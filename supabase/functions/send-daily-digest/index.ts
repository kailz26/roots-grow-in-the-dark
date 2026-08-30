// Supabase Edge Function: send-daily-digest
// Sends a daily digest of new/active listings to each opted-in member, matched to their
// chosen categories and states.
// Run on a schedule (Supabase Scheduled Function / pg_cron / external cron) at 7am AEST.
// Deploy with: supabase functions deploy send-daily-digest --no-verify-jwt
//
// Required Edge Function secrets:
//   RESEND_API_KEY      - Resend API key
//   FROM_EMAIL          - e.g. "Roots Grow in the Dark <hello@rootsgrowinthedark.org>"
//   SITE_URL            - e.g. https://rootsgrowinthedark.org
//   CRON_SECRET         - optional bearer token for cron callers to authenticate
// (SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are auto-injected by Supabase)

import { serve } from "https://deno.land/std@0.224.0/http/server.ts";
import { createClient } from "https://esm.sh/@supabase/supabase-js@2.45.0";

const SB_URL              = Deno.env.get("SUPABASE_URL")!;
const SB_SERVICE_ROLE_KEY = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;
const RESEND_API_KEY      = Deno.env.get("RESEND_API_KEY")!;
const FROM_EMAIL          = Deno.env.get("FROM_EMAIL") ?? "Roots Grow in the Dark <hello@rootsgrowinthedark.org>";
const SITE_URL            = Deno.env.get("SITE_URL") ?? "https://rootsgrowinthedark.org";
const CRON_SECRET         = Deno.env.get("CRON_SECRET");

function esc(s: string) {
  return String(s ?? "").replace(/[&<>"']/g, (m) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]!));
}

serve(async (req) => {
  // Optional gate so random visitors can't trigger it
  if (CRON_SECRET) {
    const auth = req.headers.get("Authorization") || "";
    if (auth !== `Bearer ${CRON_SECRET}`) return new Response("Forbidden", { status: 403 });
  }

  const admin = createClient(SB_URL, SB_SERVICE_ROLE_KEY, { auth: { persistSession: false } });

  // Window: listings active in the last 26 hours (overlap to cover any slight scheduler drift)
  const since = new Date(Date.now() - 26 * 60 * 60 * 1000).toISOString();

  // Fetch eligible subscribers — opted-in profiles only
  const { data: subs, error: subsErr } = await admin
    .from("profiles")
    .select("id, display_name, digest_categories, digest_states, digest_enabled, digest_token")
    .eq("digest_enabled", true);
  if (subsErr) {
    console.error("Failed to load subscribers:", subsErr);
    return new Response(JSON.stringify({ error: subsErr.message }), { status: 500 });
  }
  if (!subs?.length) return new Response(JSON.stringify({ ok: true, sent: 0, note: "no subscribers" }), { status: 200 });

  // Pull recipient emails in batch
  const userIds = subs.map((s) => s.id);
  const { data: authUsers } = await admin.auth.admin.listUsers({ perPage: 1000 });
  const emailById = new Map<string, string>();
  (authUsers?.users ?? []).forEach((u) => { if (userIds.includes(u.id) && u.email) emailById.set(u.id, u.email); });

  // Listings in window
  const { data: listings, error: listErr } = await admin
    .from("listings_public")
    .select("id, title, i_offer, i_want, category, state, suburb, last_activity_at, owner_name")
    .eq("status", "open")
    .gte("last_activity_at", since)
    .order("last_activity_at", { ascending: false })
    .limit(400);
  if (listErr) {
    console.error("Failed to load listings:", listErr);
    return new Response(JSON.stringify({ error: listErr.message }), { status: 500 });
  }

  let sent = 0, skipped = 0, failed = 0;

  for (const sub of subs) {
    const recipientEmail = emailById.get(sub.id);
    if (!recipientEmail) { skipped++; continue; }

    const wantCats = (sub.digest_categories?.length ? sub.digest_categories : null) as string[] | null;
    const wantStates = (sub.digest_states?.length ? sub.digest_states : null) as string[] | null;

    const matching = (listings ?? []).filter((l: any) =>
      (!wantCats || wantCats.includes(l.category)) &&
      (!wantStates || wantStates.includes(l.state))
    );

    // Quiet day — don't email if nothing matches
    if (matching.length === 0) { skipped++; continue; }

    const top = matching.slice(0, 12);
    const html = renderDigest(sub.display_name ?? "neighbour", top, sub.digest_token ?? "");
    const subject = matching.length === 1
      ? `1 new listing — ${top[0].title}`
      : `${matching.length} new listings in your slice of the community`;

    const r = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: { "Authorization": `Bearer ${RESEND_API_KEY}`, "Content-Type": "application/json" },
      body: JSON.stringify({ from: FROM_EMAIL, to: [recipientEmail], subject, html }),
    });
    if (r.ok) sent++;
    else { failed++; console.warn("Send failed for", recipientEmail, await r.text().catch(() => "")); }
  }

  return new Response(JSON.stringify({ ok: true, sent, skipped, failed }), {
    status: 200,
    headers: { "Content-Type": "application/json" },
  });
});

function renderDigest(name: string, listings: any[], token: string) {
  const optOutUrl = `${SITE_URL}/digest-unsubscribe.html?t=${encodeURIComponent(token)}`;
  const items = listings.map((l) => `
    <div style="padding: 14px 0; border-bottom: 1px solid #eee;">
      <div style="font-family: 'Cinzel', serif; font-size: 10px; letter-spacing: 2px; color: #8a7a5c; margin-bottom: 4px;">${esc((l.category ?? "").toUpperCase())} · ${esc([l.suburb, l.state].filter(Boolean).join(" · "))}</div>
      <div style="font-family: Georgia, serif; font-size: 18px; color: #1a1a1a; margin-bottom: 6px;">
        <a href="${SITE_URL}/listing.html?id=${esc(l.id)}" style="color: #5c1a1a; text-decoration: none;">${esc(l.title)}</a>
      </div>
      <div style="font-size: 14px; color: #555; line-height: 1.55;">
        <strong>Offering:</strong> ${esc(l.i_offer)}<br>
        <strong>Looking for:</strong> ${esc(l.i_want)}
      </div>
      <div style="font-size: 12px; color: #999; margin-top: 4px;">by ${esc(l.owner_name ?? "a member")}</div>
    </div>
  `).join("");

  return `
    <div style="font-family: Georgia, serif; max-width: 580px; margin: 0 auto; padding: 24px 20px; color: #333;">
      <p style="font-family: 'Cinzel', serif; font-size: 11px; letter-spacing: 4px; color: #8a7a5c; margin: 0 0 6px;">ROOTS GROW IN THE DARK</p>
      <h1 style="font-family: Georgia, serif; font-weight: normal; font-size: 24px; color: #1a1a1a; margin: 0 0 20px;">Good morning, ${esc(name)}.</h1>
      <p style="font-size: 16px; color: #555; line-height: 1.6;">Here's what neighbours in your slice of the community are offering and asking for today.</p>
      ${items}
      <div style="margin-top: 28px; padding-top: 18px; border-top: 1px solid #ddd; font-size: 13px; color: #888; line-height: 1.6;">
        <a href="${SITE_URL}/trade.html" style="color: #c9a961;">Browse all current listings →</a><br>
        <a href="${SITE_URL}/member-dashboard.html" style="color: #c9a961;">Change which categories or states reach you →</a><br>
        <a href="${optOutUrl}" style="color: #888; text-decoration: underline;">Stop these emails</a>
      </div>
      <p style="font-size: 11px; color: #aaa; margin-top: 18px;">You're receiving this because you opted in for daily digests in your dashboard. We do not earn from listings — your $2 covers hosting and sending these. <em>Stay soft. Stay informed. Stay here.</em></p>
    </div>
  `;
}
