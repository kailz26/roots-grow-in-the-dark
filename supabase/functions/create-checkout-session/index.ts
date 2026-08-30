// Supabase Edge Function: create-checkout-session
// Creates a Stripe Checkout session for the $2 one-time membership contribution.
// Deploy with: supabase functions deploy create-checkout-session --no-verify-jwt
//
// Required Edge Function secrets:
//   STRIPE_SECRET_KEY   - Stripe secret key (sk_live_... or sk_test_...)
//   SITE_URL            - e.g. https://rootsgrowinthedark.org
// (SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are auto-injected by Supabase)

import { serve } from "https://deno.land/std@0.224.0/http/server.ts";
import { createClient } from "https://esm.sh/@supabase/supabase-js@2.45.0";

const SB_URL              = Deno.env.get("SUPABASE_URL")!;
const SB_SERVICE_ROLE_KEY = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;
const STRIPE_SECRET_KEY   = Deno.env.get("STRIPE_SECRET_KEY")!;
const SITE_URL            = Deno.env.get("SITE_URL") ?? "https://rootsgrowinthedark.org";

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};

function json(status: number, body: unknown) {
  return new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json", ...CORS } });
}

serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: CORS });
  if (req.method !== "POST") return json(405, { error: "Method not allowed" });

  const authHeader = req.headers.get("Authorization");
  if (!authHeader) return json(401, { error: "Sign in to continue." });
  const token = authHeader.replace(/^Bearer\s+/, "");
  const admin = createClient(SB_URL, SB_SERVICE_ROLE_KEY, { auth: { persistSession: false } });
  const { data: userRes, error: userErr } = await admin.auth.getUser(token);
  if (userErr || !userRes?.user) return json(401, { error: "Session expired. Sign in again." });
  const user = userRes.user;

  // If already paid, redirect them home — don't take their money twice
  const { data: profile } = await admin.from("profiles").select("paid_member").eq("id", user.id).maybeSingle();
  if (profile?.paid_member) return json(200, { already_paid: true, redirect: `${SITE_URL}/member-dashboard.html` });

  let body: { next?: string };
  try { body = await req.json(); } catch { body = {}; }
  const nextPath = (body.next ?? "/member-dashboard.html").replace(/^https?:\/\/[^/]+/, "");
  const safeNext = nextPath.startsWith("/") ? nextPath : `/${nextPath}`;

  const successUrl = `${SITE_URL}${safeNext}${safeNext.includes("?") ? "&" : "?"}paid=1`;
  const cancelUrl  = `${SITE_URL}/member-dashboard.html?paid=cancel`;

  // Stripe Checkout Sessions API (one-time payment, $2 AUD)
  const params = new URLSearchParams();
  params.append("mode", "payment");
  params.append("success_url", successUrl);
  params.append("cancel_url", cancelUrl);
  params.append("customer_email", user.email ?? "");
  params.append("client_reference_id", user.id);
  params.append("metadata[user_id]", user.id);
  params.append("payment_intent_data[metadata][user_id]", user.id);
  params.append("line_items[0][price_data][currency]", "aud");
  params.append("line_items[0][price_data][unit_amount]", "200");
  params.append("line_items[0][price_data][product_data][name]", "Roots Grow in the Dark — one-time member contribution");
  params.append("line_items[0][price_data][product_data][description]", "Keeps bots out and signals you are real. The project does not earn from member exchanges.");
  params.append("line_items[0][quantity]", "1");
  params.append("submit_type", "donate");
  params.append("allow_promotion_codes", "false");

  const stripeRes = await fetch("https://api.stripe.com/v1/checkout/sessions", {
    method: "POST",
    headers: {
      "Authorization": `Bearer ${STRIPE_SECRET_KEY}`,
      "Content-Type": "application/x-www-form-urlencoded",
    },
    body: params.toString(),
  });

  if (!stripeRes.ok) {
    const errText = await stripeRes.text().catch(() => "");
    console.error("Stripe checkout failed:", stripeRes.status, errText);
    return json(502, { error: "Could not start checkout. Please try again in a moment." });
  }
  const session = await stripeRes.json();
  return json(200, { url: session.url });
});
