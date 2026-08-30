// Supabase Edge Function: stripe-webhook
// Listens for Stripe events and flips profiles.paid_member = true on successful checkout.
// Also marks ledger rows refunded when a charge is refunded in Stripe.
// Deploy with: supabase functions deploy stripe-webhook --no-verify-jwt
// (or paste this file over the function in the Supabase web dashboard)
// Add the resulting URL as a webhook endpoint in Stripe Dashboard, listening for:
//   checkout.session.completed
//   charge.refunded
//
// NOTE: a refund does NOT revoke paid_member. Site policy: people who
// cannot afford the $2 stay members; a refund only corrects the ledger.
//
// Required Edge Function secrets:
//   STRIPE_WEBHOOK_SECRET    - signing secret from Stripe (whsec_...)
// (SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are auto-injected by Supabase)

import { serve } from "https://deno.land/std@0.224.0/http/server.ts";
import { createClient } from "https://esm.sh/@supabase/supabase-js@2.45.0";

const SB_URL                = Deno.env.get("SUPABASE_URL")!;
const SB_SERVICE_ROLE_KEY   = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;
const STRIPE_WEBHOOK_SECRET = Deno.env.get("STRIPE_WEBHOOK_SECRET")!;

async function verifyStripeSig(body: string, sigHeader: string | null, secret: string): Promise<boolean> {
  if (!sigHeader) return false;
  // Header is "t=<timestamp>,v1=<sig>,v0=<sig>"
  const parts = Object.fromEntries(sigHeader.split(",").map(p => p.split("=")));
  const t = parts.t;
  const v1 = parts.v1;
  if (!t || !v1) return false;
  // Reject events older than 5 minutes
  if (Math.abs(Math.floor(Date.now() / 1000) - Number(t)) > 300) return false;
  const payload = `${t}.${body}`;
  const enc = new TextEncoder();
  const key = await crypto.subtle.importKey("raw", enc.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sigBuf = await crypto.subtle.sign("HMAC", key, enc.encode(payload));
  const sigHex = Array.from(new Uint8Array(sigBuf)).map(b => b.toString(16).padStart(2, "0")).join("");
  // Constant-time compare
  if (sigHex.length !== v1.length) return false;
  let diff = 0;
  for (let i = 0; i < sigHex.length; i++) diff |= sigHex.charCodeAt(i) ^ v1.charCodeAt(i);
  return diff === 0;
}

serve(async (req) => {
  if (req.method !== "POST") return new Response("Method not allowed", { status: 405 });

  const sig = req.headers.get("Stripe-Signature");
  const raw = await req.text();
  const ok = await verifyStripeSig(raw, sig, STRIPE_WEBHOOK_SECRET);
  if (!ok) return new Response("Bad signature", { status: 400 });

  let event: any;
  try { event = JSON.parse(raw); } catch { return new Response("Bad payload", { status: 400 }); }

  // Refund made in Stripe: mark the matching ledger row so the dashboard
  // totals stay honest. Membership is deliberately left untouched.
  if (event.type === "charge.refunded") {
    const charge = event.data?.object ?? {};
    const intent = charge.payment_intent;
    if (!intent) return new Response("missing payment_intent", { status: 200 });
    const admin = createClient(SB_URL, SB_SERVICE_ROLE_KEY, { auth: { persistSession: false } });
    const { error } = await admin
      .from("payments")
      .update({ refunded: true, refunded_at: new Date().toISOString(), refund_note: "Refunded via Stripe" })
      .eq("stripe_payment_intent", intent);
    if (error) console.error("Failed to mark refund:", error);
    return new Response(JSON.stringify({ ok: true, refunded: intent }), {
      status: 200,
      headers: { "Content-Type": "application/json" },
    });
  }

  if (event.type !== "checkout.session.completed") {
    return new Response("ignored", { status: 200 });
  }

  const session = event.data?.object ?? {};
  const userId = session.metadata?.user_id ?? session.client_reference_id;
  if (!userId) return new Response("missing user_id", { status: 400 });

  const admin = createClient(SB_URL, SB_SERVICE_ROLE_KEY, { auth: { persistSession: false } });

  const { error } = await admin
    .from("profiles")
    .update({ paid_member: true })
    .eq("id", userId);

  if (error) {
    console.error("Failed to mark paid_member:", error);
    return new Response("db error", { status: 500 });
  }

  // Record the payment in the ledger (idempotent via unique stripe_session_id)
  const payErr = await admin.from("payments").upsert({
    user_id:               userId,
    email:                 session.customer_email ?? session.customer_details?.email ?? null,
    amount_cents:          session.amount_total ?? 200,
    currency:              session.currency ?? "aud",
    stripe_session_id:     session.id ?? null,
    stripe_payment_intent: session.payment_intent ?? null,
  }, { onConflict: "stripe_session_id" }).then(r => r.error);

  if (payErr) console.error("Failed to record payment:", payErr);
  // We do NOT 500 here — paid_member is already set; missing ledger row is a nuisance not a blocker.

  return new Response(JSON.stringify({ ok: true, user_id: userId }), {
    status: 200,
    headers: { "Content-Type": "application/json" },
  });
});
