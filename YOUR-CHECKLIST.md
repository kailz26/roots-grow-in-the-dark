# YOUR CHECKLIST — everything you (Kayla) still need to do outside the browser

This is the master index. Detail steps live in the linked files.

Do them in this order. Each unlocks a feature that's already built into the site but currently sitting inert.

---

## 1. Location migration (Phase 1) — 2 minutes

**Why:** Enables the postcode + radius + distance sort on the community trade page. Without this, the v53 features have nothing to save into and nothing to query from.

**Where:** Supabase dashboard → SQL Editor.

**Detail:** [TODO-phase1-and-phase3-setup.md](TODO-phase1-and-phase3-setup.md) — Step 1 only.

**Verify:** Sign in → dashboard → EDIT PROFILE → the POSTCODE + SEARCH RADIUS rows appear.

---

## 2. Stripe + paid membership — ~30 minutes

**Why:** The community trade page still says "STRIPE NOT YET CONNECTED" because the Edge Functions haven't been pushed. Until this is done, the $2 paywall does nothing and no one can become a paid member.

**Where:** Terminal (Supabase CLI) + Stripe dashboard + Supabase secrets.

**Detail:** [STRIPE-SETUP.md](STRIPE-SETUP.md) — all 7 steps.

**One-off setup.** You install the Supabase CLI once, deploy four Edge Functions once, set six secrets once. After that, going test → live is just re-setting the keys with the live values and redeploying.

**Verify:** Sign in as a non-host, go to `/pay.html`, click PAY. Use test card `4242 4242 4242 4242`. Should land back on member dashboard with ACTIVE MEMBER badge.

---

## 3. Resend + notifications (Phase 3) — 15 min work + ~24 hr DNS wait

**Why:** New listings will silently queue notifications for people within radius, but with nothing to actually send the email. This step lights the fuse.

**Where:** Resend + Cloudflare DNS + Supabase secrets.

**Detail:** [TODO-phase1-and-phase3-setup.md](TODO-phase1-and-phase3-setup.md) — Steps 5 through 9.

**Only start this after Phase 1 has been live for a few days** and you're happy with how listings work. Notifications multiply impact but also multiply the way things go wrong (spam, wrong people pinged, 3am emails).

**Verify:** Post a test listing that matches your own notification preferences. Wait 60 seconds. Check inbox.

---

## Quick reference — files in this folder

| File | What it covers |
|---|---|
| `YOUR-CHECKLIST.md` | This file. Master index. |
| `STRIPE-SETUP.md` | Stripe + Supabase Edge Function deployment |
| `TODO-phase1-and-phase3-setup.md` | Location SQL migration + Resend/notifications |
| `supabase-add-location.sql` | The SQL you paste into Supabase for Phase 1 |
| `supabase-a9-trade-system.sql` | The original trade-system SQL (already run) |
| `supabase-a9-*.sql` | Older trade-system migrations (already run) |
| `supabase/functions/` | Edge Function source code (deployed via CLI in Step 2) |

---

## Rules of thumb

- **Never paste `sk_live_...` or `service_role` keys into chat, email, or GitHub.** They give full access.
- **Test mode first.** Stripe test keys start with `sk_test_...`. Test card `4242 4242 4242 4242` works in test mode only. When you're happy, switch to live.
- **Verify each step before moving on.** If step 1 didn't work, fix it before starting step 2 — errors compound.
- **If a step gets confusing, stop and tell me.** Do not push through hoping it'll work later. The specific error message is usually enough for me to point at the fix.

## Content backlog — docs to write later

These aren't setup work — they're new library docs Kayla flagged and I'll write when we come back to them.

| Slug | Title | Angle |
|---|---|---|
| `solar-batteries-rebates` | Solar and Batteries — Rebates, Door-knockers, and Who Really Pays | Door-to-door playbook, how "rebates" are actually funded, the network-cost shift onto renters and low-income, feed-in tariff collapse, buyer protection, complaint pathways |
| `offshore-petroleum` | Offshore Petroleum in Australia — Scarborough, Barossa, the Otway Basin | Woodside, Santos, INPEX, seismic surveying, NOPSEMA approvals, Traditional Owner consultation failures (Tiwi Islands Federal Court), the "fracking oceans" framing |

Last updated: 2026-07-01
