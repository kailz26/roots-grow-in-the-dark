# Cyber Security Basics for Australians

A practical guide to protecting yourself from cyber attacks, grounded in Australian government guidance. Sibling to the seven topic source maps and the citizen's companion, political mechanics, and community action documents in this folder.

The other documents map surveillance and infrastructure. This one is narrower and more urgent: how to keep your devices, accounts, and data from being compromised by criminals, scammers, and opportunists who exploit the digital infrastructure we all rely on.

This document is sourced from the Australian Cyber Security Centre (ACSC), the eSafety Commissioner, the Department of Home Affairs, and IDCARE. Specific malware names will date; the underlying defences (MFA, updates, password manager, backups, caution with links) remain constant.

<div class="quick-actions-card">
  <div class="quick-actions-label">Quick actions</div>
  <div class="quick-actions-grid">
    <div class="qa-block">
      <div class="qa-block-label">Who to call (free)</div>
      <div class="qa-phone">
        <span class="qa-phone-label">IDCARE - identity and cyber support</span>
        <a href="tel:1800595160" class="qa-phone-num">1800 595 160</a>
      </div>
      <div class="qa-phone">
        <span class="qa-phone-label">ACSC Hotline (24 hours)</span>
        <a href="tel:1300292371" class="qa-phone-num">1300 292 371</a>
      </div>
      <div class="qa-phone">
        <span class="qa-phone-label">Your bank's lost-card line</span>
        <span class="qa-phone-num">Back of card</span>
      </div>
    </div>
    <div class="qa-block">
      <div class="qa-block-label">Where to start</div>
      <div class="qa-form">
        <a href="https://www.cyber.gov.au/report-and-recover/report" target="_blank" rel="noopener" class="qa-form-link">Report cybercrime to ReportCyber</a>
        <span class="qa-badge">Official</span>
      </div>
      <div class="qa-form">
        <a href="https://www.scamwatch.gov.au/report-a-scam" target="_blank" rel="noopener" class="qa-form-link">Report a scam (Scamwatch)</a>
        <span class="qa-badge">Official</span>
      </div>
      <div class="qa-form">
        <a href="https://www.equifax.com.au/personal/products/credit-ban" target="_blank" rel="noopener" class="qa-form-link">Free credit ban (Equifax)</a>
        <span class="qa-badge">Official</span>
      </div>
    </div>
  </div>
  <div class="qa-first-step">
    <strong>If your account was just hacked or your data was just leaked:</strong> Change the password on the affected account AND on any other account that used the same password. Turn on two-factor authentication (2FA) on your email, your bank, your super, your MyGov. Place a free credit ban with all three bureaus (Equifax, illion, Experian) so no new accounts can be opened in your name. IDCARE 1800 595 160 will walk you through what else to do - free.
  </div>
  <a href="action.html?s=data-breach" class="qa-fullguide">→ Full quick-action guide: my data was leaked or my account was hacked</a>
</div>

## Abbreviation key

| Acronym | Meaning |
|---|---|
| ACSC | Australian Cyber Security Centre (part of ASD) |
| ASD | Australian Signals Directorate |
| MFA | Multi-Factor Authentication |
| 2FA | Two-Factor Authentication (a form of MFA) |
| SIM | Subscriber Identity Module (your phone's identity) |
| MDM | Mobile Device Management |
| VPN | Virtual Private Network |
| BYOD | Bring Your Own Device |
| IDCARE | National identity and cyber support service |
| NDB | Notifiable Data Breach scheme |
| OBD-II | On-Board Diagnostics port (vehicle telematics) |
| HIBP | Have I Been Pwned |

## See also in this folder

- `citizens-companion-au.md` section 12 for what to do after a data breach notification
- `legal-framework-au.md` for the SOCI Act and Cyber Security Act 2024
- `data-centres-au.md` section 8 for sovereign cloud and IRAP
- `before-you-die-au.md` for legacy contact setup (distinct from recovery contacts)

---

## 1. The three simplest actions (ACSC priority one)

The Australian government's "Act Now. Stay Secure." campaign highlights three simple actions that make the biggest difference. If you do nothing else, do these.

| Action | What it means | Why it works |
|---|---|---|
| Use a unique, strong passphrase for every account | A long, memorable phrase (for example, "Blue!Banana\$Tiger*Cloud9"). Different for every account. | Length matters more than complexity. A four-word passphrase takes thousands of years to crack with current methods. |
| Turn on multi-factor authentication (MFA) | A second check (SMS code, authenticator app, biometric, hardware key) when you log in. | Even if a password is stolen, the attacker cannot log in without the second factor. |
| Install software updates immediately | Updates for your phone, laptop, apps, and router. Turn on automatic updates. | Most attacks exploit known vulnerabilities that have already been patched. Updates close the door. |

Cybercrime is reported in Australia every few minutes. The ACSC's annual cyber threat report shows over 87,000 reports in recent financial years. Most are preventable with basic hygiene.

### 1.1 Passphrase vs password - what's the difference?

A passphrase is a sequence of random words. A password is anything else. Passphrases beat passwords because length is more important than complexity.

**Weak** (short, predictable pattern): `P@ssw0rd2024`

**Strong** (long, random, memorable): `Cabbage-Diffident-Locomotive-Snooze-7`

The classic example from xkcd is `correct horse battery staple` - four random words, easy to remember, takes thousands of years to crack.

**Rules:**

- Length matters most. Aim for 4 or more random words, or 20+ characters total.
- Do not use famous quotes, song lyrics, or common phrases (`My cat is fluffy` is weak because it is a common pattern).
- Use random words, not meaningful ones. Your password manager can generate them.
- Add a number or special character if a site requires one, but length still beats complexity.

---

## 2. The full ACSC checklist (when you have more time)

The ACSC recommends these additional steps beyond the priority three.

| Step | How to do it | Approximate time |
|---|---|---|
| Back up your devices | Copy important files to an external hard drive or cloud storage. Keep the external drive disconnected when not in use. | 30 to 60 minutes initial; ongoing |
| Use a password manager | A tool that stores and generates unique passwords for each account. See section 7 below. | 15 minutes to set up |
| Turn on automatic updates | On your phone, laptop, router, and apps. | 5 minutes |
| Use antivirus software | Windows Defender (built in to Windows) is sufficient for most people. Keep it active. | Already running |
| Watch for scams | Do not click links in unsolicited messages. Verify by contacting the organisation through a known channel. | Ongoing habit |
| Disable macros in Office files | Only enable macros if you are certain the file is safe. | 2 minutes |
| Test your backups | Periodically restore a file from backup to confirm it works. A backup you can't restore from is not a backup. | 10 minutes, quarterly |

**Official source:** <https://www.cyber.gov.au/>

### 2.1 How to do a backup - step by step

| Device | How to back up |
|---|---|
| Windows | Settings, Update & Security, Backup, Add a drive (external hard drive). Or use File History. For cloud, OneDrive is built in. |
| Mac | System Settings, Time Machine, Add Backup Disk (external hard drive). For cloud, iCloud is built in. |
| iPhone or iPad | Settings, your name, iCloud, iCloud Backup, Back Up Now. Or back up to a computer via Finder (Mac) or iTunes (Windows). |
| Android | Settings, Google, Backup, Back up now (to Google Drive). Or use a third-party app for local backups. |

### The 3-2-1 backup rule (the gold standard for important data)

- **3 copies** of your data (the working copy plus two backups)
- **2 different media types** (for example, internal drive plus external hard drive plus cloud)
- **1 copy stored offline or offsite** (disconnected from your computer or in a different physical location, so ransomware or theft can't get all copies)

**For most people this means:** working copy on your computer, an automatic backup to an external hard drive (disconnected when not in use), and an automatic backup to a cloud service (iCloud, Google Drive, OneDrive, Dropbox).

**Test your backup quarterly.** Restore one file. If you cannot restore it, your backup is theoretical, not real.

---

## 3. Defending against specific threats

### 3.1 Ransomware

Ransomware encrypts your files and demands payment to unlock them. Key defences:

| Protection | Why it works |
|---|---|
| Regular backups stored offline | You can restore your data without paying the ransom. The backup must be disconnected from your computer when not in use, otherwise the ransomware may encrypt the backup too. |
| Keep software updated | Patches known vulnerabilities that ransomware exploits to get in. |
| Use MFA on critical accounts (email, banking, cloud storage) | Prevents attackers from gaining the foothold they need to deploy ransomware. |
| Be cautious with email links and attachments | Most ransomware arrives via phishing. Treat unexpected attachments as hostile until proven safe. |
| Restrict administrator privileges | Use a standard (non-admin) account for daily work. Reserve admin accounts for installing software. |

**If you are attacked:**
- Do not pay the ransom. There is no guarantee you will get your data back. Payment funds criminal networks.
- Disconnect the infected device from the network and the internet.
- Report to the ACSC via ReportCyber at <https://www.cyber.gov.au/report-and-recover/report>
- Report to local police.

### 3.2 Phishing

Phishing is the most common delivery method for malware and account compromise.

**How to recognise a phishing attempt:**

- Urgent or threatening language ("Your account will be closed")
- Requests for personal information (password, credit card, MFA code)
- Sender email address that does not match the organisation (for example "support@paypa1.com" instead of "support@paypal.com")
- Poor spelling and grammar (though sophisticated phishing now uses AI-polished language)
- Unexpected attachments or links
- Sense of urgency or fear

**What to do if you are unsure:** Do not click. Contact the organisation directly using a known phone number or website (not the one in the message).

A newer variant is the "fake CAPTCHA" attack where a prompt tricks users into running malicious commands. The general rule: never run a command in Terminal or PowerShell that was given to you by a website or email, no matter how plausible the framing.

### 3.3 Infostealer malware

Infostealer malware steals credentials, browser data, cryptocurrency wallets, and files. It is often delivered through fake CAPTCHA prompts or compromised legitimate websites.

**Protection:**

- Keep your browser and operating system updated.
- Do not run commands in Terminal or PowerShell unless you are certain of their source.
- Use MFA on all accounts. Infostealers that capture only passwords cannot bypass MFA.
- Use a dedicated password manager rather than storing passwords in your browser.
- Be wary of cracked software, illegal streaming sites, and "free" downloads of paid tools. These are common infostealer distribution channels.

### 3.4 SIM swapping

SIM swapping is when an attacker convinces your telco to transfer your phone number to a SIM in their possession. Once they have your number, SMS-based MFA codes go to them.

**Protection:**

- Use authenticator apps (Google Authenticator, Microsoft Authenticator, Authy, or 1Password's built-in TOTP) instead of SMS for MFA where possible.
- Ask your telco about a SIM swap lock or port-out PIN. Telstra, Optus, and TPG/Vodafone each have different processes.
- Be suspicious if your phone suddenly loses service. Contact your telco immediately.

---

## 4. Device-specific guidance

### Windows

| Action | How to do it |
|---|---|
| Turn on automatic updates | Settings, Windows Update, enable automatic updates |
| Use Windows Defender | Built in and active by default. Ensure real-time protection is on. |
| Use a standard (non-admin) account | Create a separate administrator account for installations. Use your standard account for daily work. |
| Enable BitLocker (where available) | Encrypts your hard drive in case of theft |

### Mac

| Action | How to do it |
|---|---|
| Turn on automatic updates | System Settings, General, Software Update, enable automatic updates |
| Enable Gatekeeper | System Settings, Privacy & Security, allow apps from App Store and identified developers |
| Use FileVault | Encrypts your hard drive |
| Be cautious with Terminal commands | Recent versions of macOS warn when pasted commands may be malware |

### iPhone / iPad

| Action | How to do it |
|---|---|
| Keep iOS updated | Settings, General, Software Update, automatic updates |
| Use a strong passcode (6 digits or alphanumeric) | Settings, Face ID & Passcode |
| Enable Find My | Settings, your name, Find My |
| Review app permissions | Settings, Privacy & Security |
| Use Lockdown Mode if you are a high-risk individual (journalist, activist, politician, DV survivor) | Settings, Privacy & Security, Lockdown Mode |

### Android

| Action | How to do it |
|---|---|
| Keep Android updated | Settings, System, System update |
| Install apps only from Google Play Store | Avoid sideloading APKs from unknown sources |
| Disable installation from unknown sources | Settings, Security, Unknown sources |
| Review app permissions | Settings, Apps, the app, Permissions |
| Use Google Play Protect | Settings, Security, Google Play Protect (should be on by default) |

---

## 5. Router and home network

Your home router is the gateway to your internet connection. A compromised router exposes every device on your network.

| Action | How to do it |
|---|---|
| Change the default administrator password | Use a strong passphrase. Default passwords are easily guessed. |
| Update router firmware | Check your router manufacturer's website or admin panel. |
| Disable remote management | Unless you need it, turn off access to the router admin panel from the internet. |
| Use WPA3 (or WPA2) encryption | Settings, Wi-Fi, Security. Do not use WEP or unencrypted networks. |
| Change the default SSID (network name) | Avoid default names that reveal the router model. |
| Disable WPS | Wi-Fi Protected Setup is a known vulnerability. |
| Set up a guest network for visitors and IoT devices | Keeps untrusted devices off your main network. |

---

## 6. VPNs - what they do and when to use them

A VPN encrypts the connection between your device and the VPN server. It hides your IP address from the website you are visiting and hides your browsing from your ISP (your ISP sees only that you are connected to a VPN server, not the sites you visit).

**When to use a VPN:**

- On public Wi-Fi (cafés, airports, hotels)
- When travelling in countries with internet censorship
- When you want to hide your IP address from a specific website
- For sensitive activity (banking on public Wi-Fi, journalism, advocacy work)

**What a VPN does NOT do:**

- It does not make you anonymous. The VPN provider can log your activity. Choose a provider with a verified no-logs policy.
- It does not protect you from malware, phishing, or weak passwords. A VPN is not a substitute for MFA, updates, or password hygiene.
- It does not bypass all geo-blocking. Streaming services often block known VPN IPs.

**Free VPNs:** Most free VPNs are not trustworthy. They may log and sell your data, inject ads, or contain malware. ProtonVPN has a free tier with reasonable privacy protections (Switzerland-based, no-logs). Otherwise use a reputable paid VPN or none at all.

**Australian context:** The TIA Act mandatory metadata retention regime requires your ISP to store your browsing metadata for two years. A VPN can hide your browsing from your ISP, but the VPN provider may be subject to similar laws depending on where they are based. If this matters to you, choose a provider outside the Five Eyes jurisdictions (Australia, US, UK, Canada, NZ).

---

## 7. Password managers - why you need one

A password manager is an app that generates and stores unique strong passwords for every account. You remember one master password; the manager handles the rest.

| Password manager | Cost | Platforms | Notes |
|---|---|---|---|
| Bitwarden | Free; premium around \$10/year | All platforms | Open source. Strong recommendation for most users. |
| Apple Keychain | Free (included with Apple devices) | Apple only | Works well if you only use Apple devices. |
| Google Password Manager | Free (included with Google account) | Chrome, Android | Works across Chrome and Android. |
| 1Password | Around \$3 to \$6 per month | All platforms | Paid. Good for families. |
| Proton Pass | Free tier; premium tier available | All platforms | Privacy-focused. |

**Never:** store passwords in a plain text file, a spreadsheet, a sticky note, or your contacts. Do not reuse passwords across accounts.

**The master password:** This is the only one you need to remember. Make it a long, memorable passphrase (for example "Correct-Horse-Battery-Staple" style). Do not use it anywhere else. Write it down only if it goes into a sealed envelope in a known safe place (or with your solicitor for executor access; see `before-you-die-au.md`).

### 7.1 Are password managers safe?

Yes, for most people. The risk of password reuse across accounts (which leads to credential stuffing) is far greater than the risk of a well-managed password manager being compromised.

- Trusted password managers (Bitwarden, 1Password, Apple Keychain, Google Password Manager) use strong encryption. Your master password never leaves your device; the provider cannot decrypt your vault.
- The most common way a password manager is compromised is via a weak master password or a compromised device (malware). Use a strong master passphrase and keep your device clean.
- Browser-based managers (Chrome, Edge, Safari built-in) are convenient but may not have the same security controls as dedicated password managers. They are still much better than reusing passwords.

### 7.2 Generating a strong passphrase in Bitwarden (worked example)

1. Install the Bitwarden browser extension or app.
2. Open the password generator (in the desktop app, click the dice icon; in the browser extension, click the generator tab).
3. Change the type from "Password" to "Passphrase".
4. Choose 4 to 6 words.
5. Optional: add a number, capitalise a word, or use a different separator.
6. Click "Select" or "Use" to save the passphrase against a new login.

Most other password managers (1Password, Apple Keychain, Google Password Manager, Proton Pass) have similar passphrase or password generator features. The dice icon is the conventional UI symbol for password generation.

---

## 8. Multi-factor authentication - which method is best

| Method | Security | Convenience | Notes |
|---|---|---|---|
| SMS code | Low | High | Vulnerable to SIM swapping. Better than nothing, but not best. |
| Authenticator app (Google Authenticator, Microsoft Authenticator, Authy) | High | Medium | Codes generated offline. No SIM vulnerability. |
| Hardware key (YubiKey, Google Titan) | Highest | Low (you must carry a physical key) | Resists phishing. Best for high-risk individuals. |
| Biometric (fingerprint, face) on your device | Medium to high | High | Good for device access. Biometrics cannot be changed if compromised; combine with another factor. |
| Passkeys (FIDO2) | High | High | Newer; replacing passwords on some platforms. Stored in your password manager or device. |

**Recommendation for most people:** use an authenticator app where available. Use SMS only if that is the only option offered. Turn on MFA for every account that offers it.

**Backup codes:** When you set up MFA, the service gives you one-time backup codes. Save these securely (in your password manager, or printed and stored in a safe). If you lose access to your MFA method, backup codes are the only way to recover your account.

---

## 9. Account priority list (where to put your effort)

Not all accounts are equally important. Prioritise these.

| Account type | Why it matters | Priority |
|---|---|---|
| Email (Gmail, Outlook, ProtonMail, your ISP email) | Password resets for everything else flow through here | Highest. MFA, unique passphrase, password manager. |
| myGov | Access to Medicare, Centrelink, ATO, NDIS | Highest. Use myID with MFA. |
| Banking | Direct financial access | Highest. MFA, unique passphrase, account alerts. |
| Cloud storage (iCloud, Google Drive, OneDrive, Dropbox) | Personal photos, documents, recovery files | High. MFA, unique passphrase. |
| Social media | Identity theft, reputation damage | High. MFA. |
| Shopping accounts with stored payment | Stored credit cards, address history | Medium. Unique passphrase. Remove stored cards where you can. |
| Loyalty programs and forums | Lower direct risk; high credential-stuffing risk | Medium. Unique passphrase to avoid cross-account compromise. |

**Credential stuffing:** Attackers take passwords leaked from one service and try them on others. This is why every account needs a unique password. A password manager makes this manageable.

### 9.1 Recovery contacts (for account lockout, not just for legacy)

Recovery contacts are different from legacy contacts. Legacy contacts (covered in `before-you-die-au.md` section 1.1) activate after death. Recovery contacts help you get back into your account if you are locked out while still alive.

- **Google account recovery** options live under your Google Account, Security, Recovery phone and Recovery email. Add a trusted second email address and phone number you control - Google uses both to verify your identity if you are locked out. Unlike Apple, Google does not currently offer a named recovery-contact person nomination feature; the recovery email and phone are the mechanism.
- **Apple Recovery Contact** is at Settings, your name, Password & Security, Account Recovery, Add Recovery Contact. The recovery contact must have an Apple device and be over 13. They get a recovery code that lets them help you regain access. Apple Legacy Contact (for death) is separate.
- Set up both recovery contacts (for lockout) and legacy contacts (for death). They activate in different circumstances.

---

## 10. What to do if you think you have been hacked

### Immediate (within hours)

1. Change the password for the affected account and any other account using the same password.
2. Log out of all devices. Most services have a "sign out everywhere" option in security settings.
3. Enable MFA if you had not already done so.
4. Check account settings for unauthorised changes.
5. Run a virus scan on your computer and phone.

### Specifically check your recovery and forwarding setup

Attackers often add their own recovery methods so they can re-take the account after you change the password.

- **Recovery email address.** Remove anything you don't recognise.
- **Recovery phone number.** Same.
- **Authorised applications and API tokens.** Old apps that you no longer use can be an entry point. Revoke anything unfamiliar.
- **Email forwarding rules.** In Gmail: Settings, See all settings, Forwarding and POP/IMAP, plus Filters and Blocked Addresses. In Outlook: Settings, Forwarding. Attackers commonly add a rule that quietly forwards a copy of every incoming email to themselves.
- **Linked devices.** Sign out any device you don't recognise.

### If financial accounts are compromised

- Contact your bank immediately on their fraud hotline (not the number in any email you received).
- Check recent transactions; dispute unauthorised ones.
- Request a credit ban from Equifax, illion, and Experian. Free in Australia. Prevents new accounts being opened in your name.

### If identity documents are compromised - full recovery pathway

Identity theft recovery is a multi-step process. Take it methodically.

**Step 1: place a credit ban**

A credit ban prevents new credit accounts being opened in your name while it is in place. Free with each of the three credit reporting bureaus. Apply to all three (the ban is bureau-specific). Initially 21 days; renewable.

- Equifax: <https://www.equifax.com.au/personal/products/credit-and-identity-products/credit-ban>
- illion: <https://www.illion.com.au/credit-ban/>
- Experian: <https://www.experian.com.au/consumer/credit-ban>

**Step 2: contact your bank**

If financial accounts were accessed or any cards were exposed:

- Bank's fraud hotline (not the number in any suspicious email)
- New account numbers and card numbers
- New online banking password and MFA
- Review recent transactions; dispute unauthorised ones via chargeback (see `system-navigation-au.md` section 5.4)

**Step 3: report to IDCARE**

IDCARE is Australia's national identity and cyber support service. Free for individuals. They provide case management and a tailored response plan based on your specific situation.

- Phone: 1800 595 160
- Web: <https://www.idcare.org/>

They will issue an IDCARE reference number, which other agencies will ask for.

**Step 4: file reports**

| Where | What for |
|---|---|
| ReportCyber (ACSC) | If a cybercrime was involved (hacking, phishing, ransomware, malware): <https://www.cyber.gov.au/report> |
| Scamwatch (NASC/ACCC) | If it was a phishing or impersonation scam: <https://www.scamwatch.gov.au/> |
| Police (your local station or online via state police) | Many identity document replacement processes require a police report or AGRN |
| OAIC | If a specific organisation's data breach caused this and they have not notified you appropriately under NDB: <https://www.oaic.gov.au/> |

**Step 5: replace compromised documents**

| Document | Process |
|---|---|
| Driver licence | State transport department. Most states will issue a new number for identity theft victims (NSW, VIC, QLD, WA, SA, TAS, ACT, NT all have processes); request specifically. Free with police report or IDCARE reference in most states. |
| Passport | Australian Passport Office. New number requires police report or IDCARE reference. Standard passport fee applies. |
| Medicare card | Services Australia. Can issue a new number in cases of fraud. Phone 132 011 or via myGov. |
| Tax File Number | The ATO can issue a new TFN ONLY where you have been a victim of identity fraud. Not for general privacy concerns. Apply through the ATO with supporting evidence including IDCARE or police reference. |
| ImmiCard or visa documents | Department of Home Affairs |
| Birth certificate | Your state's Births, Deaths and Marriages office. New copy is straightforward; changing the number is generally not possible. |

**Step 6: clean your credit report**

- Request your free credit report from Equifax, illion, and Experian
- Mark any accounts, enquiries, or transactions you did not authorise
- Dispute them in writing to each bureau
- The bureau must investigate within 30 days under the Privacy (Credit Reporting) Code 2025
- If a bureau does not correct, complain to OAIC

**Step 7: ongoing monitoring**

- Check your credit file quarterly for at least 12 months
- Watch your bank and card statements weekly for at least 6 months
- Be alert to phishing attempts that use breach data (criminals craft convincing follow-ups using your real information)
- Sign up for breach alerts via Have I Been Pwned (see section 11)

### If identity documents are compromised (short version)

- Contact the issuing agency: DFAT for passports, your state transport department for driver licence, Services Australia for Medicare.
- Request replacement with a new number where the document type allows it.

### Reporting

| Issue | Report to | URL |
|---|---|---|
| Cybercrime (hacking, fraud, ransomware) | ACSC ReportCyber | <https://www.cyber.gov.au/report-and-recover/report> |
| Scams (financial loss or attempted) | Scamwatch | <https://www.scamwatch.gov.au/> |
| Identity theft | IDCARE | <https://www.idcare.org/> |
| Online abuse, cyberbullying, image-based abuse | eSafety Commissioner | <https://www.esafety.gov.au/report> |
| Small business cyber support | Small Business Cyber Resilience Service (delivered by IDCARE) | <https://www.idcare.org/> |
| Child sexual abuse material | eSafety Commissioner or ReportCyber | <https://www.esafety.gov.au/report> |

**IDCARE** is Australia's national identity and cyber support service. Free for individuals. They provide case management for identity theft, scams, and cyber incidents.

---

## 11. Check if your email has been in a known data breach

Have I Been Pwned (<https://haveibeenpwned.com/>) is a free service run by Australian-based security researcher Troy Hunt. It aggregates publicly disclosed data breaches and lets you check whether your email address appears in any of them.

**How to use it:**

1. Go to <https://haveibeenpwned.com/>.
2. Enter your email address.
3. The site tells you which known breaches your email appears in and what data was exposed (passwords, addresses, phone numbers, etc.).
4. If your email appears, change the password for that account and any other account using the same password. Enable MFA if you have not already.
5. Sign up for email alerts so you are notified if your email appears in a future breach.

**Limitation:** the site only knows about breaches that have been publicly disclosed. It does not contain every breach. Absence of your email from HIBP does not mean your data has never been exposed; it means HIBP does not know about an exposure.

---

## 12. Protecting children online

The eSafety Commissioner provides comprehensive guidance.

**Three key strategies:**

1. **Be engaged, open, and supportive.**
   - Get involved in your child's online activities.
   - Keep lines of communication open.
   - Reassure your child they can come to you. Do not threaten to cut off internet access as punishment; they will hide problems.

2. **Set rules.**
   - Create a family technology agreement (templates at <https://www.esafety.gov.au/>).
   - Get your child's input on the rules.
   - Model the behaviour you want to see.

3. **Use safety features and settings.**
   - Set up parental controls on devices and accounts.
   - Use privacy settings on social media.
   - Keep devices in shared family areas for younger children.
   - Review app permissions together.

**Age-specific guidance** from the eSafety Commissioner:

- Under 5s: supervised use only, parental controls, strong device passphrase so children cannot accidentally go online.
- 5 to 12 years: start conversations about online safety, set clear rules about sharing personal information, use family technology agreements.
- 13 to 18 years: focus on respectful behaviour, privacy settings, how to report harmful content. Discuss social media age restrictions (the under-16 regime rolling out from December 2025).

The eSafety Guide at <https://www.esafety.gov.au/key-topics/esafety-guide> covers specific games, apps, and social media platforms.

**First Nations resources:** the eSafety Commissioner has dedicated resources for First Nations families.

---

## 13. The Cyber Health Check tool

The Department of Home Affairs provides a free, anonymous online tool to help individuals and small businesses measure cyber awareness and get a tailored action plan.

URL: <https://www.homeaffairs.gov.au/cyber-health-check>

**What it does:**
- Asks questions about your current security practices.
- Gives you a score.
- Provides a customised action plan.

**Cost:** Free. No account required.

---

## 14. Where you cannot fully protect yourself

| Gap | Why | Mitigation |
|---|---|---|
| Data breaches of companies you use | You cannot control another organisation's security | Change passwords after a breach. Monitor your credit file. Use MFA so a leaked password alone is insufficient. Check HIBP. |
| SIM swapping | Telco customer service can be socially engineered | Use authenticator apps or hardware keys instead of SMS for MFA. Ask your telco about SIM swap protection. |
| Government surveillance authorised by law | Not a cyber attack | Use end-to-end encryption (Signal, HTTPS, etc.) where the law permits. See the surveillance camera and identity documents for the legal pathways. |
| Malware on devices you do not own (employer devices, public computers) | You have no control over the device | Do not log into personal accounts on employer or public devices. If you must, change your password afterwards. |
| Your employer's telemetry | Employee records exemption blocks APP 12 access | Covered in `workplace-surveillance-au.md`. |
| Supply chain compromises (a vendor your provider trusts is hacked) | You cannot audit every dependency | Use MFA, monitor account activity, keep backups. |

---

## 15. Priority summary

If you do nothing else, do these five things in this order.

| Priority | Action | Approximate time |
|---|---|---|
| 1 | Turn on MFA for email, banking, and myGov | 10 minutes |
| 2 | Use a unique, strong passphrase for every account (set up a password manager) | 30 minutes |
| 3 | Turn on automatic updates for all devices | 5 minutes |
| 4 | Back up your important files to an offline backup (3-2-1 rule) | 30 to 60 minutes |
| 5 | Review app permissions on your phone, and check HIBP for your email | 20 minutes |

---

## 16. Dos and Don'ts for cyber security

### DO

- Use a unique passphrase for every account. Use a password manager.
- Turn on MFA for email, banking, and myGov. Authenticator app over SMS where possible.
- Turn on automatic updates for your devices, apps, and router.
- Back up your files. Test your backup quarterly. Follow the 3-2-1 rule.
- Use a standard (non-admin) account for daily work.
- Check Have I Been Pwned for your email address. Sign up for breach alerts.
- Be suspicious of unexpected links and attachments, even if they look real.
- Set up recovery contacts (Google, Apple) for account lockout, separate from legacy contacts.

### DON'T

- Do not reuse passwords across accounts. Credential stuffing is common.
- Do not put your master password in your will. Wills become public after probate. Store it securely offline, in a sealed envelope with your solicitor.
- Do not rely on SMS for MFA if you can use an authenticator app. SIM swapping is real.
- Do not pay ransomware. No guarantee you get your data back. Report to ACSC.
- Do not use free VPNs. Most are not trustworthy. A VPN is not a substitute for MFA and backups.
- Do not ignore software updates for weeks or months. Most attacks exploit known, patched vulnerabilities.
- Do not run commands in Terminal or PowerShell that came from a website or email, regardless of how plausible the framing.
- Do not assume your browser's built-in password manager is enough on its own; consider a dedicated manager for cross-platform sync and stronger security controls.

---

## Cross-walk to the other documents

| Concern | See |
|---|---|
| Data breach notification response | `citizens-companion-au.md` section 12 |
| SOCI Act and critical infrastructure cyber requirements | `legal-framework-au.md` section 5 |
| Cyber Security Act 2024 | `legal-framework-au.md` section 5.3 |
| Sovereign cloud and IRAP for sensitive data | `data-centres-au.md` section 8 |
| Domestic violence and technology-facilitated abuse | `citizens-companion-au.md` section 9 |
| Workplace device monitoring and BYOD | `workplace-surveillance-au.md` section 5.1 |
| Children's Online Privacy Code | `citizens-companion-au.md` section 10 and `legal-framework-au.md` section 1.7 |
| Legacy contacts for after death (distinct from recovery contacts) | `before-you-die-au.md` section 1.1 |

---

## Where to read the primary sources

| Source | Where | What it provides |
|---|---|---|
| Australian Cyber Security Centre | cyber.gov.au | National cyber security hub, alerts, advice |
| eSafety Commissioner | esafety.gov.au | Online harms, tech-facilitated abuse, image-based abuse |
| Office of the Australian Information Commissioner | oaic.gov.au | Privacy Act and Notifiable Data Breach scheme |
| Scamwatch | scamwatch.gov.au | ACCC scam reporting and trends |
| IDCARE | idcare.org | Free identity and cyber support service |
| ACSC threat reports | cyber.gov.au/threats | Annual Cyber Threat Report, advisories |
| Department of Home Affairs | homeaffairs.gov.au | Critical infrastructure, SOCI Act |
| AUSTRAC | austrac.gov.au | Financial intelligence, AML/CTF |
| Privacy Act 1988 (Cth) | legislation.gov.au | The current consolidated statute |
| Australian Federal Police | afp.gov.au | Cybercrime reporting (via ReportCyber) |
| Office of National Intelligence | oni.gov.au | National intelligence coordination |

## Known gaps and workarounds

| Gap | Why | Workaround |
|---|---|---|
| Specific malware names will date | Threat actors rebrand and rotate tools | The defences (MFA, updates, password manager, backups, link caution) are constant. Subscribe to ACSC alerts for current named threats. |
| Some banks force SMS MFA | Bank choice not yours | Use a SIM swap lock with your telco; consider switching to a bank that supports app-based MFA |
| Some employers block password managers on work devices | IT policy | Use the password manager for personal accounts only. Keep work and personal accounts separate. |
| Some accounts do not offer MFA | Service has not implemented it | Use a unique strong passphrase; rely on monitoring; complain to the service |
| Backups are easy to neglect | Out of sight, out of mind | Set a monthly calendar reminder. Test a restore quarterly. |
| Public Wi-Fi is risky | Anyone on the same network can intercept unencrypted traffic | Use HTTPS sites only. Use a reputable VPN for sensitive activity. Avoid banking on public Wi-Fi. |
| HIBP only knows about disclosed breaches | Many breaches are undisclosed or only released years later | Absence from HIBP does not mean safe; still use MFA and unique passphrases |

## Editorial notes

This document focuses on individual and household cyber security.

**For small business owners and sole traders:** the ACSC's "Essential Eight" framework is the baseline for business cyber security. It adds application control, patch applications, configure Microsoft Office macro settings, user application hardening, restrict administrative privileges, patch operating systems, multi-factor authentication, and regular backups (a more rigorous version of the individual checklist). See <https://www.cyber.gov.au/resources-business-and-government/essential-cyber-security/essential-eight>.

The threats described are based on ACSC and eSafety Commissioner guidance available in mid-2026. Specific named threats (current malware families, current scam variants) shift constantly; the principles do not.

For incidents in progress (ongoing fraud, active intrusion, ongoing harassment), call the relevant hotline immediately rather than working through this document.

Last verified: 12 May 2026.
