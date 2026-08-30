# The Identity Layer in Australia - Source Map

A research index of the federal and state systems that decide "who you are" online and in person in Australia. Sibling document to the data centres, surveillance camera, energy grid telemetry, workplace surveillance, legal framework, and net zero maps in this folder.

The identity layer is the master key. Without stable identifiers, the surveillance cameras, energy telemetry, workplace, and climate data flows cannot be reliably linked across datasets. The NMI (energy), driver licence image in NDLFRS (face), Director ID (corporate), Medicare number (health), and myID (federal digital ID) are the joinery. A cross-walk table at the end of this document maps each identifier to the other documents where it surfaces.

Verification note: URLs were checked via search index, not always by direct fetch. Where a deep PDF or sub-page could not be confirmed, the entry points to the parent domain with a search tip. Where a register is statutorily non-public, that is flagged.

## See also in this folder

- `data-centres-au.md` for where identity records are stored and processed
- `surveillance-cameras-au.md` for face-matching infrastructure (NDLFRS, FVS) intersection
- `cyber-security-au.md` for protecting identity credentials and the breach-response framework
- `workplace-surveillance-au.md` for workplace identity verification and biometric attendance
- `cash-and-payment-privacy-au.md` for the financial-identity rails (KYC, BSB linkage)
- `legal-framework-au.md` for the Identity Verification Services Act and Privacy Act overlay
- `citizens-companion-au.md` for APP 12 access requests over your identity records
- `information-hygiene-au.md` for sharing identity data online safely
- `first-guardian-shield-au.md` for the Financial Adviser Register identity check
- `dispute-processes-au.md` for identity-related complaints (Equifax, illion, OAIC pathways)

## 1. Federal Digital ID Architecture

### 1.1 Primary Legislation

#### **Digital ID Act 2024 (Cth) - Federal Register of Legislation**
The statutory basis for the Australian Government Digital ID System (AGDIS) and the accreditation scheme for digital ID providers. Commenced 30 November 2024.

URL: <https://www.legislation.gov.au/C2024A00025/asmade>

**What's accessible:** Full as-made text of the Act, explanatory memorandum, links to compilations, and the supporting Digital ID (Transitional and Consequential Provisions) Act 2024 at <https://www.legislation.gov.au/C2024A00026/latest/text>.

**Search tips:** On legislation.gov.au search for "Digital ID Act 2024" to find current compilations. The Digital ID Rules 2024 at <https://www.legislation.gov.au/F2024L01430/asmade/text> contain the operational detail.

**Limits:** The Act is law but a lot of operational behaviour sits in delegated rules and accreditation conditions which the ACCC, as regulator, can amend.

#### **Identity Verification Services Act 2023 (Cth)**
Separate Commonwealth Act that puts the existing Document Verification Service (DVS) and Face Verification Service (FVS) on a legislative footing. Passed 7 December 2023. Administered by the Attorney-General's Department.

URL: <https://www.legislation.gov.au/C2023A00115/asmade>

**What's accessible:** Full text, explanatory memorandum, and supporting Identity Verification Services Rules 2024.

### 1.2 The System

#### **Digital ID System (AGDIS) - main portal**
The government-facing site for the Australian Government Digital ID System. Run jointly by the Department of Finance and the Digital ID Regulator (ACCC).

URL: <https://www.digitalidsystem.gov.au/>

**What's accessible:** What AGDIS is, how the system works, the accreditation pathway, lists of participating relying parties and identity providers.

#### **Accredited Entities Register**
Public register of all entities accredited under the Digital ID Act 2024. Maintained by the ACCC as Digital ID Regulator.

URL: <https://www.accc.gov.au/public-registers/digital-id-registers/accredited-entities-register>

**What's accessible:** Name of each accredited entity, accreditation type (identity service provider, attribute service provider, identity exchange), and accreditation dates. Searchable interface at <https://accreditation.register.digitalidsystem.gov.au/?context=accc>.

#### **Australian Government Digital ID System Register**
Separate ACCC public register listing the entities approved to participate in AGDIS (which is narrower than accreditation alone).

URL: <https://www.accc.gov.au/public-registers/digital-id-registers/australian-government-digital-id-system-register>

#### **Digital ID regulation - ACCC**
The Digital ID Regulator's main page. Confirms that the ACCC (not OAIC alone) is the Digital ID Regulator.

URL: <https://www.accc.gov.au/by-industry/digital-platforms-and-services/digital-id-regulation>

#### **Relationship authorisation under the Digital ID Act**
The Act introduces the concept of relationship authorisation: an accredited entity can be authorised by an individual to act on their behalf for specified purposes (for example, a tax agent authorised to access ATO records via myID, or a financial planner authorised to retrieve account data). The authority is granular: purpose-limited, time-limited, and revocable.

**Why it matters:** This is the legal hook for consent-driven data sharing between accredited entities. The OAIC's Digital ID privacy assessment (2024) discusses this at policy level; operational detail sits in the Digital ID Rules 2024.

### 1.3 The Government App - myID (formerly myGovID)

#### **myID - official portal**
The Australian Government's primary first-party digital ID app, used for ATO online services for business, myGov sign-in, and a range of other services. Renamed from myGovID to myID in mid-November 2024 to reduce confusion with the myGov account.

URL: <https://www.myid.gov.au/>

**What's accessible:** Setup instructions, identity strength levels (Basic, Standard, Strong), supported services, and the help centre at <https://www.myid.gov.au/help/managing-your-myid>.

**Search tips:** For background on the rename see the ATO media release at <https://www.ato.gov.au/media-centre/mygovid-is-now-called-myid>.

#### **myGov vs myID - the recurring confusion**
myGov and myID are different products. Conflating them is the most common error in identity discussions.

- **myGov** (Services Australia) is a federal services portal that aggregates access to Centrelink, Medicare, the ATO, and other services. It has its own legacy username/password authentication and, since 2024-2025, supports passkey sign-in on mobile devices.
- **myID** (ATO) is an identity provider app that can be used to sign into myGov as one of several authentication options.

A user can sign into myGov using myID, or using legacy myGov credentials, or using a passkey. The portal and the identity provider are distinct. A privacy impact assessment on the myGov passkey feature exists; search the Services Australia site for current detail.

#### **Legacy: AUSkey phase-out**
Before myGovID / myID, the ATO used AUSkey, a software-based digital certificate, to authenticate businesses accessing ATO online services. AUSkey was phased out in 2020. The migration to myGovID was rocky and the ANAO conducted a performance audit on the replacement. AUSkey is no longer active but appears in older AusTender contracts, privacy impact assessments, and corporate IT documentation.

**Search tips:** Search anao.gov.au for "AUSkey" or "myGovID" to find the audit report.

### 1.4 The Trust Exchange (TEx)

#### **Trust Exchange (TEx) - Services Australia proposal**
A separate but related Services Australia-led concept that would let people share verified attributes (e.g. "over 18", "is a registered nurse") via a token in their myGov, rather than handing over the underlying identity documents. Distinct from the AGDIS digital ID itself.

URL: <https://ministers.dss.gov.au/media-releases/15621>

**What's accessible:** The original ministerial announcement and design notes. The Strategist piece at <https://www.aspistrategist.org.au/getting-australias-digital-trust-exchange-right/> gives a critical policy lens.

**Search tips:** Status as of mid-2025: TEx was in proof-of-concept and pilot phase under Services Australia. Search "Trust Exchange Services Australia pilot" for the most recent status.

**Limits:** TEx has been described both as minimal-disclosure attribute exchange and as a potential universal profiling rail depending on which civil society source you read. There is no consolidated public technical specification on a permanent government URL.

### 1.5 Trusted Digital Identity Framework (TDIF) - predecessor

#### **Trusted Digital Identity Framework (TDIF)**
The executive scheme that operated from 2018 to 2024, run by the Digital Transformation Agency. The Digital ID Act 2024 replaced TDIF with a statutory regime; TDIF-accredited entities had to transition to the new framework.

URL: <https://www.dta.gov.au/our-projects/trusted-digital-identity-framework>

**What's accessible:** TDIF technical standards, accreditation decisions, and privacy impact assessments. Many of these inputs informed the delegated rules under the Digital ID Act 2024.

**Why it matters:** Many existing government and private sector identity integrations were built to TDIF. Older AusTender contracts, privacy impact assessments, and OAIC determinations reference it. Understanding TDIF helps interpret the historical record.

**Limits:** The framework itself is no longer the operative scheme. Treat TDIF artefacts as historical context, not current law.

---

## 2. Facial Recognition and Biometric Matching Infrastructure

### 2.1 Federal Face Matching and Document Verification

#### **IDMatch (Identity Verification Services) - main portal**
The Attorney-General's Department portal for the Document Verification Service and Face Verification Service.

URL: <https://www.idmatch.gov.au/>

**What's accessible:** Service descriptions, the difference between FVS and FIS, lists of organisation types that can use the services at <https://www.idmatch.gov.au/about-our-services>, and the DVS availability dashboard at <https://dvsstatus.idmatch.gov.au/>.

#### **Document Verification Service (DVS)**
The most heavily used federal identity service in Australia. Checks a document number (passport, driver licence, birth certificate, visa, Medicare card, citizenship certificate) against the issuing agency's record and returns a verified / not verified / not yet verified response. Does NOT transmit the document image, only the validation answer.

**Participating issuing agencies:** State transport departments (driver licences), DFAT (passports), Medicare, Department of Home Affairs (visas, citizenship), state Births Deaths and Marriages registries.

**Volume:** Aggregate annual volumes are published in the Attorney-General's Department Annual Report. Evidence to the Senate Legal and Constitutional Affairs Committee in 2023 cited over 140 million DVS transactions in 2022.

**Search tips:** AGD policy page at <https://www.ag.gov.au/national-security/identity-security/identity-verification-services>. The IVS Act 2023 allows DVS responses to include latest issuance date to help detect fraud.

**Limits:** The DVS confirms a document number is valid; it does not confirm the person presenting it is the legitimate holder. Photo or biometric matching is a separate step.

#### **Face Verification Service (FVS) - architecture page**
One-to-one matching. Confirms a face matches a specific government record (e.g. passport, citizenship, visa).

URL: <https://architecture.digital.gov.au/design/face-verification-service-fvs>

**What's accessible:** System-level description of FVS hosted in the Australian Government Architecture catalogue.

**Search tips:** The Attorney-General's Department page at <https://www.ag.gov.au/national-security/identity-security/identity-verification-services> is the policy-side companion. FVS reportedly was used over 140 million times in 2022 per evidence to the Senate Legal and Constitutional Affairs Committee in 2023 (note: that volume figure tracks DVS, FVS, and combined service usage in different reports; treat as a high-volume indicator rather than a single confirmed FVS-only figure).

**Limits:** Real-time volume statistics are not on a public dashboard.

#### **Face Identification Service (FIS) - Home Affairs / AGD policy**
One-to-many matching. Takes a face and searches it against multiple government records. Statutorily restricted under the Identity Verification Services Act 2023 to a narrow set of protected-identity use cases (for example, witness protection).

URL: <https://www.homeaffairs.gov.au/criminal-justice/files/face-identification-service-fis-access-policy.pdf>

**What's accessible:** The FIS Access Policy PDF hosted by Home Affairs covers permitted uses. Legislative responsibility was moved from Home Affairs to the Attorney-General's Department in August 2023.

**Search tips:** If this PDF URL ages out, search homeaffairs.gov.au and ag.gov.au for "Face Identification Service FIS access policy".

**Limits:** FIS usage is far narrower than FVS by design. Specific use-case logs are not public.

### 2.2 The Driver Licence Database

#### **National Driver Licence Facial Recognition Solution (NDLFRS)**
The Commonwealth-run database that holds copies of state and territory driver licence photographs so they can be searched via FVS. Administered by the Attorney-General's Department, operated by Fujitsu, hosted in a Canberra data centre, underpinned by Cognitec face matching software.

URL: <https://architecture.digital.gov.au/design/national-driver-licence-facial-recognition-solution-ndlfrs>

**What's accessible:** System-level description in the Australian Government Architecture catalogue. Privacy Impact Assessment response at <https://www.idmatch.gov.au/resources/response-recommendations-national-driver-licence-facial-recognition-solution-privacy-impact-assessment>.

**Search tips:** As of late 2025 the system was preparing to go operational, with Western Australia announced (in press reporting and ministerial statements) as the first state to feed data into a live verification path. **Caveat:** that claim is based on press reporting; verify against the Attorney-General's Department Annual Report or a primary AGD media release before citing in published work.

**Limits:** Per-state image counts, the operational dates by jurisdiction, and the access logs are not public. Fujitsu was awarded a managed-services contract reportedly worth around \$37 million over three years (search AusTender by CN ID for the original notice).

### 2.3 Law Enforcement Biometrics

#### **ACIC Biometric and Forensic Services**
The Australian Criminal Intelligence Commission's biometric infrastructure for law enforcement. Includes the National Automated Fingerprint Identification System (NAFIS) and is distinct from the Home Affairs / AGD face matching stack.

URL: <https://www.acic.gov.au/biometric-and-forensic-services>

**What's accessible:** Overview of NAFIS, NAFIS NextGen upgrade (IDEMIA), reported holdings of around 12.5 million fingerprint sets for over 7 million individuals, and search volume of around 4,000 per day.

#### **ANAO audit of the Biometric Identification Services (BIS) project**
The Biometric Identification Services project was an ACIC initiative aimed at adding face matching to NAFIS. The ANAO performance audit (2020) is the single most candid public account.

URL: <https://www.anao.gov.au/work/performance-audit/the-australian-criminal-intelligence-commission-administration-the-biometric-identification-services>

**Key audit findings (paraphrased; see the report for exact figures):** the project suffered cost overruns, scope reductions, and delays. It did not deliver the originally envisaged capability. The audit is essential reading for understanding why Australia's federated law enforcement face matching has been slower to mature than the equivalent in other Five Eyes jurisdictions.

**Limits:** ACIC face matching capability is not the same as the FVS / FIS at AGD. These are parallel systems with different governing legislation.

#### **Identity-matching Services Bill 2019 - parliamentary history**
The original (now superseded) bill that the PJCIS rejected in 2019 and recommended be entirely redrafted. The replacement is the Identity Verification Services Act 2023.

URL: <https://parlinfo.aph.gov.au/parlInfo/search/display/display.w3p;query=Id:%22legislation/ems/r6031_ems_faf1ba43-d9a2-46d6-b626-e5df9ec6f504%22>

**What's accessible:** Explanatory memorandum, second reading speeches, the PJCIS report at the Parliamentary Joint Committee on Intelligence and Security site at <https://www.aph.gov.au/Parliamentary_Business/Committees/Joint/Intelligence_and_Security>.

### 2.4 State and territory Births, Deaths and Marriages (BDM) registries

State and territory BDM registries are the authoritative source for birth certificates, the most fundamental Australian identity document. Each BDM participates in the DVS (can verify that a birth certificate number is valid and, under the IVS Act 2023, return latest issuance date). State FOI laws apply.

- **NSW BDM:** <https://www.nsw.gov.au/births-deaths-marriages>
- **VIC BDM:** <https://www.bdm.vic.gov.au/>
- **QLD BDM:** <https://www.qld.gov.au/births-deaths-marriages>
- **WA BDM:** <https://www.bdm.dotag.wa.gov.au/>
- **SA BDM:** <https://www.sa.gov.au/bdm>
- **TAS BDM:** <https://www.justice.tas.gov.au/bdm>
- **ACT BDM:** <https://www.accesscanberra.act.gov.au/bdm>
- **NT BDM:** <https://nt.gov.au/bdm>

**Why it matters:** Birth certificate fraud is a known identity crime vector. The DVS can verify that a birth certificate number is valid, but not that the person presenting it is the legitimate holder. State BDM policies on who can request historical records (genealogists, journalists, family members of deceased persons) vary by jurisdiction.

---

## 3. Passport and Travel Biometrics

#### **Australian Passport Office - DFAT**
Issues all Australian passports. Australia has issued biometric (ICAO-compliant) passports since 24 October 2005. The passport chip stores the digital photo and biographic data used by SmartGates.

URL: <https://www.passports.gov.au/>

**What's accessible:** Policy at <https://www.dfat.gov.au/about-us/publications/corporate/passports/passport-policy>, news including the 20-year ePassport anniversary at <https://www.passports.gov.au/news/australia-marks-20-years-biometric-passports>.

**Search tips:** The ANAO audits of ePassport management at <https://www.anao.gov.au/work/performance-audit/management-epassports> are the most candid public assessments of the program.

#### **Passport cancellation and refusal powers (Australian Passports Act 2005)**
Identity is not only about verification; it is also about denial. The Australian Passports Act 2005 lets the Minister or their delegate refuse or cancel an Australian passport on specified grounds, including:

- National security
- Foreign incursion (fighting in foreign conflicts)
- Unpaid child support above a threshold (Child Support (Registration and Collection) Act 1988)
- Outstanding arrest warrants
- Court orders

URL (Act): <https://www.legislation.gov.au/Series/C2004A01382>

**What's accessible:** Annual cancellation and refusal statistics are published in the Australian Passport Office Annual Report.

**Limits:** Individual cancellation decisions are not generally public. Review pathways are via the Administrative Review Tribunal in most categories.

#### **SmartGate - Australian Border Force**
Automated facial-recognition border control at major Australian international airports. Operated by ABF, vendor stack provided historically by Vision-Box, now part of Amadeus.

URL: <https://www.abf.gov.au/smartgates>

**What's accessible:** Eligibility, supported passports, how the two-step (kiosk then gate) process works.

**Limits:** Retention periods for arrival and departure facial images, and onward sharing rules with intelligence partners, are not in the public-facing material.

#### **Department of Home Affairs - biometrics policy**
Policy home for inbound biometrics collected at border crossings, including the 10-print fingerprint collection from certain non-citizens and the facial images captured at primary line and SmartGate.

URL: <https://www.homeaffairs.gov.au/>

**Search tips:** The Migration Act 1958 framework for "personal identifiers" sits in Part 4A. Combine the legislation.gov.au consolidation of the Migration Act with the Home Affairs guidance for the operational picture.

---

## 4. Sector-Specific Identity Rails

### 4.1 Working with Children and Vulnerable People

WWCC is administered state by state, not federally. Names and validity vary.

#### **NSW Working with Children Check - Office of the Children's Guardian**
URL: <https://www.service.nsw.gov.au/transaction/apply-for-a-working-with-children-check>

OCG main page is at <https://ocg.nsw.gov.au/>. Five-year validity. Volunteer checks are free.

#### **Victoria Working with Children Check - Service Victoria**
URL: <https://service.vic.gov.au/services/working-with-children>

Five-year validity. Department of Government Services administers the underlying scheme.

#### **Queensland Blue Card - Blue Card Services**
URL: <https://www.qld.gov.au/law/laws-regulated-industries-and-accountability/queensland-laws-and-regulations/regulated-industries-and-licensing/blue-card>

Three-year validity. Interstate Blue Cards do not transfer in.

#### **Western Australia Working with Children Check**
URL: <https://workingwithchildren.wa.gov.au/>

Three-year validity.

#### **South Australia Working with Children Check - DHS Screening Unit**
URL: <https://screening.sa.gov.au/>

Five-year validity. SA also operates aged care, NDIS, vulnerable person, and disability service checks through the same unit.

#### **Tasmania Registration to Work with Vulnerable People**
URL: <https://www.justice.tas.gov.au/working_with_children>

Three-year validity. Tasmania uses a broader "Working with Vulnerable People" registration, not a WWCC.

#### **ACT Working with Vulnerable People Check - Access Canberra**
URL: <https://www.accesscanberra.act.gov.au/business-and-work/working-with-vulnerable-people-wwvp-registration>

Five-year validity. Covers both children and vulnerable adults.

#### **Northern Territory Ochre Card - SAFE NT**
URL: <https://forms.pfes.nt.gov.au/safent/Default.aspx>

Two-year validity, shortest in the country.

### 4.2 NDIS and Disability

#### **NDIS Worker Screening - NDIS Quality and Safeguards Commission**
A nationally recognised check, applied through whichever state or territory unit you live in. Records are recorded centrally in the NDIS Worker Screening Database.

URL: <https://www.ndiscommission.gov.au/workforce/worker-screening>

**What's accessible:** Worker obligations, employer obligations, links to each state and territory's application portal. A clearance is valid for up to 5 years and nationally portable.

**Limits:** The national NDIS Worker Screening Database itself is not publicly searchable. Employers verify a worker's status by lookup against their NDIS Commission registration.

### 4.3 Aged Care

#### **Aged Care Worker Screening - Department of Health, Disability and Ageing**
The Aged Care Act 2024 commenced 1 November 2025. Interim screening pathway uses a Nationally Coordinated Criminal History Check no older than three years.

URL: <https://www.health.gov.au/topics/aged-care-workforce/screening-requirements>

**Search tips:** A dedicated Aged Care Worker Screening Check, modelled on NDIS, is scheduled to begin no earlier than mid-2026.

### 4.4 Police Checks

#### **ACIC National Police Checking Service - Nationally Coordinated Criminal History Check**
The federal cooperative police check service. ACIC does not deal with individuals directly; applications go through accredited bodies.

URL: <https://www.acic.gov.au/national-police-checking-service>

**What's accessible:** How the service works at <https://www.acic.gov.au/how-service-works>, the list of accredited bodies at <https://www.acic.gov.au/accredited-bodies>.

### 4.5 Business and Director Identity

#### **Australian Business Register / ABN Lookup**
URL: <https://abr.business.gov.au/>

**What's accessible:** Free search by ABN, ACN, or business name. Returns entity name, ABN status, GST and DGR status, and address suburb / state. Advanced search at <https://abr.business.gov.au/Search/Advanced>.

**Limits:** Residential addresses of directors are not on the public ABN lookup. Director ID linking is via the Director ID scheme administered by ABRS at <https://www.abrs.gov.au/>.

#### **Australian Business Registry Services (ABRS) - Director ID**
URL: <https://www.abrs.gov.au/>

**What's accessible:** Apply for a Director ID, link to your myID. The Director ID is a unique identifier for company directors verified using myID. Mandatory since 2022.

**Limits:** Search by Director ID is not publicly available. The number itself is private. Cross-reference via ASIC company search to see which directors are linked to which companies.

### 4.6 Medicare card as an identity document

The Medicare card is not a secure identity document: no photo, no biometric, no chip. But it is widely accepted as a secondary identifier in KYC processes (banks, telcos, ATO), and it participates in the DVS.

- **Format:** 10 digits with an Individual Reference Number (IRN) for each family member.
- **DVS participation:** the number can be verified against Medicare records.
- **Digital Medicare card** in the myGov app includes a QR code and a dynamic display to combat physical-card forgery.
- **Privacy implication:** the Medicare card's weakness as a physical document is a known identity fraud vector; the digital version partially addresses this.

URL: <https://www.servicesaustralia.gov.au/medicare-card>

---

## 5. Financial Sector KYC and Identity Rails

#### **AUSTRAC - customer identification (KYC) guidance**
The financial-sector layer of identity verification. The AML/CTF Act 2006 and AML/CTF Rules require reporting entities to identify customers before providing designated services and to conduct ongoing customer due diligence.

URL: <https://www.austrac.gov.au/business/core-guidance/customer-identification-and-verification>

**What's accessible:** Plain-language guidance, the KYC core obligations at <https://www.austrac.gov.au/business/core-guidance/customer-identification-and-verification/customer-identification-know-your-customer-kyc>, and recent rule amendments at <https://www.austrac.gov.au/about-us/legislation/updates-legislation/amendments-amlctf-rules>.

**Search tips:** The AML/CTF Amendment Act 2024 extended obligations to lawyers, accountants, real estate agents, and dealers in precious metals and stones (tranche 2), with full compliance required by 2026.

#### **OAIC - Privacy guidance for AML/CTF reporting entities**
URL: <https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/organisations/privacy-guidance-for-reporting-entities-under-the-anti-money-laundering-and-counter-terrorism-financing-act>

#### **Consumer Data Right (CDR) - main portal**
URL: <https://www.cdr.gov.au/>

**What's accessible:** Consumer-facing overview, accredited data recipient list, how to become accredited at <https://www.cdr.gov.au/for-providers/become-accredited-data-recipient>.

#### **OAIC CDR pages**
URL: <https://www.oaic.gov.au/consumer-data-right>

#### **Comprehensive Credit Reporting - OAIC**
URL: <https://www.oaic.gov.au/privacy/privacy-legislation/the-privacy-act/credit-reporting>

**What's accessible:** Overview of Part IIIA, the Privacy (Credit Reporting) Code 2025 register entry at <https://www.oaic.gov.au/privacy/privacy-registers/privacy-codes/privacy-credit-reporting-code-2014-version-2.2>, and individual credit reporting rights.

#### **Commercial KYC and identity verification vendors**
URLs:
- FrankieOne: <https://frankieone.com/>
- IDVerse (formerly OCR Labs, now LexisNexis Risk Solutions): <https://risk.lexisnexis.com/global/en/products/idverse>
- GBG (greenID): <https://www.gbgplc.com/>
- Trulioo: <https://www.trulioo.com/>
- Equifax: <https://www.equifax.com.au/>
- Experian: <https://www.experian.com.au/>

**Search tips:** Cross-check vendor accreditation status against the ACCC accredited entities register before accepting marketing claims about "government accredited".

---

## 6. State and Territory Identity Systems

### 6.1 New South Wales

#### **Service NSW - app and digital wallet**
URL: <https://www.service.nsw.gov.au/services/service-nsw-mobile-app>

**What's accessible:** Setup, supported credentials, the NSW Digital Driver Licence page at <https://www.service.nsw.gov.au/nsw-digital-driver-licence>.

### 6.2 Victoria

#### **Service Victoria - Digital Driver Licence**
URL: <https://service.vic.gov.au/find-services/digital-wallet/digital-driver-licence>

**What's accessible:** Digital driver licence in the Service Victoria app, with a parallel pathway via myVicRoads at <https://www.vicroads.vic.gov.au/licences/digital-driver-licence/>.

### 6.3 Queensland

#### **Queensland Digital Licence app**
URL: <https://www.tmr.qld.gov.au/about-us/news-and-media/digital-licence-app-media-assets>

**What's accessible:** App description (Thales-powered mobile driver's licence). Over 1.25 million Queenslanders are using the app per Queensland Government statements (2025). In 2025 the app expanded to include construction licences (QBCC) and professional driving credentials.

### 6.4 Western Australia

#### **ServiceWA - app and Digital ID**
URL: <https://www.wa.gov.au/organisation/servicewa/servicewa-app>

**What's accessible:** ServiceWA app pages including "Get your Digital ID" at <https://www.wa.gov.au/organisation/servicewa/servicewa-app-get-your-digital-id>.

**Search tips:** WA's mobile driver licence is scheduled to go live in 2027 with a trial in early 2027. WA was also named (in press reporting) as the first state to feed images into the NDLFRS for FVS use; these are two different programs.

### 6.5 South Australia

#### **mySA GOV app**
URL: <https://www.sa.gov.au/mysagov/my-sagov-mobile-app>

### 6.6 Tasmania

#### **myServiceTas - portal and app**
URL: <https://www.service.tas.gov.au/myservicetas>

### 6.7 Australian Capital Territory

#### **ACT Digital Account - Access Canberra**
URL: <https://www.accesscanberra.act.gov.au/act-digital-account>

### 6.8 Northern Territory

#### **NT Rego app and MVR portal**
URL: <https://digitalterritory.nt.gov.au/showcase/digital-portals/nt-reg-app-and-mvr>

---

## 7. Privacy and Oversight

### 7.1 Regulators

#### **OAIC - Digital ID role**
URL: <https://www.oaic.gov.au/digital-id>

**What's accessible:** OAIC's specific Digital ID functions (oversight of additional privacy safeguards, complaint handling, notifiable data breach scheme for Digital ID, compliance assessments of accredited providers). The OAIC privacy assessment on law enforcement access at <https://www.oaic.gov.au/privacy/privacy-assessments-and-decisions/privacy-assessments/digital-id-assessment-law-enforcement-access-to-personal-and-biometric-information> is the most useful single document on the boundary between Digital ID and law enforcement use.

**Limits:** OAIC is the privacy regulator. The ACCC (not OAIC) is the Digital ID Regulator.

#### **Australian Competition and Consumer Commission - as Digital ID Regulator**
URL: <https://www.accc.gov.au/by-industry/digital-platforms-and-services/digital-id-regulation>

### 7.2 Parliamentary Scrutiny

#### **Parliamentary Joint Committee on Intelligence and Security (PJCIS)**
URL: <https://www.aph.gov.au/Parliamentary_Business/Committees/Joint/Intelligence_and_Security>

#### **Senate Standing Committees on Legal and Constitutional Affairs**
URL: <https://www.aph.gov.au/Parliamentary_Business/Committees/Senate/Legal_and_Constitutional_Affairs>

#### **Senate Economics Legislation Committee - Digital ID Bill inquiry**
URL: <https://www.aph.gov.au/Parliamentary_Business/Committees/Senate/Economics>

OAIC submission at <https://www.oaic.gov.au/engage-with-us/submissions/digital-id-bill-2023-and-the-digital-id-transitional-and-consequential-provisions-bill-2023-submission-to-senate-economics-legislation-committee>.

### 7.3 Civil Society

#### **Australian Privacy Foundation**
URL: <https://privacy.org.au/>

#### **Electronic Frontiers Australia (EFA)**
URL: <https://efa.org.au/>

#### **Digital Rights Watch**
URL: <https://digitalrightswatch.org.au/>

#### **Human Technology Institute (HTI) - University of Technology Sydney**
URL: <https://www.uts.edu.au/human-technology-institute>

#### **Justice and Equity Centre (formerly PIAC)**
URL: <https://jec.org.au/>

---

## 8. Critical Gaps and Known Limitations

| Item | Why it is hidden | How to (try to) get visibility |
|------|------------------|--------------------------------|
| FVS / FIS / NDLFRS per-agency access logs | Operational law enforcement security; not statutorily public | FOI to Attorney-General's Department; aggregate statistics in Annual Reports |
| Vendor contract dollar values and scope (Fujitsu, Cognitec, Vision-Box/Amadeus, IDEMIA) | Commercial in confidence with redaction | AusTender at <https://www.tenders.gov.au/cn/search> |
| Internal participation agreements under IVS Act 2023 | Not all listed on idmatch.gov.au | FOI to AGD for specific named agreements |
| Director ID database | Statutorily non-searchable | Cross-reference via ASIC company search |
| NDIS Worker Screening Database | Restricted to NDIS Commission and worker screening units | Verify a specific worker via the NDIS Commission worker check verification service |
| AUSTRAC Suspicious Matter Reports | Confidential under AML/CTF Act | None - this is a closed dataset |
| PJCIS classified evidence | National security | Not retrievable |
| Trust Exchange (TEx) technical specification | Still in proof of concept / pilot | Monitor Services Australia and Department of Finance updates |
| Per-state image counts uploaded to NDLFRS | Not routinely published | Senate Estimates questions on notice; FOI |
| Biometric retention periods at SmartGate (arrival and departure images) | Policy not exposed in public-facing materials | FOI to Department of Home Affairs / ABF |
| National Birth Certificate proposal | Discussed in federal-state identity coordination forums; no current legislative proposal as of mid-2026 | Monitor Standing Council on Federal Financial Relations and federal-state attorneys-general meeting communiques |

### The TEx privacy split

The civil society community is divided on the Trust Exchange model. Two positions visible in the public record:

- **Minimal-disclosure framing.** TEx lets people prove an attribute (over 18, registered nurse) without showing the underlying ID. This reduces ID document sharing and could reduce data breach exposure.
- **Universal-profiling concern.** A single government-mediated rail through myGov that all relying parties use creates a potential audit trail of every identity-asserting transaction, even when individual messages are minimal. Without strong "blind" exchange design and unlinkability guarantees, the concern is that aggregate behaviour becomes inferable.

Neither side has been definitively answered in public technical specifications because TEx specifications are not yet finalised at a permanent government URL.

---

## 9. Methodology - Investigating a Specific Identity Transaction or System

### To find out who is accredited under the Digital ID Act

1. Open the ACCC Accredited Entities Register at <https://www.accc.gov.au/public-registers/digital-id-registers/accredited-entities-register>.
2. Cross-check against the AGDIS register at <https://www.accc.gov.au/public-registers/digital-id-registers/australian-government-digital-id-system-register>.
3. If a private operator advertises "government accredited", check the registers before accepting the claim.

### To find face matching service usage statistics

1. Try the IDMatch site at <https://www.idmatch.gov.au/> for any published aggregates.
2. Search the Attorney-General's Department Annual Report on the Federal Register of Legislation or transparency.gov.au.
3. If still not visible, file an FOI request with the Attorney-General's Department.

### To find vendor contracts

1. Go to AusTender contract notice search at <https://www.tenders.gov.au/cn/search>.
2. Filter by agency and category.
3. Look up specific known vendors: Fujitsu, IDEMIA, Cognitec, Amadeus / Vision-Box, Thales, Mastercard, Australia Post, IDVerse / LexisNexis Risk Solutions.

### To find OAIC determinations relevant to identity

1. OAIC Privacy determinations register at <https://www.oaic.gov.au/privacy/privacy-decisions/privacy-determinations>.
2. Search for keywords: "identity", "biometric", "Document Verification", "Face Verification", "Digital ID", "credit reporting", "data breach".

### To follow current parliamentary scrutiny

1. Bookmark the PJCIS page.
2. Bookmark Senate Legal and Constitutional Affairs.
3. For Digital ID specifically, monitor Senate Economics Legislation Committee.

### To track a state-level digital ID change

Start with the relevant Service[State] page, cross-check media releases, then state ombudsman or information commissioner.

---

## Where to read the primary sources

| Source | Where | What it provides |
|---|---|---|
| Department of Home Affairs | homeaffairs.gov.au | Visas, citizenship, identity policy |
| Department of Finance Digital ID Program | digitalidentity.gov.au | Federal Digital ID architecture |
| Australian Taxation Office (myID) | ato.gov.au | Federal Digital ID consumer interface |
| myGov | my.gov.au | Federal services portal |
| Australian Securities and Investments Commission registers | asic.gov.au | Company, business name, adviser registers |
| Australian Business Register | abr.gov.au | ABN/ACN lookup |
| Australian Business Registry Services (Director ID) | abrs.gov.au | Director ID system |
| Identity Verification Services Act 2023 | legislation.gov.au | Federal face-matching statute |
| Office of the Australian Information Commissioner | oaic.gov.au | Privacy of identity data |
| Australian Border Force | abf.gov.au | Passport biometrics, border identity checks |
| Attorney-General's Department | ag.gov.au | National identity matching framework |

## 10. Known Gaps and Workarounds

| Gap | Where it shows | Workaround |
|-----|----------------|------------|
| Trust Exchange specification incomplete | No permanent URL with the technical spec | Track Services Australia and Department of Finance announcements |
| FIS access policy hosted at a Home Affairs URL but legislative responsibility moved to AGD | Some links still go to homeaffairs.gov.au | If the PDF link breaks search ag.gov.au for "Face Identification Service access policy" |
| NDLFRS go-live date keeps slipping | Press reporting versus government statements diverge | Treat any single date as provisional; cross-check legislation.gov.au for the relevant commencement instrument |
| WA "first to feed NDLFRS" claim | Press-reported, not always backed by AGD Annual Report citation | Verify against AGD Annual Report or specific ministerial media release before citing |
| Director ID lookup is statutorily private | Cannot verify directly | Use ASIC company search to see which directors are linked to which companies |
| State WWCC schemes do not interoperate | Workers crossing borders need separate checks | Plan early; QLD Blue Card and others can take weeks |
| OCR Labs is now IDVerse, now part of LexisNexis | Older sources use the old name | When researching cite the current legal entity (LexisNexis Risk Solutions) and the brand IDVerse |
| myGovID is now myID | Older documentation, contracts and screenshots use myGovID | Treat the names as the same product through the November 2024 transition |
| AUSkey is no longer active but appears in old contracts | Pre-2020 documents reference it | Treat any AUSkey reference as legacy; the current equivalent is myID |
| BIS / NAFIS at ACIC is separate from FVS / FIS at AGD | Press conflates federal biometrics | Always check which agency runs the system before drawing oversight conclusions |
| Aged Care Worker Screening Check does not yet exist as a national portal | Health Department page references a future system | Use the interim NCCHC-based pathway via ACIC accredited bodies |
| TEx and AGDIS are sometimes called the same thing | They are not | AGDIS is the federation. TEx is a proposed attribute-exchange layer that may sit on top |
| myGov vs myID | Routinely confused | myGov is the portal; myID is one of several authentication options |
| BIS project cost overruns | ANAO audit specifics need verification | Read the ANAO audit directly for the exact figures |

---

## 11. Cross-walk: identifiers across the seven documents

The identity layer is the joinery for the broader surveillance and infrastructure documents in this folder. Each identifier surfaces in multiple domains.

| Identifier | Appears in | Purpose |
|---|---|---|
| **NMI** (energy connection point, 10-11 digits) | `energy-grid-telemetry-au.md`, `netzero-surveillance-au.md` | Links address to interval data, DER register, retailer billing |
| **Driver licence photograph (NDLFRS)** | `identity-au.md`, `surveillance-cameras-au.md` | Federal face matching service input; intersection with ANPR and council CCTV |
| **Director ID** (ABRS) | `identity-au.md`, `data-centres-au.md` | Corporate director identity; tracing who owns a data centre operator or carbon project proponent |
| **ABN / ACN** | `identity-au.md`, `data-centres-au.md`, `netzero-surveillance-au.md`, `workplace-surveillance-au.md` | Business identity for ASIC, AusTender, ACCU project lodgement, employer records |
| **Medicare number** (10 digits + IRN) | `identity-au.md`, `netzero-surveillance-au.md` (My Health Record connection) | Health and welfare identity rail, DVS-verifiable |
| **myID** (federal Digital ID) | `identity-au.md`, `data-centres-au.md` (sovereign cloud access), `workplace-surveillance-au.md` (federal employer access) | Federal digital authentication |
| **Working with Children Check / Blue Card / Ochre Card / WWVP** | `identity-au.md`, `workplace-surveillance-au.md` | Sector-specific worker identity and screening |
| **Passport number** | `identity-au.md`, `surveillance-cameras-au.md` (SmartGate) | Travel identity, biometric chip |
| **Director ID + ASIC officeholder records** | `identity-au.md`, `data-centres-au.md`, `netzero-surveillance-au.md` | Beneficial ownership inference (the closest thing Australia has without a true beneficial ownership register) |
| **Address (parcel, lot/DP)** | `data-centres-au.md`, `surveillance-cameras-au.md`, `netzero-surveillance-au.md`, `energy-grid-telemetry-au.md` | Spatial joinery across building, energy, vegetation, and camera data |

**How to read this table:** any single dataset on its own discloses limited information. The combinations are where surveillance and inference live. The Privacy Act's "authorised by law" exception (see `legal-framework-au.md`) is what lets agencies legally combine identifiers that would otherwise be separate.

---

## Editorial Notes - What This Document Excludes

This document intentionally does not include:

- Press summaries or opinion pieces, except where there was no primary source for a specific contracting or rollout date.
- Marketing materials from KYC vendors, except where their pages are the primary public source for a stated product capability.
- Generic privacy theory, except where civil society has applied it to Australian identity reform submissions.
- Personal identity advice (how to apply for an ID, how to dispute a credit file). The links above point readers to the operational portals.
- International identity systems (Aadhaar, eIDAS, ICAO) except where they connect directly to Australian implementation.

Last verified: 2026-05-11. Where deep PDFs could not be confirmed live they are accompanied by search tips to find the same document via the parent agency site. The WA NDLFRS claim is flagged as press-reported and should be verified against AGD primary sources before citing in published work. The BIS ANAO audit specifics are described in general terms; the report itself has the exact figures.
