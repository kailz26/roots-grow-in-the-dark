# Surveillance Cameras in Australia - Source Map

A research document mapping the surveillance camera ecosystem across federal, state, council, and private layers in Australia. Every leaf node is a primary source URL with notes on what is accessible, search tips, and limits.

Built as a sibling to the data centre source map. Hierarchy is designed for clean import into mindmap tools (XMind, MindMeister, FreeMind, Obsidian Canvas, Markmap).

Note on access: government registers are mostly free to search. Privacy regulators (OAIC, OVIC, IPC NSW) publish determinations and guidance free. State police FOI requests typically incur a fee around \$30 plus processing time. State government URLs occasionally get reorganised; if any link is dead, paste the page title into a search engine or use the Wayback Machine at <https://web.archive.org/>.

---

## Abbreviation key

| Acronym | Meaning |
|---|---|
| OAIC | Office of the Australian Information Commissioner |
| OVIC | Office of the Victorian Information Commissioner |
| IPC NSW | Information and Privacy Commission NSW |
| APP | Australian Privacy Principles (under Privacy Act 1988) |
| FRT | Facial Recognition Technology |
| AFR | Automated Facial Recognition |
| ANPR | Automatic Number Plate Recognition |
| NDLFRS | National Driver Licence Facial Recognition Solution |
| FVS | Face Verification Service (Home Affairs) |
| FIS | Face Identification Service (Home Affairs) |
| PJCIS | Parliamentary Joint Committee on Intelligence and Security |
| ABF | Australian Border Force |
| AFP | Australian Federal Police |
| ACIC | Australian Criminal Intelligence Commission |
| FOI | Freedom of Information (federal) |
| GIPA | Government Information (Public Access) Act 2009 (NSW) |
| RTI | Right to Information (Qld, Tas) |
| BWC | Body-worn camera |
| BWV | Body-worn video |
| VAGO | Victorian Auditor-General's Office |
| SOCI Act | Security of Critical Infrastructure Act 2018 |
| IRAP | Information Security Registered Assessors Program |
| ASD | Australian Signals Directorate |
| ISM | Information Security Manual |
| NICC | NSW Independent Casino Commission |
| VGCCC | Victorian Gambling and Casino Control Commission |
| OLGR | Office of Liquor and Gaming Regulation (QLD) |

## See also in this folder

- `data-centres-au.md` for where footage and image data is stored and processed
- `workplace-surveillance-au.md` for workplace CCTV and biometric access systems
- `identity-au.md` for face-matching and biometric infrastructure (NDLFRS, FVS)
- `housing-and-rental-au.md` for landlord CCTV and tenant rights
- `legal-framework-au.md` for state Surveillance Devices Acts and Privacy Act overlay
- `citizens-companion-au.md` for your access rights and complaint pathways
- `manipulation-and-gaslighting-au.md` for institutional patterns of denial and gaslighting
- `cyber-security-au.md` for the security of camera and ANPR systems
- `travel-rights-au.md` for transport-related surveillance and your rights at borders
- `energy-grid-telemetry-au.md` for the parallel "what gets monitored" infrastructure

---

## 1. Federal layer

### 1.1 Privacy regulator

#### **Office of the Australian Information Commissioner (OAIC)**
The federal privacy regulator. Issues binding determinations under the Privacy Act 1988 against organisations that breach privacy.

URL: <https://www.oaic.gov.au/>

**What's accessible:** All public decisions, guidance, media statements, and enforcement actions. The OAIC publishes final determinations as both HTML summaries and PDF full text.

**Search tips:** Use the site search for "facial recognition", "CCTV", "biometric", "surveillance". The newsroom is the fastest way to find recent enforcement actions. Google example: `site:oaic.gov.au "facial recognition" after:2024`.

#### **OAIC Privacy Decisions Register**
The full set of public privacy determinations made under section 52 of the Privacy Act since 2010.

URL: <https://www.oaic.gov.au/privacy/privacy-assessments-and-decisions/privacy-decisions/privacy-determinations>

**What's accessible:** Each determination has a summary page linking to the full AICmr decision. Includes Commissioner-initiated investigations and individual complaints.

**Search tips:** Browse chronologically. Recent landmark cases are Bunnings (Nov 2024), Kmart (Aug 2025), 7-Eleven (Oct 2021), and Clearview AI (Oct 2021).

#### **OAIC Public Interest Determinations Register**
A separate register required under section 80E of the Privacy Act, listing current and temporary public interest determinations.

URL: <https://www.oaic.gov.au/privacy/privacy-registers/public-interest-determinations-register>

**What's accessible:** Each determination's text and the period of effect. Less voluminous than the privacy decisions register but legally significant.

#### **OAIC privacy assessment register**
Voluntary and mandatory privacy assessments OAIC has carried out on agencies and regulated entities.

URL: <https://www.oaic.gov.au/about-the-OAIC/access-our-information/our-privacy-impact-assessment-register>

**What's accessible:** Lists past assessments with summaries.

**Limits:** Assessments are carried out at OAIC's discretion. Many are not public.

#### **OAIC Australian Privacy Principles guidelines**
The Information Commissioner's interpretation of the 13 APPs, with practical examples.

URL: <https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines>

**What's accessible:** Chapter-by-chapter guidance on each APP. Includes the consolidated PDF version.

**Search tips:** APP 3 (collection of solicited personal information), APP 5 (notification), and APP 11 (security) are most relevant for camera deployments.

#### **OAIC Clearview AI determination 2021 (AICmr 54)**
The landmark Australian decision finding Clearview AI's scraping of Australian images breached the Privacy Act. Clearview later challenged it in the AAT, withdrew in 2023.

URL: <https://www.oaic.gov.au/__data/assets/pdf_file/0016/11284/Commissioner-initiated-investigation-into-Clearview-AI,-Inc.-Privacy-2021-AICmr-54-14-October-2021.pdf>

**What's accessible:** Full PDF of the determination. The press release is at <https://www.oaic.gov.au/newsroom/clearview-ai-breached-australians-privacy>.

#### **OAIC Bunnings facial recognition determination (Nov 2024)**
Found Bunnings used facial recognition across 62 stores from 2018 to 2021 in breach of the Privacy Act.

URL: <https://www.oaic.gov.au/news/media-centre/bunnings-breached-australians-privacy-with-facial-recognition-tool>

**What's accessible:** Press release, link to the full determination. The case set Australian retail precedent on biometric collection.

**Limits:** Bunnings is appealing. Tribunal proceedings have produced partial findings since.

#### **OAIC Kmart facial recognition determination (Aug 2025)**
Found Kmart used facial recognition at 28 store returns counters from 2020 to 2022 in breach of the Privacy Act.

URL: <https://www.oaic.gov.au/news/media-centre/18-kmarts-use-of-facial-recognition-to-tackle-refund-fraud-unlawful,-privacy-commissioner-finds>

**What's accessible:** Press release and reasoning. Together with Bunnings this is the regulatory baseline for Australian retail FRT.

### 1.2 Federal grant funding for cameras

#### **GrantConnect (grants.gov.au)**
Central register of all Australian Government grant awards above the reporting threshold.

URL: <https://www.grants.gov.au/>

**What's accessible:** Searchable database of grants awarded. Each grant lists the recipient, value, purpose, and program.

**Search tips:** Use the keyword search and filter by program "Safer Communities Fund". You can also search recipient names. Each grant has a unique GA-number permalink.

**Limits:** Some grant detail is summarised; you may need to follow the program page on business.gov.au for full guidelines.

#### **Safer Communities Fund - business.gov.au program pages**
The funding program that has put CCTV into hundreds of Australian council and community sites since 2016.

URL: <https://business.gov.au/grants-and-programs/safer-communities-fund-round-6-infrastructure-grants>

**What's accessible:** Round-by-round eligibility, grant size ranges, and links to outcome lists. Earlier rounds (3, 4, 5) are also indexed at business.gov.au.

**Search tips:** Cross-reference outcomes against grants.gov.au to see exact recipient detail. About \$184 million has been awarded across rounds.

#### **ANAO performance audit: Award of Funding under the Safer Communities Fund**
The Australian National Audit Office's review of how Safer Communities Fund money was allocated.

URL: <https://www.anao.gov.au/work/performance-audit/award-funding-under-the-safer-communities-fund>

**What's accessible:** Full audit report. Useful for understanding ministerial discretion patterns and whether funds were directed to need or to electorates.

### 1.3 Identity matching and biometrics

#### **Department of Home Affairs - Face Matching Services**
Home Affairs operates the federal face matching architecture, including the National Driver Licence Facial Recognition Solution (NDLFRS).

URL: <https://www.homeaffairs.gov.au/about-us/our-portfolios/criminal-justice/identity-security/face-matching-services>

**What's accessible:** Description of FVS (Face Verification Service), FIS (Face Identification Service), and the NDLFRS. Fact sheets and policies are linked from this page.

**Search tips:** The Face Identification Service Access Policy PDF and the Statement of Biometric Interoperability PDF are useful primary documents.

**Limits:** Operational detail (vendors, data volumes, agency access logs) is not on the public site. FOI is the main path.

#### **Department of Home Affairs - Identity-matching Services Bill history**
The 2018 Identity-matching Services Bill was rejected by the PJCIS in 2019 and a redrafted version moved through parliament with various amendments.

URL: <https://www.aph.gov.au/Parliamentary_Business/Bills_Legislation>

**Search tips:** Search "identity matching services" on aph.gov.au Bills Search to find current and lapsed versions, including PJCIS and other committee reports.

#### **Australian Border Force - SmartGate**
ABF's automated passport processing using facial recognition at international airports.

URL: <https://www.abf.gov.au/entering-and-leaving-australia/smartgates>

**What's accessible:** Description of where SmartGates operate (10 international airports), eligibility, and how the matching works.

**Limits:** Vendor identity, accuracy rates, and false-match handling are not published. Unisys won a \$44.2m EBIS contract previously documented in trade press.

### 1.4 Federal policing surveillance

#### **AFP annual reports**
The Australian Federal Police annual report contains chapters on surveillance device warrants, technical capabilities, and operational outcomes.

URL: <https://www.afp.gov.au/about-us/governance-and-accountability/annual-report>

**What's accessible:** PDF annual reports back to 2019 directly, with earlier reports on the Australian Government Transparency Portal and Trove.

**Search tips:** Search inside the PDF for "surveillance device", "warrant", "biometric", "ANPR" to find substantive disclosures. The AFP also submits a separate Controlled Operations Annual Report jointly with ACIC.

#### **AFP disclosure log and routinely requested information**
FOI documents the AFP has released, plus routinely requested categories.

URL: <https://www.afp.gov.au/about-us/governance-and-accountability/disclosure-log>

#### **AFP Information Publication Scheme**
Statutory portal for proactively published AFP information.

URL: <https://www.afp.gov.au/about-us/governance-and-accountability/ips>

#### **Surveillance Devices Act 2004 (Cth) on the Federal Register of Legislation**
URL: <https://www.legislation.gov.au/C2004A01387/latest>

**What's accessible:** Full text of the Act, plus historical versions and uncommenced amendments.

**Search tips:** Pair with the Telecommunications (Interception and Access) Act 1979 for the broader interception framework.

#### **Telecommunications (Interception and Access) Act 1979 on the Federal Register of Legislation**
URL: <https://www.legislation.gov.au/Details/C2018C00422>

**Limits:** Many operational details are exempt from disclosure under the Act itself.

### 1.5 Parliamentary inquiries

#### **Parliament of Australia bills and committees search**
URL: <https://www.aph.gov.au/Parliamentary_Business/Bills_Legislation>

**Search tips:** Useful searches: "facial recognition", "identity matching", "surveillance", "biometric", "CCTV". The PJCIS and the Senate Legal and Constitutional Affairs References Committee carry the main work.

#### **ParlInfo search (Hansard, committee evidence, press)**
URL: <https://parlinfo.aph.gov.au/>

**What's accessible:** Free-text search across debates, committee evidence, and bills. Useful for tracing specific senators' questions on facial recognition.

### 1.6 Body-worn cameras (federal and state policies)

Body-worn cameras are standard issue in every Australian police force, plus some council rangers and private security. Retention periods for non-evidentiary footage typically range from 30 to 90 days, after which footage is auto-deleted. This is critical to know for FOI: requests for footage older than the retention period yield nothing.

#### **AFP Body Worn Camera policy**
URL: <https://www.afp.gov.au/about-us/governance-and-accountability/policies>

**Search tips:** Use the AFP site search for "body worn" or "BWC". Specific retention periods and access rules may require FOI to surface.

#### **NSW Police Body Worn Video policy**
URL: <https://www.police.nsw.gov.au/about_us/policies__procedures_and_legislation/disclosure_log>

**What's accessible:** Search the NSW Police FOI disclosure log for Body Worn Video policy documents. No stable public PDF URL was identified for the policy itself; apply for the current policy under GIPA if it is not in the disclosure log.

#### **Victoria Police BWC (via VAGO audit)**
URL: <https://www.audit.vic.gov.au/>

**What's accessible:** VAGO has audited body-worn cameras in Victoria. Search the VAGO site for "body worn" - the report slug has been renumbered before, so use site search rather than relying on a fixed URL. The audit covers activation, retention, and compliance.

#### **Queensland Police BWC**
URL: <https://www.police.qld.gov.au/initiatives/body-worn-cameras>

**What's accessible:** Program overview page. Retention is typically 30 days for general footage, longer if flagged as evidence.

#### **WA Police BWC**
URL: <https://www.police.wa.gov.au/>

**What's accessible:** Search the WA Police site for "body worn" for the current policy summary. Detailed operational documents are FOI-only.

#### **South Australia Police Body Worn Video General Order (April 2023)**
URL: <https://www.police.sa.gov.au/__data/assets/pdf_file/0003/1316127/Doc-1-GO-Body-Worn-Video-and-Videomanager-25-0054.pdf>

**What's accessible:** Full PDF of the General Order, including categories of activation, retention, and secondary use.

#### **Tasmania Police BWC**
URL: <https://www.police.tas.gov.au/>

**What's accessible:** Program detail in annual reports (https://www.police.tas.gov.au/about-us/corporate-documents/annual-report/) and via FOI. Tasmania Police rolled out BWCs across operational policing during the 2010s.

#### **ACT Policing BWC**
URL: <https://police.act.gov.au/>

**What's accessible:** ACT Policing is a branch of AFP but has separate local policy. Search the site for "body worn" for current policy. Annual reports at <https://police.act.gov.au/about-us/annual-reports> reference operational use.

#### **Northern Territory Police BWC**
URL: <https://pfes.nt.gov.au/>

**What's accessible:** Search the PFES site for "body worn". Annual reports at <https://pfes.nt.gov.au/corporate/publications> contain usage statistics.

**Why this matters:** BWC retention policies are the cliff edge for FOI. Footage older than the retention period (typically 30 to 90 days) is routinely deleted unless flagged as evidentiary. Even where a complaint or incident has been recorded, footage can be gone within months.

---

## 2. State police ANPR and CCTV programs

### 2.1 Western Australia

#### **WA Police Force - Cam-Map WA**
URL: <https://cam-mapwa.police.wa.gov.au/>

**What's accessible:** Register portal where users can self-register their CCTV. The State CCTV Register page is at <https://www.police.wa.gov.au/Your-Safety/State-CCTV-Register>.

**Search tips:** Premier's Circular 2025/03 mandates registration for public sector bodies; see <https://www.wa.gov.au/government/publications/registration-of-cctv-systems-premiers-circular-202503>.

**Limits:** The public-facing register does not display individual camera locations. Only WA Police see the database.

#### **WA Police Force - news and operational disclosures (ANPR)**
URL: <https://www.police.wa.gov.au/About-Us/News/Technology-Targets-Driving-Offences>

**Search tips:** Use the WA Police news search for "ANPR", "automatic number plate", "Live ANPR". Google example: `site:police.wa.gov.au "ANPR" after:2024`.

**Limits:** No published map or live program page for WA Police ANPR. FOI is required for camera locations and data flow detail.

### 2.2 New South Wales

#### **NSW Police Force - main site**
URL: <https://www.police.nsw.gov.au/>

**Search tips:** Browse the Technology and Communication Services Command page. For ANPR, search iTnews and InnovationAus rather than the police site.

**Limits:** The Capability Realisation Program is not described in detail on the public site (see Known gaps).

#### **NSW Information and Privacy Commission - council CCTV fact sheet**
URL: <https://www.ipc.nsw.gov.au/resources/fact-sheet-local-councils-use-closed-circuit-tv-cctv-cameras-public-places>

**What's accessible:** Plain-language summary of council obligations, links to the NSW CCTV Code of Practice.

#### **NSW Government CCTV Code of Practice (2000)**
URL: <https://www.privacy.org.au/Papers/NSWG-CCTV-Code-2000.pdf>

**Limits:** Older document, but still cited in council policies.

### 2.3 Victoria

#### **Victoria Police - road safety strategy 2024-2028 (ANPR commitments)**
URL: <https://www.police.vic.gov.au/victoria-police-road-safety-strategy-july-2024-june-2028/road-safety-areas-focus>

**What's accessible:** Strategy document. Full PDF at <https://www.police.vic.gov.au/sites/default/files/2024-11/Victoria-Police-Road-Safety-Strategy-July-2024-to-June-2028.pdf>.

#### **Victoria Police road safety cameras program**
URL: <https://www.police.vic.gov.au/road-safety-cameras>

**Limits:** Operational ANPR and CCTV detail is mostly available only via FOI to Victoria Police, with some context from VAGO audits.

#### **Victorian Auditor-General's Office - Security and Privacy of Surveillance Technologies in Public Places**
URL: <https://www.audit.vic.gov.au/report/security-and-privacy-surveillance-technologies-public-places>

**What's accessible:** Full report PDF, including Appendix B on Victoria Police arrangements with councils for public safety CCTV.

### 2.4 Queensland

#### **Queensland Police Service - Community Camera Alliance**
URL: <https://www.police.qld.gov.au/safety-and-preventing-crime/community-camera-alliance>

#### **QPS body worn cameras**
URL: <https://www.police.qld.gov.au/initiatives/body-worn-cameras>

#### **QPS red light and speed cameras**
URL: <https://www.police.qld.gov.au/initiatives/road-safety/red-light-and-speed-cameras>

### 2.5 South Australia

#### **SAPOL annual reports**
URL: <https://www.police.sa.gov.au/about-us/annual-reporting>

**What's accessible:** Annual reports in PDF including the most recent 2023-24. Search the PDFs for "CCTV" and "BWV".

#### **SAPOL Body Worn Video General Order (April 2023)**
URL: <https://www.police.sa.gov.au/__data/assets/pdf_file/0003/1316127/Doc-1-GO-Body-Worn-Video-and-Videomanager-25-0054.pdf>

### 2.6 Tasmania

#### **DPFEM annual reports (Tasmania Police)**
URL: <https://www.police.tas.gov.au/about-us/corporate-documents/annual-report/>

**What's accessible:** PDF annual reports back to 2014-15. Search inside for "CCTV", "automated traffic", "body worn".

### 2.7 Australian Capital Territory

#### **ACT Policing annual reports**
URL: <https://police.act.gov.au/about-us/annual-reports>

**What's accessible:** Annual and special-purposes reports. The 2020-21 report references the launch of an ANPR-equipped motorcycle.

### 2.8 Northern Territory

#### **NT Police, Fire and Emergency Services - CCTV in public places**
URL: <https://pfes.nt.gov.au/police/community-safety/cctv>

**What's accessible:** Description of the public CCTV program covering Alice Springs CBD, Casuarina, Darwin CBD, Palmerston CBD and Parap, monitored 24/7.

#### **NT Community CCTV Register**
URL: <https://pfes.nt.gov.au/CCTVregister>

#### **NT PFES Corporate Publications (annual reports)**
URL: <https://pfes.nt.gov.au/corporate/publications>

---

## 3. Transport authority surveillance

### 3.1 Western Australia

#### **Main Roads WA - Smart Freeways**
URL: <https://www.mainroads.wa.gov.au/technical-commercial/smartfreeways/>

#### **Main Roads WA Traffic Map**
URL: <https://trafficmap.mainroads.wa.gov.au/>

### 3.2 New South Wales

#### **Transport for NSW - average speed (point-to-point) cameras**
URL: <https://www.transport.nsw.gov.au/roadsafety/topics-tips/speeding/enforcement-cameras/average-speed-cameras>

#### **NSW Average Speed Camera Map**
URL: <https://www.transport.nsw.gov.au/news-and-events/reports-and-publications/nsw-average-speed-camera-map>

**Limits:** Light vehicle enforcement was being trialled at the time of writing; the heavy-vehicle program runs at 25-plus locations.

### 3.3 Victoria

#### **Department of Transport and Planning - Smart technology on freeways**
URL: <https://transport.vic.gov.au/road-and-active-transport/business/road-and-traffic-management/smart-technology-on-freeways>

#### **Department of Transport and Planning - traffic cameras and CCTV**
URL: <https://transport.vic.gov.au/road-and-active-transport/business/road-and-traffic-management/traffic-cameras-and-cctv>

#### **vic.gov.au - Find a road safety camera**
URL: <https://www.vic.gov.au/find-road-safety-camera>

### 3.4 Queensland

#### **TMR - Camera Detected Offence Program**
URL: <https://www.tmr.qld.gov.au/cameras>

#### **TMR toll roads page**
URL: <https://www.tmr.qld.gov.au/business-industry/transport-sectors/toll-roads>

### 3.5 South Australia

#### **DIT South Australia - Average speed cameras**
URL: <https://www.dit.sa.gov.au/towardszerotogether/safer_speeds/average_speed_safety_camera>

#### **DIT SA - Safety Camera Locations PDF**
URL: <https://dit.sa.gov.au/__data/assets/pdf_file/0005/112838/Safety_Camera_Locations.pdf>

### 3.6 Tasmania

#### **Department of State Growth - Traffic cameras**
URL: <https://www.transport.tas.gov.au/managing_the_roads/traffic-cameras>

**What's accessible:** Description of the Traffic Management Centre's CCTV. Note Tasmanian traffic CCTV explicitly does not record.

#### **Department of State Growth - Automated Traffic Enforcement Program**
URL: <https://www.transport.tas.gov.au/road_safety_and_rules/automated_traffic_enforcement_program>

### 3.7 Toll operators

#### **Transurban / Linkt privacy policy**
URL: <https://www.linkt.com.au/legal/policies/transurban-privacy-policy>

**What's accessible:** Detailed privacy policy describing what the tolling system collects: registration numbers, video, tag data, occasionally inadvertent images of pedestrians and vehicle occupants. Explains data sharing with other Australian toll operators.

**Search tips:** Companion policy at <https://www.transurban.com/privacy>. The Customer Service Agreements at <https://www.linkt.com.au/legal/csa/postpaid> spell out data retention and enforcement.

### 3.8 Australian Capital Territory

#### **Access Canberra - mobile phone detection cameras**
URL: <https://www.accesscanberra.act.gov.au/>

**What's accessible:** ACT mobile phone and seatbelt detection cameras. Search the Access Canberra site for "mobile phone detection" for the current program page.

### 3.9 Mobile phone detection cameras (consolidated)

These are distinct from speed and ANPR cameras: downward-facing cameras at head height, AI-analysed for phone-in-hand. Often co-located with seatbelt detection. NSW was the first jurisdiction in the world to deploy them.

| State | Primary source | Notes |
|---|---|---|
| NSW | <https://www.transport.nsw.gov.au/roadsafety/mobile-phone-detection-cameras> | First jurisdiction globally. Fixed and trailer-mounted. Vendor: Acusensus. |
| Victoria | <https://www.cameradetection.vic.gov.au/> | Rollout from 2024. Vendor: Acusensus. |
| Queensland | <https://www.tmr.qld.gov.au/Safety/Driver-guide/Speeding-and-speed-cameras/Mobile-phone-detection-cameras> | Trial completed; permanent rollout from 2025. |
| WA | <https://www.rsc.wa.gov.au/> | Search Road Safety Commission for "mobile phone detection". First cameras active 2024. |
| SA | <https://dit.sa.gov.au/thinkroadsafety/mobile-phone-detection-cameras/introduction> | Live as of 2023. |
| ACT | <https://www.accesscanberra.act.gov.au/> | First fixed camera at Kings Avenue, Braddon. |
| Tasmania | Not deployed as of May 2026 | Trial under consideration. |
| NT | Not deployed | No announced program. |

**What's accessible per jurisdiction:** Camera locations (some states publish, some do not), penalty values, image retention periods (typically 7 to 30 days), and demerit point schedules.

**Limits:** The AI software vendor (Acusensus is the dominant Australian player, having grown out of UNSW research) is sometimes disclosed, sometimes not. Cross-reference AusTender for confirmed contracts.

---

## 4. Council CCTV networks

### 4.1 Federal regulatory hooks

#### **Federal Safer Communities Fund**
See section 1.2. This is the main federal funding pipeline that has put council and community CCTV across Australia.

URL: <https://www.grants.gov.au/>

### 4.2 NSW councils

#### **City of Sydney - Street Safety Cameras**
URL: <https://www.cityofsydney.nsw.gov.au/public-health-safety-programs/street-safety-cameras>

#### **City of Sydney Data Hub - Street safety cameras map**
URL: <https://data.cityofsydney.nsw.gov.au/maps/street-safety-cameras>

**What's accessible:** Locations of City of Sydney street safety cameras as an interactive map.

#### **City of Sydney - Street Safety Camera Program Code of Practice (2023)**
URL: <https://www.cityofsydney.nsw.gov.au/policies/street-safety-camera-program-code-practice>

#### **Wollongong CCTV Code of Practice (2025)**
URL: <https://wollongong.nsw.gov.au/__data/assets/pdf_file/0025/8836/CCTV-Code-of-Practice-2025.pdf>

#### **Waverley Council CCTV Code of Practice**
URL: <https://www.waverley.nsw.gov.au/media/documents/council/policies/CCTV_Code_of_Practice.pdf>

### 4.3 Victorian councils

#### **City of Melbourne - Safe City Cameras**
328 CCTV cameras at 126 locations across the CBD, Carlton, Docklands and Southbank, plus a security patrol vehicle with 360-degree cameras.

URL: <https://www.melbourne.vic.gov.au/safe-city-cameras>

**Search tips:** The Participate Melbourne page at <https://participate.melbourne.vic.gov.au/safe-city-cameras> has consultation history.

#### **City of Melbourne - SCCP Audit Committee annual audit reports**
URL: <https://mvga-prod-files.s3.ap-southeast-4.amazonaws.com/public/2024-08/sccp-audit-committee-annual-audit-report-2023.pdf>

### 4.4 Queensland councils

#### **Brisbane City Council - Safety Camera Network**
Council operates a large permanent, temporary and mobile camera network (figures widely reported at around 4,500 cameras; not independently verified in this document). The Lord Mayor's Safer Suburbs initiative funds new fixed and mobile cameras.

URL: <https://www.brisbane.qld.gov.au/community-support-and-safety/health-and-safety/safety-camera-network-closed-circuit-television-footage>

#### **Brisbane City Council - Traffic safety and CCTV**
URL: <https://www.brisbane.qld.gov.au/transport-and-parking/traffic-management-and-safety/traffic-safety-and-cctv>

### 4.5 South Australian councils

#### **City of Adelaide - City Safe CCTV network**
URL: <https://www.cityofadelaide.com.au/community/safety/city-safe-cctv-network/>

**What's accessible:** Program overview. Council resolved in November 2021 to oppose facial recognition on the network.

### 4.6 Western Australian councils

#### **City of Perth - City Watch / Security and Surveillance**
More than 700 cameras monitored 24/7 since 1991.

URL: <https://perth.wa.gov.au/community/community-services-and-facilities/security-and-surveillance>

#### **City of Perth Open Data Initiative - Security Cameras**
URL: <https://geohub-perth.opendata.arcgis.com/datasets/perth::security-cameras-2/about>

#### **City of Perth - CCTV Code of Practice**
URL: <https://perth.wa.gov.au/-/media/Project/COP/COP/COP/Documents-and-Forms/Live-and-Work/Documents/Community-Services-and-Facilities/cctv-code-of-practice.pdf>

#### **City of Stirling - CCTV cameras**
Over 600 fixed cameras at 39 strategic locations, plus mobile, body-worn and vehicle-mounted CCTV. Includes ANPR.

URL: <https://www.stirling.wa.gov.au/residential-services/community-safety/cctv-cameras>

**Limits:** The 39 strategic locations are not individually mapped on the public page.

#### **City of Joondalup - CCTV cameras**
URL: <https://www.joondalup.wa.gov.au/community-and-spaces/community-safety/cctv-cameras>

#### **City of Cockburn - CCTV cameras and CoSafe**
Council uses around 800 fixed and mobile cameras with an AI control room platform feeding the CoSafe Community Security Service.

URL: <https://www.cockburn.wa.gov.au/Health-Safety-and-Rangers/Safety-and-Crime-Prevention/CCTV-Security-Cameras>

#### **City of Cockburn - CCTV Home Rebate**
Council subsidises private home CCTV by up to 50% (max \$500). Indirectly expands the camera footprint.

URL: <https://www.cockburn.wa.gov.au/Health-Safety-and-Rangers/Safety-and-Crime-Prevention/Apply-for-the-new-CCTV-Home-Rebate>

---

## 5. Private surveillance ecosystem

### 5.1 Shopping centres

#### **Westfield (Scentre Group) Australia privacy policy**
URL: <https://www.westfield.com.au/privacy-policy>

**What's accessible:** Statement that all centres and car parks are under video, camera and audio surveillance, including team safety body cameras. Discloses sharing with police and other agencies. Notes Quividi-style demographic-inference camera analytics on some digital displays.

**Search tips:** Read together with the Scentre Group Privacy Policy. Note Westfield's stated position that demographic inference data is deleted immediately and not combined with identification.

#### **Vicinity Centres privacy policy**
Vicinity operates Chadstone, DFOs, and many regional centres.

URL: <https://www.vicinity.com.au/>

**Limits:** Public detail on facial recognition is limited; Vicinity has not been the subject of an OAIC determination on FRT.

### 5.2 Retail and service stations

#### **OAIC determination - 7-Eleven (October 2021)**
The first major Australian decision on retail facial recognition. Held that 7-Eleven captured customers' faces via tablet-based feedback surveys without adequate notice.

URL: <https://www.oaic.gov.au/privacy/privacy-assessments-and-decisions/privacy-decisions/privacy-determinations>

**Search tips:** Filter the determinations register for 7-Eleven. The Salinger Privacy 2021 blog at <https://www.heliossalinger.com.au/2021/10/15/7-eleven-blog/> is a good plain-language explainer.

### 5.3 Doorbell cameras

#### **Ring (Amazon) Australia**
Ring sells smart doorbell and home cameras in Australia. Australia does not have an equivalent of the US "Neighbors" police-data-sharing portal, although the Neighbors app itself was retired globally in 2024.

URL: <https://en-au.ring.com/>

**Limits:** Less primary documentation than in the US context. Australian police forces typically request footage individually rather than through an Amazon-administered portal.

### 5.4 Strata and apartments

#### **OAIC guidance on CCTV in private settings**
URL: <https://www.oaic.gov.au/privacy/your-privacy-rights/surveillance-and-monitoring>

**Search tips:** Pair with state-specific resources, e.g. NSW Fair Trading on strata, and the Workplace Surveillance Act 2005 (NSW) for residential staff.

### 5.5 Private car park ANPR

#### **Wilson Parking Australia**
URL: <https://www.wilsonparking.com.au/legal-stuff/wilson-parking-terms/>

**What's accessible:** Privacy and terms of entry pages explain the data collected (registration number, time, video).

#### **Secure Parking Australia - terms of entry**
URL: <https://www.secureparking.com.au/en-au/about/stuff-to-know/car-park-terms-of-entry/>

**What's accessible:** Discloses CCTV and licence-plate recognition use, including for system training and incident investigation. Notes data sharing with related entities in Australia and Japan (parent Park24 group).

### 5.6 Casinos and mandatory facial recognition

Australian casinos use facial recognition to enforce self-exclusion and exclusion orders. The legal compulsion stems from binding licence conditions imposed by state gambling regulators after the wave of casino royal commissions and inquiries (Bell Inquiry into The Star Sydney 2022, Finkelstein Royal Commission into Crown Melbourne 2021, Owen Inquiry into Crown Perth 2022), not from standalone legislation. The use is lawful under APP 3 because the casino licence conditions amount to "authorised by law" within the meaning of that principle.

#### **NSW Independent Casino Commission (NICC)**
URL: <https://www.nicc.nsw.gov.au/>

**What's accessible:** Compliance reports, directions, and remediation orders for The Star Sydney. Search the NICC site for "facial recognition" or "exclusion" for current directives.

#### **Victorian Gambling and Casino Control Commission (VGCCC)**
URL: <https://www.vgccc.vic.gov.au/>

**What's accessible:** Casino compliance reports for Crown Melbourne. The supervisor's annual reviews discuss biometric exclusion enforcement.

#### **Queensland Office of Liquor and Gaming Regulation (OLGR)**
URL: <https://www.business.qld.gov.au/industries/hospitality-tourism/liquor-gaming/regulation/olgr>

**Search tips:** Casino annual reports for The Star Gold Coast and Treasury Casino reference facial recognition use for exclusion. Search the OLGR site or QLD government site for "facial recognition casino".

#### **WA Department of Local Government, Sport and Cultural Industries (Gaming and Wagering Commission)**
URL: <https://www.dlgsc.wa.gov.au/gaming-and-wagering>

**What's accessible:** Crown Perth licence compliance obligations including facial recognition for exclusion.

#### **Casino privacy policies (primary sources)**

- **The Star Entertainment Group**: <https://www.starentertainment.com.au/privacy> (group-wide policy, covers The Star Sydney, Brisbane, Gold Coast). Discloses biometric collection for exclusion enforcement.
- **Crown Resorts**: <https://www.crownresorts.com.au/privacy> (group-wide policy, covers Crown Melbourne and Crown Perth). Discloses biometric use for "gambling harm prevention" and exclusion.

**Why it matters:** This is the largest lawful, government-mandated FRT deployment in Australian commercial premises. It sits outside the Bunnings and Kmart determinations precisely because the licence conditions create the "authorised by law" exception under APP 3.

### 5.7 Commercial building surveillance

Large commercial office buildings (Brookfield Place, Chifley Tower, Rialto, Salesforce Tower, and similar) operate extensive CCTV. They are not covered by residential strata law nor shopping centre privacy policies. They fall under building management privacy policies, which are usually published on the manager's website.

**Major building managers and operators (privacy policies):**

- Dexus: <https://www.dexus.com/privacy>
- Mirvac: <https://www.mirvac.com/privacy-policy>
- GPT Group: <https://www.gpt.com.au/privacy>
- Charter Hall: <https://www.charterhall.com.au/privacy>
- JLL: <https://www.jll.com.au/en/privacy-policy>
- CBRE: <https://www.cbre.com.au/about/privacy-statement>

**What's accessible:** Each policy discloses that lobbies, lifts, car parks, and common areas are under CCTV. Retention periods vary (7 to 90 days typical). Sharing with police is standard.

**Limits:** Building-specific camera locations and security management plans are not published. For government-tenanted buildings, an FOI to the landlord agency (e.g., Property and Development NSW, Development Victoria, Department of Finance for federal tenancies) may yield a security management plan.

**Search tips for specific buildings:** Search "[building name] security policy" or "[building name] privacy policy". Large towers often have standalone building policies separate from the manager's generic policy.

---

## 6. AI, analytics, and vendors

### 6.1 Major vendors

#### **Genetec - supported devices and Australian deployments**
URL: <https://www.genetec.com/supported-device-list>

#### **NEC Australia - public safety**
URL: <https://www.nec.com.au/>

#### **Idemia (formerly Morpho) Australia**
URL: <https://www.idemia.com/>

#### **Motorola Solutions / Avigilon Australia**
URL: <https://www.avigilon.com/>

#### **BriefCam (now part of Milestone)**
Video analytics layered over existing camera networks, popular with policing and large councils.

URL: <https://www.briefcam.com/>

#### **Acusensus**
Australian-founded analytics vendor; dominant in NSW and Vic mobile phone detection rollouts. Grew out of UNSW research.

URL: <https://acusensus.com/>

### 6.2 Hikvision and Dahua

#### **Department of Defence removal of Hikvision and Dahua cameras**
A 2023 audit identified more than 900 Chinese-made cameras across 250 federal sites. Defence and other agencies removed them. There is no formal nationwide ban; private use remains lawful.

URL: <https://ipvm.com/reports/aus-hikua-federal-ban>

**Search tips:** ABC, The Register, and IPVM all carried detailed reporting; the original audit was disclosed by Senator Paterson in February 2023. Use ParlInfo to find the parliamentary questions on notice that produced the data.

### 6.3 Federal biometric vendors

#### **National Driver Licence Facial Recognition Solution (Fujitsu contract)**
Fujitsu reportedly holds the operating contract until 2026. Western Australia was set to be the first state with licence images in the system.

**Search tips:** Use AusTender (https://www.tenders.gov.au/) and search "NDLFRS", "facial verification service", "face matching". Cross-reference with iTnews and Biometric Update reporting.

#### **AusTender - federal contracts search**
URL: <https://www.tenders.gov.au/cn/search>

**What's accessible:** Every federal contract above the reporting threshold is published here. Includes Bureau of Meteorology CCTV standing offer; Home Affairs video surveillance equipment panels; Defence and ABF biometric panels.

**Search tips:** Use precise terms: "facial recognition", "CCTV", "video surveillance", "biometric". Filter by agency. Example: `CCTV AND Defence`.

**Limits:** Many descriptions are kept generic. For details, follow up with FOI to the contracting agency.

---

## 7. Law and regulation

### 7.1 Federal

#### **Privacy Act 1988 (Cth)**
URL: <https://www.legislation.gov.au/C2004A03712/latest>

#### **Privacy and Other Legislation Amendment Act 2024**
Implements 23 of the recommendations from the Privacy Act Review, including a children's online privacy code framework and a new statutory tort for serious invasions of privacy.

URL: <https://www.legislation.gov.au/>

**Search tips:** Search "Privacy and Other Legislation Amendment" on the Federal Register.

#### **Attorney-General's Department - Privacy Act review materials**
URL: <https://www.ag.gov.au/rights-and-protections/privacy>

### 7.2 State surveillance devices laws

#### **Surveillance Devices Act 1998 (WA)**
URL: <https://www.legislation.wa.gov.au/legislation/statutes.nsf/main_mrtitle_946_homepage.html>

#### **Surveillance Devices Act 2007 (NSW)**
URL: <https://legislation.nsw.gov.au/view/whole/html/inforce/current/act-2007-064>

#### **Surveillance Devices Act 1999 (Vic)**
URL: <https://www.legislation.vic.gov.au/in-force/acts/surveillance-devices-act-1999>

#### **Police Powers and Responsibilities Act 2000 (Qld) - surveillance device chapters**
URL: <https://www.legislation.qld.gov.au/view/html/inforce/current/act-2000-005>

#### **Surveillance Devices Act 2016 (SA)**
URL: <https://www.legislation.sa.gov.au/__legislation/lz/c/a/surveillance%20devices%20act%202016/current/2016.40.auth.pdf>

#### **Listening Devices Act 1991 (Tas)**
URL: <https://www.legislation.tas.gov.au/view/html/inforce/current/act-1991-098>

#### **Surveillance Devices Act 2007 (NT)**
URL: <https://legislation.nt.gov.au/Legislation/SURVEILLANCE-DEVICES-ACT-2007>

#### **Listening Devices Act 1992 (ACT)**
URL: <https://www.legislation.act.gov.au/a/1992-2/>

### 7.3 NSW workplace CCTV

#### **Workplace Surveillance Act 2005 (NSW)**
URL: <https://legislation.nsw.gov.au/view/whole/html/inforce/current/act-2005-047>

### 7.4 Victorian privacy law

#### **Privacy and Data Protection Act 2014 (Vic)**
URL: <https://www.legislation.vic.gov.au/in-force/acts/privacy-and-data-protection-act-2014>

#### **OVIC - Guiding Principles for Surveillance**
URL: <https://ovic.vic.gov.au/privacy/resources-for-organisations/guiding-principles-for-surveillance/>

**What's accessible:** OVIC's best-practice framework for surveillance, including a privacy impact assessment template for camera deployments.

#### **OVIC - Biometrics and Privacy guidance**
URL: <https://ovic.vic.gov.au/privacy/resources-for-organisations/biometrics-and-privacy-issues-and-challenges/>

### 7.5 Critical infrastructure

#### **Cyber and Infrastructure Security Centre - SOCI Act 2018**
URL: <https://www.cisc.gov.au/legislation-regulation-and-compliance/soci-act-2018>

**What's accessible:** Plain-language explanation of the Security of Critical Infrastructure Act, the 11 sectors covered, the cyber incident reporting timeline (12 hours for significant impact, 72 for relevant impact), and risk management program duties. Relevant where surveillance footage is held in regulated data centres.

### 7.6 Queensland - Invasion of Privacy Act 1971

#### **Invasion of Privacy Act 1971 (Qld)**
URL: <https://www.legislation.qld.gov.au/view/html/inforce/current/act-1971-022>

**What's accessible:** Queensland has no dedicated workplace surveillance Act. CCTV in Queensland workplaces is regulated fragmentarily via this Act and general employment law. The Act covers listening devices but not visual surveillance as comprehensively as the NSW workplace regime.

### 7.7 Workplace surveillance - state comparative table

NSW is the only Australian state with a standalone Workplace Surveillance Act. Other states rely on a patchwork of surveillance devices acts, privacy laws, and common law.

| State | Dedicated workplace surveillance law | Primary legislation | Notes |
|---|---|---|---|
| NSW | Yes | Workplace Surveillance Act 2005 | Covers camera, computer, and tracking surveillance. Requires written notice to employees (14 days for overt) or court authorisation (covert). |
| Vic | No | Surveillance Devices Act 1999 + Privacy and Data Protection Act 2014 | No specific workplace act. General surveillance device rules apply. |
| Qld | No | Invasion of Privacy Act 1971 | Covers listening devices. Visual surveillance in workplaces largely unregulated. |
| WA | No | Surveillance Devices Act 1998 | No dedicated workplace provisions. |
| SA | No | Surveillance Devices Act 2016 | No dedicated workplace act. |
| Tas | No | Listening Devices Act 1991 | No dedicated workplace act. |
| ACT | No | Listening Devices Act 1992 | No dedicated workplace act. |
| NT | No | Surveillance Devices Act 2007 | No dedicated workplace act. |

**Why it matters:** In NSW, a workplace camera without the required notice may breach the Workplace Surveillance Act. In other states, the same camera may be lawful under general surveillance devices law (which typically only prohibits recording in clearly private spaces like bathrooms). This is a significant jurisdictional difference that matters for employment lawyers, HR, and anyone bringing a complaint.

### 7.8 CCTV signage requirements

Australian privacy law (APP 5) requires "reasonable notice" of surveillance, but the specifics vary by state and context.

#### **Federal OAIC guidance on APP 5 (notification)**
URL: <https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-5-app-5-notification>

**What's accessible:** OAIC's guidance on what constitutes reasonable notice. Not prescriptive about size or wording.

**State signage position (high level):**

| State | Specific signage law | Where notice is required | Source |
|---|---|---|---|
| NSW | No specific public CCTV signage law | Reliance on OAIC guidance + common law | OAIC APP 5 |
| Vic | Surveillance Devices Act 1999 (Vic) | See Part 2 Division 2 on optical surveillance devices; consent / notice required in many private settings | Act linked at 7.2 |
| Qld | Invasion of Privacy Act 1971 (mainly audio) | Visual surveillance signage not explicitly required by statute | Act linked at 7.6 |
| WA | Surveillance Devices Act 1998 (WA) | See provisions on optical surveillance and circumstances requiring consent | Act linked at 7.2 |
| SA | No specific signage law | General surveillance devices act applies | Act linked at 7.2 |
| Tas | No specific signage law | Listening Devices Act covers audio | Act linked at 7.2 |
| ACT | No specific signage law | Listening Devices Act covers audio | Act linked at 7.2 |
| NT | No specific signage law | General surveillance devices act | Act linked at 7.2 |

Section numbers in surveillance devices acts shift with amendments. Always verify the current section against the live Act text rather than relying on a fixed section reference.

**Private property (shopping centres, car parks):** No state explicitly requires CCTV signage at every entry, but failure to provide notice may breach APP 5. Most large operators (Westfield, Vicinity, Wilson Parking, Secure Parking) include notice on their terms of entry or privacy policies, which is treated as satisfying "reasonable notice" under OAIC interpretation.

**Why it matters:** A camera without visible signage may be unlawful or at least challengeable. Activists, journalists, and privacy advocates use signage absence as a complaint trigger to the OAIC or state privacy regulator.

---

## 8. Connection to data centre infrastructure

### 8.1 Sovereign cloud arrangements

#### **Hosting Certification Framework - Digital Transformation Agency**
The federal framework that certifies hosting providers as "Certified" or "Strategic". AWS, Sliced Tech, Vault Cloud and AUCloud were among the first wave of strategically certified providers.

URL: <https://www.dta.gov.au/our-projects/hosting-strategy>

### 8.2 Defence-grade hosting

#### **Vault Cloud - government hosting**
Vault was the first cloud provider to obtain ASD certification for classified workloads. Hosts Defence and NSW Government workloads.

URL: <https://vaultcloud.com.au/government-cloud/>

#### **Macquarie Government - sovereign cloud**
Macquarie Technology Group received a \$200m NRFC investment in 2026 to expand sovereign cloud, AI cyber and sovereign data facilities for Defence and government.

URL: <https://www.macquariegovernment.com/glossary/sovereign-cloud/>

#### **Sliced Tech**
URL: <https://slicedtech.com.au/>

### 8.3 Hyperscaler IRAP

#### **Microsoft Azure IRAP assessment summary**
URL: <https://learn.microsoft.com/en-us/azure/compliance/offerings/offering-australia-irap>

**What's accessible:** Lists Azure services assessed against the Information Security Manual at OFFICIAL: Sensitive and PROTECTED levels.

#### **AWS IRAP compliance page**
URL: <https://aws.amazon.com/compliance/irap/>

#### **Cyber.gov.au - Information Security Manual**
URL: <https://www.cyber.gov.au/resources-business-and-government/essential-cybersecurity/ism>

### 8.4 Data centre physical security camera networks

Data centres (NEXTDC, Equinix, CDC, AirTrunk, Macquarie Telecom, Vocus) operate their own extensive CCTV networks. These are private, not public, and their coverage areas often extend into surrounding streets via perimeter cameras trained on loading docks, fences, and vehicle gates.

No public register exists for data centre perimeter cameras. To infer a data centre's camera footprint:

- **Council DA documents.** Security management plans attached to DAs (see the data centre source map, sections 2 and 6) sometimes include camera placement diagrams. Look for "Security Plan", "CCTV coverage", "perimeter surveillance".
- **EPA licences** (see data centre source map, section 11). Backup generator licences sometimes reference camera-monitored generator enclosures.
- **Google Earth historical imagery.** Perimeter cameras are often visible as small white domes on poles at the property line. Compare across years.
- **ASIC company search.** Building management subsidiaries may have their own CCTV policies.

**Cross-reference with this surveillance map:** If you are researching a data centre site from the sibling document, use Step 5 (council DA portal) and Step 11 (Wayback Machine) from that document's methodology to locate security management plans that may disclose camera locations and retention policies.

---

## 9. Civil society and oversight

#### **Digital Rights Watch**
URL: <https://digitalrightswatch.org.au/>

**Search tips:** Useful entry pages: <https://digitalrightswatch.org.au/campaigns/ban-facial-recognition/> and <https://digitalrightswatch.org.au/tag/facial-recognition/>.

#### **Electronic Frontiers Australia**
URL: <https://efa.org.au/>

#### **EFA submissions and publications**
URL: <https://efa.org.au/our-work/submissions/>

#### **Australian Privacy Foundation**
URL: <https://privacy.org.au/>

#### **APF papers and submissions**
URL: <https://www.privacy.org.au/Papers/> and <https://privacy.org.au/category/submissions/>

#### **Salinger Privacy blog**
Professional privacy commentary from Anna Johnston and team. Often the first detailed Australian analysis of new OAIC determinations.

URL: <https://www.salingerprivacy.com.au/blog/>

**What's accessible:** Free blog content; commercial training and advisory services are paid.

#### **Liberty Victoria**
URL: <https://libertyvictoria.org.au/>

**Search tips:** Their page on the right to privacy is at <https://libertyvictoria.org.au/right-to-privacy-and-freedom-from-surveillance/>.

#### **NSW Council for Civil Liberties**
URL: <https://www.nswccl.org.au/>

#### **NSWCCL submissions archive**
URL: <https://www.nswccl.org.au/nswccl_submissions>

#### **Queensland Council for Civil Liberties**
URL: <https://www.qccl.org.au/>

#### **South Australian Council for Civil Liberties**
URL: <https://www.sacouncilforcivilliberties.org.au/>

---

## 10. Independent press and trade press

#### **iTnews**
URL: <https://www.itnews.com.au/>

**Search tips:** Search "facial recognition", "CCTV", "ANPR", agency names. Some articles are behind a soft registration wall.

#### **InnovationAus**
URL: <https://www.innovationaus.com/>

**Limits:** Some content is subscriber-only.

#### **The Mandarin**
URL: <https://www.themandarin.com.au/>

**Limits:** Premium long-form content is behind a paywall.

#### **Crikey**
URL: <https://www.crikey.com.au/>

**Limits:** Paywalled.

#### **The Saturday Paper**
URL: <https://www.thesaturdaypaper.com.au/>

**Limits:** Paywalled.

#### **Right to Know (Australian FOI requests)**
URL: <https://www.righttoknow.org.au/>

**What's accessible:** Public archive of FOI requests and responses. Useful for finding what others have already asked about CCTV, ANPR or facial recognition.

---

## 11. Methodology - identifying a camera you see in public

### Step 1. Capture evidence on the spot
- Photograph the pole or housing including any visible asset numbers, attribution stickers, council logos, branding, model numbers.
- Note the location precisely: street, nearest property number, GPS pin if possible.
- Note the orientation of the camera (where it points).

### Step 2. Visual identification
- Dome cameras on streetlight poles: typically council or police public-place CCTV.
- Long, rectangular cameras with infrared illuminators on overhead gantries: most likely ANPR (police, transport, or tolling).
- Short, fixed cameras on traffic poles pointing downward at lanes: traffic management CCTV.
- Cameras with flash housings on overhead gantries: enforcement (red-light or point-to-point speed).
- Downward-facing cameras at head height: mobile phone detection.
- Solar-panel topped temporary cameras: mobile council or police CCTV.

### Step 3. Council CCTV register check
- WA: search Cam-Map WA at <https://cam-mapwa.police.wa.gov.au/>. Premier's Circular 2025/03 means most public sector cameras should be on the register.
- City of Perth open data: <https://geohub-perth.opendata.arcgis.com/datasets/perth::security-cameras-2/about>.
- City of Sydney: <https://data.cityofsydney.nsw.gov.au/maps/street-safety-cameras>.
- City of Melbourne: <https://www.melbourne.vic.gov.au/safe-city-cameras>.
- Brisbane: <https://www.brisbane.qld.gov.au/community-support-and-safety/health-and-safety/safety-camera-network-closed-circuit-television-footage>.
- Other councils: search "[council name] CCTV register" or "CCTV code of practice".

### Step 4. State transport authority
- WA: Main Roads traffic map <https://trafficmap.mainroads.wa.gov.au/>.
- NSW: <https://www.transport.nsw.gov.au/news-and-events/reports-and-publications/nsw-average-speed-camera-map> and the Live Traffic NSW site.
- Vic: <https://www.vic.gov.au/find-road-safety-camera> and <https://transport.vic.gov.au/road-and-active-transport/business/road-and-traffic-management/traffic-cameras-and-cctv>.
- Qld: <https://www.tmr.qld.gov.au/cameras>.
- SA: <https://www.dit.sa.gov.au/towardszerotogether/safer_speeds/average_speed_safety_camera> and <https://dit.sa.gov.au/__data/assets/pdf_file/0005/112838/Safety_Camera_Locations.pdf>.
- Tas: <https://www.transport.tas.gov.au/managing_the_roads/traffic-cameras>.

### Step 5. State police program disclosures
- WA: <https://www.police.wa.gov.au/About-Us/News> (search "ANPR", "Live ANPR").
- Vic: <https://www.police.vic.gov.au/road-safety-cameras>.
- Qld: <https://www.police.qld.gov.au/safety-and-preventing-crime/community-camera-alliance>.
- ACT: <https://police.act.gov.au/about-us/annual-reports>.
- NT: <https://pfes.nt.gov.au/police/community-safety/cctv>.

### Step 6. AusTender check
Search <https://www.tenders.gov.au/cn/search> for recent contracts. Useful queries:
- "[suburb name] CCTV"
- "[council name] CCTV"
- Vendor names: Genetec, Avigilon, NEC, BriefCam, Motorola, Acusensus.

### Step 7. Lodge an FOI / GIPA / RTI request
If still unidentified, lodge a written information request to the local council asking what cameras exist at that exact address and who owns them. See Appendix A for a template.

- Commonwealth FOI: <https://www.oaic.gov.au/freedom-of-information>.
- NSW (GIPA): <https://www.ipc.nsw.gov.au/>. Lodge with the relevant council. \$30 application fee, 20 working days.
- Victoria (FOI): <https://ovic.vic.gov.au/freedom-of-information/>.
- Queensland (Right to Information): <https://www.oic.qld.gov.au/>.
- WA (FOI): <https://www.foi.wa.gov.au/>. \$30 application fee for personal-information requests; non-personal can be higher.
- SA (FOI): <https://archives.sa.gov.au/freedom-of-information>.
- Tasmania (Right to Information): <https://www.ombudsman.tas.gov.au/right-to-information>.
- ACT (FOI): <https://www.act.gov.au/>.
- NT (Information Act): <https://infocomm.nt.gov.au/>.

For practical templates and a public archive of past responses, use <https://www.righttoknow.org.au/>.

### Step 8. If the camera is private (shopping centre, car park, business)
- Look for the privacy notice or signage at the entry. Australian privacy law generally requires reasonable notice (see section 7.8).
- For large operators check the corporate privacy policy: Westfield (Scentre Group), Vicinity, Stockland, GPT.
- For car parks, see Wilson Parking and Secure Parking terms of entry pages cited above.
- For office towers, check the building manager's privacy policy (Dexus, Mirvac, GPT, Charter Hall, JLL, CBRE).
- For casinos, see section 5.6.
- Where you suspect biometric (face or gait) processing, lodge a complaint with the OAIC at <https://www.oaic.gov.au/privacy/privacy-complaints>.

---

## Appendix A. Sample FOI request for CCTV locations

Use this template for a state FOI / GIPA / RTI request to a council or police agency. Adjust scope based on what you already know - a single street address narrows nicely, a whole suburb will usually exceed the practical refusal limit, so narrow first.

```
[Agency name]
[Address]

[Date]

Freedom of Information request

Dear FOI Officer,

Under the [insert relevant Act: GIPA Act 2009 (NSW) / FOI Act 1982 (Cth)
/ Right to Information Act 2009 (Qld) / FOI Act 1992 (WA) / FOI Act 1991
(SA) / RTI Act 2009 (Tas) / FOI Act 1989 (ACT) / Information Act 2002
(NT)], I request access to the following documents:

1. The number and locations of all CCTV cameras operated or controlled
   by [agency name] within [suburb / postcode / specific address],
   including:
   - street address or lot/plan for each camera
   - mounting type (e.g. pole, building, trailer)
   - orientation (direction of capture)
   - any camera identifiers (asset numbers, serial numbers)

2. Any policy, code of practice, or operational procedure governing
   the use of these cameras, including:
   - retention period for footage
   - access controls (who can view footage)
   - disclosure protocols, including with third parties such as police

3. Any agreements or memoranda of understanding between [agency name]
   and third parties (including private shopping centres, transport
   operators, or other government agencies) for the sharing of CCTV
   footage or camera access.

4. The total number of requests for footage received from police or
   other agencies in the last financial year, and the number of times
   footage was disclosed.

I request that fees be waived on the basis that this request is in the
public interest and relates to the exercise of public functions in a
matter of significant community concern (surveillance in public places).

Please send responses in an accessible format (PDF or CSV).

Yours sincerely,
[Your name]
[Your email]
[Your phone]
```

**Past examples on Right to Know:** Search <https://www.righttoknow.org.au/> for similar requests using terms like "CCTV locations", "council cameras", or "ANPR".

---

## Where to read the primary sources

| Source | Where | What it provides |
|---|---|---|
| Office of the Australian Information Commissioner | oaic.gov.au | Privacy regulator, OAIC determinations on facial recognition |
| Surveillance Devices Act 2004 (Cth) | legislation.gov.au | Federal law enforcement surveillance |
| State Surveillance Devices Acts | legislation.[state].gov.au | NSW 2007, VIC 1999, QLD listening only, WA 1998, SA 2016, TAS 2005, ACT 2010, NT 2007 |
| Australian Federal Police | afp.gov.au | Federal policing surveillance practices |
| State police agencies | police.[state].gov.au | State CCTV and body-worn camera programs |
| Department of Home Affairs | homeaffairs.gov.au | Identity matching framework, ANPR, biometrics |
| Identity Verification Services Act 2023 | legislation.gov.au | Federal face-matching statute |
| Australian Human Rights Commission | humanrights.gov.au | Anti-discrimination, surveillance and rights |
| eSafety Commissioner | esafety.gov.au | Image-based abuse, tech-facilitated surveillance |
| Productivity Commission - Data and Digital Platforms inquiries | pc.gov.au | Independent analysis of surveillance economy |
| Office of the Victorian Information Commissioner | ovic.vic.gov.au | Victorian public sector surveillance oversight |
| AustLII | austlii.edu.au | Surveillance device case law |
| Digital Rights Watch | digitalrightswatch.org.au | NGO surveillance research and advocacy |
| Civil Liberties Australia | cla.asn.au | Civil liberties advocacy |
| Australian Privacy Foundation | privacy.org.au | Privacy advocacy and research |

## Known gaps and workarounds

The following could not be verified within scope or are not public. Inference from indirect sources (marked accordingly) is the only route.

| Gap | Why not public / not verified | Workaround |
|---|---|---|
| Victoria Police "LAPSCAN" ANPR | No current primary source under that name. May be historical or internal-only. | FOI to Victoria Police. Use the 2024 to 2028 Road Safety Strategy as the substantive source. Search iTnews and InnovationAus for references. |
| NSW Police Capability Realisation Program | No dedicated public program page. Budget documents and trade press only. | FOI to NSW Police. Search budget estimates via ParlInfo (questions on notice). |
| Hikvision and Dahua federal ban status | No formal nationwide legislation. Federal agencies removed cameras after the 2023 audit; private use remains lawful. | ABC, The Register, IPVM reporting. Senate Estimates Questions on Notice (search ParlInfo for "Hikvision" plus "Paterson"). |
| Vendor contract details (NEC, Idemia, Avigilon, Genetec, BriefCam, Acusensus) | AusTender gives contract value but descriptions are often generic ("security equipment", "video management system"). | FOI to the contracting agency for the statement of work. Cross-reference with trade press. |
| Commercial building camera locations | No public register. Building-specific security plans are confidential. | For government-tenanted buildings: FOI to the landlord agency (Property NSW, Development Victoria, Department of Finance). For private buildings: unlikely to be disclosed. |
| Data centre perimeter cameras | Private property; no public register. | Council DA security management plans (often partially redacted attachments). Google Earth historical imagery. |
| Ring Australia police data-sharing | Ring's "Neighbors" portal is not active in Australia. The global app was retired in 2024. | No direct workaround. Police must request footage individually under normal FOI or warrant. |
| Facial recognition accuracy rates | Not published by vendors (NEC, Idemia) or user agencies (ABF, state police). | FOI to user agency. Trade press occasionally obtains leaked test data. |
| Biometric retention periods (NDLFRS) | Not published. The NDLFRS is operational but retention not disclosed. | FOI to the Department of Home Affairs. |
| Casino exclusion biometric database scope | Not public. Each casino runs its own database under licence conditions. | Submissions to royal commissions (Bell, Finkelstein, Owen) contain partial detail. Salinger Privacy and Digital Rights Watch occasionally publish analysis. |

---

## Editorial notes on this document

This document intentionally excludes:

- **Press summaries.** Every leaf is a primary source you can open and search yourself.
- **Mainstream news as primary citation.** ABC, The Saturday Paper, and similar appear only where they have published material that primary sources confirm.
- **Commercial intelligence reports.** No paywalled vendor research or proprietary databases.
- **Inference presented as fact.** Where a claim is probable but not confirmed, it is flagged as inference.

If you find a broken link, paste the page title into a search engine or use the Wayback Machine at <https://web.archive.org/>. Government and agency URL structures change without notice; the underlying records usually still exist.
