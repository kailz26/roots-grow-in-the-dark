# Sign-in code setup (one-time, about 5 minutes)

The login page now accepts a one-time code as well as the link. The code is typed straight into the page, so nothing opens in a new window and you stay in the tab you started in.

For the code to actually appear in the email, the Supabase email templates need one small addition. Supabase already generates the code every time; the default template just never shows it.

## Step 1. Open the templates

1. Go to https://supabase.com/dashboard and open your project
2. Left sidebar: **Authentication**
3. Click **Emails** (sometimes shown as **Email Templates**)
4. You will see tabs like Confirm signup, Invite user, Magic Link, and so on

## Step 2. Update the Magic Link template

Click the **Magic Link** tab. Replace whatever is in the message body with this:

```html
<h2>Your sign-in for Roots Grow in the Dark</h2>

<p>Two ways in. Use whichever is easier.</p>

<p><strong>Option 1.</strong> Type this code on the sign-in page:</p>

<p style="font-size: 28px; letter-spacing: 6px; font-weight: bold;">{{ .Token }}</p>

<p><strong>Option 2.</strong> Click this link:</p>

<p><a href="{{ .ConfirmationURL }}">Sign me in</a></p>

<p>The code and link work once and expire in an hour. If you did not ask for this email, you can safely ignore it. Nobody can get into your account without it.</p>
```

Click **Save**.

## Step 3. Update the Confirm signup template

New people (the I'M NEW HERE button) get a different template. Click the **Confirm signup** tab and replace the body with this:

```html
<h2>Welcome to Roots Grow in the Dark</h2>

<p>Two ways to finish setting up. Use whichever is easier.</p>

<p><strong>Option 1.</strong> Type this code on the sign-in page:</p>

<p style="font-size: 28px; letter-spacing: 6px; font-weight: bold;">{{ .Token }}</p>

<p><strong>Option 2.</strong> Click this link:</p>

<p><a href="{{ .ConfirmationURL }}">Confirm my email</a></p>

<p>The code and link work once and expire in an hour. If you did not sign up, you can safely ignore this email.</p>
```

Click **Save**.

## Step 4. Test it

1. Upload the new site zip first (the login page needs the new code box)
2. Go to the login page, enter your email, send
3. The email should now show a big code plus the link (yours are 8 digits)
4. Type the code into the box on the login page and press SIGN IN

## Why "Could not send" kept happening

Supabase's built-in email service only allows a couple of auth emails per hour. Your testing today used them up, so it refused to send more. That is also why it felt random: it works, then suddenly it does not.

The login page now tells you honestly when this happens, shows a countdown before you can resend, and lets you use the code from an email you already received instead of forcing a fresh one.

## The permanent fix: send auth emails through Resend

This removes the hourly limit almost entirely and makes the emails come from hello@rootsgrowinthedark.org instead of Supabase's address. Do this after your Resend account is verified (Phase 3 in TODO-phase1-and-phase3-setup.md):

1. In Resend: create an API key if you have not already (starts with `re_`)
2. In Supabase: **Project Settings** (gear icon) then **Authentication**, scroll to **SMTP Settings**
3. Toggle **Enable Custom SMTP** on and fill in:
   - Sender email: `hello@rootsgrowinthedark.org`
   - Sender name: `Roots Grow in the Dark`
   - Host: `smtp.resend.com`
   - Port: `465`
   - Username: `resend`
   - Password: your Resend API key
4. Save, then send yourself a test sign-in email

Until this is done, sign-in emails come from Supabase's own address (something like noreply@mail.app.supabase.io), not hello@rootsgrowinthedark.org, and the hourly limit stays low.
