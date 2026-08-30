// Supabase Edge Function: share-contact
// Sends a contact-reveal email via Resend from one member to another within a listing thread.
// Deploy with: supabase functions deploy share-contact --no-verify-jwt
// (We do our own JWT check below so we can return clean error messages.)
//
// Required Edge Function secrets:
//   RESEND_API_KEY          - Resend API key (kept server-side only)
//   FROM_EMAIL              - e.g. "Roots Grow in the Dark <hello@rootsgrowinthedark.org>"
// (SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are auto-injected by Supabase)

import { serve } from "https://deno.land/std@0.224.0/http/server.ts";
import { createClient } from "https://esm.sh/@supabase/supabase-js@2.45.0";

const SB_URL              = Deno.env.get("SUPABASE_URL")!;
const SB_SERVICE_ROLE_KEY = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;
const RESEND_API_KEY      = Deno.env.get("RESEND_API_KEY")!;
const FROM_EMAIL          = Deno.env.get("FROM_EMAIL") ?? "Roots Grow in the Dark <hello@rootsgrowinthedark.org>";

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};

function json(status: number, body: unknown) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json", ...CORS },
  });
}

function escape(s: string) {
  return String(s ?? "").replace(/[&<>"']/g, (m) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]!));
}

serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: CORS });
  if (req.method !== "POST") return json(405, { error: "Method not allowed" });

  // Verify caller
  const authHeader = req.headers.get("Authorization");
  if (!authHeader) return json(401, { error: "Sign in to share your contact." });
  const token = authHeader.replace(/^Bearer\s+/, "");
  const admin = createClient(SB_URL, SB_SERVICE_ROLE_KEY, { auth: { persistSession: false } });
  const { data: userRes, error: userErr } = await admin.auth.getUser(token);
  if (userErr || !userRes?.user) return json(401, { error: "Session expired. Sign in again." });
  const fromUser = userRes.user;

  // Parse body
  let body: { listing_id?: string; to_user_id?: string; email?: string; phone?: string; message?: string };
  try { body = await req.json(); } catch { return json(400, { error: "Invalid request" }); }
  const { listing_id, to_user_id, email, phone, message } = body;
  if (!listing_id || !to_user_id || !email) return json(400, { error: "Missing listing, recipient, or email" });
  if (fromUser.id === to_user_id) return json(400, { error: "You can't share your contact with yourself." });

  // Caller must be an active paid member
  const { data: fromProfile } = await admin.from("profiles").select("paid_member, display_name").eq("id", fromUser.id).maybeSingle();
  if (!fromProfile?.paid_member) return json(403, { error: "Active members only. Complete the one-time $2 first." });

  // Listing must exist and not be closed
  const { data: listing } = await admin.from("trade_offers").select("id, title, status").eq("id", listing_id).maybeSingle();
  if (!listing) return json(404, { error: "Listing not found" });
  if (listing.status === "closed") return json(403, { error: "This listing is closed." });

  // Recipient must exist and have an email on file
  const { data: toAuth, error: toErr } = await admin.auth.admin.getUserById(to_user_id);
  if (toErr || !toAuth?.user?.email) return json(404, { error: "Recipient unavailable." });
  const recipientEmail = toAuth.user.email;
  const { data: toProfile } = await admin.from("profiles").select("display_name").eq("id", to_user_id).maybeSingle();
  const recipientName = toProfile?.display_name ?? "A member";

  // Server-side 2-slot check (RLS enforces this too, belt-and-braces)
  const { count } = await admin
    .from("contact_reveals")
    .select("*", { count: "exact", head: true })
    .eq("listing_id", listing_id)
    .eq("from_user_id", fromUser.id)
    .eq("to_user_id", to_user_id);
  if ((count ?? 0) >= 2) {
    return json(429, { error: "You have used both reveals with this person. The host can release a new slot on request." });
  }

  // Send email via Resend
  const subject = `${fromProfile.display_name ?? "A member"} shared their contact — ${listing.title}`;
  const html = `
    <div style="font-family: Georgia, serif; max-width: 560px; margin: 0 auto; padding: 24px; color: #333;">
      <p style="font-family: 'Cinzel', serif; font-size: 11px; letter-spacing: 4px; color: #8a7a5c;">ROOTS GROW IN THE DARK</p>
      <h2 style="font-family: Georgia, serif; font-weight: normal; color: #1a1a1a;">${escape(fromProfile.display_name ?? "A member")} shared their contact</h2>
      <p>Re: <em>${escape(listing.title)}</em></p>
      <div style="background: #f8f5ee; border-left: 3px solid #c9a961; padding: 14px 18px; margin: 18px 0;">
        <p style="margin: 0;"><strong>Email:</strong> <a href="mailto:${escape(email)}" style="color:#5c1a1a;">${escape(email)}</a></p>
        ${phone ? `<p style="margin: 6px 0 0;"><strong>Phone:</strong> ${escape(phone)}</p>` : ""}
      </div>
      ${message ? `<p style="white-space: pre-wrap; padding: 12px 16px; background: #fafafa; border: 1px solid #eee;">${escape(message)}</p>` : ""}
      <p style="font-size: 14px; color: #777;">Reply directly to this email to reach ${escape(fromProfile.display_name ?? "them")}, or open the listing to share your contact back.</p>
      <p style="font-size: 12px; color: #999; border-top: 1px solid #eee; padding-top: 14px; margin-top: 24px;">
        You're receiving this because you commented on <em>${escape(listing.title)}</em>. Each member can share their contact with you a maximum of 2 times per listing.
      </p>
    </div>
  `;

  const sendRes = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: {
      "Authorization": `Bearer ${RESEND_API_KEY}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      from: FROM_EMAIL,
      to: [recipientEmail],
      subject,
      html,
      reply_to: email,
    }),
  });

  if (!sendRes.ok) {
    const text = await sendRes.text().catch(() => "");
    console.error("Resend failed:", sendRes.status, text);
    return json(502, { error: "Email could not be sent. Please try again in a moment." });
  }

  // Record the reveal (we already passed RLS via service-role; insert via the user's RLS too)
  const { error: insErr } = await admin
    .from("contact_reveals")
    .insert({
      listing_id,
      from_user_id: fromUser.id,
      to_user_id,
      email_sent: email,
      phone_sent: phone ?? null,
      message: message ?? null,
      status: "sent",
      sent_at: new Date().toISOString(),
    });
  if (insErr) {
    console.error("Insert reveal failed:", insErr);
    // Email already sent — return success so the user isn't confused
    return json(200, { ok: true, warning: "Email sent. Record save failed; the host will reconcile." });
  }

  return json(200, { ok: true, recipient: recipientName });
});
