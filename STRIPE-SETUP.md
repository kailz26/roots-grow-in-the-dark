# Stripe + Supabase Edge Functions — One-time setup

You're seeing **"STRIPE NOT YET CONNECTED"** because the Edge Functions that talk to Stripe haven't been deployed to your Supabase project yet. This is a one-time setup, ~30 minutes if you've never used the Supabase CLI before.

The code is already written and sitting in `supabase/functions/`. We just need to push it to Supabase + give it the keys.

---

## What you need

1. **Stripe account** with verified bank details (so payouts can land in your account)
2. **Supabase CLI** installed on your computer
3. **About 30 minutes**

---

## Step 1 — Install the Supabase CLI

**Windows (PowerShell):**
```powershell
scoop install supabase
```
If you don't have scoop: `iwr -useb get.scoop.sh | iex`

**Mac:**
```bash
brew install supabase/tap/supabase
```

**Verify:** `supabase --version`

---

## Step 2 — Link your local folder to your Supabase project

From the `WEBSITE` folder:

```bash
supabase login
supabase link --project-ref kfekuqycpfttfocjfsnj
```

(That ref comes from your `SUPABASE_URL` in `config.js`.)

---

## Step 3 — Get your Stripe keys

In your Stripe dashboard:

1. **Developers → API keys**
   - Copy **Secret key** (`sk_live_...` for real money, `sk_test_...` for testing)
2. **Developers → Webhooks → Add endpoint**
   - URL: `https://kfekuqycpfttfocjfsnj.supabase.co/functions/v1/stripe-webhook`
   - Events: `checkout.session.completed`
   - Save, then copy the **Signing secret** (`whsec_...`)

3. **Products → Add product**
   - Name: "Community Trade membership"
   - Price: $2.00 AUD, one-time
   - Copy the **Price ID** (`price_...`)

---

## Step 4 — Set the secrets in Supabase

From the `WEBSITE` folder:

```bash
supabase secrets set STRIPE_SECRET_KEY=sk_live_YOUR_KEY_HERE
supabase secrets set STRIPE_WEBHOOK_SECRET=whsec_YOUR_WEBHOOK_SECRET
supabase secrets set STRIPE_PRICE_ID=price_YOUR_PRICE_ID
supabase secrets set SB_URL=https://kfekuqycpfttfocjfsnj.supabase.co
supabase secrets set SB_SERVICE_ROLE_KEY=YOUR_SUPABASE_SERVICE_ROLE_KEY
supabase secrets set SITE_URL=https://rootsgrowinthedark.org
```

**Where to find the service role key:** Supabase dashboard → Settings → API → `service_role` key (keep it secret — it has full database access).

---

## Step 5 — Deploy the four Edge Functions

```bash
supabase functions deploy create-checkout-session --no-verify-jwt
supabase functions deploy stripe-webhook --no-verify-jwt
supabase functions deploy share-contact
supabase functions deploy send-daily-digest --no-verify-jwt
```

The `--no-verify-jwt` flag is needed for webhooks (Stripe doesn't send Supabase auth tokens) and for the checkout function (handles its own auth).

---

## Step 6 — Add the Resend API key (for digest emails)

If you've signed up for Resend (for the daily digest emails):

1. Get your API key from [resend.com](https://resend.com)
2. `supabase secrets set RESEND_API_KEY=re_YOUR_KEY`

---

## Step 7 — Test it

1. Sign in to the live site as a non-host user
2. Go to `/pay.html`
3. Click **PAY $2 ON STRIPE**
4. Use a Stripe test card if you're in test mode: `4242 4242 4242 4242`, any future expiry, any CVC, any postcode
5. After payment, you should land on `/member-dashboard.html` with **ACTIVE MEMBER** badge

If anything fails, check:
- `supabase functions logs create-checkout-session` for the function output
- Browser DevTools → Network tab for the response

---

## What's already done (no action needed)

- ✅ Edge Function code written: `supabase/functions/create-checkout-session/index.ts` + `stripe-webhook/index.ts`
- ✅ Frontend (`pay.html`) handles the Stripe redirect
- ✅ Webhook updates `profiles.paid_member = true` on successful payment
- ✅ Member dashboard shows membership status
- ✅ All RLS policies in place

## What you control

- Keys, secrets, prices — all live in Stripe + Supabase, never in the code or this repo
- Switching between test mode (`sk_test_...`) and live mode (`sk_live_...`) is just changing the secret + redeploying

---

## Going from test → live

When you're ready to take real $2 payments:

1. In Stripe: switch from Test Mode to Live Mode (top-right toggle)
2. Get a fresh **live** Secret Key, Webhook Secret, Price ID
3. Repeat Step 4 with the live values
4. Redeploy the functions (`supabase functions deploy create-checkout-session --no-verify-jwt` etc.)

---

## Troubleshooting

**"STRIPE NOT YET CONNECTED" still showing**
- Functions not deployed: run Step 5 again
- Secrets not set: `supabase secrets list` to confirm they're all there
- CORS error in browser console: redeploy the function (CORS headers are in the function code)

**Webhook not firing**
- Check Stripe → Developers → Webhooks → click your endpoint → Recent deliveries
- Look for 401/500 errors and check the Edge Function logs

**Payment succeeds but member isn't activated**
- Webhook secret mismatch: re-copy from Stripe dashboard, re-set in Supabase, redeploy
- Check `profiles` table in Supabase to confirm `paid_member` is being set

---

## Money safety reminder

- Never paste `sk_live_...` keys into Slack, email, chat, or GitHub
- The `service_role` key has full database access — same rules
- The publishable Stripe key (`pk_...`) and the Supabase anon key (`sb_publishable_...`) are safe to put in `config.js` — they're designed for browser exposure
- This file (`STRIPE-SETUP.md`) is in the deploy-zip excludes by default
