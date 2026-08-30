# Legal Framework: Australian Surveillance and Infrastructure

A source-mapped guide to the statutes, regulators, and oversight bodies that govern surveillance, data, identity, and critical infrastructure in Australia. Sibling to the data centres, cameras, identity, energy, workplace surveillance, and net zero research documents.

Every URL is wrapped in autolink syntax. Where a section number is not certain it is described in plain language rather than guessed.

## Abbreviation key

| Acronym | Meaning |
|---|---|
| APP | Australian Privacy Principle (Privacy Act Schedule 1) |
| NDB | Notifiable Data Breach scheme (Part IIIC of Privacy Act) |
| PID | Public Interest Determination |
| TIA Act | Telecommunications (Interception and Access) Act 1979 |
| TOLA | Telecommunications and Other Legislation Amendment (Assistance and Access) Act 2018 |
| TAR | Technical Assistance Request (voluntary) |
| TAN | Technical Assistance Notice (compulsory, existing capability) |
| TCN | Technical Capability Notice (compulsory, new capability) |
| SOCI Act | Security of Critical Infrastructure Act 2018 |
| CISC | Cyber and Infrastructure Security Centre |
| OAIC | Office of the Australian Information Commissioner |
| OVIC | Office of the Victorian Information Commissioner |
| INSLM | Independent National Security Legislation Monitor |
| IGIS | Inspector-General of Intelligence and Security |
| PJCIS | Parliamentary Joint Committee on Intelligence and Security |
| PJC LE | Parliamentary Joint Committee on Law Enforcement |
| FOI | Freedom of Information (federal) |
| GIPA | Government Information (Public Access) Act 2009 (NSW) |
| RTI | Right to Information (Qld, Tas) |
| TFN | Tax File Number |
| AGD | Attorney-General's Department |
| ART | Administrative Review Tribunal |

## How to use this document

Open a leaf source, confirm the legislation is the current compilation, then trace through the definitions section, the operative provisions, the exceptions, and any oversight or review clauses. The methodology section at the end walks through this process step by step. The cross-walk table in section 14 maps which statutes apply to which surveillance domain (data centres, cameras, identity, energy, net zero, workplace).

## Top of mind: the "authorised by law" shortcut

Most Australian government and police surveillance does not rely on consent. It relies on the "required or authorised by or under an Australian law" exception that appears across the Privacy Act, the Telecommunications (Interception and Access) Act, and the Surveillance Devices Act. The Privacy Act spine sets a privacy default. The surveillance, telecommunications, and national security Acts override the default for the agencies they cover. The result is a legal architecture where private actors are constrained and public actors are largely permitted, subject to internal warrants, ministerial authorisations, and after-the-fact oversight by the Ombudsman, IGIS, INSLM, and PJCIS.

**What this means in practice.** Under APP 3, an APP entity can collect personal information without consent if the collection is "required or authorised by or under an Australian law". This single phrase does most of the heavy lifting in Australian government data collection. Worked examples:

- Police can collect telecommunications data (metadata) from your telco without a judicial warrant, on internal authorisation under the TIA Act.
- Your employer can require fingerprint or face-based time-clock attendance where the direction is lawful and reasonable (see Lee v Superior Wood [2019] FWCFB 2946 for the limits).
- Smart meters can collect 30-minute interval consumption data on your connection point under the National Electricity Rules, without an individual opt-out.
- State driver licence photos are loaded into the National Driver Licence Facial Recognition Solution under the Identity Verification Services Act 2023.
- ASIO can use special intelligence powers under the ASIO Act 1979 with ministerial authorisation rather than consent.

**Where to find the specific authorisation:** the relevant statute or regulation, not the Privacy Act itself. The Privacy Act is the door that opens; the authorising Act says who is allowed through. Section 10.3 below lists the most common authorising statutes. Senate Estimates transcripts and Explanatory Memoranda often contain the cleanest descriptions of how an agency reads its own authority.

## Top of mind: the small business exemption

Under section 6D of the Privacy Act, businesses with annual turnover under \$3 million are generally exempt from the Australian Privacy Principles. The majority of Australian businesses fall below this threshold. Practically that means the local café, your independent plumber, most small daycare centres, and most retail sole traders are not bound by the APPs at all.

**Exceptions where the exemption does NOT apply, even below \$3 million:**

- Health service providers (including small clinics, allied health, and pharmacies)
- Credit reporting bodies and credit providers
- Businesses that sell or trade in personal information
- Businesses related to a larger entity above the threshold
- Contracted service providers for Commonwealth government contracts

**What this means if you have a complaint:** if a small business mishandles your information and none of the exceptions apply, the OAIC cannot investigate the APP issues. Your recourse is to complain directly to the business, escalate to a community legal centre, or rely on contract or consumer protection law where available. The Notifiable Data Breach scheme still applies to small businesses for eligible breaches (the NDB scheme is not exempted by s.6D). See section 1.12 for the statutory detail and reform watch.

## See also in this folder

- `citizens-companion-au.md` for the broader rights-and-complaints framework that uses these statutes
- `austlii-guide-au.md` for how to look up the actual statutes and case law on AustLII
- `dispute-processes-au.md` for AFCA, ASIC, OAIC, and the complaint pathway
- `manipulation-and-gaslighting-au.md` for the institutional patterns these laws are meant to constrain
- `workplace-surveillance-au.md` for how workplace surveillance Acts overlay employment law
- `cyber-security-au.md` for the Notifiable Data Breach scheme and security obligations
- `surveillance-cameras-au.md` for state surveillance device legislation
- `identity-au.md` for identity-related statutes (the Identity Verification Services Act, etc.)
- `housing-and-rental-au.md` for tenancy statutes and landlord CCTV
- `political-mechanics-au.md` for how legislation is made and amended

---

## 1. The Privacy Act 1988 (Cth): the spine

### 1.1 Statutory text and current compilation

#### **Privacy Act 1988 (Cth) on the Federal Register of Legislation**
URL: <https://www.legislation.gov.au/Series/C2004A03712>

**What's accessible:** Full text of the current compilation, schedules including Schedule 1 which contains the 13 Australian Privacy Principles, historical compilations, and links to amending Acts.

#### **Privacy Act 1988 on AustLII**
URL: <https://www.austlii.edu.au/cgi-bin/viewdb/au/legis/cth/consol_act/pa1988108/>

**Search tips:** Click any section heading to see cases and articles that cite it via LawCite.

**Limits:** AustLII compilations sometimes lag the Federal Register. Always cross-check against legislation.gov.au for the current text.

### 1.2 The 13 Australian Privacy Principles

#### **OAIC Australian Privacy Principles overview**
URL: <https://www.oaic.gov.au/privacy/australian-privacy-principles>

#### **OAIC APP Guidelines (full chapter set)**
URL: <https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines>

### 1.3 APP 3: collection of solicited personal information

#### **OAIC APP 3 chapter**
URL: <https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-3-app-3-collection-of-solicited-personal-information>

**What's accessible:** OAIC's view on when collection is "reasonably necessary", the rules for collecting sensitive information including biometric and health information, and the consent and "required or authorised by or under an Australian law" exceptions.

### 1.4 APP 5: notification

#### **OAIC APP 5 chapter**
URL: <https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-5-app-5-notification-of-the-collection-of-personal-information>

**What's accessible:** What counts as a "reasonable" notice, when notice must be given, the matters that must be communicated.

### 1.5 APP 7 and the employee records exemption

#### **OAIC APP 7 chapter (direct marketing)**
URL: <https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-7-app-7-direct-marketing>

#### **OAIC employee records exemption explainer**
URL: <https://www.oaic.gov.au/privacy>

**The employee records exemption in detail (Privacy Act s.7B(3)):** An APP entity's handling of an "employee record" (a record of personal information about an employee relating to their employment) is exempt from most of the APPs. The exemption covers:

- Recruitment processes once a person has been engaged
- Termination, discipline, leave, pay
- Health information in the employment context
- Union membership
- Performance and conduct records

**What the exemption does NOT cover:**
- Independent contractors (they are not "employees")
- Job applicants who are not hired
- Former employees, for most purposes after the employment relationship ends
- The Notifiable Data Breach (NDB) scheme - employee data breaches must still be notified under Part IIIC

The 2022 Privacy Act Review recommended narrowing or removing the exemption. The 2024 reforms did not implement this; track the foreshadowed second tranche.

### 1.6 APP 11: security and retention plus the Notifiable Data Breaches scheme

#### **OAIC APP 11 chapter**
URL: <https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-11-app-11-security-of-personal-information>

#### **OAIC Notifiable Data Breaches scheme**
URL: <https://www.oaic.gov.au/privacy/notifiable-data-breaches>

**The NDB scheme in detail (Part IIIC):** Operational since 22 February 2018. Requires APP entities to notify the OAIC and affected individuals of an "eligible data breach" - unauthorised access, disclosure, or loss likely to result in serious harm to one or more individuals. Notification must be made as soon as practicable; OAIC guidance suggests within 30 days where feasible.

#### **OAIC NDB statistical reports**
URL: <https://www.oaic.gov.au/privacy/notifiable-data-breaches/notifiable-data-breaches-publications>

**What's accessible:** Six-monthly reports on the number and type of breaches, which sectors are affected, breach causes (malicious, human error, system fault), and whether data was encrypted. The NDB reports are the best public source of data breach trend information in Australia.

### 1.7 The 2024 reforms

#### **Privacy and Other Legislation Amendment Act 2024**
URL: <https://www.legislation.gov.au/C2024A00121>

**What's accessible:** Full text of the amending Act. Introduces the statutory tort of serious invasion of privacy, doxxing offences, a Children's Online Privacy Code, and enhanced enforcement.

#### **Privacy and Other Legislation Amendment Bill 2024 explanatory memorandum**
URL: <https://www.aph.gov.au/Parliamentary_Business/Bills_Legislation/Bills_Search_Results/Result?bId=r7249>

#### **Attorney-General's Privacy Act Review Report**
URL: <https://www.ag.gov.au/rights-and-protections/publications/privacy-act-review-report>

### 1.8 Statutory tort of serious invasion of privacy

The 2024 Act inserted a new statutory cause of action for serious invasions of privacy. The cause of action covers intrusion upon seclusion and misuse of private information, requires the invasion to be intentional or reckless and serious, and is subject to public interest defences.

### 1.9 APP entities vs state authorities - the jurisdictional split

The Privacy Act 1988 does not bind state and territory government agencies in the same way it binds private sector organisations. This is one of the most consequential misunderstandings in Australian privacy law.

**The APPs bind:**
- Most private sector organisations with annual turnover above the small business threshold
- All health service providers regardless of size
- Credit reporting bodies and credit providers
- Some Commonwealth contracted service providers
- Federal government agencies

**State and territory government agencies are generally not bound by the APPs.** They are bound by state privacy laws (listed in section 2) where those exist. In WA and SA the position is weaker still (no general statutory regime / administrative instruction only).

**Cross-jurisdiction examples:**

| Complaint about | Goes to | Under |
|---|---|---|
| Victoria Police's handling of personal information | OVIC | Privacy and Data Protection Act 2014 (Vic) |
| NSW Health's handling of patient records | NSW IPC | HRIP Act 2002 |
| A private security contractor working at a federal site | OAIC | Privacy Act 1988 (Cth) (if turnover above threshold or contracted to Commonwealth) |
| A WA state agency's handling of your information | No statutory regulator | Use FOI Act 1992 (WA) for access; complain to WA Ombudsman for maladministration |

**Limited federal reach into state agencies:** State agencies are caught by the federal Privacy Act in narrow cases, including when they handle Tax File Number (TFN) information, when they hold personal information for a Commonwealth purpose, and where specific intergovernmental arrangements apply.

### 1.10 Credit reporting (Part IIIA)

Part IIIA of the Privacy Act creates a separate regulatory regime for credit reporting bodies (Equifax, illion, Experian) and credit providers. Governs what credit information can be collected, how long it can be retained, and who can access it. The Privacy (Credit Reporting) Code 2025 (commenced 25 March 2025) tightens hardship reporting and dispute handling.

#### **OAIC credit reporting overview**
URL: <https://www.oaic.gov.au/privacy/credit-reporting>

#### **Privacy (Credit Reporting) Code 2025**
URL: <https://www.oaic.gov.au/privacy/privacy-registers/privacy-codes/privacy-credit-reporting-code-2014-version-2.2>

**Why this matters for surveillance research:** Credit reporting is a significant identity-data rail often overlooked. Three private companies hold detailed financial behavioural data on most adult Australians, with statutory access rules separate from the general APPs.

### 1.11 Public Interest Determinations (PIDs)

Under sections 80 to 80E of the Privacy Act, the OAIC can make a Public Interest Determination that an act or practice does not breach the APPs (or is treated as authorised) if the public interest in doing so substantially outweighs the public interest in adhering to the APPs. PIDs are time-limited (usually 12 months to 3 years).

#### **OAIC Public Interest Determinations Register**
URL: <https://www.oaic.gov.au/privacy/privacy-registers/public-interest-determinations-register>

**Why this matters:** PIDs are a lawful authorisation that satisfies the "authorised by law" exception in APP 3 and APP 6. The register is small (historically used for emergency management, research, and some law enforcement data matching). It is rarely cited in privacy analysis but legally significant.

### 1.12 Small business exemption

Under section 6D of the Privacy Act, businesses with annual turnover under \$3 million are generally exempt from the APPs. The 2022 Privacy Act Review recommended this exemption be removed; the 2024 reforms did not implement that recommendation.

**Exceptions (where the exemption does NOT apply, even below the threshold):**
- Health service providers
- Credit reporting bodies and credit providers
- Businesses that sell or trade in personal information
- Businesses related to a larger entity above the threshold
- Contracted service providers for Commonwealth government contracts

#### **OAIC small business and not-for-profit guidance**
URL: <https://www.oaic.gov.au/privacy>

---

## 2. State and territory privacy laws

### 2.1 Victoria

#### **Privacy and Data Protection Act 2014 (Vic)**
URL: <https://www.legislation.vic.gov.au/in-force/acts/privacy-and-data-protection-act-2014>

#### **Office of the Victorian Information Commissioner (OVIC)**
URL: <https://ovic.vic.gov.au/>

#### **Health Records Act 2001 (Vic)**
URL: <https://www.legislation.vic.gov.au/in-force/acts/health-records-act-2001>

### 2.2 New South Wales

#### **Privacy and Personal Information Protection Act 1998 (NSW)**
URL: <https://legislation.nsw.gov.au/view/whole/html/inforce/current/act-1998-133>

#### **Health Records and Information Privacy Act 2002 (NSW)**
URL: <https://legislation.nsw.gov.au/view/whole/html/inforce/current/act-2002-071>

#### **Information and Privacy Commission NSW**
URL: <https://www.ipc.nsw.gov.au/privacy>

### 2.3 Queensland

#### **Information Privacy Act 2009 (Qld)**
URL: <https://www.legislation.qld.gov.au/view/html/inforce/current/act-2009-014>

### 2.4 Western Australia

#### **No general state privacy Act in WA**
WA is the only state without a general statutory privacy regime.

URL: <https://www.wa.gov.au/government/document-collections/privacy>

**Limits:** Documented gap. WA citizens dealing with state agencies do not have an APP-equivalent right.

### 2.5 South Australia

#### **South Australian Information Privacy Principles Instruction**
SA uses an administrative instruction (Cabinet directive) rather than a statute to bind the public sector.

URL: <https://www.dpc.sa.gov.au/responsibilities/privacy-freedom-of-information-and-records-management/privacy>

**Limits:** Not statute. There is no enforceable individual right of action.

### 2.6 Tasmania

#### **Personal Information Protection Act 2004 (Tas)**
URL: <https://www.legislation.tas.gov.au/view/whole/html/inforce/current/act-2004-046>

### 2.7 Australian Capital Territory

#### **Information Privacy Act 2014 (ACT)**
URL: <https://www.legislation.act.gov.au/a/2014-24/>

### 2.8 Northern Territory

#### **Information Act 2002 (NT)**
URL: <https://legislation.nt.gov.au/Legislation/INFORMATION-ACT-2002>

---

## 3. Surveillance devices laws

### 3.1 Federal

#### **Surveillance Devices Act 2004 (Cth)**
URL: <https://www.legislation.gov.au/Series/C2004A01356>

#### **Commonwealth Ombudsman SDA oversight reports**
URL: <https://www.ombudsman.gov.au/publications-and-reports/reports>

### 3.2 State surveillance Acts

#### **Surveillance Devices Act 1999 (Vic)**
URL: <https://www.legislation.vic.gov.au/in-force/acts/surveillance-devices-act-1999>

#### **Surveillance Devices Act 2007 (NSW)**
URL: <https://legislation.nsw.gov.au/view/whole/html/inforce/current/act-2007-064>

#### **Workplace Surveillance Act 2005 (NSW)**
URL: <https://legislation.nsw.gov.au/view/whole/html/inforce/current/act-2005-047>

#### **Surveillance Devices Act 1998 (WA)**
URL: <https://www.legislation.wa.gov.au/legislation/statutes.nsf/main_mrtitle_946_homepage.html>

#### **Surveillance Devices Act 2016 (SA)**
URL: <https://www.legislation.sa.gov.au/lz?path=%2FC%2FA%2FSURVEILLANCE%20DEVICES%20ACT%202016>

#### **Surveillance Devices Act 2007 (NT)**
URL: <https://legislation.nt.gov.au/Legislation/SURVEILLANCE-DEVICES-ACT-2007>

#### **Listening Devices Act 1991 (Tas)**
URL: <https://www.legislation.tas.gov.au/view/whole/html/inforce/current/act-1991-040>

#### **Listening Devices Act 1992 (ACT)**
URL: <https://www.legislation.act.gov.au/a/1992-66/>

#### **Workplace Privacy Act 2011 (ACT)**
URL: <https://www.legislation.act.gov.au/a/2011-4/>

#### **Queensland: Invasion of Privacy Act 1971**
URL: <https://www.legislation.qld.gov.au/view/whole/html/inforce/current/act-1971-050>

**Limits:** Queensland uniquely never enacted a modern Surveillance Devices Act. Visual and tracking surveillance gaps are widely commented on.

#### **Police Powers and Responsibilities Act 2000 (Qld)**
URL: <https://www.legislation.qld.gov.au/view/whole/html/inforce/current/act-2000-005>

### 3.3 The private versus public surveillance patchwork

The state Acts above mostly regulate private use of devices while creating exceptions for police acting under warrant. The result is asymmetric: a neighbour pointing a camera at your yard is more clearly regulated than a state agency installing the same camera with a justification.

---

## 4. Telecommunications interception and metadata

### 4.1 The TIA Act

#### **Telecommunications (Interception and Access) Act 1979 (Cth)**
URL: <https://www.legislation.gov.au/Series/C2004A02124>

**What's accessible:** Full text. Chapter 2 (interception of content under warrant), Chapter 3 (access to stored communications under warrant), Chapter 4 (access to telecommunications data, i.e. metadata, on internal authorisation without judicial warrant), Chapter 5 (cooperation by carriers), oversight, and reporting.

#### **Attorney-General's Department telecommunications interception page**
URL: <https://www.ag.gov.au/national-security>

### 4.2 Mandatory metadata retention

#### **Mandatory data retention regime overview**
URL: <https://www.ag.gov.au/national-security/data-retention-obligations>

#### **PJCIS review of the mandatory data retention regime**
URL: <https://www.aph.gov.au/Parliamentary_Business/Committees/Joint/Intelligence_and_Security/Dataretentionregime>

### 4.3 Warrants vs notices: the authorised disclosure regime

#### **Annual TIA Act reports**
URL: <https://www.ag.gov.au/national-security>

**What's accessible:** Aggregate counts of interception warrants, stored communications warrants, telecommunications data authorisations broken down by agency, journalist information warrants, and convictions resulting from intercepted material.

### 4.4 Industry assistance

#### **Telecommunications Act 1997 (Cth)**
URL: <https://www.legislation.gov.au/Series/C2004A05145>

### 4.5 The 2018 encryption regime (TOLA / "AABill")

#### **Telecommunications and Other Legislation Amendment (Assistance and Access) Act 2018**
URL: <https://www.legislation.gov.au/C2018A00148>

**The three instrument types under TOLA:**

| Instrument | Voluntariness | Legal threshold | Can compel new capability? |
|---|---|---|---|
| Technical Assistance Request (TAR) | Voluntary | None (request only) | No |
| Technical Assistance Notice (TAN) | Compulsory | Reasonable and proportionate; provider already has the capability | No |
| Technical Capability Notice (TCN) | Compulsory | Reasonable and proportionate; subject to industry consultation and Parliamentary disallowance | Yes |

**Notes on each:**
- **TAR:** the lowest-friction instrument. The provider can decline. Information sharing under a TAR is protected by immunities under the Telecommunications Act.
- **TAN:** the workhorse. A senior official can compel a provider to use an existing capability, for example to decrypt data for which they already hold the keys, or to hand over data they already log.
- **TCN:** the most controversial. Can require a provider to build a new capability into a system, subject to a carve-out that prevents requiring a "systemic weakness" (the scope of that carve-out is contested). TCNs apply industry-wide where directed and are subject to Parliamentary disallowance.

**Public statements and INSLM reviews indicate no TCN had been issued as of mid-2026.** The PJCIS and INSLM have recommended TCNs be used only as a last resort.

#### **INSLM review of TOLA**
URL: <https://www.inslm.gov.au/reviews/trust-but-verify-review-encryption-laws>

**Verify live:** INSLM renumbers review pages when new reviews are published; if this URL breaks, search inslm.gov.au for "Trust but Verify".

### 4.6 Ombudsman compliance reporting on the TIA Act

#### **Commonwealth Ombudsman TIA Act inspection reports**
URL: <https://www.ombudsman.gov.au/publications-and-reports/reports>

### 4.7 Journalist Information Warrants

The TIA Act contains a separate regime for warrants to access a journalist's telecommunications data, inserted by the Data Retention Act 2015 amendments. The regime is higher-threshold than ordinary metadata access:

- Agencies cannot rely on internal authorisation alone
- The Attorney-General must be satisfied that access is necessary for a defined purpose (preventing imminent death or serious harm, or where there are reasonable grounds to suspect a journalist is engaged in conduct that is a serious offence)
- A Public Interest Advocate may make submissions on the application
- The number of journalist information warrants issued each year is reported separately in the TIA Act annual reports

This regime was added specifically to protect journalist sources after concerns that the standard metadata regime could be used to identify whistleblowers.

---

## 5. Critical infrastructure

### 5.1 SOCI Act

#### **Security of Critical Infrastructure Act 2018 (Cth)**
URL: <https://www.legislation.gov.au/Series/C2018A00029>

**What's accessible:** Full consolidated Act, asset definitions, registration and reporting obligations, cyber incident reporting, ministerial direction powers, and the Government assistance regime.

#### **Cyber and Infrastructure Security Centre (CISC)**
URL: <https://www.cisc.gov.au/>

### 5.2 Ministerial direction powers

The SOCI Act contains ministerial intervention powers including the power to direct a responsible entity to take action to mitigate a serious cyber security incident and the "step-in" Government assistance powers that can let the Australian Signals Directorate act on an entity's systems.

#### **PJCIS reviews of SOCI**
URL: <https://www.aph.gov.au/Parliamentary_Business/Committees/Joint/Intelligence_and_Security>

### 5.3 Cyber Security Act 2024

#### **Cyber Security Act 2024 (Cth)**
URL: <https://www.legislation.gov.au/C2024A00130>

**What's accessible:** Full text. Includes the National Cyber Security Coordinator, mandatory ransomware payment reporting for larger entities, the cyber incident review board, and "limited use" obligations on government recipients of voluntary incident information.

### 5.4 SOCI confidentiality

The SOCI Act contains statutory confidentiality protections for information given to Government under the Act, including incident notifications, risk management program details, and information given during a Government assistance intervention.

---

## 6. Identity matching and biometrics

### 6.1 Digital ID

#### **Digital ID Act 2024 (Cth)**
URL: <https://www.legislation.gov.au/C2024A00025>

#### **Digital ID System home page**
URL: <https://www.digitalidsystem.gov.au/>

### 6.2 Identity-matching services history

#### **Identity-matching Services Bill 2019**
URL: <https://www.aph.gov.au/Parliamentary_Business/Bills_Legislation/Bills_Search_Results/Result?bId=r6387>

**Limits:** The Bill is lapsed; replaced by the Identity Verification Services Act 2023.

### 6.3 Passports and biometrics

#### **Australian Passports Act 2005 (Cth)**
URL: <https://www.legislation.gov.au/Series/C2004A01382>

#### **Migration Act 1958 (Cth)**
URL: <https://www.legislation.gov.au/Series/C1958A00062>

---

## 7. Online safety and content moderation

### 7.1 Online Safety Act

#### **Online Safety Act 2021 (Cth)**
URL: <https://www.legislation.gov.au/Series/C2021A00076>

#### **eSafety Commissioner home page**
URL: <https://www.esafety.gov.au/>

### 7.2 Basic Online Safety Expectations

#### **Online Safety (Basic Online Safety Expectations) Determination 2022**
URL: <https://www.legislation.gov.au/F2022L00062>

### 7.3 Misinformation and disinformation

#### **Communications Legislation Amendment (Combatting Misinformation and Disinformation) Bill**
The 2023 exposure draft and 2024 introduced bill was withdrawn in late 2024 after sustained Senate opposition.

URL: <https://www.infrastructure.gov.au/have-your-say/combatting-misinformation-and-disinformation-bill>

**Limits:** No current statute. Treat anything described as "the misinformation bill" carefully because there is no operative law.

### 7.4 Age assurance

#### **Online safety amendments and age assurance trial**
URL: <https://www.esafety.gov.au/industry/age-assurance>

#### **Online Safety Amendment (Social Media Minimum Age) Act 2024**
URL: <https://www.legislation.gov.au/C2024A00128>

---

## 8. Oversight, review, and ombudsmen

### 8.1 OAIC

#### **Office of the Australian Information Commissioner**
URL: <https://www.oaic.gov.au/>

### 8.2 INSLM

#### **Independent National Security Legislation Monitor**
URL: <https://www.inslm.gov.au/>

### 8.3 Commonwealth Ombudsman

#### **Commonwealth Ombudsman**
URL: <https://www.ombudsman.gov.au/>

### 8.4 IGIS

#### **Inspector-General of Intelligence and Security**
URL: <https://www.igis.gov.au/>

**What's accessible:** Annual reports, inquiry reports, and complaint pathway. Oversees ASIO, ASIS, ASD, AGO, DIO, and ONI.

### 8.5 PJCIS and PJC LE

#### **Parliamentary Joint Committee on Intelligence and Security**
URL: <https://www.aph.gov.au/Parliamentary_Business/Committees/Joint/Intelligence_and_Security>

#### **Parliamentary Joint Committee on Law Enforcement**
URL: <https://www.aph.gov.au/Parliamentary_Business/Committees/Joint/Law_Enforcement>

### 8.6 State integrity and oversight bodies

#### **NSW Inspector of the Law Enforcement Conduct Commission**
URL: <https://www.oilecc.nsw.gov.au/>

#### **Victorian IBAC**
URL: <https://www.ibac.vic.gov.au/>

#### **Queensland Crime and Corruption Commission**
URL: <https://www.ccc.qld.gov.au/>

#### **Western Australia Corruption and Crime Commission**
URL: <https://www.ccc.wa.gov.au/>

#### **South Australia Independent Commission Against Corruption**
URL: <https://www.icac.sa.gov.au/>

---

## 9. Cross-border data and the Five Eyes

### 9.1 CLOUD Act

#### **US CLOUD Act overview (US Department of Justice)**
URL: <https://www.justice.gov/criminal/criminal-oia/cloud-act-resources>

#### **Australia-US CLOUD Act bilateral agreement**
URL: <https://www.ag.gov.au/national-security>

#### **Telecommunications Legislation Amendment (International Production Orders) Act 2021**
URL: <https://www.legislation.gov.au/C2021A00114>

### 9.2 Mutual Legal Assistance

#### **Mutual Assistance in Criminal Matters Act 1987 (Cth)**
URL: <https://www.legislation.gov.au/Series/C2004A03483>

### 9.3 Five Eyes

#### **Office of National Intelligence**
URL: <https://www.oni.gov.au/>

#### **UKUSA Agreement archive (US National Security Agency declassified release)**
URL: <https://www.nsa.gov/Helpful-Links/NSA-FOIA/Declassification-Transparency-Initiatives/Historical-Releases/UKUSA/>

---

## 10. The "authorised by law" landscape

### 10.1 What counts as an Australian law

The OAIC reads "Australian law" to mean Commonwealth, state, or territory statute or regulation, and certain court or tribunal orders. Soft instruments (policy, guidelines, ministerial statements) do not count.

### 10.2 What counts as "authorised"

The OAIC has consistently read "authorised" to require that the law clearly authorise the specific handling, not merely permit it as one option. This is contested in practice.

### 10.3 Where to look for specific authorisations

- Telecommunications (Interception and Access) Act 1979 (Cth): <https://www.legislation.gov.au/Series/C2004A02124>
- Surveillance Devices Act 2004 (Cth) and state equivalents
- Crimes Act 1914 (Cth) Part IAA on search and seizure: <https://www.legislation.gov.au/Series/C1914A00012>
- Surveillance Legislation Amendment (Identify and Disrupt) Act 2021: <https://www.legislation.gov.au/C2021A00098>
- Australian Security Intelligence Organisation Act 1979 (Cth): <https://www.legislation.gov.au/Series/C2004A02123>
- Intelligence Services Act 2001 (Cth): <https://www.legislation.gov.au/Series/C2004A00928>
- Australian Border Force Act 2015 (Cth): <https://www.legislation.gov.au/Series/C2015A00040>
- Migration Act 1958 (Cth): <https://www.legislation.gov.au/Series/C1958A00062>
- Australian Passports Act 2005 (Cth): <https://www.legislation.gov.au/Series/C2004A01382>
- Public Interest Determinations under sections 80 to 80E of the Privacy Act 1988 (see section 1.11)

### 10.4 What "authorised by law" does not authorise

Even where collection or use is authorised, APP 1 (open and transparent management), APP 11 (security), APP 12 (access), and APP 13 (correction) still apply unless they are themselves displaced.

---

## 11. Key cases and determinations

### 11.1 OAIC determinations

#### **Commissioner Initiated Investigation into Clearview AI, Inc. (2021)**
URL: <https://www.oaic.gov.au/privacy/privacy-decisions/commissioner-initiated-investigation-reports/commissioner-initiated-investigation-into-clearview-ai,-inc-(privacy)-au-icr-54-2021>

#### **Commissioner Initiated Investigation into 7-Eleven Stores Pty Ltd (2021)**
URL: <https://www.oaic.gov.au/privacy/privacy-decisions/commissioner-initiated-investigation-reports/commissioner-initiated-investigation-into-7-eleven-stores-pty-ltd>

#### **OAIC determination on Bunnings Group Limited (2024)**
URL: <https://www.oaic.gov.au/privacy/privacy-decisions/commissioner-initiated-investigation-reports>

#### **OAIC determination on Kmart Australia Limited (2025)**
URL: <https://www.oaic.gov.au/privacy/privacy-decisions/commissioner-initiated-investigation-reports>

### 11.2 Workplace biometrics

#### **Lee v Superior Wood Pty Ltd [2019] FWCFB 2946**
URL: <https://www.fwc.gov.au/documents/decisionssigned/html/2019fwcfb2946.htm>

### 11.3 High Court authorities

#### **Australian Broadcasting Corporation v Lenah Game Meats Pty Ltd [2001] HCA 63**
URL: <https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2001/63.html>

#### **Smethurst v Commissioner of Police [2020] HCA 14**
URL: <https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2020/14.html>

---

## 12. Methodology: how to read an Act to find your rights

### 12.1 Start at the Federal Register or the state portal

For Commonwealth Acts, always open the current compilation on <https://www.legislation.gov.au>.

**Search tip for legislation.gov.au:** The site search is unreliable. Direct URL construction works better. The pattern is:

- Acts: `https://www.legislation.gov.au/Series/C2004A03712` (Privacy Act 1988)
- Specific amending Acts: `https://www.legislation.gov.au/C2024A00121` (Privacy and Other Legislation Amendment Act 2024)
- Legislative instruments: `https://www.legislation.gov.au/F2024L01430` (Digital ID Rules 2024)

Find the series ID by searching Google for "[Act name] site:legislation.gov.au" and looking for the `/Series/C...` pattern. The "C" prefix indicates Commonwealth; state legislation uses different prefixes on the state portals.

For state Acts:
- Vic: <https://www.legislation.vic.gov.au/>
- NSW: <https://legislation.nsw.gov.au/>
- Qld: <https://www.legislation.qld.gov.au/>
- WA: <https://www.legislation.wa.gov.au/>
- SA: <https://www.legislation.sa.gov.au/>
- Tas: <https://www.legislation.tas.gov.au/>
- ACT: <https://www.legislation.act.gov.au/>
- NT: <https://legislation.nt.gov.au/>

### 12.2 Read the definitions section first

The definition of "personal information", "telecommunications data", "private conversation", or "critical infrastructure asset" controls the entire reach of the Act.

### 12.3 Find the operative provisions

Operative provisions usually appear in the middle of the Act. They are the "must", "must not", and "may" rules that create obligations and powers.

### 12.4 Read the exceptions

Exceptions live immediately after the rule they qualify, or in a separate division near the end of the Part.

### 12.5 Check the explanatory memorandum

Find the bill on the Parliament of Australia website at <https://www.aph.gov.au/Parliamentary_Business/Bills_Legislation>.

### 12.6 Check the second reading speech

The minister's second reading speech is admissible in interpretation.

### 12.7 Check committee reports

Bills routed through PJCIS or Senate committees typically have published reports.

### 12.8 Check the regulator's guidance

For privacy, the OAIC APP Guidelines. For online safety, eSafety guidance. For critical infrastructure, CISC guidance.

### 12.9 Check the cases on AustLII

Use AustLII <https://www.austlii.edu.au/> and LawCite to find cases that have considered the provision you are reading.

### 12.10 Cross-check with the oversight body's reports

For surveillance and intelligence Acts, read the most recent Commonwealth Ombudsman inspection report, IGIS annual report, INSLM review, or PJCIS report.

---

## 13. State and territory FOI / GIPA / RTI regimes

Separate from privacy law, these Acts give individuals a right to access documents held by government agencies, including camera footage, metadata logs, identity verification records, and policy documents. Each jurisdiction has its own statute, regulator, and application process.

| Jurisdiction | Act | Regulator | URL |
|---|---|---|---|
| Commonwealth | Freedom of Information Act 1982 | OAIC | <https://www.oaic.gov.au/freedom-of-information> |
| NSW | Government Information (Public Access) Act 2009 (GIPA) | IPC NSW | <https://www.ipc.nsw.gov.au/> |
| Vic | Freedom of Information Act 1982 (Vic) | OVIC | <https://ovic.vic.gov.au/freedom-of-information/> |
| Qld | Right to Information Act 2009 | OIC Qld | <https://www.oic.qld.gov.au/> |
| WA | Freedom of Information Act 1992 | WA Information Commissioner | <https://www.foi.wa.gov.au/> |
| SA | Freedom of Information Act 1991 | SA Ombudsman | <https://archives.sa.gov.au/freedom-of-information> |
| Tas | Right to Information Act 2009 | Tasmanian Ombudsman | <https://www.ombudsman.tas.gov.au/right-to-information> |
| ACT | Freedom of Information Act 2016 | ACT Ombudsman | <https://www.act.gov.au/> |
| NT | Information Act 2002 (combines FOI and privacy) | NT Information Commissioner | <https://infocomm.nt.gov.au/> |

**Search tips for surveillance-relevant FOI requests:**
- Be specific: include the date range, location, identifier (NMI, vehicle plate, address), and the type of record sought (camera footage, metadata access logs, identity verification records, policy documents).
- Most states charge a small application fee (typically \$30 to \$50) and have a statutory response timeframe (20 to 30 working days).
- Internal review is usually the first step if refused; external review goes to the relevant Commissioner or Ombudsman.

#### **Right to Know (Australian FOI public archive)**
URL: <https://www.righttoknow.org.au/>

**What's accessible:** Public archive of FOI requests and responses across federal, state, and territory agencies. Search by agency, keyword, or requester. Useful for finding what others have already asked about surveillance, CCTV, ANPR, biometrics, and metadata access.

---

## 14. Cross-walk: legal framework to the other documents in this folder

Each surveillance domain in this research series is governed by an intersecting set of statutes. This table maps the primary law to each domain.

| Document | Primary statutes | Key authorisations / exemptions | Oversight body |
|---|---|---|---|
| `data-centres-au.md` | SOCI Act 2018, Cyber Security Act 2024, Privacy Act (APP 11 security), Telecommunications Act 1997 | SOCI ministerial direction powers; SOCI confidentiality; "authorised by law" for emergency cyber response | CISC, OAIC, PJCIS |
| `surveillance-cameras-au.md` | State Surveillance Devices Acts, Privacy Act (APP 3, APP 5), Workplace Surveillance Act 2005 (NSW), Workplace Privacy Act 2011 (ACT) | Police warrant exceptions; "reasonable notice" under APP 5; Public Interest Determinations | State Ombudsmen, OAIC, OVIC, IPC NSW |
| `identity-au.md` | Digital ID Act 2024, Identity Verification Services Act 2023, Privacy Act, Australian Passports Act 2005, Migration Act 1958 | "Authorised by law" for biometric collection; Digital ID Act privacy safeguards; APP 3 sensitive information rules | ACCC (as Digital ID Regulator), OAIC, IGIS for ASIO/ASIS use |
| `energy-grid-telemetry-au.md` | National Electricity Rules (Chapter 7), Privacy Act (APP 6 disclosure, APP 12 access), Consumer Data Right rules | "Metering purposes" exception under NER; CDR consent flow; "authorised by law" via TIA Act and state police powers | AER, AEMC, OAIC (CDR privacy), state energy regulators |
| `workplace-surveillance-au.md` | Workplace Surveillance Act 2005 (NSW), Workplace Privacy Act 2011 (ACT), Surveillance Devices Acts (other states), Fair Work Act 2009, Privacy Act (employee records exemption in s.7B(3)) | Employee records exemption removes most workplace handling from APP scope; state notice requirements (NSW, ACT) | Fair Work Commission, OAIC for non-exempt data, state WHS regulators for psychosocial hazards |
| `netzero-surveillance-au.md` | NGER Act 2007, Carbon Credits (Carbon Farming Initiative) Act 2011, Treasury Laws Amendment for AASB S2 disclosures, Privacy Act | "Authorised by law" for emissions reporting; s.24 NGER protected information; APP 3 sensitive information for Scope 3 personal data | Clean Energy Regulator, ASIC, APRA, OAIC |
| `surveillance-cameras-au.md` (casino FRT specifically) | State casino licence conditions; Privacy Act APP 3 "authorised by law" exception | Casino licence conditions act as the "authorised by law" hook for mandatory facial recognition | State gambling regulators (NICC, VGCCC, OLGR, WA Gaming) |

**How to read this table:** The same Privacy Act, the same APPs, and the same "authorised by law" exception appear across every domain. What changes is which specific Act creates the authorisation, which regulator enforces compliance, and which oversight body reviews after the fact. The legal architecture is uniform in shape but jurisdictionally fragmented.

---

## Where to read the primary sources

| Source | Where | What it provides |
|---|---|---|
| Federal Register of Legislation | legislation.gov.au | Current consolidated text of every federal Act |
| AustLII | austlii.edu.au | Cases, legislation, law reform reports across jurisdictions |
| Office of the Australian Information Commissioner | oaic.gov.au | Privacy and FOI regulator, guidance and determinations |
| Attorney-General's Department | ag.gov.au | Integrity framework, national security legislation |
| Office of Parliamentary Counsel | opc.gov.au | Drafting standards for federal legislation |
| Independent National Security Legislation Monitor | inslm.gov.au | Statutory monitor of counter-terrorism law |
| Inspector-General of Intelligence and Security | igis.gov.au | Oversight of intelligence agencies |
| Commonwealth Ombudsman | ombudsman.gov.au | Federal complaints, immigration detention |
| Parliament of Australia | aph.gov.au | Hansard, committee reports, Bills, Questions on Notice |
| NSW Legislation | legislation.nsw.gov.au | NSW Acts and instruments |
| VIC Legislation | legislation.vic.gov.au | Victorian Acts |
| QLD Legislation | legislation.qld.gov.au | Queensland Acts |
| Australian Law Reform Commission | alrc.gov.au | Law reform reports and recommendations |

## Known gaps and workarounds

| Gap | Effect | Workaround |
| --- | --- | --- |
| No general privacy Act in WA | WA state agencies are not bound by an APP-equivalent regime | Use the WA Freedom of Information Act 1992 for access; complain to WA Ombudsman for maladministration |
| SA privacy regime is administrative, not statutory | No enforceable individual right of action against SA agencies for IPP breach | Use FOI Act 1991 (SA); complain to SA Ombudsman or ICAC where relevant |
| Queensland has no modern Surveillance Devices Act | Visual and tracking surveillance by private parties is not comprehensively prohibited | Read the 1971 Invasion of Privacy Act and the Criminal Code; QPRA for police use |
| Employee records exemption in the federal Privacy Act | Most employer handling of employee personal information sits outside the APPs | Rely on state workplace surveillance Acts (NSW, ACT), the Fair Work Act, and common law contract |
| Small business exemption (under \$3m turnover) in the federal Privacy Act | Most Australian businesses are exempt from the APPs | Exceptions apply: health, credit, traders in personal information, related entities, Commonwealth contractors |
| State agencies generally not APP entities | Federal Privacy Act has limited reach into state government conduct | Use the relevant state privacy Act; for WA and SA, use FOI plus the Ombudsman |
| Metadata access without judicial warrant | Senior agency officers authorise their own access to two years of historical metadata | Watch the PJCIS statutory review and annual TIA Act reports |
| "Authorised by law" is read broadly in practice | Surveillance is permitted under many broad statutory authorisations beyond the obvious surveillance Acts | Read the specific authorising Act, not just the Privacy Act exception |
| TOLA encryption notices are confidential | The existence and content of TANs, TCNs, and TARs is not public | Watch INSLM and PJCIS reviews for aggregate analysis |
| No TCN had been issued as of mid-2026 | Publicly reported via INSLM and parliamentary statements | Treat as a snapshot; verify current status before citing |
| State-by-state inconsistency in surveillance device offences | Recording the same conversation can be lawful in one state and unlawful in another | Check the law of the place where each party is located and where the recording is made |
| Identity-matching legal basis is patchwork | No single Identity-matching Services Act | Track the foreshadowed second tranche of privacy reform |
| Public Interest Determinations rarely cited | Register is small but legally significant | Check the OAIC PID register before assuming an act needs consent |

## Editorial notes

This document is a research starting point, not legal advice.

- All Commonwealth Act URLs use the legislation.gov.au series page where possible. Series pages survive renumbering of compilations.
- All state Act URLs point to the state's current consolidated text.
- Section numbers are intentionally avoided where the citation could not be confirmed against the current compilation at the time of writing.
- The OAIC determinations register and the Commonwealth Ombudsman publications page change as new determinations and reports are published. Bookmark the index pages, not specific reports.
- The 2024 Privacy reforms are only the first tranche. A second tranche is foreshadowed and will likely affect the employee records exemption, the small business exemption, the right of erasure, and direct rights of action.
- Anything described in media reporting as "the misinformation bill" is, at the time of writing, lapsed.
- The INSLM Trust but Verify review URL may be reorganised; verify on inslm.gov.au directly if the link breaks.
- Any reliance on a deep PDF URL not visited at the time you read it should be cross-checked.

Last verified: 11 May 2026.
