# The Citizen's Companion - Acting on Your Rights in Australia

A practical guide to rights, requests, complaints, and oversight access. Sibling to the data centres, surveillance cameras, identity, energy grid telemetry, workplace surveillance, legal framework, and net zero source maps. Where those documents describe the infrastructure, this one tells you what to do about it, with cross-references back to the relevant source map at each step.

This document assumes you have read (or skimmed) the relevant source maps and want to take action. It is descriptive and procedural, not legal advice. Where the stakes are high (employment dismissal, domestic violence, identity theft, serious financial loss), seek tailored legal advice from a qualified Australian lawyer or community legal centre.

<div class="quick-actions-card">
  <div class="quick-actions-label">Quick actions</div>
  <div class="quick-actions-grid">
    <div class="qa-block">
      <div class="qa-block-label">Who to call (free)</div>
      <div class="qa-phone">
        <span class="qa-phone-label">OAIC - privacy complaints</span>
        <a href="tel:1300363992" class="qa-phone-num">1300 363 992</a>
      </div>
      <div class="qa-phone">
        <span class="qa-phone-label">National Debt Helpline</span>
        <a href="tel:1800007007" class="qa-phone-num">1800 007 007</a>
      </div>
      <div class="qa-phone">
        <span class="qa-phone-label">1800RESPECT (DV, tech abuse)</span>
        <a href="tel:1800737732" class="qa-phone-num">1800 737 732</a>
      </div>
    </div>
    <div class="qa-block">
      <div class="qa-block-label">Where to start</div>
      <div class="qa-form">
        <a href="#appendix-a-templates-collected" class="qa-form-link">Templates ready to use (FOI, APP 12, OAIC, Parliament)</a>
        <span class="qa-badge">In this doc</span>
      </div>
      <div class="qa-form">
        <a href="https://www.righttoknow.org.au/" target="_blank" rel="noopener" class="qa-form-link">Right to Know - Federal FOI portal</a>
        <span class="qa-badge">Official</span>
      </div>
      <div class="qa-form">
        <a href="https://www.oaic.gov.au/privacy/privacy-complaints/lodge-a-privacy-complaint-with-us" target="_blank" rel="noopener" class="qa-form-link">Lodge a privacy complaint with OAIC</a>
        <span class="qa-badge">Official</span>
      </div>
    </div>
  </div>
  <div class="qa-first-step">
    <strong>Start with what you actually need:</strong> a complaint, an FOI/GIPA/RTI request, or an APP 12 access request. Each has a different starting point and a ready-to-use template in Appendix A. If you are in danger, scroll to Section 9 first.
  </div>
  <a href="action.html?s=request-records" class="qa-fullguide">→ Full quick-action guide: I want my own records</a>
</div>

## Abbreviation key

| Acronym | Meaning |
|---|---|
| APP | Australian Privacy Principle |
| OAIC | Office of the Australian Information Commissioner |
| FWC | Fair Work Commission |
| CDR | Consumer Data Right |
| FOI | Freedom of Information (federal) |
| GIPA | Government Information (Public Access) Act 2009 (NSW) |
| RTI | Right to Information (Qld, Tas) |
| NDB | Notifiable Data Breach scheme |
| NDLFRS | National Driver Licence Facial Recognition Solution |
| FVS / FIS | Face Verification / Face Identification Service |
| CCTV | Closed-Circuit Television |
| ANPR | Automatic Number Plate Recognition |
| TIA Act | Telecommunications (Interception and Access) Act 1979 |
| UBI | Usage-based insurance (vehicle telematics product) |
| OBD-II | On-Board Diagnostics port (used by UBI dongles) |
| WESNET | Women's Services Network (technology-facilitated abuse specialists) |

## See also in this folder

- `data-centres-au.md`, `surveillance-cameras-au.md`, `identity-au.md`, `energy-grid-telemetry-au.md`, `workplace-surveillance-au.md`, `netzero-surveillance-au.md`, `legal-framework-au.md`, `cyber-security-au.md`, `community-action-au.md`, `political-mechanics-au.md`, `before-you-die-au.md`, `austlii-guide-au.md`, `food-growing-au.md`, `mutual-aid-au.md`, `body-literacy-au.md`, `food-system-au.md`, `grocery-cheat-sheet-au.md`, `cash-and-payment-privacy-au.md`, `information-hygiene-au.md`, `system-navigation-au.md`, `reproductive-hormonal-au.md`, `foundations-au.md`, `manipulation-and-gaslighting-au.md`, `housing-and-rental-au.md`, `consumer-rights-au.md`, `travel-rights-au.md`, `mental-health-au.md`, `centrelink-au.md`, `emergency-preparedness-au.md`

---

## 0. Why this document exists

### 0.1 You are not paranoid, but you are also not helpless

The infrastructure mapped in this folder is real.

- Smart meters collect 30-minute interval data on most Australian households (`energy-grid-telemetry-au.md`).
- Facial recognition systems are deployed in retail, airports, and casinos (`surveillance-cameras-au.md`).
- Your employer can monitor your keystrokes, screens, and location (`workplace-surveillance-au.md`).
- Your driver licence photo sits in a federal database (`identity-au.md` section 2).
- Telecommunications metadata is retained for two years (`legal-framework-au.md` section 4).

The aim of this folder is not to make you afraid. Most of this infrastructure was built for legitimate purposes (grid management, border security, anti-fraud). The surveillance capability is sometimes incidental and sometimes the primary goal. The point is to know which is which.

What you can do, in order of effort:

- Secure your own devices and accounts (`cyber-security-au.md`).
- Access your own data via APP 12, CDR, FOI / GIPA / RTI, and My Health Record (sections 1, 2, 5 below).
- Complain to the OAIC, FWC, eSafety Commissioner, state information commissioners (section 3).
- Lean on oversight bodies: Commonwealth Ombudsman, IGIS, PJCIS (`legal-framework-au.md` section 8).
- Opt out where the option exists (section 6).
- Organise collectively (`community-action-au.md`).
- Change the law (`political-mechanics-au.md`).

Information is the prerequisite for any of these. That is what this folder is for.

### 0.2 How your data flows across systems (the interoperability principle)

The most consequential surveillance risk in Australia is rarely any single system. It is what happens when systems link.

Each identifier below is held by multiple databases. When those databases match against each other (lawfully or otherwise) the picture they build of you is far more detailed than any single system was designed to reveal.

| Identifier | Systems that use it | What linking reveals | See also |
|---|---|---|---|
| NMI (your electricity connection point) | Smart meter readings, retailer billing, distributor network operations, AEMO DER register, CDR Energy | Occupancy patterns, appliance use, EV charging behaviour, solar export | `energy-grid-telemetry-au.md` |
| Driver licence photo (NDLFRS) | State transport, federal AGD, police FVS / FIS, casino licence compliance | Your face matched across state and federal databases | `identity-au.md` section 2 |
| Medicare number | My Health Record, Medicare claims, pharmacy dispensing, hospital records | Health history, prescriptions, hospital visits | `identity-au.md` section 4.6 |
| myID (Digital ID) | ATO, myGov-linked services, CDR Banking and Energy verification, private bank KYC | Identity verified across federal services and some private rails | `identity-au.md` section 1 |
| ABN / ACN | ASIC registry, AusTender contracts, NGER emissions reporting, ACCU project registry | Corporate identity linked to directors and shareholders | `legal-framework-au.md` section 1 |
| Vehicle plate | Tolling (Linkt and similar), ANPR (police, state transport), EV charging networks, fleet telematics, UBI insurance | Vehicle movement and charging history | `surveillance-cameras-au.md` section 11 |
| Phone number | Telco metadata (2-year retention under TIA Act), CDR banking verification, social media accounts | Communications and location history | `legal-framework-au.md` section 4 |
| TFN (Tax File Number) | ATO, banks (for interest reporting), super funds, employers, Centrelink | Lifetime financial activity | `legal-framework-au.md` section 1.9 |

The Privacy Act and other statutes regulate each system separately. They do not prevent cross-system data matching where it is "authorised by law" (see `legal-framework-au.md` section 10).

**The principle:** each system in isolation looks proportionate to its stated purpose. The aggregate is what matters. This is the thesis of the whole folder.

**Where you see it in action:**

- ATO data-matching programs with state transport agencies for unpaid fines and unregistered vehicles.
- NDLFRS linking state driver licence databases to federal face matching (FVS / FIS).
- CDR Energy dataset (your smart meter data) shared with accredited third parties under your consent.
- PJCIS reviews of telecommunications metadata accessible to multiple agencies under internal authorisation.

**Why this matters for the rest of this guide:** the access rights and complaint pathways below are scoped to single systems. To understand your full data picture you may need to send several requests in parallel and stitch the results together. Section 11 (privacy hygiene) and section 14 (annual calendar) are designed to support that ongoing posture, not a one-off audit.

---

## 1. Know your rights by data type

| What data | Who holds it | Your access right | How to request | See also |
|---|---|---|---|---|
| Smart meter interval data | Retailer or distributor | APP 12 (private) or CDR Energy | CDR accredited recipient, or written request to retailer | `energy-grid-telemetry-au.md` sections 1-4 |
| Your CCTV footage (you are in it) | Council, police, private operator | Public sector: FOI/GIPA/RTI. Private: APP 12 (if entity over \$3m turnover) | Written request with time, date, location, description of yourself | `surveillance-cameras-au.md` section 11 |
| Your driver licence photo (NDLFRS) | Attorney-General's Department | No direct citizen portal. FOI possible but often limited | FOI to AGD requesting "any personal information held about me in the NDLFRS" | `identity-au.md` section 2.2 |
| Your face matching to government records (FVS/FIS) | AGD / Home Affairs | No direct access. Audit logs not public | Senate Estimates questions via your local MP; FOI for your own records (narrow) | `identity-au.md` section 2.1 |
| Your employment surveillance file (private sector) | Employer | No APP 12 right (employee records exemption, Privacy Act s.7B(3)). FWC discovery if you file a claim | Written request to employer (voluntary). If refused, consider FWC claim | `workplace-surveillance-au.md` section 2 |
| Your employment surveillance file (public sector) | State or federal government employer | FOI/GIPA/RTI (state depending) | FOI to agency | `workplace-surveillance-au.md` section 12 |
| Your vehicle telematics (company fleet) | Employer or fleet manager | No direct right unless you are the registered owner. For fleet: employer policy | Ask employer for data export under privacy policy | `workplace-surveillance-au.md` section 9 |
| Usage-based insurance (UBI) telematics dongle (OBD-II) | Insurer (QBE, NRMA, AAMI, similar) | APP 12 (insurers are above the small business threshold) | Written APP 12 request to insurer; check the PDS for retention | `workplace-surveillance-au.md` section 9 |
| Your gig platform data (Uber, DoorDash, Menulog) | Platform | APP 12 (platforms above threshold) | Use platform's "Download your data" feature in app. If not available, written APP 12 request | `workplace-surveillance-au.md` section 7 |
| Your credit file | Equifax, illion, Experian | Free access (typically every 3 months from each bureau under the Privacy (Credit Reporting) Code 2025; verify each bureau's current frequency) | Request via each bureau's website | `legal-framework-au.md` section 1.10 |
| Your Medicare or My Health Record | Services Australia | My Health Record access via myGov. Medicare claims history: request via Services Australia | myGov portal | `identity-au.md` section 4.6 |
| Your water meter data (smart meter) | Water utility (varies by state) | Varies. Sydney Water: MyAccount. Others: written APP 12 or FOI (public utilities) | Check utility's privacy policy or website | `netzero-surveillance-au.md` section 10 |
| Your DER register entry (solar, battery, EV charger) | Distributor | No public lookup; APP 12 to your distributor | Written APP 12 request specifying your NMI | `energy-grid-telemetry-au.md` section 7.3 |
| Your face on retailer FRT systems | Retailer | APP 12 (Bunnings, Kmart, 7-Eleven have all been the subject of OAIC determinations) | Written APP 12 request specifying date and store | `surveillance-cameras-au.md` section 5.2 |

---

## 2. How to make a successful FOI/GIPA/RTI request

FOI is the most underused tool for surveillance research. Most requests fail because they are too broad or too vague.

### Step 1: Identify the right agency

| Data type | Likely agency |
|---|---|
| Council CCTV footage | Local council (FOI/GIPA) |
| Police ANPR logs | State police (FOI/GIPA/RTI) |
| Transport camera images | State transport department |
| Smart meter data (publicly owned utility) | Utility (FOI) |
| Government building BMS logs | Property agency (Property NSW, Development Victoria, etc.) |
| Ministerial correspondence about surveillance | Relevant department |
| Federal face matching usage statistics | Attorney-General's Department |

### Step 2: Draft a narrow, specific request

**Poor request:** "All documents relating to surveillance in Australia." (Will be refused as impractical.)

**Good request:** "Any CCTV footage of the intersection of George Street and Market Street, Sydney, between 2pm and 3pm on 15 May 2026, showing a person wearing a red jacket and blue backpack."

**Best request (for metadata, not footage):** "Documents sufficient to show: (1) the number of ANPR cameras operated by [agency] in [suburb], (2) the retention period for ANPR images, (3) any agreements with third parties (including toll operators) for data sharing, and (4) the number of occasions in 2025 that [agency] accessed footage from private CCTV cameras without a warrant."

### Step 3: Use a template
See Appendix A.1.

### Step 4: Escalate if refused

1. Internal review (agency head)
2. External review (state information commissioner or Ombudsman)
3. Appeal to civil tribunal or court (varies by state)

### Step 5: Use Right to Know effectively

URL: <https://www.righttoknow.org.au/>

- Before drafting your own FOI, search the site for similar requests. Example: search "CCTV council" or "ANPR police" and see how successful requesters framed their scope.
- The site archives responses, including redacted PDFs. A council's CCTV camera register or a police ANPR location list may already have been released to someone else.
- For some federal agencies (OAIC, Home Affairs, AGD, Services Australia) you can lodge directly through Right to Know. For state agencies, use the state's own portal or email.
- If your request is refused, the refusal notice is also archived. Others can learn from it.
- Narrow, specific, date-bound requests work best; the site's archive lets you see which framings produced disclosure and which produced refusal.

### Step 6: Quick field guide to identifying a camera you see in public

(Cross-reference: `surveillance-cameras-au.md` section 11 has the full methodology.)

| What you see | Most likely | Owner |
|---|---|---|
| Dome on streetlight pole | Council or police public-place CCTV | Local council or state police |
| Long rectangular camera with infrared illuminator on overhead gantry | ANPR (number plate reader) | Police or state transport |
| Short fixed camera on traffic pole pointing down at lanes | Traffic management CCTV (often not recorded) | State transport department |
| Camera with flash housing on gantry | Enforcement (red-light or point-to-point speed) | State transport / state police |
| Downward-facing camera at head height | Mobile phone detection | State transport (Acusensus is the dominant vendor) |
| Solar-panel topped temporary unit on a trailer | Mobile council or police CCTV | Council or state police |

**To identify the owner:** look for a sticker, asset number, or council logo on the pole. Photograph the pole including any visible markings. Search the council's CCTV register (if they publish one). If still unknown, FOI the council asking for cameras at that exact location and who operates them.

---

## 3. How to complain

| Issue | Jurisdiction | Regulator | Time limit | See also |
|---|---|---|---|---|
| Privacy breach (private sector, above small business threshold) | Federal | OAIC | Generally 6 months from when you became aware | `legal-framework-au.md` section 1 |
| Privacy breach (small business under threshold) | Federal (limited) | OAIC (may be declined; check exceptions) | Same, but exemption may apply | `legal-framework-au.md` section 1.12 |
| Privacy breach (state public sector) | Varies by state | State information commissioner | Varies (NSW 12 months, Vic 12 months, etc.) | `legal-framework-au.md` section 2 |
| Surveillance device breach (state law) | State | State police or courts (no single regulator) | Varies; criminal offence reported to police | `legal-framework-au.md` section 3 |
| Unfair dismissal based on surveillance evidence | Federal | Fair Work Commission | 21 days from dismissal | `workplace-surveillance-au.md` section 2 |
| General protections (adverse action) | Federal | Fair Work Commission | 21 days dismissal; 6 years other | `workplace-surveillance-au.md` section 2 |
| Biometric or identity misuse (Digital ID) | Federal | OAIC or ACCC (Digital ID Regulator) | No statutory time limit, complain promptly | `identity-au.md` section 7 |
| Credit reporting breach | Federal | OAIC | Generally 6 months | `legal-framework-au.md` section 1.10 |
| Unlawful interception (telecommunications) | Federal | Commonwealth Ombudsman (TIA Act oversight) | No specific limit, complain promptly | `legal-framework-au.md` section 4 |
| Workplace health and safety (surveillance as psychosocial hazard) | State | State WHS regulator | Varies | `workplace-surveillance-au.md` section 11 |
| Cyber-bullying or image-based abuse | Federal | eSafety Commissioner | No specific limit | `surveillance-cameras-au.md` section 1.3 (eSafety) |

**Key limit for private-sector employees:** The employee records exemption (Privacy Act s.7B(3)) means the OAIC cannot investigate most workplace surveillance complaints against your employer. Use the Fair Work Commission instead. See `workplace-surveillance-au.md` section 2.

---

## 4. How to use parliamentary oversight

Senate Estimates Committees question government agencies about spending and operations. Surveillance programs are often disclosed here first.

- **Senate Legal and Constitutional Affairs** - privacy, surveillance, identity
- **Senate Environment and Communications** - telecommunications, metadata, online safety
- **Senate Economics** - Digital ID, CDR, consumer data
- **Parliamentary Joint Committee on Intelligence and Security (PJCIS)** - reviews intelligence and surveillance legislation. Public submissions are accepted during inquiries.

URL: <https://www.aph.gov.au/Parliamentary_Business/Committees>

(See also: `legal-framework-au.md` section 8.5 for the full oversight ecosystem.)

### How to submit a question on notice

You cannot submit directly. Ask your local federal MP or Senator to place a question on notice to the relevant agency. Template in Appendix A.5.

Responses are published in Hansard and become public record.

---

## 5. How to request your own data from private companies

Under APP 12 of the Privacy Act (for entities above the small business threshold, health providers, credit bureaus, etc.), you have a right to request access to personal information held about you.

Template in Appendix A.2.

**If refused or ignored:** Complain to the OAIC. Keep records of every step.

**Note:** APP 12 does not apply to your private-sector employer (employee records exemption). See section 1 above and `workplace-surveillance-au.md` section 2.

### 5.1 Correction and deletion (APP 13)

Under APP 13, you can request an APP entity to correct personal information that is inaccurate, out of date, incomplete, irrelevant, or misleading. Correction can mean amendment, addition, or in limited circumstances deletion.

**There is no general "right to be forgotten" in Australian privacy law.** Exceptions:

- **My Health Record** - you can cancel your record at any time
- **Credit defaults** - automatically removed from your credit file after the statutory period (typically 5 to 7 years depending on the entry type)
- **Some retail FRT templates** - the OAIC Bunnings and Kmart determinations ordered deletion of biometric templates collected unlawfully

For most other data (smart meter history, CCTV footage, employer surveillance files), you cannot demand deletion simply because you no longer want the data held. The entity may have a legal obligation to retain it - for example, the National Electricity Rules require metering data providers to retain interval data for 7 years for settlement purposes.

(See also: `legal-framework-au.md` section 1.2 for the full APP framework.)

---

## 6. Where you can opt out (and where you cannot)

| System | Opt-out available? | Notes |
|---|---|---|
| Communicating smart meter (Type 4) | Limited | You can request a Type 4A non-communicating meter under NER clause 7.8.4(h) when refusing a Type 4 install. A retailer may charge a fee. Type 4A is manually read, no wireless reporting. |
| Smart meter once installed | No | Once a Type 4 is fitted, you cannot have it removed |
| CDR data sharing | Yes (consent-based) | Do not consent. Revoke consent via retailer or accredited recipient |
| My Health Record | Yes | Adults can cancel via myGov or phone. New babies opted in from 2019 unless parents opt out. |
| Facial recognition in retail (Bunnings, Kmart, 7-Eleven) | No individual opt-out | Choose not to enter. Complaint to OAIC is the formal recourse |
| Casino facial recognition | No | Mandatory under casino licence conditions |
| Digital ID (myID) | Yes | Use alternative identity verification where available |
| Workplace productivity monitoring | Limited | If unreasonable, challenge via FWC under "lawful and reasonable" test |
| Vehicle telematics (employer fleet) | No | Employer direction |
| Gig platform location tracking | No | Stopping use is the only exit |
| Public transport smart card | Partly | Some states still offer anonymous cards; check current operator availability |
| Tolling (Linkt, Transurban) | No (if you use the toll road) | Use alternate non-toll routes |
| ANPR on public roads | No | No individual opt-out |
| Council CCTV in public places | No | Notice signage required where the operator is an APP entity |

---

## 7. Practical steps tiered by effort

### Low effort (under 30 minutes each)

- Request your credit file from Equifax, illion, and Experian. Free under the Privacy (Credit Reporting) Code 2025; check each bureau's current frequency (typically every 3 months).
- Download your Uber, DoorDash, or Menulog data via the app's "Download your data" feature.
- Check your My Health Record access log to see who has viewed it. Log in via myGov.
- Search Right to Know for FOI requests in your area about CCTV, ANPR, or police surveillance.
- Revoke any CDR Energy consents you no longer need via your retailer's CDR management portal.

### Medium effort (1 to 2 hours each)

- Submit a CDR Energy request to your electricity retailer for your interval data via an accredited recipient.
- Submit a FOI/GIPA/RTI to your local council for CCTV camera locations, retention policies, and any data-sharing agreements.
- Submit an APP 12 request to your bank for the data they hold about you (including transaction geolocation, login history, device fingerprints).
- Write to your local MP or Senator asking a question on notice about a surveillance program (template in Appendix A.5).
- Submit an APP 12 request to your distributor for your DER register entry (if you have solar, battery, or EV charger).
- Submit an APP 12 request to your motor insurer if you have a UBI telematics product. Ask for all OBD-II derived data plus retention period.
- Submit a public submission to a parliamentary inquiry (check aph.gov.au committees page for open inquiries).

### High effort (ongoing)

- Make a privacy complaint to the OAIC where applicable.
- File an unfair dismissal or general protections claim with the FWC within 21 days of dismissal if surveillance evidence was used.
- Submit a written submission to a PJCIS or Senate inquiry on surveillance, identity, or critical infrastructure.
- Request all data held about you by a state government agency via FOI (police, transport, health).
- Lodge an FOI for the Cam-Map WA register or your council's CCTV asset register to map cameras in your immediate area.

---

## 8. Where the gaps remain

| What you cannot do | Why |
|---|---|
| Opt out of the universal smart meter rollout entirely | No statutory right. The Type 4A non-comms option exists but a retailer can refuse service if you refuse all options. |
| See who has accessed your NDLFRS or FVS record | No citizen access portal. FOI may be refused on national security grounds. |
| Know if you are in a police face search database | No notification requirement. No access right. |
| See the algorithms that score you on gig platforms | Trade secret claims. FWC minimum standards orders may change this for regulated workers. |
| Know if your employer has a covert surveillance authority (NSW) | Authorities are confidential. No public register. |
| Know if your vehicle telematics data has been sold to an insurer | No mandatory disclosure. |
| Delete your smart meter history | No deletion right. Data retained for the minimum period set by the NER. |
| Know if your image has been used to train a facial recognition model | No notification, no access right. |

### 8.1 Statutorily non-public registers - you cannot access these at all

These are not "we will not tell you" registers; they are "we are not allowed to tell you" registers. The information is held by Australian authorities but disclosure is prohibited by statute.

- **NDIS Worker Screening Database** - restricted to NDIS Commission and screening units. Verify a specific worker's status via the NDIS Commission, but you cannot browse the database. (`identity-au.md` section 4.2)
- **Director ID database** - statutorily non-searchable by the public. You can only cross-reference via ASIC company search if the director is listed on a company. (`identity-au.md` section 4.5)
- **FVS / FIS / NDLFRS access logs** - national security exemption. (`identity-au.md` section 2 and 8)
- **SOCI Act critical infrastructure asset register** - it is an offence to disclose registered information. (`legal-framework-au.md` section 5)
- **FIRB register of foreign ownership** - statutorily non-public, only aggregate statistics released. (`data-centres-au.md` section 1.3)
- **AUSTRAC Suspicious Matter Reports** - closed dataset under AML/CTF Act. (`identity-au.md` section 5)
- **TOLA TANs and TCNs** (encryption notices under the Telecommunications and Other Legislation Amendment Act 2018) - existence and content of notices is not public. (`legal-framework-au.md` section 4.5)

**The only oversight pathways for these** are parliamentary (Senate Estimates, PJCIS inquiries), occasional FOI for aggregate statistics (not per-record), and INSLM or Ombudsman reports. Individual citizens have no access right.

---

## 9. Domestic violence, stalking, and technology-facilitated abuse

Surveillance and identity tools can be weaponised by abusers, including ex-partners, family members, and (in some cases) people in positions of authority who improperly access records.

**Critical safety note:** if you are in immediate danger, call 000. If you suspect your devices or accounts are being monitored, **do not change anything yet** - abusers often escalate when they detect their control is slipping. Get help first.

### Specialist support

- **1800RESPECT** (1800 737 732) - national sexual assault, domestic and family violence counselling. 24/7. URL: <https://www.1800respect.org.au/>
- **WESNET Safety Net Australia** - technology-facilitated abuse specialists; trains DV workers and supports survivors with phone and device safety. URL: <https://wesnet.org.au/our-work/safetynet/>
- **eSafety Commissioner adult cyber abuse pathway** - take-down powers for cyber abuse including image-based abuse. URL: <https://www.esafety.gov.au/report>
- **Services Australia family and domestic violence team** - help with Centrelink, Medicare, and myGov when an abuser may have access. URL: <https://www.servicesaustralia.gov.au/family-and-domestic-violence>
- **State DV lines:** NSW Domestic Violence Line 1800 65 64 63, Victoria Safe Steps 1800 015 188, Queensland DV Connect 1800 811 811, WA Crisis Care 1800 199 008, SA DV Crisis Line 1800 800 098, Tasmania 1800 RESPECT, ACT DV Crisis Service 02 6280 0900, NT DV Helpline 1800 019 116.

### Tools that may help (used carefully)

- **OAIC family violence resources** - the OAIC has specific guidance for handling privacy concerns when family violence is involved.
- **FOI / APP 12 to find out who accessed your records.** If you suspect a rogue police officer, council employee, or hospital staff member has been accessing your records on behalf of an abuser, you can request access logs. Police access of LEAP (Vic), COPS (NSW), and equivalent state systems is audited. Multiple police officers in Australia have been disciplined or charged for improper access on behalf of partners. (See also: `identity-au.md` section 8.)
- **Notifiable Data Breach reports** - if an organisation that holds your data is breached and an abuser may have obtained it, you have a right to be notified. (See section 12 below.)
- **Address-suppression options.** Each state has confidential elector roll, child protection, and family violence address suppression schemes. Check the AEC for federal and your state electoral commission for state.
- **Stalkerware detection.** The Australian Cyber Security Centre at <https://www.cyber.gov.au/> and WESNET publish guidance. The Coalition Against Stalkerware at <https://stopstalkerware.org/> maintains tool lists.

### Critical context

The infrastructure mapped in the other documents (CCTV, ANPR, smart meter data, fleet telematics, gig platform location data) can all be used against survivors when the abuser is the employer, parent, partner-with-access-to-accounts, or someone with an institutional role giving improper access. Legal protections often assume a normally-functioning relationship between the data holder and the data subject. They do not always anticipate the abuse case.

If you are supporting someone in this situation, lead with WESNET and 1800RESPECT rather than the technical pathways above.

---

## 10. Children and young people

Children and young people are subject to specific protections and specific surveillance contexts.

### Federal regime

- **Children's Online Privacy Code** under the Privacy and Other Legislation Amendment Act 2024 - obligations on services likely to be accessed by children. The Code is being developed by the OAIC as of mid-2026. (`legal-framework-au.md` section 1.7)
- **Online Safety Amendment (Social Media Minimum Age) Act 2024** - the under-16 social media age regime. (`legal-framework-au.md` section 7.4)
- **eSafety Commissioner** - cyber-bullying, image-based abuse, illegal content. URL: <https://www.esafety.gov.au/>

### School surveillance

State education departments operate CCTV in schools, often without published policies. Each state has its own school records and privacy regime.

- NSW Department of Education privacy: <https://education.nsw.gov.au/about-us/rights-and-accountability/privacy-policy>
- Victorian Department of Education privacy: <https://www.education.vic.gov.au/about/department/Pages/privacypolicy.aspx>
- QLD Department of Education privacy: <https://www.qed.qld.gov.au/contact-us/privacy>

Parents generally have a right to access their child's school records under state privacy law (varies by jurisdiction and the child's age).

(See also: `surveillance-cameras-au.md` for general CCTV regulation; `legal-framework-au.md` section 2 for state privacy regimes.)

### Working with Children Checks

Worker screening for adults dealing with children is mandatory in every state and territory. See `identity-au.md` section 4.1 for the state-by-state schemes.

### Devices issued by schools

School-issued laptops and tablets often have monitoring software installed. Parents can request the device acceptable use policy and the surveillance disclosures. For BYOD at school, the school's MDM (if any) should be disclosed in writing. (See also: `workplace-surveillance-au.md` section 5.1 on BYOD and MDM.)

---

## 11. Privacy hygiene checklist

Day-to-day actions that reduce your data trail without going off-grid.

### Identity

- Have a separate email for retail loyalty programs and online shopping. Keep your "real" email for banking, government, and trusted contacts.
- Review your myGov account: which services are linked, who has access (tax agents), and revoke anything stale. (`identity-au.md` section 1.3)
- Decline retail facial recognition where you can. If the retailer demands it, complain to the OAIC.

### Devices and apps

- Audit installed apps on your phone monthly.
- Check app permissions: location, contacts, camera, microphone, photos. Set to "Only when using app" where possible.
- Use Signal (<https://signal.org/>) for sensitive conversations.
- For email where privacy matters, consider ProtonMail (<https://proton.me/mail>) or Tutanota.

### Payments and transport

- Use cash for small purchases where practical.
- Use anonymous transport cards where they exist (check current availability with your state's transport operator).
- Use cash or single-use prepaid cards for purchases you do not want linked to your loyalty programs or bank records.

### Location

- Review the location history on your phone. Both Google (<https://myactivity.google.com/>) and Apple let you see and delete it.
- Turn off "location services" for apps that do not need it.

### Cars

- For new cars, check the manufacturer's privacy policy for telematics data.
- If you have a UBI insurance device plugged into your car's OBD-II port (QBE, NRMA, AAMI, similar), check the insurer's privacy policy. Submit an APP 12 request once a year to see what they hold. Some insurers retain data for years after the policy ends.

### Energy

- Read your electricity retailer's privacy policy and CDR Policy. (`energy-grid-telemetry-au.md` section 5)
- Revoke any CDR Energy consents you no longer need.
- For new solar or battery installations, confirm with the installer what is being submitted to the AEMO DER Register.

### Social media and search

- Review your social media privacy settings annually.
- Consider DuckDuckGo (<https://duckduckgo.com/>) or Brave Search for queries you do not want logged against your name.

### Children

- Talk to your kids about what apps they use and what those apps collect. The eSafety Commissioner has age-appropriate guides.
- For under-16s, the Social Media Minimum Age regime is rolling out; check current eSafety guidance for specific platforms.

---

## 12. What to do if you receive a data breach notification

Under the Notifiable Data Breaches (NDB) scheme, an organisation that holds your personal information must notify you of an "eligible data breach". (See `legal-framework-au.md` section 1.6.)

### Immediate (within 24 hours)

1. **Read the notification carefully.** What data? When? What does the entity recommend?
2. **Change passwords** for any account that may share credentials with the breached service. Use a password manager.
3. **Enable multi-factor authentication** on the breached account and related accounts.
4. **Check the OAIC NDB statistics page** for broader public information: <https://www.oaic.gov.au/privacy/notifiable-data-breaches/notifiable-data-breaches-publications>

### Within a week

5. **Request your credit file** from Equifax, illion, and Experian. Look for unauthorised credit enquiries.
6. **Consider a credit ban** (formerly "credit freeze") with each bureau. Free in Australia.
7. **Check bank and card statements** for unauthorised transactions.
8. **If government ID was breached** (driver licence, passport, Medicare): contact the issuing agency about replacement. Some states issue free replacements after a breach.

### Within a month

9. **Update your records.** Some compromised data (date of birth, address history) cannot be changed but can be flagged.
10. **Lodge an OAIC complaint** if the breach was caused by inadequate security or the entity has not handled it properly. URL: <https://www.oaic.gov.au/privacy/privacy-complaints>
11. **Watch for follow-up scams.** Breach data is sold; criminals craft convincing phishing using it. Be especially careful for 6 to 12 months.

### Ongoing

12. **Monitor your credit file** quarterly for at least a year.
13. **Keep records** of every step. If financial loss occurs and you make a claim, you will need a paper trail.

### Using NDB statistics as a research tool

The OAIC publishes six-monthly NDB reports at <https://www.oaic.gov.au/privacy/notifiable-data-breaches/notifiable-data-breaches-publications>. These show:

- Which sectors (health, finance, retail, education, etc.) report the most breaches
- Whether the breach involved malicious attack, human error, or system fault
- What types of personal information were compromised (contact, financial, health, identity, biometric)
- Whether the data was encrypted at the time of breach

This is public data. If you are researching surveillance risks, the NDB reports tell you where data is most vulnerable to unauthorised access (including by insiders, rogue employees, or external attackers). Other documents in this series note that access logs are not public; NDB statistics are a partial proxy for the scale of improper or insecure access.

---

## 13. Legal aid and free legal help

### Federal

- **National Legal Aid:** <https://www.nationallegalaid.org/>
- **Justice Connect:** <https://justiceconnect.org.au/>
- **Australian Privacy Foundation:** <https://privacy.org.au/>

### State legal aid commissions

- **Legal Aid NSW:** <https://www.legalaid.nsw.gov.au/>
- **Victoria Legal Aid:** <https://www.legalaid.vic.gov.au/>
- **Legal Aid Queensland:** <https://www.legalaid.qld.gov.au/>
- **Legal Aid WA:** <https://www.legalaid.wa.gov.au/>
- **Legal Services Commission of South Australia:** <https://lsc.sa.gov.au/>
- **Legal Aid Tasmania:** <https://www.legalaid.tas.gov.au/>
- **Legal Aid ACT:** <https://www.legalaidact.org.au/>
- **NT Legal Aid Commission:** <https://www.legalaid.nt.gov.au/>

### Community legal centres

- **Community Legal Centres Australia:** <https://clcs.org.au/>
- **LawAccess NSW** phone line: 1300 888 529

### Specialist services

- **Working Women's Centres** (NT, Qld, SA) - free advice on workplace issues including surveillance and dismissal.
- **Redfern Legal Centre, Inner City Legal Centre, Kingsford Legal Centre (NSW)** - longstanding centres with privacy and police-complaints experience.
- **Cyber Civil Rights Initiative Australia** - image-based abuse (also via eSafety).
- **Refugee Legal** and **Asylum Seeker Resource Centre** - for migration-status-linked surveillance and identity issues.

For employment-related surveillance, the union covering your industry often has free industrial officer support for members.

---

## 14. Annual calendar of actions

### Quarterly

- Request your credit file from one of the three bureaus (rotate so you check each annually at minimum).
- Review CDR Energy consents and revoke any stale ones.

### Annually

- Audit your phone apps and permissions.
- Review social media privacy settings.
- Check your My Health Record access log for unfamiliar entries.
- Review who is linked to your myGov account.
- Audit which devices are signed into your Google, Microsoft, and Apple accounts.
- If you have a NABERS or BASIX rating for your property, note it for your own records.
- Review your insurer's privacy policy for telematics changes. Submit an APP 12 request if you have a UBI device.
- Review your employer's surveillance policy (NSW and ACT require this to be provided; in other states ask anyway).

### Every 2 to 3 years

- Submit a fresh FOI to your local council for CCTV camera locations and retention policies (camera networks change).
- Review who has Director ID linkage to your name (via ASIC if you are a director).
- Re-read the Privacy Act review status; the second tranche of reforms may bring new rights.

---

## 15. Public interest pathway

If your research turns up something significant, here is how to amplify it responsibly.

### First: verify

- Confirm primary sources directly, not just press summaries.
- Save copies of original documents (including Wayback Machine snapshots if you fear they will be taken down).
- Document the chain of evidence.

### Then: choose your channel

**Trade press first** - technical context, no sensationalism:

- DataCenterDynamics: <https://www.datacenterdynamics.com/>
- iTnews: <https://www.itnews.com.au/>
- InnovationAus: <https://www.innovationaus.com/>
- Renew Economy: <https://reneweconomy.com.au/>
- The Mandarin: <https://www.themandarin.com.au/>

**Specialist investigative outlets** - higher-stakes stories:

- The Saturday Paper: <https://www.thesaturdaypaper.com.au/>
- Background Briefing (ABC RN): <https://www.abc.net.au/listen/programs/backgroundbriefing>
- Crikey: <https://www.crikey.com.au/>
- 7am podcast: <https://7ampodcast.com.au/>

**Civil society amplifiers**:

- Digital Rights Watch: <https://digitalrightswatch.org.au/>
- Electronic Frontiers Australia: <https://efa.org.au/>
- Australian Privacy Foundation: <https://privacy.org.au/>
- Human Technology Institute (UTS): <https://www.uts.edu.au/human-technology-institute>

**Parliamentary route**:

- Submission to the relevant Senate or PJCIS inquiry.
- Brief your local MP via their office. Provide a one-page summary plus supporting documents.

### Whistleblower protections

If you are an employee or contractor of an agency and your information comes from your work, you have specific (and limited) protections under the Public Interest Disclosure Act 2013 (federal public servants) and state equivalents.

URL: <https://www.ag.gov.au/integrity>

**Consult a lawyer before disclosing** if you may be relying on whistleblower protections; the rules are intricate and missteps can remove your protection.

---

## 16. Cross-border data and your rights

If your data is held by a company headquartered overseas (Microsoft, Google, AWS, Meta, Apple, TikTok, Tesla), several extra considerations apply.

### US CLOUD Act

The US Clarifying Lawful Overseas Use of Data Act 2018 allows US law enforcement to compel US-based providers to produce data they hold regardless of where the data is stored. Australia has a bilateral CLOUD Act agreement allowing reciprocal access in both directions. (See `legal-framework-au.md` section 9.)

What this means for you: if a US company holds your data, that data may be accessible to US law enforcement under US legal process. The provider's Australian compliance with the Australian Privacy Act does not stop that access.

### Practical implications

- Microsoft 365, Google Workspace, AWS, Apple iCloud, Meta, TikTok, and Slack all may store Australian customer data overseas.
- IRAP-certified Australian government workloads are increasingly hosted in Australian-only regions, partly to manage this exposure. See `data-centres-au.md` section 8 on sovereign cloud.
- For your own most sensitive personal data, prefer Australian-owned providers (Vault, Macquarie Government for govt; ProtonMail-style providers in jurisdictions with strong privacy law for personal).

### Privacy Act extraterritoriality

The Australian Privacy Act applies to foreign companies that "carry on business in Australia" with respect to personal information they collect or hold in Australia. The OAIC's 2021 Clearview AI determination is the leading case applying this principle. (`legal-framework-au.md` section 11.1)

---

## Appendix A. Templates collected

### A.1 FOI / GIPA / RTI request template

```
[Agency name]
FOI Officer / Information Access team
[Address or online portal]

[Date]

Subject: Application under the [insert relevant Act]

Dear FOI Officer,

Under the above Act, I apply for access to the following documents:

1. [Be specific: dates, locations, identifiers, document types]
2. [Continue numbered list]

I request fees be waived on public interest grounds.

Please provide documents in [PDF / CSV / machine-readable format].

If processing fees exceed [$50 / $100], please notify me before
proceeding.

Yours sincerely,
[Your name]
[Your address]
[Your email]
[Your phone]
```

### A.2 APP 12 access request to a private company

```
[Company name]
Privacy Officer / Information Access team
[Address or email]

[Date]

Subject: Request for access to personal information under
Australian Privacy Principle 12 (Privacy Act 1988)

Dear Privacy Officer,

Under Australian Privacy Principle 12 of the Privacy Act 1988
(Cth), I request access to the following personal information
held about me:

1. My account data, including login history, IP addresses, and
   device identifiers.

2. My usage data, including [application or feature name]
   activity logs.

3. Any location data, GPS or IP-based, associated with my account.

4. Any camera or image data (including facial recognition templates)
   associated with my account or my use of your services.

5. Any third party disclosures of my personal information in the
   last 12 months, including the recipient and legal basis.

Please provide the information in a machine-readable format
(CSV, JSON, or PDF) within the 30 calendar day timeframe permitted
under the APPs.

Yours sincerely,
[Your name]
[Your address]
[Your email]
[Your phone]
[Your account identifier or membership number if applicable]
```

### A.3 OAIC privacy complaint summary

The OAIC online complaint form requires:

- The respondent organisation
- The act or practice you are complaining about
- When you became aware (the 6-month clock starts here)
- What harm you have suffered
- Whether you have complained to the organisation first (usually required)

Form: <https://www.oaic.gov.au/privacy/privacy-complaints>

### A.4 Fair Work Commission application context

For unfair dismissal (Form F2) or general protections involving dismissal (Form F8): the 21-day clock starts on the day after dismissal. Lodge online at <https://www.fwc.gov.au/apply-or-lodge>. Application fee applies (currently around \$80, waivers available).

### A.5 Parliamentary question on notice draft (for your MP)

```
Dear [MP name / Senator name],

I am a constituent in [your electorate] and I am writing to ask
whether you would place the following question on notice with
[the relevant Minister and Department]:

"[Senator / Member] to [Minister]: For the [specific program /
agency], (a) [specific factual question about scale, scope,
funding, or outcomes], (b) [related question], (c) [related
question]?"

This question is in the public interest because [one paragraph
on why this matters: privacy, accountability, public spending,
etc.].

I have attached [supporting documents] for your reference.

Thank you for your time.

[Your name]
[Your address in electorate]
[Your email]
[Your phone]
```

---

## Where to read the primary sources

| Source | Where | What it provides |
|---|---|---|
| Office of the Australian Information Commissioner | oaic.gov.au | Privacy Act, FOI Act federal regulator |
| Federal Register of Legislation | legislation.gov.au | Current text of every Commonwealth Act and instrument |
| AustLII | austlii.edu.au | Cases, legislation, law reform reports (free, comprehensive) |
| Right to Know | righttoknow.org.au | Free FOI request portal for federal agencies |
| Attorney-General's Department | ag.gov.au | Public Interest Disclosure Act, integrity framework |
| Parliament of Australia | aph.gov.au | Hansard, committee inquiries, Bills, Questions on Notice |
| Commonwealth Ombudsman | ombudsman.gov.au | Federal agency complaints |
| Independent National Security Legislation Monitor | inslm.gov.au | Statutory monitor of counter-terrorism and national security law |
| Inspector-General of Intelligence and Security | igis.gov.au | Oversight of ASIO, ASIS, ASD, AGO, ONI, DIO |
| Australian Human Rights Commission | humanrights.gov.au | Anti-discrimination, complaints, rights education |

## Known gaps and workarounds

| Gap | Why | Workaround |
|---|---|---|
| Employee records exemption blocks APP 12 for private-sector workers | Statutory exemption since 2000 | FWC discovery (in an active claim); FOI (public sector employer); voluntary employer cooperation |
| Small business exemption blocks complaints against under-\$3m businesses | Statutory exemption | Check the exceptions (health, credit, traders in personal information, related entities, Commonwealth contractors) which may still apply |
| Smart meter cannot be removed once installed | NER framework | Type 4A request at install time only |
| Algorithmic deactivation on gig platforms has no statutory due process | Closing Loopholes minimum standards orders are still being made | Watch FWC orders; TWU is the primary advocate |
| Public registers do not list every council's CCTV cameras at site level | Patchy publication | FOI per council |
| No notification if you are searched against NDLFRS or FVS | National security framing | Senate Estimates questions are the only public route |
| Foreign-only entities are hard to enforce against | Limited Australian jurisdiction | Cross-border privacy regulators may coordinate; OAIC has done this in the Clearview AI case |
| No general right to erasure | APP 13 covers correction not deletion | Exceptions: My Health Record, expired credit defaults, OAIC-ordered deletion |

---

## Editorial notes

This is a practical guide, not legal advice. The templates are starting points; tailor them to your facts. The complaint pathways and time limits change over time; verify against the regulator's current page before acting.

Where the stakes are high (employment, family violence, identity theft, serious financial loss, criminal exposure), seek tailored legal advice from a qualified Australian lawyer or community legal centre. Section 13 lists free and low-cost options.

The document is deliberately silent on tactics that would put you in legal jeopardy. It maps lawful pathways to information you are entitled to, lawful complaints, and lawful advocacy.

Last verified: 12 May 2026.
