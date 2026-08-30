# Net Zero and Surveillance in Australia

A source-mapped guide to where Australia's climate transition generates data about households, buildings, vehicles, land, and corporate operations. Sibling document to the data-centre, surveillance-camera, identity, energy-grid-telemetry, workplace-surveillance, and legal-framework references in this folder.

## Abbreviation key

| Acronym | Meaning |
|---|---|
| CER | Clean Energy Regulator |
| NGER | National Greenhouse and Energy Reporting |
| ACCU | Australian Carbon Credit Unit |
| SMC | Safeguard Mechanism Credit |
| ANREU | Australian National Registry of Emissions Units |
| NABERS | National Australian Built Environment Rating System |
| BEEC | Building Energy Efficiency Certificate |
| BASIX | Building Sustainability Index (NSW) |
| EER | Energy Efficiency Rating (ACT) |
| VEU | Victorian Energy Upgrades |
| VEEC | Victorian Energy Efficiency Certificate |
| ESS | Energy Savings Scheme (NSW) |
| PDRS | Peak Demand Reduction Scheme (NSW) |
| EEIS | Energy Efficiency Improvement Scheme (ACT) |
| REPS | Retailer Energy Productivity Scheme (SA) |
| HEUF | Household Energy Upgrades Fund |
| NMI | National Meter Identifier |
| DER | Distributed Energy Resources |
| CDR | Consumer Data Right |
| WDRM | Wholesale Demand Response Mechanism |
| TCU | Telematics Control Unit |
| ADR | Australian Design Rule |
| NVIS | National Vegetation Information System |
| TERN | Terrestrial Ecosystem Research Network |
| DEA | Digital Earth Australia |
| AGEIS | Australian Greenhouse Emissions Information System |
| NGIS | National Groundwater Information System |
| MDBA | Murray-Darling Basin Authority |
| BMS | Building Management System |
| NatHERS | Nationwide House Energy Rating Scheme |
| NCC | National Construction Code |
| CCA | Climate Change Authority |
| CAIC | Carbon Abatement Integrity Committee |
| NER | National Electricity Rules |
| AEMC | Australian Energy Market Commission |
| AEMO | Australian Energy Market Operator |
| FOI | Freedom of Information |

## See also in this folder

- `energy-grid-telemetry-au.md` - smart meter interval data, AEMO market data, police access to telemetry
- `surveillance-cameras-au.md` - CCTV at EV charging sites, council EV infrastructure
- `identity-au.md` - proof-of-identity for ACCU project lodgement, ASIC director ID linkage
- `data-centres-au.md` - hosting of CER, AEMO, and carbon accounting platforms
- `workplace-surveillance-au.md` - employee commute survey and badge swipe data for Scope 3
- `legal-framework-au.md` - Privacy Act, Telecommunications Act, state police powers, FOI

This is a map, not a polemic. Climate policy produces a great deal of public-interest transparency data, and a great deal of personal and operational data held under privacy or commercial-in-confidence rules. The point of this document is to mark where each layer lives and who can reach it.

Verification note: URLs in this document point to the canonical regulator or scheme home pages and known public-register entry points. Some deep PDF and direct register-search URLs were not independently verified in this session because of network-fetch restrictions, so they are linked at the parent landing page where the regulator's site search will surface the document. Items I could not confirm by direct fetch are flagged in section 14.

---

## 1. Federal climate reporting and registries

### 1.1 Clean Energy Regulator (CER)

#### **Clean Energy Regulator home**
The federal regulator administering the Renewable Energy Target, Safeguard Mechanism, Australian Carbon Credit Unit (ACCU) scheme, Safeguard Mechanism Credits, the National Greenhouse and Energy Reporting (NGER) scheme, and the Australian Carbon Exchange.

URL: <https://cleanenergyregulator.gov.au/>

**What's accessible:** scheme rules, public registers, annual data, the Quarterly Carbon Market Reports, legislative instruments.

**Search tips:** the site's left-hand navigation is split by scheme. Each scheme has a "data and reports" or "registers" sub-page. Use the "Search the website" box for specific entity names.

**Limits:** facility-level emissions are published but operational data, internal monitoring, and supply-chain detail are not.

#### **National Greenhouse and Energy Reporting (NGER) public register**
Mandatory annual emissions, energy production, and energy consumption reporting for corporate groups above NGER thresholds.

URL: <https://cleanenergyregulator.gov.au/NGER/National%20greenhouse%20and%20energy%20reporting%20data>

**What's accessible:** the names of registered corporations, designated officers, controlling corporations, total Scope 1 and Scope 2 emissions, net energy consumption, and net energy production at the corporate-group level. Facility-level emissions and energy data are published annually for facilities above the publication thresholds.

**Search tips:** download the annual "Greenhouse and energy information" CSV. The "Liable entities under the safeguard mechanism" page lists each safeguard facility with baseline, emissions, and any SMCs issued or ACCUs surrendered.

**Limits:** Scope 3 emissions are not published under NGER. Site-specific monitoring methods, continuous emissions monitoring data, and audit reports are not in the public register.

#### **Safeguard Mechanism**
The federal cap-and-baseline regime for facilities emitting more than 100,000 tCO2-e per year.

URL: <https://cleanenergyregulator.gov.au/NGER/The-safeguard-mechanism>

**What's accessible:** facility names, baselines, headline emissions, surrendered ACCUs, issued Safeguard Mechanism Credits (SMCs), and exemptions.

**Search tips:** the "Safeguard facility data" table is published annually. SMC issuance is itemised in the SMC register linked from the same page.

**Baseline setting documents:** For each Safeguard facility, the baseline calculation is not public by default. The CER may publish redacted versions if not commercially sensitive. Section 24 of the NGER Act allows the CER to withhold protected information. FOI to the CER is the workaround for unredacted or non-published baselines.

**Limits:** detailed abatement pathways and confidential business information held under section 24 of the NGER Act are redacted.

#### **Australian Carbon Credit Units (ACCUs) project register**
The public register of every project issued ACCUs under the ACCU Scheme.

URL: <https://cleanenergyregulator.gov.au/OSR/ANREU/ACCU-register>

**What's accessible:** project ID, project name, proponent name, method (e.g. human-induced regeneration, savanna burning, soil carbon), state, approximate location (region or local government area), area, crediting period, and ACCUs issued. Project area maps are available for many projects through the linked "Emissions Reduction Fund project register" map view.

**Search tips:** the Emissions Reduction Fund / ACCU project map shows polygons for many vegetation and soil projects. Cross-reference proponent names with ASIC company search and with the National Native Title Register where projects sit on Indigenous land.

**Limits:** exact farm-level coordinates are usually shown at parcel scale, not paddock scale. Carbon estimation area boundaries for individual sub-projects are not all public.

#### **Emissions Reduction Fund project register**
Legacy and ongoing project list for ERF and ACCU Scheme.

URL: <https://cleanenergyregulator.gov.au/ERF/project-and-contracts-registers>

**What's accessible:** contracts between the Commonwealth and project proponents, contracted volumes, delivery schedule, and contract prices for fixed-price legacy contracts.

**Search tips:** the "ERF project register" CSV download is the cleanest dataset. Filter by method to find soil-carbon, vegetation, landfill-gas, or savanna projects.

**Limits:** spot prices on the Australian Carbon Exchange are aggregated, not transaction-level.

#### **Australian National Registry of Emissions Units (ANREU)**
The electronic registry holding ACCUs, Kyoto units, and SMCs.

URL: <https://cleanenergyregulator.gov.au/OSR/ANREU>

**What's accessible:** account holder lists (where holders consent to publication), aggregate holdings, and the unit transaction register at scheme level.

**Search tips:** the quarterly Carbon Market Reports summarise trade volumes and holdings by holder type.

**Limits:** individual account balances are not public by default. Transaction-level data linking buyer and seller is generally not published.

#### **Post-Chubb reforms and the Carbon Abatement Integrity Committee**
The Chubb Review (March 2023, Hon Ian Chubb AC) made recommendations on ACCU integrity. The government implemented most recommendations through amendments to the Carbon Credits (Carbon Farming Initiative) Act 2011 passed in 2024. The reforms established the Carbon Abatement Integrity Committee (CAIC), an independent statutory body that reviews method integrity and publishes recommendations.

URL: <https://cleanenergyregulator.gov.au/ACCU-Scheme/About-the-ACCU-Scheme/Independent-Accreditation>

**What's accessible:** CAIC method reviews, public recommendations, and the government's response to the Chubb Review.

**Limits:** CAIC does not publish project-level audit data. Verify the exact amending Act title on the Federal Register of Legislation before citing in published work.

### 1.2 Climate Active

#### **Climate Active certification register**
Federal voluntary certification for "carbon neutral" claims on organisations, products, services, events, buildings, and precincts.

URL: <https://www.climateactive.org.au/buy-climate-active/certified-brands>

**What's accessible:** every certified entity, the public disclosure summary (PDS) for each year, the inventory boundary, total emissions claimed, and the offsets retired against the claim including offset registry, project name, and vintage.

**Search tips:** the "Certified brands" search box accepts company names and brand names. Each entity page links to the year-by-year PDS PDFs which list offset projects.

**Limits:** Scope 3 boundary choices are made by the certified entity within rule limits. Underlying activity data is not published.

### 1.3 Climate Change Authority

#### **Climate Change Authority (CCA)**
Independent statutory body providing advice to government on emissions reduction targets, sectoral pathways, and policy effectiveness.

URL: <https://www.climatechangeauthority.gov.au/>

**What's accessible:** Annual progress reports, sectoral pathway reviews (electricity, transport, industry, agriculture, land, waste), method assessments, and public consultation submissions.

**Search tips:** the "Publications" page indexes all reports. The "Sector pathways" section contains granular analysis not in CER operational data.

**Limits:** The CCA advises; it does not administer schemes or hold project-level data.

### 1.4 GreenPower

#### **GreenPower**
Federal-state accredited voluntary renewable energy purchasing program. Households and businesses can purchase accredited renewable electricity (the GreenPower product) from participating retailers.

URL: <https://www.greenpower.gov.au/>

**What's accessible:** program rules, accredited product list, annual scheme reports, and the list of participating retailers.

**Search tips:** The "For households" and "For business" pages explain the product. The annual "GreenPower Performance Report" contains aggregated data on how many customers and how much load is covered.

**Limits:** Individual customer lists (which households or businesses have chosen a GreenPower product) are held by retailers and subject to the Privacy Act. No public register of GreenPower customers exists. Retailer-held GreenPower customer lists are a behavioural signal (willingness to pay premium for renewable energy).

---

## 2. Corporate climate disclosures

### 2.1 Mandatory climate disclosures

#### **Treasury - climate-related financial disclosures**
The federal policy hub for the mandatory disclosure regime legislated through the Treasury Laws Amendment (Financial Market Infrastructure and Other Measures) Act 2024.

URL: <https://treasury.gov.au/policy-topics/climate-change/sustainable-finance>

**What's accessible:** the consultation papers, response summary, exposure draft legislation, and final policy decisions. The Sustainable Finance hub indexes the rolling work.

**Search tips:** look for "Climate-related financial disclosure" and "Group 1, Group 2, Group 3" entity thresholds. Group 1 reporting started for financial years commencing on or after 1 January 2025.

**Limits:** Treasury sets policy, ASIC enforces. Look to ASIC for filed reports.

#### **AASB S2 Climate-related Disclosures**
The Australian Accounting Standards Board standard implementing IFRS S2 in Australia.

URL: <https://aasb.gov.au/standards-list/?tax-aasb-standard-type=sustainability-reporting-standards>

**What's accessible:** the full standard, basis for conclusions, illustrative examples, and any Australian-specific modifications.

**Search tips:** the AASB site lists AASB S1 (general sustainability disclosures) and AASB S2 (climate). Look for the "Compiled" version for the in-force text.

**Limits:** standard text only. Compliance reports are filed with ASIC under the Corporations Act.

#### **ASIC - sustainability reporting**
ASIC oversees climate-related disclosures filed under Chapter 2M of the Corporations Act.

URL: <https://asic.gov.au/regulatory-resources/sustainability-reporting/>

**What's accessible:** regulatory guides, the surveillance approach, no-action positions, and information sheets. Filed sustainability reports themselves are lodged with annual financial reports through ASIC's company search.

**Search tips:** for filed reports use <https://connectonline.asic.gov.au/> and search the company. Annual reports and sustainability reports are listed under "Documents". Note that some are pay-walled at the standard ASIC document fee.

**Limits:** the directors' declaration covers reasonable basis for disclosures, but ASIC has signalled a transitional approach to enforcement.

### 2.2 Prudential standards

#### **APRA CPG 229 Climate Change Financial Risks**
Practice guide for banks, insurers, and superannuation trustees on climate financial risk management.

URL: <https://www.apra.gov.au/climate-change-financial-risks>

**What's accessible:** the CPG 229 guidance, the climate vulnerability assessment results for major banks, and APRA's climate risk self-assessment survey aggregate results.

**Search tips:** the APRA "Climate change financial risks" hub indexes CPG 229, the CVA report, and the survey. APRA prudential standards index at <https://www.apra.gov.au/list-of-current-prudential-standards-and-practice-guides> lists CPS 230 (Operational Risk Management), CPS 220 (Risk Management), and others that touch climate.

**Limits:** institution-specific assessments and supervisory letters are not public.

#### **APRA CPS 230 Operational Risk Management**
Cross-sector standard requiring entities to identify and manage operational risks, including climate-related operational risk.

URL: <https://www.apra.gov.au/operational-risk-management-3>

**What's accessible:** the prudential standard, response letters, and FAQs.

**Search tips:** CPS 230 takes effect from 1 July 2025. The standard text is in the "Final" letter on the page.

**Limits:** not a direct climate standard. The intersection sits in service-provider risk and business continuity disclosures.

### 2.3 Voluntary frameworks still in use

#### **TCFD and the ISSB transition**
TCFD recommendations were folded into IFRS S2 in 2024. Many Australian entities published TCFD-aligned reports before the mandatory regime.

URL: <https://www.fsb.org/work-of-the-fsb/financial-innovation-and-structural-change/climate-related-financial-disclosures/>

**What's accessible:** the FSB TCFD status reports and the Australian Sustainable Finance Initiative ASFI Roadmap that referenced TCFD.

**Search tips:** ASIC's REP 593 and later climate-disclosure reports summarise Australian TCFD adoption. Search ASIC publications at <https://asic.gov.au/regulatory-resources/find-a-document/reports/>.

**Limits:** voluntary disclosures vary widely in scope.

---

## 3. Building energy ratings

### 3.1 National schemes

#### **NABERS - National Australian Built Environment Rating System**
Federal-state scheme administered by the NSW Department of Climate Change, Energy, the Environment and Water for the Commonwealth, rating offices, shopping centres, hotels, data centres, apartments, hospitals, and warehouses on energy, water, waste, and indoor environment.

URL: <https://www.nabers.gov.au/>

**What's accessible:** the public ratings register at <https://www.nabers.gov.au/ratings/find-a-rating> lists every current and historic rating: building address, owner or operator, rating type, star rating, certified date, and validity period.

**Search tips:** the register accepts partial-address and suburb searches. Each rating page links to the certificate PDF.

**Limits:** the underlying energy consumption profile is summarised on the certificate but the raw interval data behind the rating is not public.

#### **Commercial Building Disclosure (CBD) and Building Energy Efficiency Certificates (BEEC)**
Federal scheme requiring most office buildings over 1,000 square metres to disclose energy efficiency at sale or lease.

URL: <https://www.cbd.gov.au/>

**What's accessible:** the BEEC register at <https://www.cbd.gov.au/program-publications/buildings-rated-and-disclosed> lists building address, NABERS energy rating, tenancy lighting assessment, and certificate validity.

**Search tips:** download the "Buildings rated and disclosed" CSV for bulk analysis.

**Limits:** does not cover non-office commercial property or buildings below threshold.

#### **Building Management System (BMS) data for commercial buildings**
NABERS rating is an annual snapshot. The live BMS data (temperature setpoints, zone occupancy, equipment runtime, real-time energy use) is held by the building owner or facility manager. For government-owned buildings (Commonwealth, state, or local government), BMS logs may be accessible through FOI.

**What to look for:** FOI requests to the landlord agency (e.g., Property and Development NSW, Development Victoria, individual federal agencies) for "BMS trend logs for [building address] for [date range]". Private building owners are not subject to FOI; their BMS data is held under the Privacy Act only if it contains personal information.

**Limits:** No public register of BMS data exists.

#### **Council energy benchmarking**
Unlike New York City (Local Law 84 of 2009) or other US and European cities, no Australian council has adopted a mandatory annual energy and water benchmarking ordinance for commercial buildings. The closest Australian equivalents are:

- NABERS (national, mandatory for office buildings over 1,000sqm at point of sale or lease)
- BEEC (national, same trigger)
- Voluntary council programs - City of Sydney's Better Buildings Partnership (industry collaboration, not mandatory), City of Melbourne's Zero Carbon Melbourne (voluntary targets), City of Perth's Climate Action Plan (voluntary reporting)

Environmental Upgrade Agreements (EUAs) under the Local Government Act 1993 (NSW) and equivalent legislation in other states allow councils to finance building upgrades through council rates, but these are financing mechanisms, not benchmarking or disclosure regimes. No Australian council publishes a building-by-building energy performance register equivalent to NYC's. Researchers seeking building-level commercial energy data in Australia should rely on NABERS and BEEC registers (national, public) and, for government-owned buildings, FOI to the relevant state or federal property agency.

### 3.2 State schemes

#### **BASIX - Building Sustainability Index (NSW)**
Mandatory sustainability assessment for new dwellings and major renovations in NSW since 2004.

URL: <https://www.planningportal.nsw.gov.au/basix>

**What's accessible:** the public BASIX certificate is lodged with the development application. Aggregate BASIX outcomes are reported in NSW DPHI annual data.

**Search tips:** individual BASIX certificates appear in DA documents on council planning portals. Search the relevant council DA tracker or the NSW Planning Portal application register.

**Limits:** household-level appliance and lighting data submitted to BASIX is not directly public, but the lodged certificate is part of the public DA record.

#### **Victorian Residential Efficiency Scorecard**
State-managed voluntary scorecard for existing homes.

URL: <https://www.victorianenergysaver.vic.gov.au/scorecard>

**What's accessible:** program rules, accredited assessor list, sample reports.

**Search tips:** individual scorecards are issued to the homeowner. Not a public register at address level.

**Limits:** no public address-level register.

#### **ACT Energy Efficiency Rating disclosure**
Mandatory disclosure of EER at sale or rental of residential property in the ACT under the Civil Law (Sale of Residential Property) Act 2003.

URL: <https://www.climatechoices.act.gov.au/policy-programs/energy-efficiency-rating-disclosure>

**What's accessible:** the EER must appear in sale and rental advertisements. The Allhomes and other portals carry the rating as a field.

**Search tips:** Allhomes search filters by EER. The ACT government does not publish a single central register.

**Limits:** rentals were only fully captured from late 2022 onward; older listings may not show EER.

#### **NatHERS - Nationwide House Energy Rating Scheme**
Software-based star rating for thermal performance of new residential buildings. Mandatory under the National Construction Code (NCC) for new homes and major renovations in most jurisdictions. The rating is based on building fabric (insulation, glazing, orientation, thermal mass) not appliances.

URL: <https://www.nathers.gov.au/>

**What's accessible:** NatHERS accredited software list, scheme rules, and training materials. The rating itself (star rating out of 10) appears on the building's DA documents, lodged with the council. The detailed input file (floor plans, insulation values, glazing specifications) is held by the building certifier or the NatHERS assessor.

**Search tips:** to find a NatHERS rating for a specific address, search the relevant council DA portal. The certificate (or a summary page) is typically attached to the approved DA. There is no national central register of NatHERS ratings by address.

**Limits:** The detailed input file is not public by default. FOI to the council or a request to the building certifier (if private) may be required.

#### **State residential minimum energy standards (rentals)**
A patchwork. Victoria's "minimum standards" for rental properties under the Residential Tenancies Regulations 2021 include heating, insulation, and other items. ACT introduced minimum ceiling insulation standards under the Residential Tenancies (Minimum Energy Efficiency Standards for Rental Homes) Standard 2022.

URL (Vic): <https://www.consumer.vic.gov.au/housing/renting/repairs-alterations-safety-and-pets/minimum-standards>

URL (ACT): <https://www.climatechoices.act.gov.au/policy-programs/minimum-energy-efficiency-standards-for-rental-homes>

**What's accessible:** standards, compliance guidance, and Consumer Affairs Victoria enforcement bulletins.

**Search tips:** compliance is complaint-driven. There is no public register of which rentals meet the standards.

**Limits:** no proactive central register.

---

## 4. Household energy efficiency programs and the data they collect

### 4.1 State and territory white certificate schemes

#### **Victorian Energy Upgrades (VEU)**
Victoria's energy efficiency obligation on retailers, generating Victorian Energy Efficiency Certificates (VEECs).

URL: <https://www.energy.vic.gov.au/victorian-energy-upgrades>

**What's accessible:** the Essential Services Commission VEEC scheme page at <https://www.esc.vic.gov.au/victorian-energy-upgrades-program> lists accredited providers, certificate volumes, and program data. The ESC publishes quarterly performance reports.

**Search tips:** for accredited persons see <https://www.esc.vic.gov.au/victorian-energy-upgrades-program/accredited-persons-veu-program>.

**Limits:** the certificate-level data includes a household address. The accredited provider holds the customer record, including site assessment notes, appliances replaced, and pre-and-post installation photos. The ESC holds the activity record. Privacy Act and the Victorian PDP Act apply. Audits can pull individual records.

#### **NSW Energy Savings Scheme (ESS) and Peak Demand Reduction Scheme (PDRS)**
NSW retailer obligation scheme administered by IPART, generating Energy Savings Certificates.

URL: <https://www.energy.nsw.gov.au/business-and-industry/programs-grants-and-schemes/energy-savings-scheme>

**What's accessible:** IPART is the Scheme Regulator. IPART publishes the accredited certificate provider list, methods, and annual scheme reports.

**Search tips:** see the IPART energy schemes pages at <https://www.ipart.nsw.gov.au/Home/Industries/Energy> for accredited certificate providers and scheme reports.

**Limits:** site-level installation records are held by certificate providers.

#### **ACT Energy Efficiency Improvement Scheme (EEIS)**
ACT retailer obligation scheme administered by the Independent Competition and Regulatory Commission.

URL: <https://www.climatechoices.act.gov.au/policy-programs/energy-efficiency-improvement-scheme>

**What's accessible:** program rules, eligible activity list, retailer obligations, and annual reports.

**Search tips:** ICRC reports at <https://www.icrc.act.gov.au/energy/energy-efficiency-improvement-scheme>.

**Limits:** site-level customer records are with retailers.

#### **South Australian Retailer Energy Productivity Scheme (REPS)**
SA scheme administered by the Essential Services Commission of South Australia.

URL: <https://www.escosa.sa.gov.au/industry/reps/overview>

**What's accessible:** scheme rules, activity list, audit reports, and annual performance reports.

**Search tips:** ESCOSA publishes the scheme's annual report and quarterly performance updates. Look for "REPS" in the publication list.

**Limits:** site-level records are with obligated retailers.

### 4.2 Federal funding

#### **Household Energy Upgrades Fund (HEUF)**
Federal initiative through the Clean Energy Finance Corporation supporting low-interest loans for household upgrades.

URL: <https://www.cefc.com.au/where-we-invest/special-investment-programs/household-energy-upgrades-fund/>

**What's accessible:** CEFC partner list, program design, total committed funding.

**Search tips:** the CEFC site lists participating lenders. Loan-level data is held by the lender.

**Limits:** no public register of households who took a HEUF-backed loan.

### 4.3 Water efficiency assessment data

#### **Water efficiency assessment data**
State water utilities run efficiency programs parallel to VEU but for water. Sydney Water's WaterFix program is one example.

URL (Sydney Water): <https://www.sydneywater.com.au/water-the-environment/what-we-re-doing/water-efficiency/waterfix-residential/waterfix-assessment.html>

**What's accessible:** program descriptions. The assessment file (address, fixtures inventoried, flow rates, photographs, household size estimates) is held by the utility.

**Search tips:** If your home has had a water efficiency assessment, request the file directly from the utility under APP 12 (access to own personal information) or FOI.

**Limits:** No public register. Utility-held records subject to Privacy Act.

### 4.4 What an in-home assessment typically captures

Across the schemes above, an in-home assessment or installation file usually includes:

- Address, NMI (electricity meter ID), and customer name.
- Pre-existing appliance make, model, age, and condition (hot water unit, heating, cooling, lighting, refrigerators, pool pump).
- Roof, ceiling, and wall insulation levels and photographs.
- Window type, orientation, and glazing.
- Building envelope photographs.
- Occupancy patterns and household size (some methods).
- Pre and post installation photographs of installed equipment, including serial numbers.

The accredited person retains records for the period required by the scheme rules (typically 5 to 7 years for audit). Records can be requested by the scheme regulator, the Energy and Water Ombudsman, and in some cases by law enforcement under standard statutory powers.

---

## 5. Smart grid visibility and distributed energy resources

#### **AEMO Distributed Energy Resources (DER) Register**
Mandatory register under National Electricity Rules for all small generating units, batteries, and progressively EV chargers connected to the National Electricity Market.

URL: <https://aemo.com.au/en/energy-systems/electricity/der-register>

**What's accessible:** at aggregate level: capacity by postcode, technology mix, and inverter standard compliance.

**Search tips:** AEMO publishes the "DER register quarterly summary" and quarterly DER report. For postcode-level capacity see the DER Insights dashboard.

**Limits:** the register contains site-level NMI, inverter make, model, serial number, capacity, phases, and connection date. This is not public at site level. You can request your own DER register record under APP 12 from your distributor.

#### **Distribution network DER visibility platforms**
Each distribution network now has a real-time or near-real-time DER visibility platform for solar curtailment, voltage management, and dynamic operating envelopes (DOEs).

URL: <https://www.energynetworks.com.au/>

**What's accessible:** Energy Networks Australia publishes roadmaps and case studies. Individual distributors describe their platforms in annual regulatory information notices to the AER.

**Search tips:** look at distributor websites (Ausgrid, Endeavour, Essential Energy, Energex, Ergon, SA Power Networks, Powercor, CitiPower, United Energy, AusNet, Jemena, TasNetworks, Power and Water, Western Power) for "dynamic operating envelopes" or "DER hosting capacity".

**Limits:** the real-time inverter-level telemetry flowing into these platforms is not public. It is held by the distributor and shared with AEMO under specified arrangements.

#### **Access to metering data under the National Electricity Rules (NER)**
Chapter 7 of the National Electricity Rules governs who can access metering data (interval data, NMI, consumption) and for what permitted purposes. The Metering Coordinator (typically the distributor) can only release data to:

- The customer
- The retailer
- The distributor itself
- AEMO (for market settlement and planning)
- The Australian Energy Regulator (for compliance)
- Other parties explicitly authorised by the customer (e.g., CDR Energy, see below)

There is no general "third-party access" framework for researchers or analytics providers to obtain de-identified interval data without customer consent. The AEMC has consulted on a Smart Meter Data Access Framework (see AEMC's 2024-2025 consultation papers) but as of mid-2026 this remains policy development, not an operational register. Aggregated and de-identified interval data is published by AEMO through the dashboards already linked in this document.

URL (AEMC consultation): <https://www.aemc.gov.au/regulation/energy-efficiency/smart-meter-data-access-framework>

**Source:** National Electricity Rules, Chapter 7 (clauses 7.7 to 7.10 for metering data).

#### **Network demand response programs**
Programs through which retailers or networks can adjust household load (typically air conditioning, pool pumps, EV charging, batteries) under contract.

URL: <https://aemo.com.au/en/initiatives/major-programs/nem-distributed-energy-resources-der-program>

**What's accessible:** wholesale demand response mechanism (WDRM) participant lists at the aggregator level. AEMO publishes annual reliability and reserve reports that summarise WDRM events.

**Search tips:** for retailer programs like AGL Peak Energy Rewards, Origin Spike, EnergyAustralia PowerResponse, and OVO Charge Anytime, see the retailer's program terms.

**Limits:** household-level dispatch records sit with the aggregator and the retailer.

#### **Consumer Data Right - Energy**
The CDR sector designation enabling consumers to authorise data sharing of their billing, meter, and connection data with accredited recipients.

URL: <https://www.cdr.gov.au/consumers/energy>

**What's accessible:** the consumer can request their own data through accredited data recipients. Standards are at <https://consumerdatastandardsaustralia.github.io/standards/>.

**Search tips:** the ACCC accredited data recipient register is at <https://www.cdr.gov.au/find-a-provider>.

**Limits:** the consumer chooses what to share and with whom. Once shared, the recipient's data handling is governed by CDR privacy safeguards which differ from the general Privacy Act.

---

## 6. EV charging infrastructure

### 6.1 Public network operators

#### **Chargefox**
Australia's largest open public charging network.

URL: <https://www.chargefox.com/privacy/>

**What's accessible:** privacy policy describes collection of email, payment, vehicle details (optional), location of charging sessions, session energy, session duration, and connected vehicle telematics where the user opts in.

**Search tips:** Chargefox is owned by NRMA. Cross-refer to the NRMA group privacy policy.

**Limits:** no public register of users or sessions.

#### **Evie Networks**
Privately-owned fast-charging network backed by St Baker Energy Innovation Fund.

URL: <https://www.eviecharging.com.au/legal>

**What's accessible:** terms and privacy policy describe account, payment, session, and location data collection.

**Limits:** no public session data.

#### **Tesla Supercharger Australia**
Tesla's proprietary network, opened to non-Tesla CCS2 vehicles at select sites from 2024.

URL: <https://www.tesla.com/en_au/legal/privacy>

**What's accessible:** Tesla's privacy notice covers vehicle telematics, charging-session data, location, energy, and account data.

**Limits:** Tesla discloses to "service providers", "business partners", and where required by law. Vehicle telematics for Tesla owners is extensive.

#### **BP Pulse Australia**
URL: <https://www.bppulse.com.au/privacy>

#### **Ampol AmpCharge**
URL: <https://www.ampol.com.au/about-ampol/our-company/legal-and-policies/privacy-policy>

#### **NRMA EV charging network**
URL: <https://www.mynrma.com.au/privacy>

#### **Jolt**
Free 7 kWh kerbside charging network in partnership with several councils. Jolt's chargers carry advertising screens; the privacy policy includes ad-targeting clauses.

URL: <https://jolt.co/privacy-policy>

### 6.2 Federal and state funding

#### **Driving the Nation Fund and the National EV Charging Network (ARENA)**
URL: <https://arena.gov.au/funding/driving-the-nation/>

#### **NSW Drive Electric**
URL: <https://www.energy.nsw.gov.au/business-and-industry/programs-grants-and-schemes/electric-vehicles>

#### **Victoria - Zero Emissions Vehicles**
URL: <https://www.energy.vic.gov.au/renewable-energy/zero-emission-vehicles>

#### **Queensland Electric Super Highway**
URL: <https://www.qld.gov.au/transport/projects/electricvehicles/super-highway>

### 6.3 Vehicle telematics under Australian Design Rules

#### **Australian Design Rules**
ADRs do not mandate retention or transmission of vehicle telematics. Most modern vehicles include a telematics control unit (TCU) under manufacturer-specific terms.

URL: <https://www.infrastructure.gov.au/infrastructure-transport-vehicles/vehicles/vehicle-design-regulation-australian-design-rules>

**Search tips:** ADR 79 (light vehicle emissions) and ADR 80 (heavy vehicle emissions). The ACCC's Motor Vehicle Service and Repair Information Sharing Scheme at <https://www.accc.gov.au/business/industry-codes/motor-vehicle-service-and-repair-information-sharing-scheme>.

---

## 7. Carbon accounting platforms

### 7.1 Major SaaS platforms used by Australian corporates

#### **Watershed**
URL: <https://watershed.com/privacy>

#### **Persefoni**
URL: <https://persefoni.com/legal/privacy-policy>

#### **Sweep**
URL: <https://www.sweep.net/privacy-policy>

#### **Plan A**
URL: <https://plana.earth/privacy>

#### **Salesforce Net Zero Cloud**
URL: <https://www.salesforce.com/products/net-zero-cloud/overview/>

Salesforce privacy notice at <https://www.salesforce.com/company/privacy/>. Trust site at <https://trust.salesforce.com/> lists subprocessors and data location.

### 7.2 The Scope 3 personal-data layer

Scope 3 reporting under the Greenhouse Gas Protocol and AASB S2 covers categories including business travel (flights, hotels), employee commuting, and use of sold products. To estimate these, corporates often run:

- Employee commute surveys (postcode, mode, distance, days per week in office).
- Travel-management-company data extracts (employee name, flight, hotel, dates).
- Expense system extracts (employee name, vendor, amount).
- Building badge swipes (occupancy proxy).

This data is personal information under the Privacy Act 1988. The corporate is the entity with privacy obligations, even when the SaaS platform processes the data.

Reference for category definitions: the GHG Protocol Scope 3 standard at <https://ghgprotocol.org/corporate-value-chain-scope-3-standard>.

---

## 8. Land, vegetation, and offset registries

#### **ACCU project register and map**
See section 1. URL: <https://cleanenergyregulator.gov.au/OSR/ANREU/ACCU-register>.

#### **National Vegetation Information System (NVIS)**
URL: <https://www.dcceew.gov.au/environment/land/native-vegetation/national-vegetation-information-system>

#### **TERN - Terrestrial Ecosystem Research Network**
URL: <https://www.tern.org.au/>

**Search tips:** TERN's data portal at <https://portal.tern.org.au/> lists hundreds of datasets.

#### **State vegetation management approvals**
- NSW: <https://www.lmbc.nsw.gov.au/>
- QLD: <https://www.qld.gov.au/environment/land/management/vegetation>
- VIC: <https://www.environment.vic.gov.au/native-vegetation>
- WA: <https://www.dwer.wa.gov.au/clearing-permits>
- SA: <https://www.environment.sa.gov.au/topics/native-vegetation>
- NSW Biodiversity Conservation Trust: <https://www.bct.nsw.gov.au/>

#### **Reef 2050 Plan**
URL: <https://www.dcceew.gov.au/parks-heritage/great-barrier-reef/long-term-sustainability-plan>

Reef Authority at <https://www2.gbrmpa.gov.au/>.

#### **Australian Soil Carbon and methods**
URL: <https://www.agriculture.gov.au/agriculture-land/farm-food-drought/natural-resources/soils>

CER methods page: <https://cleanenergyregulator.gov.au/ERF/Want-to-participate-in-the-Emissions-Reduction-Fund/Step-1-Check-the-methods>

---

## 9. Climate-related earth observation

#### **Bureau of Meteorology**
URL: <http://www.bom.gov.au/climate/>

Climate Data Online at <http://www.bom.gov.au/climate/data/>.

#### **Geoscience Australia**
URL: <https://www.ga.gov.au/>

National Map at <https://nationalmap.gov.au/>. ELVIS at <https://elevation.fsdf.org.au/>. SARA at <https://copernicus.nci.org.au/>.

#### **Digital Earth Australia (DEA)**
URL: <https://www.dea.ga.gov.au/>

DEA Maps at <https://maps.dea.ga.gov.au/>.

#### **DEA Hotspots**
URL: <https://hotspots.dea.ga.gov.au/>

#### **Australian Space Agency**
URL: <https://www.space.gov.au/>

The National Space Mission for Earth Observation announced in 2022 was substantially scaled back in 2023; check current ASA position before relying on a domestic constellation in any analysis.

#### **National Greenhouse Gas Inventory (AGEIS)**
URL: <https://greenhouseaccounts.climatechange.gov.au/>

---

## 10. Water and resource monitoring

#### **Bureau of Meteorology - Water Information**
URL: <http://www.bom.gov.au/water/>

Water Data Online at <http://www.bom.gov.au/waterdata/>. National Water Account at <http://www.bom.gov.au/water/nwa/>. NGIS at <http://www.bom.gov.au/water/groundwater/ngis/>.

#### **Murray-Darling Basin Authority**
URL: <https://www.mdba.gov.au/>

Water markets data at <https://www.mdba.gov.au/water-management/water-markets-and-trade>.

#### **State water registers**
- NSW: <https://www.waternsw.com.au/customer-service/water-licensing/registers>
- VIC: <https://www.water.vic.gov.au/our-programs/water-information>
- QLD: <https://www.business.qld.gov.au/industries/mining-energy-water/water/access-entitlements>
- SA: <https://www.waterconnect.sa.gov.au/>
- WA: <https://www.wa.gov.au/organisation/department-of-water-and-environmental-regulation/water-licensing-information>

#### **Smart water meters**
- Sydney Water: <https://www.sydneywater.com.au/water-the-environment/what-we-re-doing/water-network-program/digital-meters.html>
- South East Water: <https://southeastwater.com.au/about-us/our-projects/digital-water-meters/>

There is no Consumer Data Right energy-equivalent for water yet.

---

## 11. Where this data intersects with surveillance

Climate policy in Australia is generating fine-grained data across at least five layers. None of this is hidden, but the layering matters.

### 11.1 The data layers

- **Building layer:** NABERS, BEEC, BASIX, NatHERS, EER all attach a quantitative profile to a specific address. NABERS and BEEC are deliberately public. BASIX and NatHERS certificates ride with the development application and are part of the public DA record. EER appears in advertising.
- **Household appliance layer:** VEU, ESS, EEIS, REPS, and the Victorian Scorecard generate site-level installation files with photographs, appliance details, and sometimes occupancy patterns. Held by the accredited person and the scheme regulator. Not public, but accessible to the regulator and to law enforcement through normal statutory channels.
- **Energy telemetry layer:** smart meter interval data (Type 1-4 meters under the National Electricity Rules), DER register entries for inverters, batteries, and dynamic operating envelope dispatch records. See `energy-grid-telemetry-au.md`.
- **Vehicle layer:** EV operator session data, vehicle telematics through OEM TCUs, and public network camera footage at charging stations. See `surveillance-cameras-au.md` for the camera layer.
- **Land and vegetation layer:** ACCU projects, NVIS, DEA EO products, NGGI sectoral data, and state vegetation registers. Largely public but at coarse spatial resolution.
- **Corporate operations layer:** NGER, Safeguard, AASB S2 disclosures filed with ASIC. Public at corporate-group level, deeper data held by the regulator.

### 11.2 Who holds the data

- **Federal regulators:** Clean Energy Regulator (NGER, Safeguard, ACCU, SMC, Climate Active), ASIC (lodged S2 reports), APRA (prudential climate data), Treasury (policy), ACCC and AER (CDR Energy, retail market), AEMO (DER register, market data).
- **State regulators:** ESC (VEU), IPART (ESS), ICRC (EEIS), ESCOSA (REPS), state energy and environment departments (vegetation, water, BASIX, EER).
- **Network operators:** distributors hold the meter and DER telemetry.
- **Retailers and aggregators:** hold demand-response participation, EV smart-charging tariff data, and consumer-billing data.
- **Accredited providers:** hold in-home assessment files, photos, and installer records.
- **EV charging operators:** hold session-by-session records keyed to an account.
- **Carbon accounting SaaS vendors:** hold corporate inventory data.
- **Councils:** hold DA records (including BASIX certificates and NatHERS ratings) and EV charger contracts.

### 11.3 How this connects to the surveillance and legal-framework documents

- **Smart meter access by police** is covered in the energy-grid-telemetry document; the same statutory access mechanisms (Telecommunications Act warrants, Privacy Act exceptions, state police powers acts) apply to any of the data layers above when held by a private entity.
- **CCTV at EV charging sites** is covered in the surveillance-cameras document. Operators typically retain footage for 30 to 90 days.
- **Corporate climate disclosures** are filed under the Corporations Act and become part of the company's public lodgement file with ASIC, alongside ID-linked director registrations covered in the identity document.
- **Carbon project applications** sometimes include landholder identity verification under proof-of-identity rules, intersecting with the identity document.
- **Data centres** hosting climate-modelling, carbon-accounting SaaS, and AEMO DER infrastructure are mapped in the data-centre document.

### 11.4 The framing

Climate transparency is a deliberate policy choice in many of the registers above (NGER, ACCU, NABERS, BEEC, Climate Active). The public benefit is investor and citizen oversight of who emits, who abates, and how buildings perform. The privacy concerns are weakest at the corporate end and strongest at the household end. The pattern in 2025-2026 is that public reporting is expanding at both ends: more granular at corporate level (AASB S2 Scope 3), and more granular at household level (DER register, smart meter rollout, mandatory in-home assessments for upgrades).

Whether this is net-positive or net-negative depends less on the climate framing than on three operational questions, all of which are covered in the legal-framework document:

1. Who can demand access (police, regulators, civil litigants, FOI applicants).
2. How long the data is retained.
3. Whether the data is matched with other datasets (ID, vehicle plate, address, employer).

---

## 12. Methodology - investigating your own household climate data trail

### Step 1: Request your own smart meter data via CDR Energy
Go to <https://www.cdr.gov.au/find-a-provider> and choose an accredited data recipient (or use your retailer's portal where it offers a direct download).

**What you get:** interval consumption (typically 30-minute), generation (if you have solar), tariff history.

### Step 2: Look up your home's NABERS, BEEC, BASIX, NatHERS, or EER status
- NABERS register: <https://www.nabers.gov.au/ratings/find-a-rating> (search by suburb).
- BEEC register: <https://www.cbd.gov.au/program-publications/buildings-rated-and-disclosed>.
- BASIX: search your council's online DA tracker for your address; the BASIX certificate is in the DA documents.
- NatHERS: same as BASIX - the rating appears in DA documents.
- ACT EER: check past sale or rental listings on Allhomes for your address.

### Step 3: Search the ACCU project register for projects on or near your land
ACCU register at <https://cleanenergyregulator.gov.au/OSR/ANREU/ACCU-register>. Filter by state and method. Cross-reference parcel coordinates with the ERF project map.

### Step 4: Check the DER register status of your solar or battery
You cannot query the DER register at site level publicly. You can ask your distributor (Ausgrid, SAPN, etc) to confirm registration, and you can request your own record under the Privacy Act 1988 Australian Privacy Principle 12 (access to own personal information).

### Step 5: FOI state energy efficiency assessment records
If your home has had a VEU, ESS, EEIS, or REPS-funded upgrade, the certificate provider holds the file. Ask the provider first. If refused, FOI to the scheme regulator (ESC, IPART, ICRC, ESCOSA) targeting your address.

### Step 6: EV charging account history
Each operator (Chargefox, Evie, Tesla, BP Pulse, Ampol AmpCharge, NRMA, Jolt) lets you download your charging history through the app or upon request. Some require a written privacy request under APP 12.

### Step 7: Water meter data
For Sydney Water digital-metered properties, log in to MyAccount. Other utilities: written privacy request under APP 12.

### Step 8: Cross-reference
Combine the smart-meter interval data, the NABERS or BASIX certificate, and any EV charging history. The combined dataset shows your home's energy signature, the building's nominal performance, and your transport pattern.

---

## Where to read the primary sources

| Source | Where | What it provides |
|---|---|---|
| Clean Energy Regulator | cleanenergyregulator.gov.au | NGER, ACCU, carbon market data |
| Department of Climate Change, Energy, the Environment and Water | dcceew.gov.au | National climate and energy policy |
| Australian Accounting Standards Board | aasb.gov.au | AASB S2 climate disclosure standard |
| Australian Securities and Investments Commission | asic.gov.au | Sustainability disclosure enforcement |
| Australian Energy Market Operator | aemo.com.au | National Electricity Market data |
| Australian Energy Market Commission | aemc.gov.au | National Electricity Rules |
| Australian Energy Regulator | aer.gov.au | Retail energy regulation |
| ARENA (Australian Renewable Energy Agency) | arena.gov.au | Renewables funding |
| Clean Energy Finance Corporation | cefc.com.au | Clean energy investment |
| CSIRO | csiro.au | Climate and energy research |
| Greenhouse and Energy Minimum Standards (GEMS) Regulator | energyrating.gov.au | Appliance energy labels |
| Treasury Sustainable Finance | treasury.gov.au | Climate-related financial disclosure framework |

## 13. Known gaps and workarounds

| Item | Gap | Workaround |
|---|---|---|
| DER register at site level | Not publicly queryable | APP 12 request to your distributor for your own NMI |
| Smart meter interval data | Held by retailer or distributor | CDR Energy via accredited recipient, or APP 12 to retailer |
| In-home assessment file (VEU, ESS, EEIS, REPS) | Not public | APP 12 to certificate provider; FOI to scheme regulator |
| ACCU project carbon-estimation-area boundaries | Coarse polygon only | Method-specific reports filed with CER; FOI for non-confidential parts |
| State vegetation clearing approval registers | Patchy and inconsistent | State-by-state portal search; FOI for individual decisions |
| EV charging session data | Operator-held | Operator app download or APP 12 |
| Vehicle telematics | OEM-controlled | OEM data subject request under the manufacturer's privacy policy (Privacy Act 1988 applies in Australia) |
| Corporate Scope 3 underlying activity data | Not public, even for AASB S2 filers | Companies disclose methodology, not raw activity files |
| Treasury and APRA supervisory letters to specific institutions | Not public | None |
| Carbon platform customer-data subprocessor lists | Public only at vendor's discretion | Check vendor "Trust" or "Legal" pages |
| Reef 2050 catchment-level landholder data | Not public | Aggregated only |
| Domestic civil EO satellite tasking | No operational domestic constellation as of mid-2026 | International partner data through DEA |
| Safeguard baseline setting documents | Often redacted under s.24 NGER Act | FOI to CER for unredacted or non-published baselines |
| BMS data for private commercial buildings | Not subject to FOI (private entity) | None - building owner's discretion |
| Council-level benchmarking ordinances | No Australian equivalent of NYC Local Law 84 | Use NABERS and BEEC registers instead |
| GreenPower customer lists | Held by retailers under Privacy Act | APP 12 to your retailer for your own record |
| Third-party access to de-identified interval data | No general framework; AEMC consultation in progress | Monitor AEMC Smart Meter Data Access Framework consultation |

---

## 14. Editorial notes

- **Verification status:** all URLs in this document were transcribed from published regulator pages and the canonical home-page URL pattern for each scheme. Treat the URLs as canonical entry points to the named scheme; specific deep-link URLs (e.g. exact register-search pages) should be re-verified by the reader before relying on them in a published work.
- **Items requiring re-check:**
  - The Treasury sustainable finance hub URL slug has changed between consultations; the canonical home is at <https://treasury.gov.au/policy-topics/climate-change/sustainable-finance>.
  - The IPART energy scheme pages were reorganised in 2024; confirm the accredited certificate provider list URL before citing.
  - The Australian Space Agency dedicated EO satellite program (NSMEO) was substantially de-funded in 2023; later programs may differ. Re-check the agency site for the current EO position.
  - The DER register has been progressively extended to include EV chargers and home batteries; AEMO's quarterly DER report at <https://aemo.com.au/en/energy-systems/electricity/der-register> lists the current scope.
  - The exact title of the 2024 amendments to the Carbon Credits (Carbon Farming Initiative) Act 2011 should be verified on the Federal Register of Legislation before citing as a specific Act name.
  - The AEMC Smart Meter Data Access Framework consultation papers were active in 2024-2025; verify current status on AEMC site.
- **Frame:** this document is descriptive, not advocacy. It maps where each dataset lives and the legal hooks for access. Conclusions about whether the trade-offs are appropriate are left to the reader.
- **Cross-references in this folder:**
  - `energy-grid-telemetry-au.md` for smart meter and AEMO market data.
  - `surveillance-cameras-au.md` for CCTV at charging sites and council EV infrastructure.
  - `identity-au.md` for proof-of-identity verification in ACCU project lodgement and corporate-director linkage.
  - `data-centres-au.md` for the hosting layer beneath regulator and SaaS climate data.
  - `workplace-surveillance-au.md` for employee-commute survey and badge-swipe data feeding Scope 3 inventories.
  - `legal-framework-au.md` for statutory access mechanisms (Telecommunications Act, Privacy Act, state police powers acts, FOI).
- **Date stamp:** compiled May 2026, expanded with verified replacements 11 May 2026.
