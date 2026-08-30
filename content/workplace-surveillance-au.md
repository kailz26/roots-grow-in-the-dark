# Workplace Surveillance in Australia

A source-mapped research document on the law, the technology, and the practice of watching workers in Australia. Sibling to the data centres, surveillance cameras, identity, energy grid telemetry, legal framework, and net zero research files in this folder. Primary public sources only: legislation, regulators, tribunal decisions, vendor documentation, union submissions.

Note on verification: URLs in this document use stable parent-domain landing pages and canonical legislation database paths rather than fragile deep links. Anything that could not be confirmed by stable convention is flagged in the Known Gaps table.

## Abbreviation key

| Acronym | Meaning |
|---|---|
| APP | Australian Privacy Principle (Privacy Act Schedule 1) |
| OAIC | Office of the Australian Information Commissioner |
| OVIC | Office of the Victorian Information Commissioner |
| FWC | Fair Work Commission |
| FWO | Fair Work Ombudsman |
| FWCFB | Fair Work Commission Full Bench |
| BWC | Body-worn camera |
| BYOD | Bring Your Own Device |
| MDM | Mobile Device Management |
| EWD | Electronic Work Diary (heavy vehicle fatigue compliance) |
| NHVR | National Heavy Vehicle Regulator |
| NDIS | National Disability Insurance Scheme |
| AOD | Alcohol and Other Drugs (workplace testing regime) |
| TWU | Transport Workers Union |
| SDA | Shop Distributive and Allied Employees Association |
| ACTU | Australian Council of Trade Unions |
| TIA Act | Telecommunications (Interception and Access) Act 1979 |
| FOI | Freedom of Information |
| GIPA | Government Information (Public Access) Act 2009 (NSW) |
| RTI | Right to Information (Qld, Tas) |
| FIFO | Fly-in fly-out (workforce model) |

## See also in this folder

- `identity-au.md` for biometric workplace identity systems and federal digital ID intersection
- `surveillance-cameras-au.md` for workplace CCTV and image capture practices
- `cyber-security-au.md` for workplace IT monitoring and the data-breach response framework
- `legal-framework-au.md` for state surveillance Acts, the Privacy Act, and the employee records exemption
- `citizens-companion-au.md` for FOI, GIPA, RTI requests and complaint pathways
- `manipulation-and-gaslighting-au.md` for workplace gaslighting and how surveillance enables it
- `cash-and-payment-privacy-au.md` for payroll data and superannuation surveillance
- `centrelink-au.md` for Centrelink data flows that intersect with workplace records
- `community-action-au.md` for unions and collective workplace action
- `mental-health-au.md` for the mental health impact of surveilled work environments

---

## Top of mind: the employee records exemption

The employee records exemption in section 7B(3) of the Privacy Act 1988 (Cth) is the single largest gap in Australian privacy protection. It removes most acts and practices of a private-sector employer in relation to current and former employees from the scope of the Australian Privacy Principles.

**What an "employee record" covers:** recruitment after engagement, termination, discipline, leave, pay, performance, conduct, union membership, health information collected in the employment context, and surveillance data collected during the employment relationship including keystroke logs, screenshots, location tracking, email monitoring, and biometric records.

**Practical consequences:**

- You generally cannot use APP 12 (right of access) to request your own surveillance data from your private-sector employer
- The OAIC cannot investigate most workplace-surveillance complaints against your private-sector employer
- The employer's published privacy policy may not apply to your employee record

**Where the exemption does NOT apply:**

- Prospective employees and job applicants who are not hired
- Independent contractors (they are not "employees")
- Former employees, for most purposes after the employment relationship has ended
- The Notifiable Data Breach scheme - employee data breaches must still be notified under Part IIIC of the Privacy Act
- Public sector employers - state and federal public servants have access pathways via FOI / GIPA / RTI and the relevant state privacy law
- Records held by third parties - a payroll processor or third-party productivity vendor may itself be an APP entity

**Workarounds if you need your employee surveillance file:**

1. State workplace-surveillance laws (NSW Workplace Surveillance Act 2005 and ACT Workplace Privacy Act 2011 are the only dedicated regimes)
2. Fair Work Commission discovery if you have filed an unfair dismissal or general protections claim
3. FOI / GIPA / RTI if your employer is a public-sector agency
4. Voluntary request to the employer (rarely succeeds without a legal trigger)

**Reform watch:** the Privacy Act Review Report 2023 recommended narrowing or removing the exemption. The first tranche of 2024 reforms did not implement this. The foreshadowed second tranche may. See `legal-framework-au.md` section 1.5 for the statutory detail and section 2.6 below for state-by-state workarounds.

---

## 1. The legal architecture, state by state

### 1.1 New South Wales

#### **Workplace Surveillance Act 2005 (NSW), legislation page**
The only dedicated workplace-surveillance statute in Australia. Sets notice rules for camera, computer, and tracking surveillance, and a Magistrate-issued covert surveillance authority regime.

URL: <https://legislation.nsw.gov.au/view/html/inforce/current/act-2005-047>

**What's accessible:** Full text of the Act, including the overt notice rules, Part 4 (covert surveillance authorities), and Part 5 (prohibited surveillance such as in change rooms and toilets).

**Search tips:** On the NSW legislation site, use "point in time" to view the version in force at a chosen date. Use the "browse by jurisdiction" filter to find related Acts such as the Surveillance Devices Act 2007 (NSW).

#### **Workplace Surveillance Regulation 2017 (NSW)**
URL: <https://legislation.nsw.gov.au/view/html/inforce/current/sl-2017-0563>

#### **NSW Industrial Relations, surveillance information for workers**
URL: <https://www.nsw.gov.au/working-and-business/industrial-relations>

**Limits:** Not a regulator with enforcement power for the Act. The Act is enforced through the courts and through Magistrates issuing covert authorities.

### 1.2 Victoria

#### **Surveillance Devices Act 1999 (Vic)**
Governs optical, listening, tracking, and data surveillance devices in Victoria, including in workplaces. No separate workplace surveillance act.

URL: <https://www.legislation.vic.gov.au/in-force/acts/surveillance-devices-act-1999>

#### **Privacy and Data Protection Act 2014 (Vic)**
Applies to Victorian public-sector employers and contracted service providers.

URL: <https://www.legislation.vic.gov.au/in-force/acts/privacy-and-data-protection-act-2014>

#### **OVIC, Office of the Victorian Information Commissioner**
URL: <https://ovic.vic.gov.au>

### 1.3 Queensland

#### **Invasion of Privacy Act 1971 (Qld)**
Queensland's only listening-device statute. Old, narrow, and pre-digital. There is no Queensland surveillance-devices act and no workplace surveillance act.

URL: <https://www.legislation.qld.gov.au/view/html/inforce/current/act-1971-059>

**Limits:** No specific provision for camera surveillance, computer monitoring, or tracking devices in Qld workplaces. General employment law applies.

#### **OIC Queensland, Office of the Information Commissioner**
URL: <https://www.oic.qld.gov.au>

### 1.4 Western Australia

#### **Surveillance Devices Act 1998 (WA)**
URL: <https://www.legislation.wa.gov.au/legislation/statutes.nsf/main_mrtitle_946_homepage.html>

**Limits:** No employer-specific obligations. WA has no general privacy statute for the private sector.

### 1.5 South Australia

#### **Surveillance Devices Act 2016 (SA)**
The newest of the state surveillance device acts. Modernised definitions including data surveillance devices.

URL: <https://www.legislation.sa.gov.au/lz?path=%2FC%2FA%2FSURVEILLANCE+DEVICES+ACT+2016>

### 1.6 Tasmania

#### **Listening Devices Act 1991 (Tas)**
Limited to listening devices. No surveillance-devices act. No workplace-specific statute.

URL: <https://www.legislation.tas.gov.au/view/html/inforce/current/act-1991-019>

### 1.7 Australian Capital Territory

#### **Listening Devices Act 1992 (ACT)**
URL: <https://www.legislation.act.gov.au/a/1992-44/>

#### **Workplace Privacy Act 2011 (ACT)**
Lesser-known ACT statute that imposes notice and policy obligations on ACT employers, modelled in part on the NSW Workplace Surveillance Act.

URL: <https://www.legislation.act.gov.au/a/2011-4/>

**What's accessible:** Full text including the notice, consultation, and policy requirements and a covert surveillance authority regime similar to NSW.

### 1.8 Northern Territory

#### **Surveillance Devices Act 2007 (NT)**
URL: <https://legislation.nt.gov.au/Legislation/SURVEILLANCE-DEVICES-ACT-2007>

#### **Information Act 2002 (NT)**
URL: <https://legislation.nt.gov.au/Legislation/INFORMATION-ACT-2002>

### 1.9 The "lawful and reasonable direction" test (common law)

In the absence of a dedicated workplace surveillance statute, an employer's direction to an employee to submit to monitoring (install productivity software, use a biometric time clock, accept GPS tracking) is governed by the common law of employment. The direction must be:

- **Lawful** - not contrary to any statute, including the relevant state Surveillance Devices Act
- **Reasonable** - proportionate to the employer's legitimate business interests, properly notified to employees, not arbitrary or capricious

This is the primary constraint on employer surveillance in every state except NSW and ACT. The leading case is **Lee v Superior Wood Pty Ltd [2019] FWCFB 2946** (see section 6 below), which applied the test to biometric fingerprint scanning and found the direction unreasonable because the employer could not demonstrate genuine consent or a legitimate need that outweighed the employee's privacy interest.

Unfair dismissal and general protections claims under the Fair Work Act are the primary enforcement mechanism for breaches of this test.

### 1.10 Covert surveillance across states - jurisdictional comparison

"Covert" surveillance means surveillance the person being watched is unaware of. The jurisdictional differences are extreme and often overlooked.

| State | Position on covert workplace surveillance | Practical effect |
|---|---|---|
| NSW | Workplace Surveillance Act 2005 - covert surveillance generally prohibited; Magistrate's authority required for limited cases (serious safety or theft risk) | Strongest worker protection; covert surveillance without authority can be a criminal offence |
| Vic | Surveillance Devices Act 1999 - prohibits installing an optical surveillance device to record a "private activity" without consent; workplaces are often not deemed "private" | Limited worker protection; depends on what counts as "private activity" |
| Qld | Invasion of Privacy Act 1971 covers listening devices only; visual surveillance is largely unregulated | Weakest worker protection; covert cameras in non-private workplace areas can be lawful |
| WA | Surveillance Devices Act 1998 - installation in a "private place" without consent is an offence; workplaces generally not "private places" | Limited protection; private place test rarely satisfied for general work areas |
| SA | Surveillance Devices Act 2016 - prohibits installing a surveillance device to record a "private activity" without consent | Limited protection; private activity test |
| Tas | Listening Devices Act 1991 only | Covert visual surveillance in Tasmanian workplaces is largely unregulated (subject only to common law) |
| ACT | Workplace Privacy Act 2011 - notice required for overt surveillance; covert surveillance requires written authority | Strong worker protection similar to NSW; less frequently used in practice |
| NT | Surveillance Devices Act 2007 - prohibits installing an optical surveillance device in a "private place" without consent | Limited protection; private place test |

**Why this matters:** An employer who installs cameras without notice in a break room in Queensland faces only general employment law constraints (lawful and reasonable direction). The same employer in NSW faces a potential criminal offence under the Workplace Surveillance Act 2005. Workers crossing state lines, or businesses operating in multiple states, often discover the difference only when something goes wrong. Always read the actual Act for the specific provisions; section numbers shift with amendments.

---

## 2. Federal employment law overlay

#### **Fair Work Act 2009 (Cth)**
The main federal employment statute. Surveillance is not directly regulated but interacts via general protections, unfair dismissal, and the new regulated worker provisions.

URL: <https://www.legislation.gov.au/C2009A00028/latest/text>

**Search tips:** Key parts for surveillance interaction: Part 3-1 (general protections), Part 3-2 (unfair dismissal), and the Closing Loopholes No. 2 amendments to the Fair Work Act 2009 (passed February 2024) which inserted employee-like-worker provisions for digital platforms. Verify the exact amending Act number on the Federal Register before citing.

#### **Privacy Act 1988 (Cth), employee records exemption**
The employee records exemption in section 7B(3) of the Privacy Act removes most acts and practices of a private-sector employer in relation to current and former employees from the scope of the Australian Privacy Principles.

URL: <https://www.legislation.gov.au/C2004A03712/latest/text>

**Why the exemption matters for access requests:** Under APP 12 of the Privacy Act, an individual has a right to request access to personal information held by an APP entity. The employee records exemption (s.7B(3)) means that most personal information held by a private-sector employer about a current or former employee is not subject to the APPs. **A private-sector employee cannot rely on APP 12 to request their own CCTV footage, keystroke logs, GPS location history, or email monitoring records.**

**Access pathways are narrower:**
1. If the employer is a public-sector agency, use FOI / GIPA / RTI
2. If you have filed an unfair dismissal or general protections claim, seek discovery through the Fair Work Commission
3. Request voluntarily (unlikely to succeed without a legal trigger)
4. State surveillance device Acts (limited scope, often complaint-driven not access-driven)

The OAIC has repeatedly flagged this as a gap in its Privacy Act Review submissions. The Attorney-General's Department Privacy Act Review Report 2023 recommended narrowing or removing the exemption; as of mid-2026, this has not been legislated.

#### **OAIC employee records guidance**
URL: <https://www.oaic.gov.au/privacy>

#### **OAIC APP guidelines**
URL: <https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines>

#### **Access to stored communications (post-termination email)**
Employer access to stored employee communications is more complex than commonly assumed. The Telecommunications (Interception and Access) Act 1979 distinguishes between "interception" (capturing a communication in transit, which requires a warrant for most purposes) and access to "stored communications" (communications at rest in a system).

The general position is that an employer's right to read an employee's stored work emails is governed by a combination of:
- The TIA Act's stored communications provisions
- The employment contract and any IT acceptable use policy
- Whether the employee had a reasonable expectation of privacy in particular communications

The exceptions in the TIA Act are narrower than the everyday "the employer owns the system, so they can read anything" framing suggests. Where personal communications are mixed with work communications, the position becomes more contested. The Fair Work Commission has heard cases where employers reading personal emails stored on work accounts was held to be a breach of privacy depending on the facts.

**Practical guidance:** If access to stored communications is material to a workplace dispute, seek legal advice on the specific facts. Do not assume the employer's access is unconstrained.

#### **Privacy Act Review Report (Attorney-General's Department)**
URL: <https://www.ag.gov.au/rights-and-protections/publications/privacy-act-review-report>

#### **Fair Work Commission, decisions database**
URL: <https://www.fwc.gov.au/decisions-and-orders>

#### **AustLII, FWC decisions mirror**
URL: <https://www.austlii.edu.au/cgi-bin/viewdb/au/cases/cth/FWC/>

---

## 3. Microsoft 365 telemetry

#### **Microsoft Viva Insights, official documentation**
URL: <https://learn.microsoft.com/en-us/viva/insights/>

#### **Microsoft Productivity Score, current documentation**
URL: <https://learn.microsoft.com/en-us/microsoft-365/admin/productivity/productivity-score>

#### **Wolfie Christl, Cracked Labs research on Microsoft 365 surveillance**
URL: <https://crackedlabs.org>

#### **Microsoft Purview, audit and compliance documentation**
URL: <https://learn.microsoft.com/en-us/purview/>

#### **Microsoft Workplace Analytics, deprecated**
URL: <https://learn.microsoft.com/en-us/viva/insights/advanced/introduction-to-advanced-insights>

---

## 4. Google Workspace

#### **Google Workspace Admin reporting, official documentation**
URL: <https://support.google.com/a/topic/9202>

#### **Google Vault, eDiscovery and retention**
URL: <https://support.google.com/vault/>

**Limits:** Vault is silent to the end user. There is no in-product notification when a hold is placed.

---

## 5. Productivity monitoring software (commercial)

### 5.1 Bring Your Own Device (BYOD) and Mobile Device Management (MDM)

When an employee uses a personal device for work (Outlook, Teams, Slack on a personal phone), the employer may require installation of an MDM profile or security app. Capabilities vary widely:

- **Some MDM solutions create a "work container"** that the employer can manage and wipe remotely, leaving personal data untouched. Examples: Microsoft Intune App Protection Policies, Google Android Work Profile.
- **Other MDM solutions enrol the entire device**, allowing the employer to view device location, installed apps, and (depending on configuration) make broader interventions. Full device wipe is typically possible.

Before enrolling a personal device, review the MDM's privacy policy, the employer's acceptable use policy, and any consent forms. Test what the employer can actually see by asking IT to demonstrate the admin view of your device. The Fair Work Commission has heard cases involving directions to install tracking software on personal phones; outcomes turn on the "lawful and reasonable" test discussed in section 1.9.

No dedicated Australian BYOD surveillance statute exists. General workplace surveillance, state Surveillance Devices Acts, and the common law direction test apply.

### 5.2 Endpoint and productivity monitoring vendors

#### **Teramind**
URL: <https://www.teramind.co>

**Documentation portal:** <https://kb.teramind.co>

#### **ActivTrak**
URL: <https://www.activtrak.com>

#### **Hubstaff**
URL: <https://hubstaff.com>

#### **Time Doctor**
URL: <https://www.timedoctor.com>

#### **DeskTime**
URL: <https://desktime.com>

#### **Veriato (Cerebral)**
URL: <https://www.veriato.com>

#### **Sneek**
Always-on webcam photos at set intervals. Marketed for "team presence". Often cited as the canonical example of intrusive remote-work monitoring.

URL: <https://sneek.io>

---

## 6. Biometric attendance and access

#### **UKG (Kronos), workforce management**
URL: <https://www.ukg.com.au>

#### **ADP Australia**
URL: <https://www.adp.com.au>

#### **Microkeeper**
Australian-built time, attendance, and rostering platform.

URL: <https://microkeeper.com.au>

#### **Tanda**
URL: <https://www.tanda.co>

#### **Deputy**
URL: <https://www.deputy.com>

#### **Lee v Superior Wood Pty Ltd [2019] FWCFB 2946**
Leading Full Bench decision on biometric fingerprint scanning, consent, and the employee records exemption. Found that requiring an employee to use a fingerprint scanner without genuine consent was not a lawful and reasonable direction.

URL: <https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/FWCFB/2019/2946.html>

#### **OAIC determinations, biometric and workplace**
URL: <https://www.oaic.gov.au/privacy/privacy-decisions>

**Limits:** The employee records exemption limits what OAIC can act on for current and former private-sector employees. Job applicants and contractors are not exempt.

---

## 7. Gig platform monitoring

#### **Uber, driver data and privacy**
URL: <https://www.uber.com/legal/en/document/?country=australia&lang=en&name=privacy-notice>

#### **Menulog, courier privacy**
URL: <https://www.menulog.com.au/privacy-policy>

#### **DoorDash Australia**
URL: <https://help.doordash.com/legal/document?type=cx-privacy-policy&region=AU>

#### **Amazon Flex, Australia**
URL: <https://flex.amazon.com.au>

#### **AirTasker**
URL: <https://www.airtasker.com/privacy>

#### **Closing Loopholes No. 2 amendments to the Fair Work Act 2009 (passed 2024)**
The Closing Loopholes No. 2 amendments inserted a new framework for "employee-like" workers on digital labour platforms. Includes a path to minimum standards orders that may cover monitoring transparency, deactivation procedures, and pay floors.

**Search tips:** Look for Schedule 1 (regulated workers and regulated road transport contractors) of the amending Act. The Fair Work Commission has begun standard-setting cases under this framework; search FWC decisions for "regulated workers" and "minimum standards order". Verify the exact amending Act title and number on the Federal Register of Legislation before citing.

### 7.1 Algorithmic management in the gig economy

Gig platforms (Uber, DoorDash, Menulog, Amazon Flex) use algorithmic management to allocate work, set pay, monitor performance, and discipline or deactivate workers. The worker rarely sees the full set of data used to score them.

The Closing Loopholes No. 2 amendments give the Fair Work Commission power to make minimum standards orders for "regulated workers" (employee-like digital platform workers) and "regulated road transport contractors". Those orders can include requirements for record-keeping, transparency of algorithmic decisions, and deactivation procedures. The Transport Workers Union has been the primary applicant in early proceedings.

### 7.2 Deactivation (automated firing)

Gig platforms can deactivate a worker (effectively firing them) by algorithm, often based on aggregated ratings, completion rates, or complaint metrics. The worker is rarely shown the specific data that led to deactivation. As of mid-2026 there is no statutory prohibition on automated deactivation without notice or appeal; the FWC's minimum standards order powers under the Closing Loopholes framework give it the power to require deactivation procedures but the orders made to date should be checked for current scope.

The lack of due process around deactivation is a frequent subject of TWU and ACTU submissions.

#### **Transport Workers Union, gig platform reports**
URL: <https://www.twu.com.au>

---

## 8. Body-worn cameras at work

#### **SDA, retail BWC position**
URL: <https://www.sda.com.au>

#### **Coles, safety statements**
URL: <https://www.colesgroup.com.au>

#### **Woolworths Group, safety statements**
URL: <https://www.woolworthsgroup.com.au>

#### **Bunnings, statements on safety technology**
URL: <https://www.bunnings.com.au/about-us>

#### **Australian Nursing and Midwifery Federation, hospital BWC**
URL: <https://www.anmf.org.au>

#### **Council and ranger BWC, example: City of Sydney**
URL: <https://www.cityofsydney.nsw.gov.au>

#### **Security industry, BWC use by guards (NSW SLED)**
URL: <https://www.police.nsw.gov.au/online_services/security_industry>

### 8.1 NDIS and aged care worker surveillance

Workers in disability (NDIS) and aged care are subject to additional surveillance due to the vulnerability of clients. In-home cameras (installed by family members or providers), body-worn cameras, and GPS tracking of mobile care workers are common.

#### **NDIS Quality and Safeguards Commission**
URL: <https://www.ndiscommission.gov.au/>

**Search tips:** Search the NDIS Commission site for "surveillance", "CCTV", "body-worn", and "restrictive practices". The Commission has issued guidance on surveillance of NDIS participants and workers; specific guidance documents shift in URL but are catalogued under the Commission's resource library.

The Aged Care Act 2024 (commenced 1 November 2025) includes provisions on the rights of aged care recipients but does not create new worker-specific surveillance rules. General surveillance laws apply.

The Fair Work Commission has heard cases involving NDIS workers filmed without consent; outcomes turn on whether the surveillance was "covert" under the relevant state Surveillance Devices Act (see section 1.10).

### 8.2 Mining and FIFO worker surveillance

The mining sector (particularly in WA and Queensland) has among the highest surveillance intensity of any Australian industry. Workers are subject to:

- **Biometric access controls** at site entry and mine portals
- **Random drug and alcohol testing** (breath, saliva, urine) under site Alcohol and Other Drugs (AOD) policies. Refusal to test typically results in immediate site removal.
- **Fatigue monitoring** including in-cab cameras (Caterpillar, Komatsu, and aftermarket fatigue management systems) and biometric driver-state sensors
- **GPS tracking** of fleet vehicles and personal "smart cap" devices in some operations
- **Extensive CCTV** at processing facilities, accommodation villages, and site approaches
- **Computer and phone monitoring** for office staff at mine sites

The site security regime is governed by site-specific AOD policies and "fitness for work" standards. Consent to testing is typically a condition of entry. The Fair Work Commission has upheld some dismissals based on positive drug tests (where the policy was clear and consistently applied) and overturned others where the testing procedure was flawed or chain of custody was broken.

**Verify current status:** The WA Parliament considered model AOD testing regimes for resources workers in 2024-2025. Check the WA Government legislation site for current status before citing as established law.

---

## 9. Vehicle and fleet telemetry

#### **National Heavy Vehicle Regulator, electronic work diary**
URL: <https://www.nhvr.gov.au>

#### **Teletrac Navman Australia**
URL: <https://www.teletracnavman.com.au>

#### **Geotab Australia**
URL: <https://www.geotab.com/au/>

#### **Verizon Connect Australia**
URL: <https://www.verizonconnect.com/au/>

#### **QBE, telematics motor insurance**
URL: <https://www.qbe.com/au>

#### **NRMA Insurance, telematics**
URL: <https://www.nrma.com.au>

#### **AAMI, telematics**
URL: <https://www.aami.com.au>

### 9.1 Mobile phone detection cameras for commercial drivers

Workers who drive for work (delivery drivers, couriers, fleet drivers) are subject to mobile phone detection cameras now operating in NSW, Victoria, Queensland, WA, SA, and the ACT. These downward-facing cameras capture an image of the driver's hands and face. The image is processed by an AI (typically Acusensus, an Australian vendor) and then reviewed by a human authorised officer.

The resulting infringement notice may be issued to the driver as an individual or to the employer if the vehicle is registered to the company. The employer may also be notified of the offence as a matter of course. This means an employer receives surveillance data (driver's image, offence type, time, location, vehicle registration) without any separate workplace monitoring policy in place.

See the surveillance-cameras-au.md document, section 3.9, for the state-by-state mobile phone detection camera deployment status.

---

## 10. Union and worker perspectives

#### **ACTU, surveillance submissions and policy**
URL: <https://www.actu.org.au>

#### **CPSU, public service surveillance**
URL: <https://cpsu.org.au>

#### **ASU, local government and clerical**
URL: <https://www.asu.asn.au>

#### **SDA, retail and fast food**
URL: <https://www.sda.com.au>

#### **RAFFWU, retail and fast food alternative**
URL: <https://www.raffwu.org.au>

#### **TWU, transport and gig**
URL: <https://www.twu.com.au>

#### **NTEU, higher education**
URL: <https://www.nteu.org.au>

#### **Centre for Future Work, Australia Institute**
URL: <https://www.futurework.org.au>

---

## 11. Oversight and complaints

#### **Fair Work Ombudsman**
URL: <https://www.fairwork.gov.au>

#### **Safe Work Australia**
URL: <https://www.safeworkaustralia.gov.au>

#### **State WHS regulators**
- SafeWork NSW: <https://www.safework.nsw.gov.au>
- WorkSafe Victoria: <https://www.worksafe.vic.gov.au>
- Workplace Health and Safety Queensland: <https://www.worksafe.qld.gov.au>
- WorkSafe WA (DMIRS): <https://www.dmirs.wa.gov.au/worksafe>
- SafeWork SA: <https://www.safework.sa.gov.au>
- WorkSafe Tasmania: <https://worksafe.tas.gov.au>
- WorkSafe ACT: <https://www.worksafe.act.gov.au>
- NT WorkSafe: <https://worksafe.nt.gov.au>

#### **OAIC, complaints**
URL: <https://www.oaic.gov.au/privacy/privacy-complaints>

---

## 12. Methodology: investigating workplace surveillance at your own job

1. **Read your employment contract** in full. Look for clauses about monitoring, IT acceptable use, biometric data, and consent. Take dated screenshots if access is contingent on system login.
2. **Find the employer's surveillance policy.** In NSW and the ACT employers must have one and provide it. In other states they typically do not, but many do anyway under group HR policy. Look in your intranet, HR portal, or onboarding pack.
3. **Map your devices and accounts.** Note every employer-provided device, every employer-managed account, every browser extension, every endpoint agent. Check Settings or About on each device for "managed by your organisation" notices. For BYOD, review the MDM enrolment and what the employer can see.
4. **Request your personnel file.** For private-sector workers the employee records exemption means APP 12 access does not apply, but most employers will provide a file on written request under custom and standard HR practice. State the request in writing and keep a copy.
5. **Public-sector workers, use FOI.** Federal: <https://www.oaic.gov.au/freedom-of-information>. State: each state has its own information commissioner and FOI or RTI act. Ask for records about yourself and surveillance policies.
6. **Lodge a Fair Work Commission unfair dismissal or general protections application** if you have been dismissed and surveillance evidence was used. There is a 21-day window from dismissal. Form F2 (unfair dismissal) or Form F8 (general protections involving dismissal). URL: <https://www.fwc.gov.au/apply-or-lodge>.
7. **Lodge an OAIC complaint** if a contractor, job-applicant, or non-employee-records aspect is involved, or if your employer is a federal government agency. URL: <https://www.oaic.gov.au/privacy/privacy-complaints>.
8. **Lodge a state information commissioner complaint** if you are a state or local government worker.
9. **For covert surveillance in NSW**, search the NSW Local Court for surveillance authority applications. URL: <https://www.localcourt.nsw.gov.au>. Most applications and reports are not public, but the existence of the regime can be confirmed.
10. **Keep a contemporaneous diary** of events, dates, who said what, every system notification, every meeting where surveillance is referenced. This becomes the timeline for any FWC or OAIC matter.

---

## 13. Cross-walk: workplace surveillance and the other documents

Workplace surveillance intersects with every other domain in this research series.

| Document | Intersection with workplace surveillance |
|---|---|
| `surveillance-cameras-au.md` | CCTV in workplaces (retail, warehouses, offices). Body-worn cameras for security guards, council rangers, retail and healthcare workers. Mobile phone detection cameras for commercial drivers. Casino FRT applies to staff as well as patrons. |
| `identity-au.md` | Biometric attendance (fingerprint, facial recognition kiosks). Digital ID (myID) for accessing federal work systems. NDIS Worker Screening Check, WWCC, Aged Care Worker Screening as conditions of employment. |
| `energy-grid-telemetry-au.md` | Smart meter data for home-based workers (proxy for occupancy and work hours). EV charging session data for company fleet vehicles. DER register entries for solar and batteries at residential workplaces. |
| `netzero-surveillance-au.md` | Employee commute surveys feeding Scope 3 emissions inventories. Travel management company data extracts (named employee flight and hotel records). Building badge swipes as occupancy proxy. Fleet telematics for emissions reporting. |
| `data-centres-au.md` | Data centre physical security (CCTV, biometric access for staff). Sovereign cloud hosting requirements for federal employee data. The productivity monitoring platforms (Teramind, ActivTrak, Viva Insights) themselves run in data centres. |
| `legal-framework-au.md` | Privacy Act employee records exemption (s.7B(3)). State Surveillance Devices Acts and Workplace Surveillance Acts (NSW, ACT). Fair Work Act unfair dismissal and general protections. TIA Act for stored communications. Public Interest Determinations rarely cited but legally significant. |

**How to read this table:** The workplace is where most of the other surveillance layers intersect with the largest number of people for the largest fraction of their waking hours. The legal protections are weakest precisely there because of the employee records exemption.

---

## Where to read the primary sources

| Source | Where | What it provides |
|---|---|---|
| Fair Work Ombudsman | fairwork.gov.au | National employment standards, complaints |
| Fair Work Commission | fwc.gov.au | Tribunal for unfair dismissal, modern awards, enterprise agreements |
| Office of the Australian Information Commissioner | oaic.gov.au | Privacy Act and employee records exemption |
| Safe Work Australia | safeworkaustralia.gov.au | Federal work health and safety policy |
| State WorkSafe bodies | worksafe.[state].gov.au | State WHS regulators |
| Australian Council of Trade Unions | actu.org.au | Peak union body |
| AustLII (Fair Work cases) | austlii.edu.au | Workplace and discrimination case law |
| Australian Human Rights Commission | humanrights.gov.au | Workplace discrimination, sexual harassment |
| AHPRA | ahpra.gov.au | Health practitioner workplace regulation |
| Workplace surveillance Acts (state) | legislation.[state].gov.au | NSW Workplace Surveillance Act 2005; VIC Surveillance Devices Act etc. |
| Privacy Act 1988 (Cth) | legislation.gov.au | Federal privacy statute |

## 14. Known gaps and workarounds

| Gap | Why | Workaround |
|---|---|---|
| Private-sector employees cannot APP 12 their own surveillance data | Employee records exemption (Privacy Act s.7B(3)) | Public sector: use FOI / GIPA / RTI. Private sector: FWC discovery in an active claim, or voluntary employer cooperation |
| Deep-link FWC decision URLs change with site redesigns | FWC and AustLII restructure | Always start at the parent decisions page and search by citation |
| Vendor capability claims (Teramind, Veriato, Sneek) are vendor-supplied | Marketing-led pages | Cross-reference with Cracked Labs and similar independent research |
| Coles, Woolworths, Bunnings, Kmart BWC specifications are not public | Commercial-in-confidence | Use SDA and RAFFWU media releases, AGM Q&A, and FOI for council and police interactions |
| OAIC determinations on biometric workplace use are sparse | Employee records exemption blocks most complaints | Use Lee v Superior Wood [2019] FWCFB 2946 and later FWC decisions in lieu |
| Privacy Act reform status changes | Legislation in motion | Re-check AGD Privacy Act Review page each quarter |
| Heavy vehicle telematics outside NHVR EWD scope | Privately negotiated between fleets and drivers | Driver privacy and contract are the only lever; ask for the Telematics Acceptable Use document |
| Gig algorithmic management is opaque | Trade secret claims by platforms | Use FWC regulated worker proceedings and the data-export feature in each app |
| Automated deactivation has no statutory due process | Platform terms govern; Closing Loopholes orders may change this | Track FWC minimum standards orders for regulated workers |
| BYOD MDM capability is rarely disclosed in plain language to employees | MDM admin views are configured behind the scenes | Ask IT to demonstrate the admin view of your device before enrolling |
| Mining / FIFO AOD testing regimes vary by site and operator | Site-specific policies, not statute | Read the site induction documents; refusal to test removes you from site |
| ACT Workplace Privacy Act 2011 is rarely cited | Small workforce coverage | Note its existence; cite the Act directly when relevant |
| Listening Devices Acts (Tas, ACT) are pre-digital | Narrow drafting | Combine with general law of confidence and contract |
| State public-sector privacy schemes differ | No national scheme for state public sectors | Map state by state when working a specific matter |
| Productivity Score 2020 controversy not in current Microsoft docs | Vendor scrubbing | Use Internet Archive snapshots: <https://web.archive.org> |
| Stored communications access is more contested than commonly assumed | TIA Act stored communications provisions plus contract and acceptable use policy | Seek legal advice on specific facts; do not assume employer access is unconstrained |

---

## Editorial notes on what is intentionally excluded

- **Customer-facing CCTV and retail facial recognition** unless directly relevant to staff. The sibling surveillance-cameras document covers that.
- **State police and intelligence surveillance.** Out of scope; covered in the identity and surveillance-cameras research.
- **Education-sector student proctoring** (ProctorU, Respondus, Examity) at the student level. Only included where it touches academic staff under NTEU.
- **General Data Protection Regulation (GDPR)** comparisons. The user requested Australian-grounded sources only.
- **United States case law and Fourth Amendment analogies.** Australia has no comparable constitutional protection; importing US frames misleads.
- **Specific dollar-value damages awards** other than as flagged in decisions, because award levels are unstable and any number cited would need fresh verification.
- **Personal recommendations on which monitoring software is "best"** in any direction. Outside the brief.
- **Investigative tactics that touch unauthorised system access.** Out of scope for ethical and legal reasons.

End of document. Last verified: 11 May 2026.
