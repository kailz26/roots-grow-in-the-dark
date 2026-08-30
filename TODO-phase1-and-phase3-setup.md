# TODO — Phase 1 (Usability) + Phase 3 (Notifications) setup

Everything on this list is stuff YOU do (Kayla). The code side (frontend and Edge Function) I'll write and ship in the zips. This is the setup work on the Supabase and Resend side that only you can do because it involves your accounts and DNS.

Do these in order. If you hit an error, stop and tell me — do not push through hoping it will work later.

---

## PHASE 1 — Usability (do this now)

### Step 1. Run the location SQL migration in Supabase

**Time:** 2 minutes.

1. Go to https://supabase.com/dashboard and open your **rgitd** project
2. Left sidebar → **SQL Editor** → **New query**
3. Open the file `D:\11.WEBSITES\ROOTS GROW IN THE DARK\PART3\CURIOSITY\WEBSITE\supabase-add-location.sql` in Notepad
4. Select all (Ctrl+A), copy (Ctrl+C)
5. Paste into the SQL Editor
6. Click **Run** (or Ctrl+Enter)
7. Bottom panel should say **"Success. No rows returned."**

**What this does:**
- Adds `postcode`, `latitude`, `longitude` to your listings and profiles tables
- Creates `notification_preferences` and `notification_queue` tables (for Phase 3)
- Adds a distance calculation function
- Sets up a trigger that will queue notifications when new listings are posted (will do nothing until Phase 3 is live)

**To verify it worked:**
- Left sidebar → **Table Editor**
- You should see `notification_preferences` and `notification_queue` in the table list
- Open `trade_offers` — should have new columns `postcode`, `latitude`, `longitude` at the far right
- Open `profiles` — same columns added

### Step 2. Deploy v53 (I'll build after we agree on scope)

Once I've written the frontend changes, I'll ship a v53 zip. Upload as usual to Cloudflare Pages.

### Step 3. Test posting a listing with a postcode

After v53 deploy:
1. Log into the site
2. Post a test listing
3. Check that postcode field appears and requires input
4. Check that lat/lng populates automatically after you enter postcode

If lat/lng doesn't populate — see the Troubleshooting section below.

### Step 4. Set your own home postcode

1. Go to your member dashboard / profile
2. Enter your Perth (or wherever) postcode
3. Save

Now when you browse the community page, radius filtering will use your home location.

**That's Phase 1 done.**

---

## PHASE 3 — Notifications (do this when Phase 1 is stable)

Only start Phase 3 after Phase 1 has been running for at least a few days and you're happy with how listings work. Notifications multiply user impact but also multiply risk (spam, permission problems, wrong-people-pinged).

### Step 5. Verify your sending domain in Resend

**Time:** 15 minutes (5 min work, 10 min waiting for DNS).

Resend needs to prove that emails coming from `@rootsgrowinthedark.org` are legitimately sent by us. This is done by adding DNS records that only your Cloudflare account can add.

1. Log into https://resend.com/domains
2. Click **Add Domain**
3. Enter **rootsgrowinthedark.org**
4. Resend gives you **3 or 4 DNS records** to add (usually TXT + CNAME records for DKIM, MX for return-path)
5. In a new tab, log into Cloudflare → your rootsgrowinthedark.org domain → DNS records
6. For each Resend record: click **Add record**, choose the type (TXT/CNAME/MX), copy the name and value from Resend
7. When done, back in Resend click **Verify DNS records**
8. Should turn green within a minute or two (sometimes up to 15 min if Cloudflare is slow)

**What this does:** Allows the Edge Function to send emails from a `noreply@rootsgrowinthedark.org` address (or whatever you choose). Without domain verification, Resend can only send from resend.dev test domains, which look untrustworthy.

**Common gotcha:** Cloudflare has an "auto-proxy" toggle on some records (orange cloud vs grey cloud). For TXT and MX records, this should be OFF (grey cloud). For CNAME records used by Resend, it should also be OFF.

### Step 6. Add the Resend API key to Supabase secrets

**Time:** 3 minutes.

The Edge Function needs the API key to call Resend, and that key must not be in the frontend code where anyone can see it. So it lives as a secret in Supabase.

1. In Resend: go to **API Keys**, click **Create API Key**, name it `rgitd-notifications`, permission **Sending access**, click Create
2. Copy the key (it starts with `re_`). You will not see it again.
3. In Supabase Dashboard → **Project Settings** → **Edge Functions** → **Secrets**
4. Click **Add new secret**
5. Name: `RESEND_API_KEY`
6. Value: paste the Resend key
7. Click Save

Add a second secret at the same time:
1. Name: `RESEND_FROM_EMAIL`
2. Value: `Roots Grow in the Dark <noreply@rootsgrowinthedark.org>`
3. Click Save

### Step 7. Deploy the send-notifications Edge Function

**Time:** 5 minutes.

I'll write the Edge Function code and put it in `WEBSITE/supabase/functions/send-notifications/` in a future zip. To deploy it:

1. Install the Supabase CLI on your machine if not already: https://supabase.com/docs/guides/cli/getting-started
2. Open a terminal in `D:\11.WEBSITES\ROOTS GROW IN THE DARK\PART3\CURIOSITY\WEBSITE`
3. Log in: `supabase login` (opens browser to authenticate)
4. Link project: `supabase link --project-ref <your-project-ref>` (project ref is in your Supabase dashboard URL)
5. Deploy: `supabase functions deploy send-notifications`

**If Supabase CLI is too fiddly:** you can also copy-paste the function code directly into the Edge Function editor in the Supabase dashboard (Left sidebar → Edge Functions → New Function).

### Step 8. Schedule the Edge Function to run every minute

The function only sends notifications when triggered. We want it to trigger every minute to check the queue for pending notifications.

1. Supabase Dashboard → **Database** → **Cron Jobs** (or **Extensions** → enable `pg_cron` first)
2. Click **Create Job**
3. Name: `send-pending-notifications`
4. Schedule: `* * * * *` (every minute)
5. SQL: 
   ```sql
   select net.http_post(
     url := 'https://<project-ref>.supabase.co/functions/v1/send-notifications',
     headers := jsonb_build_object('Authorization', 'Bearer <anon-key>')
   );
   ```
6. Save

### Step 9. Send yourself a test email

1. Post a test listing that matches your notification preferences (same category, within radius)
2. Wait 60 seconds
3. Check your email inbox

If it works: the whole pipeline is live.

If it doesn't: check the Edge Function logs in the Supabase dashboard for the error.

---

## Troubleshooting

**"Lat/lng didn't populate when I entered a postcode"**
- The frontend uses OpenStreetMap Nominatim for postcode lookup. If the network call fails or the postcode isn't recognised, it silently falls back to postcode-only matching. Symptoms: your listing shows in "same postcode" results but not in radius results.
- Fix: manually enter lat/lng in the profile/listing form (there's a "get my location" button that uses browser geolocation).

**"Verify DNS records" won't turn green in Resend**
- Check that Cloudflare has propagated the records (can take up to an hour, usually 2-5 minutes). Try https://dnschecker.org to check the specific record.
- Check that Cloudflare's proxy cloud is grey (not orange) on the record.
- Check that you copied the value exactly, including any trailing dots.

**Notifications not being queued**
- SQL to check the queue: `select * from notification_queue order by created_at desc limit 20;`
- If the queue is empty when a listing is posted:
  - The listing might not have `latitude` and `longitude` populated
  - No users have notification preferences set
  - The trigger might not have run — check Supabase logs

**Notifications queued but not sent**
- Check the Edge Function logs for errors
- Check the Resend dashboard for delivery status
- Check the recipient's spam folder

---

## What NOT to do

- Don't share the Resend API key with anyone. If it leaks, rotate it immediately.
- Don't skip domain verification. Sending from unverified domains gets you flagged as spam.
- Don't run the notification job more often than once per minute. Rate limits apply.
- Don't reduce the quiet hours to nothing. People will opt out of your service if you page them at 3am.
- Don't send more than one notification per user per listing. The current trigger only queues once per new listing-status transition.

---

## What's already covered vs what you still need to do

**Already done (in code shipping in v53):**
- SQL migration file written
- Frontend changes to listing form (postcode input with Nominatim lookup + browser geolocation fallback)
- Frontend changes to community page (search, filter chips, radius, sort)
- Frontend for profile settings (home postcode + preferences)
- Notification preferences page
- Notification opt-in UI
- Edge Function code (in `supabase/functions/send-notifications/`)

**You do (this file):**
- Run the SQL in Supabase (Step 1)
- Verify domain in Resend (Step 5)
- Add secrets to Supabase (Step 6)
- Deploy Edge Function (Step 7)
- Schedule cron job (Step 8)
- Test (Step 9)

---

Last updated: 2026-06-30
