# Energy Grid Telemetry and Household Data Flows in Australia

A source-mapped reference on smart meter data, distributor and retailer data splits, market access rules, and what energy telemetry reveals about household life patterns. Every URL is wrapped in autolink brackets for Markmap. Sibling to the data centres, surveillance cameras, identity, workplace surveillance, legal framework, and net zero research notes in this folder.

## See also in this folder

- `data-centres-au.md` for where the telemetry data is stored and processed
- `surveillance-cameras-au.md` for the parallel "what gets watched" infrastructure
- `netzero-surveillance-au.md` for the carbon-disclosure data layer built on energy data
- `mining-au.md` for upstream resource and gas market policy
- `cash-and-payment-privacy-au.md` for the financial data layer parallels
- `citizens-companion-au.md` for your Consumer Data Right rights and how to exercise them
- `legal-framework-au.md` for the Privacy Act and telecommunications interception overlay
- `identity-au.md` for the customer identification rails behind retailer accounts
- `emergency-preparedness-au.md` for the household-resilience side of energy disruption
- `cyber-security-au.md` for the security of meter and retailer systems

---

## 1. Market architecture

### 1.1 Australian Energy Market Operator (AEMO)

The market operator. AEMO runs the wholesale National Electricity Market (NEM) on the east coast plus the Wholesale Electricity Market (WEM) in WA's South West Interconnected System (SWIS), operates the market-level metering data services (settlement and aggregation), and acts as a secondary data holder under the Consumer Data Right Energy framework. Individual NMI-level metering data is held by the Metering Data Provider (a separate registered participant), not by AEMO directly.

#### **AEMO NEM data dashboard**
Real-time and historical generation, demand, and price data by region.

URL: <https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/data-dashboard-nem>

**What's accessible:** Current 5 minute dispatch source mix, 24 and 48 hour, 3 month, and 12 month aggregated mix; demand and price by region (NSW, VIC, QLD, SA, TAS).

**Search tips:** Use the region toggle for state level data. The "Mix by Time" view gives hourly resolution for the last 48 hours.

**Limits:** Aggregated only. Individual NMI data is not shown here. No household resolution.

#### **AEMO data (NEM) portal**
Landing page for all NEM data products.

URL: <https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem>

#### **AEMO Nemweb market data**
Raw machine readable wholesale market data archive.

URL: <https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/market-data-nemweb>

#### **AEMO DER and interval metering dashboard**
URL: <https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/metering-data/nem-der-and-interval-metering-dashboard>

#### **AEMO WEM data dashboard (Western Australia)**
URL: <https://www.aemo.com.au/energy-systems/electricity/wholesale-electricity-market-wem/data-wem/data-dashboard>

**Search tips:** Distinct from the NEM. WA's wholesale market sits outside the NEM framework.

#### **AEMO all data dashboards index**
URL: <https://www.aemo.com.au/energy-systems/data-dashboards>

#### **AEMO DER Register**
Mandatory register for all small generating units, batteries, and progressively EV chargers connected to the NEM.

URL: <https://www.aemo.com.au/energy-systems/electricity/der-register>

**What's accessible:** Public description of the Register, governance, and what device data is collected (location, capacity, inverter type, controllability).

**Limits:** The Register itself is not publicly browsable. NSPs (Network Service Providers) submit and view records via a restricted portal. Citizens cannot search by address. You can request your own record under APP 12 from your distributor.

#### **AEMO Basic Power Quality Data consultation and specification**
URL: <https://www.aemo.com.au/consultations/current-and-closed-consultations/iec-basic-power-quality-data-consultation>

**What's accessible:** Issues paper, draft and final specifications for BPQD delivery via AEMO's Industry Data Exchange, mandated from 1 July 2026 under National Electricity Amendment Rule 2024 No. 20.

#### **AEMO Industry Data Exchange (IDX) Basic Power Quality Data technical specification**
URL: <https://tech-specs.docs.public.aemo.com.au/Content/TSP_IDX_BPQD_June2026/IDX___BPQD_-_June_2026.pdf>

#### **AEMO Consumer Data Right page**
URL: <https://www.aemo.com.au/energy-systems/electricity/cdr-at-aemo/about-cdr>

**What's accessible:** AEMO's role under CDR Energy as a secondary data holder and central gateway, plus participant-facing technical resources.

### 1.2 Australian Energy Regulator (AER)

The federal economic regulator. Sets retail and network revenue, enforces the National Energy Retail Law and Retail Rules, publishes consumer guidance on metering.

#### **AER smart meter rollout (consumer rights)**
URL: <https://www.aer.gov.au/consumers/smart-meter-rollout/consumer-rights-and-smart-meters>

**What's accessible:** Plain English summary of the rules: rollout target of 30 November 2030, no opt-out, no installation fee where retailer initiates, 5 day installation window notice, tariff freeze for 2 years without consent.

#### **AER retailer responsibilities and smart meters**
URL: <https://www.aer.gov.au/consumers/smart-meter-rollout/retailer-responsibilities-and-smart-meters>

#### **AER retail compliance and enforcement**
URL: <https://www.aer.gov.au/industry/retail/compliance-and-enforcement>

#### **AER performance reporting procedures and guidelines (retail law) 2019**
URL: <https://www.aer.gov.au/industry/registers/resources/guidelines/performance-reporting-procedures-and-guidelines-retail-law-2019>

### 1.3 Australian Energy Market Commission (AEMC)

The rule maker. Drafts and amends the National Electricity Rules (NER) and the National Energy Retail Rules (NERR).

#### **AEMC homepage**
URL: <https://www.aemc.gov.au/>

#### **AEMC real-time data for consumers (final rule, December 2025)**
URL: <https://www.aemc.gov.au/rule-changes/real-time-data-consumers>

**What's accessible:** Final determination (18 December 2025): all new smart meters installed from 30 November 2028 must wirelessly broadcast real-time data; customers can access it free via in-home displays or third party devices. The rule also allows customers to authorise "appointed representatives" (third parties) to access the real-time data stream.

**Limits:** Applies to new meters from 2028; existing fleet not retrofitted. Standard consent forms for "appointed representatives" are not prescribed by the rule, so retailer or aggregator terms of service will define the boundary in practice.

#### **AEMC accelerating smart meter deployment (rule package)**
URL: <https://www.aemc.gov.au/rule-changes/accelerating-smart-meter-deployment>

#### **AEMC National Electricity Rules (current consolidated)**
URL: <https://www.aemc.gov.au/regulation/energy-rules/national-electricity-rules/current>

**What's accessible:** Chapter 7 covers metering installations, data collection, data services, the Metering Coordinator role, confidentiality, and access rights. Key clauses: 7.8 (meter types), 7.9 (metering data retention), 7.10 (data services).

#### **AEMC Smart Meter Data Access Framework consultation**
URL: <https://www.aemc.gov.au/regulation/energy-efficiency/smart-meter-data-access-framework>

**What's accessible:** Policy development on third-party access to de-identified interval data. As of mid-2026 this remains consultation work, not an operational register.

### 1.4 State and territory regulators

#### **Economic Regulation Authority (ERA), Western Australia**
URL: <https://www.erawa.com.au/electricity>

WA sits outside the NEM. Consumer protections in WA are administered partly by the Department of Energy, Mines, Industry Regulation and Safety (DEMIRS).

#### **Essential Services Commission (Victoria)**
URL: <https://www.esc.vic.gov.au/electricity-and-gas>

Victoria did not adopt the National Energy Retail Law fully; the Victorian Energy Retail Code of Practice applies instead.

#### **Office of the Tasmanian Economic Regulator (OTTER)**
URL: <https://www.economicregulator.tas.gov.au/electricity>

#### **Independent Competition and Regulatory Commission (ICRC), ACT**
URL: <https://www.icrc.act.gov.au/energy>

#### **NT Utilities Commission**
URL: <https://utilicom.nt.gov.au/>

NT operates three separate networks (Darwin Katherine, Alice Springs, Tennant Creek) outside the NEM.

### 1.5 The National Meter Identifier (NMI)

The NMI is a 10 or 11 digit number permanently assigned to a physical connection point. It survives retailer changes, meter replacements, and site redevelopment. The NMI is the stable identifier that links:

- Your address
- Your meter's interval data
- Your DER register entries (solar, battery, EV charger)
- Your retailer's billing records
- Your distributor's network models

**Privacy implication:** Any entity with your NMI and lawful authority can assemble a longitudinal energy profile of your address across multiple retailers and meter generations. It is the master key for energy data matching.

**Where to find it:** Your NMI appears on every retailer bill, usually near the account number or supply address. Distribution bills are rare for residential customers but the NMI also appears on them where they exist.

---

## 2. Smart meters: state-by-state status

### 2.1 Victoria (rollout complete, oldest fleet)

#### **AER Victorian smart meter program (regulatory history)**
URL: <https://www.aer.gov.au/news/articles/news-releases/aer-makes-draft-determination-victorian-smart-meter-costs-and-charges>

**What's accessible:** Background on Victoria's distributor-led rollout 2009 to 2013. **Victoria is the exception:** distributors installed meters during the 2009-2013 rollout. Outside Victoria, the retailer's Metering Coordinator installs.

**Search tips:** The five Victorian distributors (AusNet, CitiPower, Jemena, Powercor, United Energy) installed approximately 2.8 million smart meters over the rollout period.

**Limits:** Older meters; many lack the latest "real-time data" capability mandated for new meters from 2028. Some pre-2017 Victorian meters may not record at 5 minutes locally even though Type 4 capability allows it; firmware varies.

#### **Victorian distributor customer pages**
- Powercor: <https://www.powercor.com.au/>
- CitiPower: <https://www.citipower.com.au/>
- United Energy: <https://www.unitedenergy.com.au/>
- Jemena: <https://www.jemena.com.au/electricity/electricity-residential>
- AusNet: <https://www.ausnetservices.com.au/electricity>

### 2.2 New South Wales (opt-in legacy, accelerated from December 2025)

#### **NSW Climate and Energy Action: smart meter rollout**
URL: <https://www.energy.nsw.gov.au/households/bills/meters/smart-meter-rollout>

#### **Ausgrid: National Smart Meter Rollout**
URL: <https://www.ausgrid.com.au/Your-Energy-Use/Meters/National-Smart-Meter-Rollout>

#### **Endeavour Energy: smart meter pages**
URL: <https://www.endeavourenergy.com.au/>

#### **Essential Energy: smart meter rollout**
URL: <https://www.essentialenergy.com.au/at-home/your-meter/Smart-meter-rollout>

### 2.3 Queensland (opt-in via Energex / Ergon)

#### **Energex: smart meters**
URL: <https://www.energex.com.au/our-services/metering/smart-meters-are-a-smart-move>

#### **Energex: Power of Choice**
URL: <https://www.energex.com.au/our-services/metering/power-of-choice-for-customers>

#### **Ergon Energy (regional QLD distributor)**
URL: <https://www.ergon.com.au/network/manage-your-energy/meters-and-reading-your-meter>

### 2.4 South Australia

#### **SA Power Networks: national smart meter rollout**
URL: <https://www.sapowernetworks.com.au/your-power/smarter-energy/national-smart-meter-rollout/>

**Search tips:** SAPN also offers an Energy Dashboard for customers to view their NMI data: <https://customer.portal.sapowernetworks.com.au/meterdata/>.

### 2.5 Western Australia

#### **Western Power: Advanced Metering Infrastructure**
URL: <https://www.westernpower.com.au/resources-education/our-network-the-grid/grid-technology/advanced-metering-infrastructure/>

**What's accessible:** Description of advanced meters (digital with comms card, bidirectional flow, fault detection, network demand management). Western Power reports passing 500,000 active meters; plans to reach 1.2 million by mid 2027.

### 2.6 Tasmania

#### **TasNetworks: metering changes**
URL: <https://www.tasnetworks.com.au/poles-and-wires/metering/metering-changes>

### 2.7 ACT

#### **Evoenergy: smart meters**
URL: <https://www.evoenergy.com.au/Your-Energy/Electricity-Meters/Smart-meters>

### 2.8 Northern Territory

#### **Power and Water Corporation: smart meter upgrade**
URL: <https://www.powerwater.com.au/about/projects/current-projects/smart-meter-upgrade>

### 2.9 Smart meter types under the NER

Meter classification determines data granularity, communications capability, and whether Basic Power Quality Data can be delivered. The types are defined in NER Chapter 7, Schedule 7.4.

| Type | Typical use | Recording | Communications |
|---|---|---|---|
| Type 1, 2, 3 | Large commercial (above NER thresholds, generally over 0.75 GWh per year) | 5 minute | Direct to AEMO |
| Type 4 | Standard residential smart meter (the post-2017 default) | 5 minute local, 30 minute reporting to MDP | Wireless (mobile or NBN) |
| Type 4A | Customer-refused-comms variant. Installed only where a small customer refuses a Type 4 communicating meter, under NER clause 7.8.4(h) | 30 minute interval | None - manually read |
| Type 5 | Older interval meter (pre-Power of Choice) | 30 minute | None - manually read |
| Type 6 | Accumulation meter (old spinning disk) | Cumulative reading only | None - manually read |

**Search tips:** NER Schedule 7.4 sets the accuracy and recording requirements per type. Type 5 and Type 6 are being phased out under the 2030 universal smart meter target. To confirm your meter type, ask your retailer in writing - the retailer is the FRMP and can identify the meter type fitted at your NMI.

**Why this matters:** Capability is set by type plus firmware. A Type 4 meter may not have BPQD-ready firmware. A Type 4A is deliberately less capable (no comms). Researchers and FOI applicants need to know the type before asking the right question.

---

## 3. Distributor vs retailer data split

### 3.1 Who holds what

Since the 2017 Power of Choice reforms, the retailer (as **Financially Responsible Market Participant**, or FRMP) appoints a **Metering Coordinator** (MC) which in turn appoints a **Metering Provider** (installs the meter) and a **Metering Data Provider** (manages the data stream). The MC owns the meter asset. The distributor does not. This is why retailer-driven smart meter installs proceed under retailer notice, not distributor notice, outside Victoria.

The four largest MCs in the NEM are **Intellihub, PLUS ES, Yurika** (owned by Energy Queensland), and **Vector AMS**. If you need to request meter data or correct an error, your retailer (as FRMP) is the single point of contact; they will liaise with the MC on your behalf. Direct contact with the MC is not recommended unless your retailer has failed to act.

**Metering Data Provider retention:** Under NER clause 7.9, the MDP must retain metering data for a minimum of 7 years for settlement purposes. After 7 years, data may be deleted unless required for a specific legal or regulatory purpose. Customers requesting historical interval data should expect to receive up to 7 years. Some MDPs retain longer as a commercial practice.

#### **National Energy Retail Rules (live consolidated)**
URL: <https://www.aemc.gov.au/regulation/energy-rules/national-energy-retail-rules/current>

**What's accessible:** Current consolidated NERR. Rule 86 family covers customer access to meter data. Rule 28 family covers metering coordinator interactions.

**Limits:** Victoria does not apply the NERR fully; uses its own Energy Retail Code of Practice.

#### **AEMO Metering Coordinator information**
URL: <https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/participate-in-the-market/registration/registration-categories-and-application-forms-and-fees>

**What's accessible:** Registration framework, list of registered metering coordinators (downloadable participant register).

**Limits:** Public list is at company level; assignment of MC to individual NMIs is not public. The FRMP (retailer) will tell you on request.

---

## 4. Customer data rights

### 4.1 Consumer Data Right (CDR) energy sector

CDR Energy is the federal framework letting consumers authorise sharing of their billing, meter, and connection data with accredited recipients. It is national legislation under the Competition and Consumer Act 2010. **Victoria's NERR opt-out does not exempt Victorian retailers from CDR Energy** - CDR applies nationally to all retailers participating in the NEM, including those operating in Victoria. Victorian customers may find that some comparison features (like Energy Made Easy) redirect them to the state-run Victorian Energy Compare.

#### **CDR: energy sector landing page**
URL: <https://www.cdr.gov.au/rollout/cdr-energy-sector>

**What's accessible:** Timeline (product data sharing live 1 October 2022; consumer data sharing live 15 November 2022 for initial retailers, with progressive expansion). Description of data categories: account, billing, tariff, NMI standing, usage interval data.

#### **AEMO as central gateway under CDR Energy**
AEMO is a **secondary data holder** under CDR Energy and operates as the **central gateway** facilitating data flow between primary data holders (retailers) and accredited data recipients. When a retailer (primary data holder) receives a CDR request that involves data held by AEMO (such as DER register entries or NMI standing data), the retailer requests that data from AEMO via the gateway.

URL: <https://www.aemo.com.au/energy-systems/electricity/cdr-at-aemo/about-cdr>

**Consumer Data Standards** (maintained by the Data Standards Body, not AEMO):
URL: <https://consumerdatastandardsaustralia.github.io/standards/>

#### **CDR: become an accredited data recipient**
URL: <https://www.cdr.gov.au/for-providers/become-accredited-data-recipient>

#### **CDR: compliance guide for data holders in the energy sector (February 2025)**
URL: <https://www.cdr.gov.au/sites/default/files/2025-02/Compliance-guide-for-data-holders-in-the-energy-sector-published-13-02-2025.pdf>

#### **CDR accredited data recipient register (ACCC)**
URL: <https://www.cdr.gov.au/find-a-provider>

### 4.2 Government price comparators

#### **Energy Made Easy (AER, federal comparator)**
URL: <https://www.energymadeeasy.gov.au/>

**Limits:** Excludes Victoria (which has Victorian Energy Compare) and WA.

#### **Victorian Energy Compare (VIC state comparator)**
URL: <https://compare.energy.vic.gov.au/>

---

## 5. Retailer privacy policies

### 5.1 The Big Three

#### **AGL: privacy policy and Consumer Data Right policy**
- Privacy policy: <https://www.agl.com.au/privacy-policy>
- CDR policy: <https://www.agl.com.au/consumer-data-right-policy>
- CDR management portal: <https://www.agl.com.au/help-support/account-setup-management/manage-consumer-data-right>

#### **Origin Energy: privacy**
URL: <https://www.originenergy.com.au/privacy/>

#### **EnergyAustralia: privacy and CDR**
- Website policy and privacy: <https://www.energyaustralia.com.au/energyaustralia-website-policy>
- Consent form for access to customer meter data: <https://www.energyaustralia.com.au/resources/PDFs/ConsentForm.pdf>

### 5.2 Other significant retailers

#### **Alinta Energy**
URL: <https://alintaenergy.com.au/about-us/policies/privacy-policy>

#### **Red Energy and Lumo Energy**
Both owned by Snowy Hydro.
- Red Energy: <https://www.redenergy.com.au/>
- Lumo Energy: <https://www.lumoenergy.com.au/>

#### **Simply Energy**
URL: <https://simplyenergy.com.au/>

#### **Powershop Australia**
URL: <https://www.powershop.com.au/>

### 5.3 State owned and regional retailers

#### **Synergy (WA)**
URL: <https://www.synergy.net.au/privacy>

Privacy policy lists overseas locations of disclosure: Europe, USA, Japan, Philippines, India, New Zealand.

#### **Aurora Energy (TAS)**
URL: <https://www.auroraenergy.com.au/about-us-charters-policies>

#### **ActewAGL (ACT regional retailer)**
URL: <https://www.actewagl.com.au/>

#### **Ergon Energy Retail (regional Queensland)**
URL: <https://www.ergon.com.au/retail>

---

## 6. Distributor privacy practices

#### **Ausgrid**
URL: <https://www.ausgrid.com.au/Privacy>

#### **Endeavour Energy**
URL: <https://www.endeavourenergy.com.au/>

#### **Essential Energy**
URL: <https://www.essentialenergy.com.au/our-policies>

#### **SA Power Networks**
URL: <https://www.sapowernetworks.com.au/privacy-policy/>

#### **Powercor / CitiPower / United Energy**
- Powercor and CitiPower: <https://www.powercor.com.au/legal/privacy/>
- United Energy: <https://www.unitedenergy.com.au/legal/privacy/>

#### **Jemena**
URL: <https://jemena.com.au/about/about/privacy>

#### **AusNet**
URL: <https://www.ausnetservices.com.au/>

#### **Energex / Ergon Energy Network (Energy Queensland)**
- <https://www.energex.com.au/privacy>
- <https://www.ergon.com.au/network/privacy>

#### **TasNetworks**
URL: <https://www.tasnetworks.com.au/privacy>

#### **Evoenergy**
URL: <https://www.evoenergy.com.au/about-us/our-policies>

#### **Western Power (WA)**
URL: <https://www.westernpower.com.au/about/policies/privacy/>

#### **Power and Water (NT)**
URL: <https://www.powerwater.com.au/about/policies-and-disclosures>

---

## 7. Specific data flows of interest

### 7.1 Interval data granularity and 5 Minute Settlement (5MS)

Under the NER, Type 4 smart meters in the NEM record consumption at 5 minute intervals locally but report 30 minute interval data to the Metering Data Provider for settlement.

**5 Minute Settlement (5MS):** Effective 1 October 2021, the wholesale market price is calculated every 5 minutes. However, most residential Type 4 meters still report at 30 minutes to the MDP. The meter's internal 5-minute data is not routinely transmitted; it sits on the meter unless specifically requested. The new "real-time data" rule (applies to new meters from 30 November 2028) changes this by requiring near-real-time 5-minute data broadcast.

**Important caveat:** Not all smart meters record at 5 minutes locally. Older Type 4 meters (pre-2017, particularly Victoria's 2009-2013 fleet) may record at 30 minutes only. The capability is determined by the meter's firmware version, not just the type classification. The gap between 5-minute recording and 30-minute reporting is an important constraint for researchers: high-resolution data exists in some meters but is not in the data flow without a separate access request.

### 7.2 Basic Power Quality Data (BPQD)

From 1 July 2026, Type 4 smart meters (excluding Type 4A and Type 8B) must deliver voltage, current, and phase angle data to the Local Network Service Provider via AEMO's Industry Data Exchange. This gives distributors continuous low voltage network visibility never previously available, including the ability to detect overvoltage events at the household connection point.

URL: <https://tech-specs.docs.public.aemo.com.au/Content/TSP_IDX_BPQD_June2026/IDX___BPQD_-_June_2026.pdf>

### 7.3 DER registration

#### **AEMO DER Register**
URL: <https://www.aemo.com.au/energy-systems/electricity/der-register>

**What's accessible:** Public description of the Register; following an April 2024 expansion, it now records rooftop solar, batteries, and controllable loads including EV chargers.

**Limits:** Citizens cannot search the Register by address; data is submitted by NSPs and visible to AEMO and authorised network parties. You can request your own record under APP 12 from your distributor.

#### **Clean Energy Regulator: postcode data for small scale installations**
URL: <https://cer.gov.au/markets/reports-and-data/postcode-data-small-scale-installations>

**What's accessible:** Number of solar PV, solar hot water, and battery installations by postcode, by year.

**Limits:** Postcode level only; cannot identify individual addresses.

### 7.4 Network demand response participation

#### **AEMO Wholesale Demand Response Mechanism**
URL: <https://aemo.com.au/energy-systems/electricity/national-electricity-market-nem/participate-in-the-market/wholesale-demand-response-mechanism>

---

## 8. Law enforcement and emergency access

The National Electricity Rules and the National Energy Retail Rules limit who can access metering data without customer consent, but they do not prevent disclosure compelled by law. Energy retailers do not currently publish annual transparency reports on law enforcement disclosures in the way that some telcos do. This is a notable gap.

**State-owned retailer FOI pathway:** For state-owned retailers (Synergy WA, Aurora Energy TAS, Ergon Energy Retail QLD, ActewAGL ACT to the extent state-owned components apply), FOI requests to the relevant state government may yield disclosure statistics. Private retailers (AGL, Origin, EnergyAustralia, Alinta, Red, Lumo, Simply, Powershop) are not subject to FOI; the OAIC complaint pathway applies if you suspect misuse.

#### **Privacy Act 1988 (Cth)**
URL: <https://www.legislation.gov.au/Series/C2004A03712>

**Search tips:** APP 6 (use or disclosure) and section 16A (permitted general situations) are the key provisions for non-consented disclosure.

#### **Office of the Australian Information Commissioner (OAIC)**
URL: <https://www.oaic.gov.au/>

---

## 9. EV charging and energy data

#### **Chargefox terms and conditions**
URL: <https://chargefox.com/terms-and-conditions>

#### **Evie Networks**
URL: <https://www.evie.com.au/>

#### **Tesla (Supercharger network in Australia)**
URL: <https://www.tesla.com/en_au/legal/privacy>

#### **BP Pulse Australia**
URL: <https://www.bppulse.com.au/>

#### **NRMA EV charging**
URL: <https://www.mynrma.com.au/cars-and-driving/electric-vehicles/charging-network>

#### **AEMO DER Register: EV chargers (post April 2024 expansion)**
URL: <https://www.aemo.com.au/energy-systems/electricity/der-register>

---

## 10. Embedded networks

Not all households are on the standard retailer-distributor model. Apartment buildings, retirement villages, caravan parks, and some new housing estates may operate on **embedded networks**: private electricity networks where the embedded network operator (ENO) buys wholesale and on-sells to residents.

In an embedded network:

- The resident typically does not have a direct relationship with a licensed retailer.
- The resident may not have an NMI in the standard sense (or may have a "child NMI" under a parent NMI for the building).
- The embedded network operator (often the building manager or a specialist like CovaU, OC Energy, Energy Trade) holds the meter data.
- CDR Energy may not apply because the ENO is not a "retailer" under the NERR.
- Privacy Act applies if the ENO turns over more than \$3 million.

#### **AER Embedded Networks**
URL: <https://www.aer.gov.au/consumers>

**What's accessible:** AER guidance on consumer protections in embedded networks, exempt seller register.

#### **AER exempt seller public register**
URL: <https://www.aer.gov.au/industry/registers/exemptions>

**What's accessible:** List of registered exempt sellers (ENOs operating without a retail authorisation). Searchable by name.

**Limits:** Meter data access in embedded networks is governed by the contract between the resident and the ENO. Residents have weaker protections than NEM customers.

---

## 11. Methodology: investigating one household's energy data trail

### Step 1: Identify the basics
- Find your NMI: a 10 or 11 digit number printed on your retailer's bill. The NMI is also on any distribution bill (rare for residential).
- Identify your distributor (Local Network Service Provider): shown on every bill. Lookup by postcode at Energy Made Easy (for NEM states) or Western Power (WA).
- Identify your retailer (FRMP): the brand on your bill.
- Identify your metering coordinator: ask your retailer in writing. The MC is not on your bill.

### Step 2: Confirm meter type
- Look at the meter; smart meters typically display a digital reading and have a backlit LCD.
- Ask your retailer in writing which meter type is fitted (Type 4, Type 4A, Type 5, Type 6).
- Distributor portals confirm meter type once you register (e.g., SAPN Energy Dashboard at <https://customer.portal.sapowernetworks.com.au/meterdata/>).

### Step 3: Get your own interval data via the retailer
- Under the National Energy Retail Rules, you can request metering data from your retailer at no charge in machine readable form. Send the request in writing. Retailers usually deliver as a CSV via email or web download.

### Step 4: Use the Consumer Data Right
- Choose a CDR accredited recipient at <https://www.cdr.gov.au/find-a-provider>.
- Authorise the recipient to pull your CDR data from your retailer.
- Revoke at any time through your retailer's CDR management portal.

### Step 5: Look at the distributor side
- If your distributor offers a customer data portal, register and download. This shows the distributor's view of your NMI consumption, which may not exactly match your retailer's billing total.

### Step 6: Freedom of Information for shared data agreements
- State owned distributors and retailers are subject to State or Territory FOI Acts.
- For private retailers, FOI does not apply. Use APP 12 (access to your own personal information) or an OAIC complaint.

### Step 7: Cross check with the AER and AEMC
- Look up any breach proceedings or compliance bulletins involving your retailer.

### Step 8: DER and solar
- If you have rooftop solar, a battery, or a home EV charger, ask the installing electrician for confirmation that AEMO's DER Register has been updated.
- Request your own DER register record under APP 12 from your distributor.

### Step 9: Embedded network check
- If you live in an apartment, retirement village, caravan park, or new estate, check the AER exempt seller register to see if your building operates on an embedded network. If yes, your data flows differently from the standard model.

---

## Where to read the primary sources

| Source | Where | What it provides |
|---|---|---|
| Australian Energy Market Operator (AEMO) | aemo.com.au | NEM/WEM market data, DER Register, BPQD |
| Australian Energy Regulator (AER) | aer.gov.au | Retail regulation, smart meter rollout consumer rights |
| Australian Energy Market Commission (AEMC) | aemc.gov.au | National Electricity Rules drafting and amendment |
| Consumer Data Right Energy | cdr.gov.au | Energy CDR framework |
| Department of Climate Change, Energy, the Environment and Water | dcceew.gov.au | National energy policy |
| Energy Made Easy (federal) | energymadeeasy.gov.au | Compare retail offers |
| Victorian Energy Compare | compare.energy.vic.gov.au | VIC offer comparison |
| Energy Networks Australia | energynetworks.com.au | Distributor industry body |
| National Electricity Rules (current consolidated) | aemc.gov.au | The rules themselves |
| Energy Consumers Australia | energyconsumersaustralia.com.au | Consumer research and advocacy |
| Smart Energy Council | smartenergy.org.au | Industry body for renewables and storage |

## 12. Known gaps and workarounds

| Gap | Why it exists | Workaround |
|-----|---------------|------------|
| No public per-NMI DER Register lookup | AEMO restricts access to NSPs | APP 12 request to your distributor for your own NMI |
| No retailer transparency reports on law enforcement disclosures | No statutory obligation comparable to telco regime | OAIC complaint; FOI for state owned retailers and distributors |
| Victoria operates outside the NERR | Historical state opt-out | Use the Victorian Energy Retail Code of Practice via the ESC site. CDR still applies. |
| Some retailers do not publish CDR Policies in obvious places | Compliance is recent (live since November 2022) | Search "[retailer name] Consumer Data Right policy" directly |
| WA outside NEM; Synergy is not currently a CDR data holder for energy | NEM scope only at present | Use Synergy's own request channels and WA privacy frameworks |
| NT outside NEM and outside CDR | Small isolated market | Power and Water customer services; NT Information Act for FOI |
| Smart meter "real-time data" capability only applies to meters installed from 30 November 2028 | Final determination December 2025 | Older smart meters still report at 30 minute resolution |
| 5-minute local data is not transmitted by Type 4 meters pre-2028 | Reporting cadence to MDP is 30 minutes | The data exists on the meter; a Home Energy Management System with the meter's HAN credentials can read it, but customer access pathways are limited |
| Pre-2017 Victorian meters may not record at 5 minutes locally | Older firmware | Check meter firmware version with retailer |
| Distributor BPQD data is shared with the LNSP but not directly to consumers | Rule 2024 No. 20 framework | Watch for AEMC follow-up rule changes on consumer access to BPQD |
| Type 4A meters have no comms | Customer refused Type 4 | Manual read only. Request data via the manual read schedule. |
| MDP retention is 7 years (NER 7.9) | Beyond settlement need | Historical data older than 7 years may have been deleted |
| Embedded network residents | Outside NERR / CDR | Contract with ENO is the only lever; AER exempt seller register helps identify the ENO |
| Third-party access to de-identified interval data | No general framework | AEMC Smart Meter Data Access Framework consultation ongoing |

---

## 13. Editorial notes

This document deliberately omits:

- Speculation on what a retailer or distributor "could" infer from interval data. The academic literature is established (occupancy patterns, sleep and wake times, appliance signatures, EV charging, major life changes) but this document focuses on the data flows themselves, not the inferences.
- Commercial product reviews.
- Smart meter health claims (out of scope; ARPANSA exposure standards apply).
- Detailed economic regulation revenue determinations.
- Gas market data flows (out of scope for an electricity grid telemetry document).
- Critical infrastructure obligations under the SOCI Act (adjacent but distinct from household data flows; see legal-framework-au.md).

**Items requiring re-check:**
- MDP retention period: NER clause 7.9 is the right area, exact subclause may shift with amendments. The 7-year minimum is well established in industry practice.
- Type 4A classification: confirmed via NER Schedule 7.4 and clause 7.8.4(h). The "customer-refused-comms" framing is the standard reading.
- AEMC Smart Meter Data Access Framework URL slug may shift as the consultation progresses.

**Last verified:** 11 May 2026.

---

## Appendix A. Sample request templates

### A.1 CDR Energy authorisation flow

CDR authorisations are made through an accredited data recipient's app, not a written letter. Process:

1. Pick an accredited recipient from <https://www.cdr.gov.au/find-a-provider>.
2. In the recipient's app, choose "Get your data" or similar.
3. The app redirects you to your retailer's CDR consent page.
4. Log in to your retailer's account.
5. Choose which data to share (account, billing, tariff, NMI standing, usage), for what period, and for how long.
6. Confirm. Data flows from retailer (and AEMO via the gateway, for DER and standing data) to the recipient.

You can revoke any time through your retailer's CDR management portal.

### A.2 APP 12 request to a retailer for your own meter data

For data not exposed via CDR, or for retailers outside CDR (WA, NT), use Australian Privacy Principle 12 access:

```
[Retailer name]
Privacy Officer / Information Access team
[Address or email]

[Date]

Subject: Request for access to personal information under Australian
Privacy Principle 12 (Privacy Act 1988)

Dear Privacy Officer,

Under Australian Privacy Principle 12 of the Privacy Act 1988 (Cth),
I request access to the following personal information held about me:

1. All metering data (interval consumption, generation, demand)
   recorded for NMI [insert NMI] for the period [insert dates,
   typically last 24 months or "since I became a customer"].

2. All billing data, payment history, tariff history, and account
   notes for my account [insert account number].

3. Any annotations, flags, or risk-rating data attached to my
   account, including hardship indicators, payment plan history,
   and complaints history.

4. The identity of the Metering Coordinator and Metering Data
   Provider currently appointed in respect of my NMI.

5. A list of any third parties (including affiliates, contractors,
   data analytics providers, debt collectors, and law enforcement
   agencies) to whom my personal information has been disclosed in
   the last 12 months, and the legal basis for each disclosure.

Please provide the response in machine-readable format (CSV or JSON
for the interval data; PDF or email for the rest) within the 30
calendar day timeframe permitted under the APPs.

Yours sincerely,
[Your name]
[Your address]
[Your email]
[Your phone]
```

### A.3 FOI request to a state-owned retailer or distributor

For state-owned entities (Synergy WA, Aurora TAS, Ergon Retail QLD, Power and Water NT, plus state-owned distributors), use the relevant state FOI Act:

```
[Agency name]
FOI Officer
[Address or online portal]

[Date]

Subject: Application under the [insert state FOI / RTI / Information Act]

Dear FOI Officer,

Under the [insert state FOI Act], I apply for access to the
following documents:

1. The number of requests received from Australian law enforcement
   agencies (including state police, AFP, ACIC, ASIO, and ATO) for
   customer metering data, customer location data, or customer
   account information in the [last financial year / specified
   period].

2. Of those requests, the number granted, refused, or partly granted,
   and the legal basis under which each was granted (e.g. warrant,
   notice, statutory disclosure, voluntary).

3. Any policy or procedure governing how [agency] responds to law
   enforcement requests for customer data.

4. Any data sharing agreement or memorandum of understanding with
   AEMO, the AER, or any other party for the sharing of customer or
   metering data.

I am prepared to pay reasonable FOI fees. If processing fees exceed
[$50 / $100], please notify me before proceeding.

Yours sincerely,
[Your name]
[Your address]
[Your email]
[Your phone]
```

### A.4 APP 12 request to your distributor for your DER Register record

```
[Distributor name]
Privacy Officer
[Address or email]

[Date]

Subject: Request for access to my personal information under APP 12

Dear Privacy Officer,

Under Australian Privacy Principle 12, I request access to the
following personal information held about me:

1. My entry on the AEMO Distributed Energy Resources Register
   for NMI [insert NMI], including device type, capacity, make,
   model, serial number, inverter standard, connection date, and
   any controllability flags.

2. Any Basic Power Quality Data (BPQD) recorded against my NMI
   since [start date].

3. Any dynamic operating envelope (DOE) dispatch instructions
   issued in respect of my connection.

Please provide the response in machine-readable format within the
30 calendar day timeframe permitted under the APPs.

Yours sincerely,
[Your name]
[Your address] (also state the property address for the NMI)
[Your email]
[Your phone]
```

---

## Last verified

Document compiled and verified May 2026. Type 4A description corrected against NER Schedule 7.4 and clause 7.8.4(h). AEMO CDR gateway framing corrected against AEMO's own CDR page. Retailer and distributor privacy URLs constructed from canonical site roots; confirm via the operator's site footer before circulating.
