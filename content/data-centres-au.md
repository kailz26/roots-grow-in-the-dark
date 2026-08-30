# Australian Data Centre Infrastructure - Source Map

A research index of public, primary-source URLs for investigating data centre development in Australia. Built for mindmap import. Every leaf is a source you can open and search yourself, not a press summary.

The structure is hierarchical: federal layer first, then state-by-state planning, water and land registries, network operators, a worked Perth council example, special precincts, industry signal, trade press, then specialist registers (native title and heritage, EPA, subsea cables, construction trades), then a methodology, a known gaps table, and editorial notes. A short methodology section shows how to chain these sources to investigate a single site.

Note on access: government registers are mostly free to search. Land titles and some title-related dealings cost money per search (roughly \$15 to \$40 depending on state). Some federal information held by FIRB and CISC is statutorily not public. Where that is the case, it is flagged. State government URLs occasionally get reorganised; if any link is dead, paste the page title into a search engine or use the Wayback Machine at <https://web.archive.org/>.

---

## Abbreviation key

| Acronym | Meaning |
|---|---|
| AEMO | Australian Energy Market Operator |
| ISP | Integrated System Plan |
| NEM | National Electricity Market (east coast, excluding WA and NT) |
| SWIS | South West Interconnected System (WA) |
| EPBC | Environment Protection and Biodiversity Conservation Act 1999 (federal) |
| FIRB | Foreign Investment Review Board |
| CISC | Cyber and Infrastructure Security Centre |
| SOCI | Security of Critical Infrastructure Act 2018 |
| AER | Australian Energy Regulator |
| RIN | Regulatory Information Notice |
| PPSR | Personal Property Securities Register |
| DA | Development Application |
| EIS | Environmental Impact Statement |
| SSD | State Significant Development (NSW) |
| SDP | Significant Development Pathway (WA) |
| REZ | Renewable Energy Zone |
| SIA | Strategic Industrial Area (WA) |
| SAP | Special Activation Precinct (NSW) |
| WAL | Water Access Licence |
| EES | Environment Effects Statement (Vic) |
| AHIMS | Aboriginal Heritage Information Management System (NSW) |
| AHIS | Aboriginal Heritage Inquiry System (WA) |
| NNTT | National Native Title Tribunal |
| AAPA | Aboriginal Areas Protection Authority (NT) |
| ACMA | Australian Communications and Media Authority |
| ACCC | Australian Competition and Consumer Commission |
| ASIC | Australian Securities and Investments Commission |
| DCCEEW | Department of Climate Change, Energy, the Environment and Water |
| AMSA | Australian Maritime Safety Authority |

## See also in this folder

- `energy-grid-telemetry-au.md` for the electricity that powers these facilities and the customer data flowing through them
- `surveillance-cameras-au.md` for the cameras feeding image data into these centres
- `netzero-surveillance-au.md` for the carbon-disclosure data infrastructure built on top
- `identity-au.md` for the federal digital ID systems hosted on this infrastructure
- `cyber-security-au.md` for how this infrastructure is secured (and breached)
- `cash-and-payment-privacy-au.md` for the financial data layer that runs on it
- `workplace-surveillance-au.md` for the workplace telemetry that feeds in
- `legal-framework-au.md` for the SOCI Act and the statutes governing critical infrastructure
- `citizens-companion-au.md` for your access rights over data held in these systems

---

## 1. Federal layer

### 1.1 Energy planning and the grid

#### **AEMO Integrated System Plan (ISP)**
The 20-year roadmap for the National Electricity Market. Tells you where transmission is being built, what generation is expected to retire, and when.

URL: <https://www.aemo.com.au/energy-systems/major-publications/integrated-system-plan-isp>

**What's accessible:** Full ISP report, supporting modelling spreadsheets, methodology, scenarios, and consultation submissions. The 2024 ISP is the current version, with a 2026 update in progress.

**Search tips:** Open the latest ISP overview PDF first for the headline maps. Then drill into the inputs, assumptions and scenarios page if you need the underlying numbers. The submissions during consultation are gold for industry positioning. Google search example: `"Integrated System Plan" "data centre" filetype:pdf`.

**Limits:** The ISP is a forecasting document, not an approvals register. It tells you what AEMO thinks should happen, not what is approved.

#### **AEMO Generation Information page (NEM connection queue)**
The closest thing Australia has to a public connection queue for the National Electricity Market. Lists existing, committed, and proposed generation projects.

URL: <https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/nem-forecasting-and-planning/forecasting-and-planning-data/generation-information>

**What's accessible:** Monthly updated spreadsheet with project name, location, capacity, fuel type, and status (existing, committed, proposed, withdrawn). Includes Key Connection Information published under National Electricity Rule 3.7F(3).

**Search tips:** Download the Excel file and filter by status. "Committed" means financial close. "Proposed" means in the pipeline at varying confidence levels. Cross-reference project names against state planning portals to find the EIS or DA.

**Limits:** Generation only, not load. Data centre connections show up as load on the network, not in this register. The Western Australian SWIS uses a separate Western Power process.

#### **Australian Energy Regulator (AER)**
Regulates network revenue and publishes performance data on transmission and distribution networks.

URL: <https://www.aer.gov.au/>

**What's accessible:** Network performance reports, revenue determinations, regulatory information notice (RIN) submissions from networks, network maps, and data on every regulated electricity and gas network.

**Search tips:** The Networks section at <https://www.aer.gov.au/industry/networks> lists every regulated entity. Each has a profile page with submissions and decisions. The RIN data dumps from networks contain detailed asset-level information.

**Limits:** Doesn't cover Western Power (SWIS), which is regulated under WA state law via the Economic Regulation Authority.

### 1.2 Environmental approvals

#### **EPBC Act Public Portal**
The current federal environmental referrals and decisions portal under the Environment Protection and Biodiversity Conservation Act 1999.

URL: <https://epbcpublicportal.environment.gov.au/all-referrals/>

**What's accessible:** Every referral lodged with the federal environment minister, the controlled action decisions, public comment periods, and final assessment decisions. Each entry has the proponent name, project description, and supporting documents.

**Search tips:** Use the "Open for comments" tab to find live referrals. Filter by state and date. For data centres, search keywords like "data centre", "hyperscale", "computing facility". Many are referred for water and biodiversity reasons.

**Limits:** Not every project triggers EPBC referral. A data centre on already-cleared industrial land, drawing town water, often does not. Public comment is open for only 10 business days per referral.

#### **Legacy EPBC public notices page**
The older public notices interface, still live and useful for historical referrals.

URL: <http://epbcnotices.environment.gov.au/>

**What's accessible:** Searchable archive of public notices on referrals, often with cleaner search by EPBC reference number.

### 1.3 Foreign investment, company and procurement registers

#### **FIRB - Register of Foreign Ownership of Australian Assets**
The federal foreign investment register, administered by the ATO under the Foreign Acquisitions and Takeovers Act 1975.

URL: <https://foreigninvestment.gov.au/guidance/conditions-and-reporting/register-foreign-ownership-australian-assets>

**What's accessible:** Public guidance on the regime, FIRB's annual report (which discusses approvals at aggregate level), and decisions of national interest. The FIRB Decisions Register on <https://firb.gov.au> lists redacted reasons for some decisions.

**Limits:** The register itself is NOT public. Only the regulator can see who owns what. Foreign acquirers must notify within 30 days of an event. So you cannot look up "who owns this data centre site" through FIRB. You can sometimes infer from FIRB media releases, ATO published statistics, and corporate announcements.

#### **ASIC Connect - company and business name search**
The federal company register. Every Australian company, business name, and registered scheme.

URL: <https://connectonline.asic.gov.au/RegistrySearch/faces/landing/SearchRegisters.jspx>

**What's accessible:** Free organisation name search returning ACN, ABN, status, and registered office. Paid extracts for current and historical company information, officeholders, and shareholders cost from \$19 to \$40 depending on document.

**Search tips:** Once you have an ACN from a title search, look up the company. Officeholders are usually the most useful field for tracing ownership. For nominee structures, the directors are often a clue to the real beneficial owner. Example: search by name "AirTrunk" or "NEXTDC" to get the ACN, then download a current company extract for officeholders and registered office.

**Limits:** Beneficial ownership is not public. Trusts are partly opaque. Foreign parents do not have to disclose unless the local entity is itself a registered foreign company.

#### **AusTender**
Central federal procurement system. Every Commonwealth contract over \$10,000 is published here.

URL: <https://www.tenders.gov.au/>

**What's accessible:** Open tenders, awarded contract notices, multi-use lists, standing offers. Searchable by agency, supplier, value, and category.

**Search tips:** For data centre intelligence, search supplier names like "Canberra Data Centres", "NEXTDC", "AWS", "Microsoft", "Macquarie Telecom". Filter contract notices by category 81111800 (computer services) or by value bands. The Department of Defence and Services Australia are the heaviest users.

**Limits:** State and local government procurement is not here. Some Defence contracts are exempt or redacted.

#### **Personal Property Securities Register (PPSR)**
The federal register for security interests over personal property (not real estate).

URL: <https://www.ppsr.gov.au/>

**What's accessible:** Search by organisation name, ACN, or serial number for registered security interests. A search costs \$2.

**Search tips:** Useful for spotting financiers behind a data centre operator. Also useful for finding leased equipment (chillers, generators) where the lessor has registered an interest.

**Limits:** Does not include land or fixtures to land. For real estate financing, look at title searches (mortgages section).

### 1.4 Communications, competition, and security

#### **ACMA - submarine cable protection zones**
The federal regulator for submarine cables and spectrum. Maintains the protection zones over cables of national significance under Schedule 3A of the Telecommunications Act 1997. See section 12 of this document for the full subsea cable regulatory map.

URL: <https://www.acma.gov.au/apply-protect-submarine-cable>

**What's accessible:** Maps and declarations for the three current protection zones (Northern Sydney, Southern Sydney, Perth), application guidance for new zones, current consultations, and the underlying legislative declarations on the Federal Register of Legislation.

**Search tips:** Each protection zone page has a coordinates schedule. Cross-reference with submarinecablemap.com to see which cables land in each zone. Recent variations (e.g. the May 2025 consultation on the Southern Sydney variation for the Tabua cable) signal new infrastructure.

#### **ACMA Register of Submarine Cable Protection Permits**
A separate ACMA register listing permit holders, the cables protected, and their landing locations. The closest thing to a "who owns what" register for telecom cables landing in Australia.

URL: <https://www.acma.gov.au/register-submarine-cable-protection-permits>

**What's accessible:** Permit holder, cable name, landing location, duration of permit.

**Search tips:** A protection zone without a listed permit holder may signal a zone declared proactively before a cable is finalised, which is a forward indicator of planned infrastructure.

#### **ACCC - mergers and acquisitions register**
The competition regulator's register of merger reviews.

URL: <https://www.accc.gov.au/public-registers/mergers-and-acquisitions-registers>

**What's accessible:** From 1 January 2026, mandatory merger notifications and outcomes are published here. Historical informal merger reviews from 2002 to 2025 are at the public informal merger reviews register.

**Search tips:** Search by party name. For data centre M&A, the parent groups (Macquarie Asset Management, Brookfield, Blackstone) are the names to chase. Public competition assessments (PCAs) contain detailed market analysis.

**Limits:** Not every transaction is reviewed. Below-threshold deals do not appear.

#### **Cyber and Infrastructure Security Centre (CISC) - SOCI Act**
Administers the Security of Critical Infrastructure Act 2018.

URL: <https://www.cisc.gov.au/legislation-regulation-and-compliance/soci-act-2018>

**What's accessible:** Legislation, regulator guidance, factsheets on critical infrastructure asset classes, public consultations on reforms.

**Limits:** The Register of Critical Infrastructure Assets itself is confidential under the SOCI Act. It is an offence to disclose registered information. Data storage and processing assets are within scope but the names of registered assets are not public. You will not find a list of critical data centres here.

### 1.5 Parliamentary oversight and open data

#### **Australian Parliament - committees and inquiries**
The federal parliamentary committee system. Every public inquiry, every submission, every Hansard transcript is here.

URL: <https://www.aph.gov.au/Parliamentary_Business/Committees>

**What's accessible:** Current and completed inquiries, submissions (most are public), public hearing transcripts, government responses. Submissions often contain detail proponents would not put in their own marketing.

**Search tips:** Use the site search for "data centre", "hyperscale", "AI infrastructure". The Senate Environment and Communications References Committee and the House Standing Committee on Communications and the Arts have both touched the sector. Read submissions from networks (AEMO, distribution companies) and from operators (NEXTDC, AWS). Google example: `site:aph.gov.au "data centre" submission`.

#### **data.gov.au**
Central Commonwealth open data catalogue.

URL: <https://data.gov.au/>

**What's accessible:** Over 30,000 datasets, including aggregated state and federal government data, with built-in mapping for spatial datasets.

**Search tips:** Useful for cross-checking specific datasets like the AER network performance data, BoM groundwater records, and Geoscience Australia infrastructure layers.

---

## 2. State planning portals

### 2.1 New South Wales

#### **NSW Major Projects portal**
The NSW state significant development (SSD) and state significant infrastructure (SSI) project register.

URL: <https://www.planningportal.nsw.gov.au/major-projects/projects>

**What's accessible:** Every SSD and SSI project, with full assessment documents, EIS, submissions received, conditions of approval, and post-approval modifications. Map-based search.

**Search tips:** Use the map filter to draw a polygon around an industrial area. Filter by application type "SSD" and by status "Under assessment" or "Determined". A data centre over \$30 million in the Sydney region is generally captured.

**Limits:** Only state-significant projects. Smaller data centres (and many fit-outs of existing buildings) go through council DA, not here.

#### **NSW Planning Portal Spatial Viewer**
Statewide map of zoning, planning controls, and overlays.

URL: <https://www.planningportal.nsw.gov.au/spatialviewer/>

**What's accessible:** Address search returning zoning under the relevant Local Environmental Plan, height of building, floor space ratio, heritage and biodiversity overlays.

**Search tips:** Always check zoning before assuming a site is fit for purpose. Industrial zones (IN1, IN2, IN3) are most common for data centres. Some are emerging in B7 Business Park.

#### **NSW Planning Portal Application Tracker (council DAs)**
The portal also indexes council development applications across NSW.

URL: <https://www.planningportal.nsw.gov.au/map>

**Search tips:** Filter by council, lodgement date, and development type. Useful when a project sits below the SSD threshold.

### 2.2 Victoria

#### **Planning Victoria - environmental assessments and EES**
The Victorian state pathway for major project environmental assessment under the Environment Effects Act 1978.

URL: <https://www.planning.vic.gov.au/environmental-assessments>

**What's accessible:** All current and past Environment Effects Statement (EES) projects, scoping requirements, public submissions, inquiry reports, and Minister's assessments.

**Search tips:** Browse projects at <https://www.planning.vic.gov.au/environmental-assessments/browse-projects>. Public exhibition of EES documents goes via Engage Victoria at <https://engage.vic.gov.au>.

**Limits:** The EES pathway is reserved for genuinely significant projects. Most data centres are determined under Planning and Environment Act 1987 council pathways, not EES.

#### **Engage Victoria**
The state-wide consultation platform where EES and other major project public submissions are run.

URL: <https://engage.vic.gov.au/>

**What's accessible:** Project pages, exhibition documents, submission portals, summaries of submissions received.

### 2.3 Queensland

#### **Office of the Coordinator-General - State Development Areas**
The Coordinator-General assesses major projects within State Development Areas (SDAs) and other coordinated projects.

URL: <https://www.coordinatorgeneral.qld.gov.au/work-with-us/state-development-areas>

**What's accessible:** Each of the 12 current SDAs has a page with the development scheme, current applications, decisions, and the boundary in spatial format.

**Search tips:** SDAs of likely data-centre relevance include Bromelton (logistics), Galilee (energy), Townsville and Gladstone (heavy industry with grid access). Most data centres are in PDAs or council areas, not SDAs.

#### **MyDAS2 - Queensland online development assessment**
The state's online lodgement and tracking system for development applications where the state is assessment manager or referral agency.

URL: <https://planning.dsdmip.qld.gov.au/>

**What's accessible:** Application search, SARA (State Assessment and Referral Agency) decisions, public submissions during consultation periods.

**Search tips:** SARA decisions are at <https://planning.dsdmip.qld.gov.au/sara-decisions>. Use map your DA tool to find applications in a region.

**Limits:** Council-only DAs are not in MyDAS2. Each Queensland council runs its own DA portal.

#### **Economic Development Queensland - Priority Development Areas**
PDAs are the QLD accelerated planning instrument administered by EDQ.

URL: <https://www.edq.qld.gov.au/priority-development-areas-pda/>

**What's accessible:** PDA boundaries, development schemes, current applications, planning instruments. The PDAs and developments map at <https://www.edq.qld.gov.au/edq-pdas-developments-map/> shows live spatial data.

### 2.4 Western Australia

#### **WA Planning Online**
The Western Australian Planning Commission and Development Assessment Panel lodgement and tracking portal.

URL: <https://planningonline.dplh.wa.gov.au/>

**What's accessible:** All WAPC and DAP applications. Subdivision, structure plans, scheme amendments, and Significant Development Pathway applications.

**Search tips:** DAP applications over \$2 million are the most useful filter. The Significant Development Pathway, in operation since March 2024, captures projects over \$20 million in Perth and \$5 million regionally.

#### **PlanWA - statewide planning data viewer**
The public mapping tool for planning, land, and heritage data in WA.

URL: <https://espatial.dplh.wa.gov.au/planwa/Index.html?viewer=planwa>

**What's accessible:** Zoning, region scheme overlays, heritage, structure plans, native title overlays, environmental constraints. Data at parcel level.

#### **Significant Development Pathway**
A WA pathway for projects of state significance, decided by the WAPC.

URL: <https://www.planning.wa.gov.au/significant-development-pathway/significant-development-applications>

**What's accessible:** All current and decided SDP applications. Each has supporting documents and decision reasons.

### 2.5 South Australia

#### **PlanSA - the statewide planning portal**
South Australia is the only state with a single statewide DA system.

URL: <https://plan.sa.gov.au/>

**What's accessible:** The Development Application Register at <https://plan.sa.gov.au/development_application_register>. Every DA in the state, search by address, applicant, or development type. Public consultation portals.

**Search tips:** This is the easiest planning system to investigate at scale because it is one system, not 68 councils. The map viewer at <https://dpti.geohub.sa.gov.au/portal/apps/webappviewer/> shows applications spatially.

### 2.6 Tasmania

#### **PlanBuild Tasmania**
The state portal for planning, building, plumbing, and environmental health enquiries.

URL: <https://www.planbuild.tas.gov.au/>

**What's accessible:** Address-based property report (planning zone, codes, overlays). Application services (lodgement and tracking) are live for City of Hobart, TasWater, and Heritage Tasmania.

**Limits:** Other Tasmanian councils run their own DA tracking. PlanBuild is being progressively rolled out.

#### **Tasmanian Planning - state planning information**
URL: <https://www.stateplanning.tas.gov.au/>

**What's accessible:** State Planning Provisions, Tasmanian Planning Scheme, projects of state significance.

### 2.7 Australian Capital Territory

#### **ACT Planning DA browse**
The Territory Planning Authority's browse-DA portal.

URL: <https://www.planning.act.gov.au/applications-and-assessments/development-applications/browse-das>

**What's accessible:** Current and decided DAs back to 2019, with full documentation. The DA Finder mobile app provides the same information on mobile.

**Search tips:** ACT is the densest concentration of federal-government-tenanted data centres in the country, especially around Hume and Fyshwick. Filter by suburb to find them.

### 2.8 Northern Territory

#### **NT Development Applications Online**
Run by the Northern Territory Land Information System.

URL: <https://www.ntlis.nt.gov.au/planning>

**What's accessible:** All currently advertised planning applications, ability to make submissions, and links into the underlying planning scheme.

#### **NT Planning Commission**
URL: <https://planningcommission.nt.gov.au/>

**What's accessible:** Strategic planning documents, area plans, and policy.

---

## 3. State water registers

### 3.1 New South Wales

#### **NSW Public Water Register**
The single point for water access licence and approval information under the NSW Water Management Act 2000.

URL: <https://waterregister.waternsw.com.au/>

**What's accessible:** Free search by licence number, holder name, water source, or approval. Returns volumes, conditions, dealings (transfers and trades).

**Search tips:** For data centres, check if a site has any associated WAL by searching the holder name once you have the company. WALs attach to entities, not parcels, but you can cross-check by the work approval at a property.

### 3.2 Victoria

#### **Victorian Water Register**
The state register of water entitlements under the Water Act 1989.

URL: <https://waterregister.vic.gov.au/>

**What's accessible:** Water shares, water-use licences, take and use licences, registration licences, bulk entitlements, environmental water. Searchable by licence number or holder.

### 3.3 Queensland

#### **QLD Water Entitlement Viewer**
Map-based search of Queensland water entitlements.

URL: <https://www.business.qld.gov.au/industries/mining-energy-water/water/maps-data/water-entitlement-viewer>

**What's accessible:** Active water licences and allocations, plotted spatially, with attributes. Underlying data is also on <https://www.data.qld.gov.au/dataset/water-entitlements> (CSV, updated quarterly).

#### **QLD Water Allocations Register**
URL: <https://www.business.qld.gov.au/industries/mining-energy-water/water/water-markets/register>

### 3.4 Western Australia

#### **WA Water Register**
DWER's licence and works approval register.

URL: <https://maps.water.wa.gov.au/>

**What's accessible:** Free search by property address, licence number, party name, or resource name. Includes a radius search tool.

**Search tips:** Useful for confirming whether a Perth industrial site has a groundwater licence attached. Many older industrial parcels in Welshpool, Kewdale, Malaga have legacy bores.

### 3.5 South Australia

#### **SA Water Register and mywater**
The DEW-administered water register under the Landscape South Australia Act 2019.

URL: <https://www.environment.sa.gov.au/topics/water-and-river-murray/water-licences-allocations-and-markets/water-register>

**What's accessible:** Free search of current permits, licences, allocations, and approvals. Some extracts attract a fee.

### 3.6 Tasmania

#### **WIST - Water Information System of Tasmania**
The DNRE-administered Tasmanian water entitlements and dam permits register.

URL: <https://wrt.tas.gov.au/wist/ui>

**What's accessible:** Search by licence number for water entitlements and dam permits. Underlying data spatially available on the LIST.

### 3.7 Northern Territory

#### **NT approved water extraction licences**
The NT Government list of approved groundwater and surface water extraction licences.

URL: <https://nt.gov.au/environment/water/licensing/water-extraction-licence/approved-water-extraction-licences>

**What's accessible:** Public list with resource, holder, and rights. Trade register at <https://nt.gov.au/environment/water/licensing/water-extraction-licence/water-trade-register>.

---

## 4. State land and title registries

Title searches are the most reliable way to confirm who owns a parcel and what dealings are registered against it. All states charge a regulated fee per search.

#### **NSW Land Registry Services**
URL: <https://www.nswlrs.com.au/>

**What's accessible:** Title searches by lot/DP, address, or name. Indicative cost around \$17.60 per title (2024-25 fee), plus extras for plans (\$5.50), dealings (\$15.50 each), and historical searches.

**Search tips:** Free preliminary search returns basic property information. For full title, dealings, and plans, you pay per item. Use a registered information broker (InfoTrack, GlobalX, CITEC Confirm) if you want batch searches.

#### **Land Use Victoria - LANDATA**
URL: <https://www.landata.online/>

**What's accessible:** Title searches via LANDATA. A registered search statement (copy of title) starts from around \$7.35. A full search with mortgages and plans typically lands under \$20.

**Search tips:** Initiate searches with volume/folio if you have it, otherwise a Land Index Fee applies. Fees scheduled to rise from 1 July 2026 for the first time in 20 years.

#### **Titles Queensland**
URL: <https://www.titlesqld.com.au/>

**What's accessible:** Online Title and Image Search at <https://search.titlesqld.com.au/>. Search and document costs typically run \$20 to \$50.

#### **Landgate (Western Australia)**
URL: <https://www.landgate.wa.gov.au/>

**What's accessible:** Title searches via Land Enquiry Services (login required for paid searches). Free to search a name and view title reference numbers; paid for the actual certificate of title and dealings. Current schedule on the 2025-26 fee PDF.

#### **SAILIS - South Australian Integrated Land Information System**
URL: <https://sailis.lssa.com.au/home/public>

**What's accessible:** Free property search by address. Paid Register Search Plus returns the full title, plan, and dealings. Historical title images for 1858 to 1992 available free for personal use.

#### **The LIST (Tasmania)**
URL: <https://www.thelist.tas.gov.au/>

**What's accessible:** A current land title search costs \$38.20 per document (statutory charge as at 1 July 2025), with scanned dealings the same price. Anyone can search; no identity check required.

#### **ACTLIS**
URL: <https://actlis.act.gov.au/>

**What's accessible:** Title search at <https://actlis.act.gov.au/titleSearch>. Check search (free) shows land parcel and current registered instruments. Full title search incurs a fee. Schedule via Access Canberra.

#### **NTLIS - Integrated Land Information System**
URL: <https://www.ntlis.nt.gov.au/>

**What's accessible:** Land title searches. External clients require an account with SSL certificate. Statutory fees apply, billed monthly. Public records search at <https://nt.gov.au/property/land-titles-office/search-for-a-land-title>.

### Land valuation and rates

Most state land registries give ownership but not rateable value. For that, use each state's separate valuation service. A parcel tripling in value with no visible DA is a strong signal that a proponent has quietly exercised a purchase option.

- **NSW Valuer General**: <https://www.valuergeneral.nsw.gov.au/>
- **VIC Valuer-General Victoria** within DTP: <https://www.land.vic.gov.au/valuations>
- **QLD land valuations via Queensland Globe**: <https://qldglobe.information.qld.gov.au/>
- **WA Landgate Valuation Services**: <https://www0.landgate.wa.gov.au/business-and-government/valuations>
- **SA Valuer-General**: <https://www.sa.gov.au/topics/planning-and-property/land-and-property-ownership/property-valuation>
- **Tasmania Valuer-General**: <https://nre.tas.gov.au/land-tasmania/property-valuations>
- **ACT Revenue Office**: <https://www.revenue.act.gov.au/rates>
- **NT Valuer-General**: <https://nt.gov.au/property/property-valuations>

---

## 5. Transmission and distribution networks

A data centre needs power. The transmission company decides if a connection at high voltage is feasible. The distribution company decides at lower voltage. Both publish maps that hint at where capacity exists.

### 5.1 Transmission

#### **Transgrid (NSW and ACT transmission)**
URL: <https://www.transgrid.com.au/about-us/network>

**What's accessible:** Interactive network map showing 500 kV, 330 kV, 220 kV, and 132 kV lines and substations. Transmission Annual Planning Report (TAPR) at <https://tapr.transgrid.com.au/>. Map portal at <https://transgridmaps.com.au/transgrid/maps>.

#### **AusNet (Victoria transmission)**
URL: <https://www.ausnetservices.com.au/electricity/transmission-network>

**What's accessible:** GridView interactive map at <https://gridview.ausnetservices.com.au/> shows distribution and substations. Rosetta Data Portal at <https://dapr.ausnetservices.com.au/> provides transmission terminal stations and sub-transmission overlays.

#### **Powerlink (Queensland transmission)**
URL: <https://www.powerlink.com.au/our-network>

**What's accessible:** Network map showing 1,700 km of transmission, 154 substations across Queensland. Project tracker at <https://www.powerlink.com.au/projects>.

#### **Western Power (WA SWIS - both transmission and distribution)**
URL: <https://www.westernpower.com.au/>

**What's accessible:** Network Capacity Mapping Tool at <https://www.westernpower.com.au/resources-education/calculators-tools/network-capacity-mapping-tool/>. Transmission System Plan and Network Opportunity Map (iNOM) updated daily at 8.30am AWST. Spatial files available for download via data.wa.gov.au.

**Search tips:** iNOM is the single best public source for SWIS connection availability. Filter by zone substation to see headroom.

#### **ElectraNet (SA transmission)**
URL: <https://electranet.com.au/network/map/>

**What's accessible:** Interactive transmission network map at 330, 275, 132 and 66 kV. 99 substations across SA.

#### **TasNetworks (Tasmania transmission and distribution)**
URL: <https://www.tasnetworks.com.au/>

**What's accessible:** Combined transmission and distribution network. Tasmanian electricity infrastructure layer at <https://maps.stategrowth.tas.gov.au/portal/apps/webappviewer/index.html?id=05d7aa53c3c146eaafd027dab9d07e9c>.

#### **Evoenergy (ACT distribution)**
URL: <https://www.evoenergy.com.au/about-us/about-our-network/network-coverage>

**What's accessible:** Network coverage map. ACT distribution network of 14 zone substations, 2,394 km overhead and 2,694 km underground. Transmission to ACT comes via Transgrid.

#### **Power and Water Corporation (NT)**
URL: <https://www.powerwater.com.au/about/what-we-do/power-networks-and-supply>

**What's accessible:** Three regulated networks (Northern, Tennant Creek, Southern) and the Transmission and Distribution Annual Planning Report. The NT is not on the NEM and not on AEMO's GIS.

### 5.2 Distribution networks (NSW)

#### **Ausgrid (Sydney, Central Coast, Hunter)**
URL: <https://www.ausgrid.com.au/About-Us/Who-we-are/Network-area-map>

**What's accessible:** Network area map. Rosetta Data Portal at <https://dtapr.ausgrid.com.au/> has 132 kV, 66 kV, 33 kV sub-transmission overlays, zone substations, and bulk supply points. Distribution zone substation data in CSV at <https://data.nsw.gov.au/data/dataset/distribution-zone-substation>.

#### **Endeavour Energy (Western Sydney, Blue Mountains, Illawarra)**
URL: <https://www.endeavourenergy.com.au/our-network>

**What's accessible:** Connection Opportunity Map at <https://dapr.endeavourenergy.com.au/connections/>. Overlays for sub-transmission and zone substations.

#### **Essential Energy (regional NSW and southern QLD)**
URL: <https://www.essentialenergy.com.au/about-us/our-network-area>

**What's accessible:** Network area map and overhead network maps at <https://www.essentialenergy.com.au/our-network/overhead-network-maps>.

### 5.3 Distribution networks (VIC)

Five distributors, each with its own area:

#### **CitiPower and Powercor**
URL: <https://www.powercor.com.au/network-planning-and-projects/network-data/>

**What's accessible:** Postcode network locator at <https://www.powercor.com.au/power-outages-and-emergencies/postcode-network-locator/>. Network planning reports.

#### **Jemena (Northwest Melbourne)**
URL: <https://jemena.com.au/>

#### **United Energy (East and southeast Melbourne, Mornington Peninsula)**
URL: <https://www.ue.com.au/>

#### **AusNet (Eastern Victoria distribution)**
Same parent as transmission. URL: <https://www.ausnetservices.com.au/>

### 5.4 Distribution networks (other states)

#### **Energex (SE Queensland)**
URL: <https://www.energex.com.au/about-us/about-our-network/our-service-map>

**What's accessible:** Service map and Network Load and Export Capacity Map at <https://www.energex.com.au/about-us/company-reports,-plans-and-charters/network-load-capacity-map>.

#### **Ergon Energy (regional Queensland)**
URL: <https://www.ergon.com.au/network/about-us/about-our-network/our-service-map>

**What's accessible:** Service map. Distribution network spatial extracts on <https://www.data.qld.gov.au/dataset/ergon-energy-electrical-distribution-network-series>.

#### **SA Power Networks**
URL: <https://www.sapowernetworks.com.au/>

**What's accessible:** Network Visualisation Portal showing zone substations and HV network. 406 zone substations across SA.

---

## 6. Council-level worked example: Perth

WA councils each run their own development application search alongside the state Planning Online portal. For data centres in Perth's industrial belts, the council DA portal is usually where the documents land first.

#### **City of Stirling (Malaga, Osborne Park)**
URL: <https://www.stirling.wa.gov.au/developing-property>

**What's accessible:** eTrack application search at <https://onlineservices.stirling.wa.gov.au/eProperty/P1/eTrack/eTrackApplicationSearchResults.aspx>. Includes development applications, building permits, and demolition permits.

**Search tips:** The default filter shows the last 28 days. Change the period filter for older searches. Malaga is a likely industrial cluster for data centres given proximity to power and fibre.

#### **City of Cockburn (Bibra Lake, Henderson, Jandakot)**
URL: <https://www.cockburn.wa.gov.au/Building-Planning-and-Roads/Applications-and-Permits/Planning-application>

**What's accessible:** Planning Online at <https://www.cockburn.wa.gov.au/Building-Planning-and-Roads/Applications-and-Permits/Planning-Online> for live applications.

**Search tips:** Henderson contains the Australian Marine Complex; Bibra Lake has industrial land near Murdoch University. Both have power and fibre advantages.

#### **City of Canning (Welshpool, Kewdale, Cannington)**
URL: <https://www.canning.wa.gov.au/plan-and-build/planning-services/development-applications/>

**What's accessible:** Application Lodgement and Tracking via My Canning portal at <https://www.canning.wa.gov.au/residents/building-here/application-lodgement-and-tracking>. Major-DA listings on Your Say Canning at <https://www.yoursaycanning.com.au/projects>.

**Search tips:** Welshpool and Kewdale are Perth's mature industrial heart, served by both Western Power transmission and several fibre providers. Many existing logistics warehouses on lots well-suited to retrofit. Recent DAP applications have included warehouses with large floorplates.

#### **City of Kwinana (Kwinana SIA)**
URL: <https://www.kwinana.wa.gov.au/business-and-development/development-and-subdivisions/development-planning-applications>

**What's accessible:** Development and planning application information. Larger projects in the Kwinana SIA may go through DevelopmentWA and the Significant Development Pathway rather than the council.

#### **City of Swan (Hazelmere, Malaga edge, Midland)**
URL: <https://www.swan.wa.gov.au/plan-and-build/planning/development-application>

**What's accessible:** Council DA portal. Hazelmere Industrial Area is an emerging precinct with several large warehousing and logistics approvals.

#### **City of Wanneroo (Neerabup, Pinjar)**
URL: <https://www.wanneroo.wa.gov.au/info/20017/planning_and_building/345/submitting_a_development_application>

**What's accessible:** Application submission and search. Neerabup Industrial Area is a designated growth precinct on the city's northern edge near the Pinjar gas-fired power station.

#### **City of Perth (CBD)**
URL: <https://perth.wa.gov.au/building-and-planning/planning-and-building-applications/development-applications>

**What's accessible:** Building and Development Applications Received and Approved page, updated weekly. Advertised planning applications. Contact (08) 9461 3366.

**Search tips:** The Perth CBD is unlikely to host hyperscale data centres but is the address of choice for edge and carrier-neutral colocation. Look for fit-out applications in office towers.

---

## 7. Special precincts and accelerated zones

### 7.1 NSW Special Activation Precincts (SAPs)

#### **NSW Special Activation Precincts**
URL: <https://www.nsw.gov.au/regional-and-primary-industries/regional-business-and-economy-nsw/special-activation-precincts>

**What's accessible:** Five precincts (Parkes, Wagga Wagga, Moree, Snowy Mountains, Williamtown). Each has a master plan and a streamlined SSD pathway. Planning Portal page at <https://www.planning.nsw.gov.au/plans-for-your-area/special-activation-precincts>.

**Search tips:** Parkes National Logistics Hub is the most likely SAP for data centre interest given inland rail and grid access. Williamtown is defence-aerospace-focused but has skilled workforce relevance.

#### **Regional Growth NSW Development Corporation (RGDC)**
URL: <https://www.rgdc.nsw.gov.au/precincts>

**What's accessible:** Project pages for each SAP, including investment prospectuses.

### 7.2 Renewable Energy Zones

#### **NSW REZs (EnergyCo)**
URL: <https://www.energyco.nsw.gov.au/renewable-energy-zones>

**What's accessible:** Five declared REZs (Central-West Orana, New England, Hunter-Central Coast, Illawarra, South West). Interactive map at <https://caportal.com.au/energyco/rez>. Central-West Orana received planning approval June 2024.

#### **Victorian REZs (VicGrid)**
URL: <https://www.vicgrid.com.au/transmission-planning/renewable-energy-zones>

**What's accessible:** Six proposed REZs in the 2025 Victorian Transmission Plan, with consultation closed March 2026 and Ministerial declaration pending. Includes a Gippsland shoreline zone for offshore wind cable corridors.

#### **Queensland REZs**
URL: <https://www.energyandclimate.qld.gov.au/energy/renewable-energy-zones>

**What's accessible:** 12 potential REZs at planning or in-flight stage. Powerlink is REZ Delivery Body. Three in-flight REZs as of 2025 (Western Downs, Southern Downs, Far North Queensland). Powerlink's REZ page at <https://www.powerlink.com.au/rez>.

### 7.3 Queensland State Development Areas

#### **Current SDAs**
URL: <https://www.coordinatorgeneral.qld.gov.au/work-with-us/state-development-areas/current-state-development-areas>

**What's accessible:** Each SDA has a development scheme and current applications register. 12 SDAs include Bromelton, Bundaberg, Cairns South, Gladstone, Townsville and others.

### 7.4 WA Strategic Industrial Areas

#### **WA Strategic Industrial Areas overview**
URL: <https://www.wa.gov.au/organisation/department-of-energy-and-economic-diversification/western-australias-strategic-industrial-areas>

**What's accessible:** Statewide list of SIAs, lead agency contacts, and overview of each.

#### **DevelopmentWA (Kwinana, Latitude 32, others)**
URL: <https://developmentwa.com.au/>

**What's accessible:** Project pages for each industrial estate, including Kwinana SIA at <https://developmentwa.com.au/projects/industrial-and-commercial/kwinana-sia/overview> and Latitude 32 at <https://developmentwa.com.au/projects/industrial-and-commercial/latitude-32-industry-zone/overview>.

---

## 8. Industry and corporate signal

### 8.1 ASX disclosures

#### **NEXTDC (ASX:NXT)**
URL: <https://www.nextdc.com/investor-centre>

**What's accessible:** All ASX announcements, financial reports, and investor presentations. ASX page at <https://www.asx.com.au/markets/company/NXT>.

**Search tips:** Capacity announcements and capital raises (the recent A\$1.7 billion hybrid offering announced 7 May 2026 is one) are the most informative for understanding pipeline and funding.

#### **Macquarie Group (ASX:MQG)**
URL: <https://www.macquarie.com/au/en/investors.html>

**What's accessible:** Through Macquarie Asset Management, Macquarie is a controlling owner of AirTrunk and other infrastructure plays. Annual results and investor presentations name key infrastructure assets.

#### **AGL (ASX:AGL) and Origin (ASX:ORG)**
- AGL: <https://www.agl.com.au/about-agl/investors>
- Origin: <https://www.originenergy.com.au/about/investors-media/>

**What's accessible:** Both companies have publicly discussed AI and data centre demand as an emerging load category.

#### **Stanwell**
URL: <https://www.stanwell.com/>

**What's accessible:** Stanwell is owned by the Queensland Government, not ASX-listed. Annual reports and corporate publications. Direct relevance through power purchase agreements and the Tarong / Stanwell power station portfolios.

### 8.2 Hyperscaler newsrooms

#### **Microsoft Australia News Centre**
URL: <https://news.microsoft.com/en-au/>

**Search tips:** Major announcements (the 2023 \$5 billion Australia commitment, subsequent regional commitments) are first issued here.

#### **Google Cloud blog**
URL: <https://cloud.google.com/blog>

**Search tips:** Filter by region. Google has confirmed a Sydney region and a Melbourne region.

#### **AWS news (Australia and global)**
URL: <https://aws.amazon.com/about-aws/whats-new/>

**Search tips:** Major investments (the Melbourne region, the \$1.3 billion Top Secret Cloud) appear on the global "what's new" feed and the AWS Public Sector blog.

#### **Meta newsroom**
URL: <https://about.fb.com/news/>

**Search tips:** Meta has not built owner-operated data centres in Australia. Announcements relate to subsea cables (Indigo, JGA-S, Bifrost) instead.

### 8.3 Subsea cable intelligence

#### **TeleGeography Submarine Cable Map**
URL: <https://www.submarinecablemap.com/>

**What's accessible:** Free interactive map of every commercial submarine cable. Australia country page at <https://www.submarinecablemap.com/country/australia>. Landing point pages including Perth at <https://www.submarinecablemap.com/landing-point/perth-wa-australia>.

**Search tips:** Click any cable for ownership, length, ready-for-service date, and landing points. New cables in planning are flagged. Cross-reference with ACMA protection zones (see section 12).

### 8.4 LinkedIn approach for project intelligence

LinkedIn is not a public register, but it is a useful supplement.

**Search approach:**
- Search for job ads at hyperscaler and operator names with location filters (Perth, Sydney suburbs, Melbourne, Brisbane).
- Look for "Site Selection Manager", "Data Center Engineering", "Critical Facilities" roles.
- Job postings at specific suburbs frequently confirm a build is happening before any DA is lodged.
- Employee posts about ribbon cuttings or commissioning leak project status.

**Limits:** Inference, not confirmation. Always cross-check against a council DA or AEMO connection record.

---

## 9. Independent press and trade press

The user reading this is sceptical of mainstream news. Trade press is technical and well-sourced. Independent investigative outlets are prepared to go deeper than wire services.

#### **DataCenterDynamics (DCD)**
URL: <https://www.datacenterdynamics.com/>

**What's accessible:** Largest dedicated data centre publication globally. Australian filter at <https://www.datacenterdynamics.com/en/news/?term=australasia>.

**Search tips:** Best single source for new project announcements, capacity, and corporate moves. Free to read.

#### **Capacity Media**
URL: <https://www.capacitymedia.com/>

**What's accessible:** Telecoms and data infrastructure trade press. Subsea cable focus. Some content paywalled.

#### **iTnews Australia**
URL: <https://www.itnews.com.au/>

**What's accessible:** Australian enterprise IT news including government cloud and data centre contracts. Regular coverage of AWS, Microsoft, NEXTDC, CDC. Free with sign-up.

#### **RenewEconomy**
URL: <https://reneweconomy.com.au/>

**What's accessible:** Clean energy news and analysis. Active and informed coverage of data centres as a grid load. Tagged data centre articles searchable from the front page.

#### **pv magazine Australia**
URL: <https://www.pv-magazine-australia.com/>

**What's accessible:** Solar and storage trade press with significant data centre coverage given the energy intersection.

#### **Crikey**
URL: <https://www.crikey.com.au/>

**What's accessible:** Subscription-only investigative and analysis. Has covered the politics of AI infrastructure and data centre policy in Australia.

**Limits:** Paywalled. Subscription required.

#### **The Saturday Paper**
URL: <https://www.thesaturdaypaper.com.au/>

**What's accessible:** Long-form investigative print and digital. Subscription-based.

#### **ABC Background Briefing (and ABC News)**
URL: <https://www.abc.net.au/listen/programs/backgroundbriefing>

**What's accessible:** Investigative radio podcast. Searchable archive. Free.

**Note:** Mainstream press is included for completeness but should be cross-checked against primary records before citing.

---

## 10. Native title and cultural heritage registers

Data centre sites in regional or fringe-urban Australia frequently trigger native title and Aboriginal heritage checks. These are public registers in most states. A registered heritage site on or adjacent to a parcel materially affects approval time and cost. Hyperscale developers run these searches as standard due diligence.

### National

#### **National Native Title Tribunal (NNTT)**
URL: <https://www.nntt.gov.au/>

**What's accessible:** Register of native title determinations, registered native title bodies corporate (RNTBCs), claimant applications, ILUAs (Indigenous Land Use Agreements), and future act notices. Free search by location or claimant name.

**Search tips:** Use the determinations search by parcel coordinates or description. A registered claim over a site does not block development but triggers a formal notification and consultation process under the Native Title Act 1993.

### State and territory heritage registers

#### **NSW Aboriginal Heritage Information Management System (AHIMS)**
URL: <https://www.heritage.nsw.gov.au/topics/aboriginal-cultural-heritage/aboriginal-heritage-information-management-system/>

**What's accessible:** Free public search for recorded Aboriginal sites, declared Aboriginal Places, and cultural heritage assessment reports. Search by place name, lot/DP, or coordinates.

**Search tips:** Run a search before assuming a site is "clean". Many industrial areas in Western Sydney and regional NSW have undetermined site records.

#### **Victorian Aboriginal Heritage Register**
Administered by First Peoples - State Relations within the Victorian Government.
URL: <https://www.firstpeoplesrelations.vic.gov.au/aboriginal-heritage-register>

**What's accessible:** Access to registered cultural heritage places and objects. Related mapping work via the Victorian Aboriginal Heritage Council at <https://www.aboriginalheritagecouncil.vic.gov.au/>.

**Search tips:** An approved Cultural Heritage Management Plan (CHMP) is often a condition of any DA on certain land classes. The register shows whether a CHMP has been lodged.

#### **Queensland Cultural Heritage Database and Register**
URL: <https://www.qld.gov.au/environment/cultural-heritage/database-register>

**What's accessible:** Free public search for Aboriginal and Torres Strait Islander cultural heritage places, landscape features, and objects. Searchable by location, site name, or registration number.

**Search tips:** Spatial viewers and registers move between QLD departments periodically. If the link is dead, search "Queensland cultural heritage database" and check the current administering department.

#### **Western Australia - Aboriginal Heritage Inquiry System (AHIS)**
URL: <https://www.dplh.wa.gov.au/ahis>

**What's accessible:** Public spatial viewer of registered Aboriginal heritage sites and place details. Search by lot/plan, street address, or site name. Sites are graded by reliability and significance.

**Search tips:** DWER and DPLH manage separate heritage databases. AHIS is the primary for Aboriginal heritage. Some surveys are confidential; most become public after a decision.

#### **South Australia - Native Title and Cultural Heritage**
URL: <https://www.environment.sa.gov.au/topics/aboriginal-affairs/native-title>

**What's accessible:** Native title claimant applications, determinations, and ILUAs. Cultural heritage registers are administered by Aboriginal Affairs and Reconciliation within the Attorney-General's Department; public access is limited and direct contact is the usual path.

#### **Tasmania - Aboriginal Heritage Register**
URL: <https://www.aboriginalheritage.tas.gov.au/>

**What's accessible:** Public register of Aboriginal heritage places, with search by location or site ID. Some sensitive information is redacted.

#### **Northern Territory - Heritage Register and Sacred Sites**
URL: <https://nt.gov.au/community/heritage-arts-and-museums/heritage/heritage-register>

**What's accessible:** NT Heritage Register including historical heritage. Sacred sites are administered separately by the Aboriginal Areas Protection Authority (AAPA) at <https://www.aapant.org.au/> - public location searches for Authority Certificates are possible by area.

#### **ACT - Heritage Register**
URL: <https://www.environment.act.gov.au/heritage/act-heritage-register>

**What's accessible:** ACT Heritage Register including Aboriginal heritage entries. Searchable by location and name.

**Why this matters for data centres:** A DA-approved site can still be blocked or delayed by a late heritage objection. Checking these registers before a purchase option is exercised is de-risking. Heritage findings on a parcel can also create cost lines (cultural heritage management plans, monitor wages, training, salvage) that change project economics.

---

## 11. Environmental Protection Authority licences

Data centres run diesel generators for backup. Large banks of chillers and cooling towers generate continuous noise. Both attract EPA licences in most states. A site may have a DA approved but not yet have an EPA licence for backup generators - that is a signal that construction is further away than the DA suggests. Conversely, a site with active EPA generator and diesel storage licences but no recent DA is almost certainly an operational data centre.

### Federal note
There is no federal EPA. Environmental approvals at federal level are limited to the EPBC Act (section 1.2). Day-to-day pollution licensing sits with state authorities.

### State EPA registers

#### **NSW EPA Public Register**
URL: <https://www.epa.nsw.gov.au/your-environment/public-register>

**What's accessible:** Environment protection licences, penalty notices, enforceable undertakings, and pollution monitoring data. Search by business name, suburb, or licence number.

**Search tips:** Look for licence schedule activities like "generation of electricity by combustion", "diesel fuel storage", or "cooling water systems".

#### **Victoria EPA Permission Register**
URL: <https://permissionregister.epa.vic.gov.au/>

**What's accessible:** All EPA permissions (licences, permits, registrations) currently in effect. Searchable by address, activity type, permission number, or applicant name. Each entry has conditions, expiry, and compliance history.

**Search tips:** Use the map view to see permissions near your parcel. Filter by activity type for cooling, generation, or trade waste.

#### **Queensland - environmental authorities (ERAs)**
URL: <https://www.qld.gov.au/environment/pollution/management/environmental-authorities>

**What's accessible:** Register of environmental authorities (EAs) for Environmentally Relevant Activities (ERAs). Search by holder name, location, or EA number.

**Search tips:** Categories that touch data centres include chemical storage, fuel burning, and electricity generation from non-renewable sources for backup. ERA numbers are periodically renumbered under amendments to the Environmental Protection Regulation; verify the current ERA number on the regulation rather than relying on a fixed list.

#### **WA DWER environmental licensing**
URL: <https://www.dwer.wa.gov.au/water-and-environmental-regulation/environmental-licensing>

**What's accessible:** Prescribed premises licences under Part V of the Environmental Protection Act 1986. Public search at <https://www.dwer.wa.gov.au/find-licence>.

**Search tips:** Data centre premises are often licensed for emissions to air (combustion generation) and noise.

#### **South Australia EPA licences and registers**
URL: <https://www.epa.sa.gov.au/data_and_publications/registers_and_licences>

**What's accessible:** Environment licences for prescribed activities of environmental significance. Search by business name or location. Each licence has conditions, compliance codes, and any exemptions.

#### **Tasmania EPA licences**
URL: <https://epa.tas.gov.au/register-of-licences>

**What's accessible:** Environment licences for activities with potential for significant environmental impact.

#### **Northern Territory EPA registers**
URL: <https://ntepa.nt.gov.au/public-registers>

**What's accessible:** Waste discharge licences, environmental approval register, and environmental audit reports.

#### **ACT - Environment Protection Authority**
URL: <https://www.environment.act.gov.au/environment/environment-protection-authority>

**What's accessible:** Environmental authorisations and notices. Smaller than other state EPAs.

### Dangerous goods licensing

Backup diesel storage above thresholds (typically 500L or 1,000L depending on jurisdiction) triggers dangerous goods licensing under state work safety regulators rather than the EPA.

- **NSW SafeWork** dangerous goods notifications: <https://www.safework.nsw.gov.au/your-industry/dangerous-goods>
- **WorkSafe Victoria** dangerous goods licences: <https://www.worksafe.vic.gov.au/dangerous-goods>
- **Workplace Health and Safety Queensland**: <https://www.worksafe.qld.gov.au/safety-and-prevention/hazards/hazardous-chemicals>
- **DMIRS Western Australia** dangerous goods licensing: <https://www.dmirs.wa.gov.au/safety-and-business/dangerous-goods>
- **SafeWork SA**: <https://www.safework.sa.gov.au/>
- **WorkSafe Tasmania**: <https://worksafe.tas.gov.au/>
- **WorkSafe ACT**: <https://www.worksafe.act.gov.au/>
- **NT WorkSafe**: <https://worksafe.nt.gov.au/>

**Why it matters together with DAs:** A site with a recent DA approval but no active EPA generator licence usually means either the DA is speculative (not funded to construction), or the developer has not yet submitted the licence application (a 3 to 6 month signal), or they intend to run on grid power only (unlikely for a hyperscale facility).

---

## 12. Subsea cable landings - verified regulatory map

Subsea telecommunications cables in Australian waters are regulated under **Schedule 3A of the Telecommunications Act 1997**, administered by **ACMA**. Schedule 3A was inserted into the Act in 2005 by the Telecommunications and Other Legislation Amendment (Protection of Submarine Cables and Other Measures) Act 2005. There are two ACMA instruments to know about, plus several parallel federal and state regimes.

#### **ACMA - Schedule 3A protection zones and installation permits**
URL: <https://www.acma.gov.au/submarine-cables> and <https://www.acma.gov.au/apply-protect-submarine-cable>

**What's accessible:** Three declared protection zones (Northern Sydney, Southern Sydney, Perth), application guidance, current variations and consultations. Each zone declaration is also on the Federal Register of Legislation.

**Two main instruments:**
1. **Protection zone declarations.** ACMA may declare a protection zone over a cable of national significance. ACMA must consult the Environment Secretary and the public before declaring one. Activities inside the zone are prohibited or restricted, and damaging a cable inside a zone is an offence.
2. **Non-protection zone installation permits.** A carrier may apply to ACMA for a permit to install one or more international submarine cables in Australian waters that are outside a protection zone and outside state or NT coastal waters.

#### **ACMA Register of Submarine Cable Protection Permits**
URL: <https://www.acma.gov.au/register-submarine-cable-protection-permits>

**What's accessible:** Permit holder, cable name, landing location, duration of protection. The closest thing to a "who owns what" register for telecom cables landing in Australia.

#### **Schedule 3A statutory text (AustLII)**
URL: <https://classic.austlii.edu.au/au/legis/cth/consol_act/ta1997214/sch3a.html>

**What's accessible:** The actual statute. Offences, permit conditions, the protection zone declaration process. Useful for verifying anything an operator or agency tells you.

### Parallel regimes that apply regardless of ACMA permit status

- **EPBC / DCCEEW** for environmental significance: <https://epbcpublicportal.environment.gov.au/all-referrals/>. Cable landings in seagrass, reef, listed species habitat, or Ramsar wetlands typically trigger referral.
- **AMSA (Australian Maritime Safety Authority)** for navigational safety, hydrographic charting, and cable burial advice: <https://www.amsa.gov.au/>
- **Department of Defence** for restricted military zones (e.g. the East Australian Exercise Area).
- **National Native Title Tribunal** for sea country future-act notification where the cable corridor crosses a registered sea country claim: <https://www.nntt.gov.au/>
- **FIRB** for foreign acquisitions of cable interests above thresholds: <https://firb.gov.au/>
- **State coastal management authorities** for the 0 to 3 nautical mile coastal water strip. ACMA's permit regime does not cover state and NT coastal waters; each state administers its own coastal permits inside that band.

### What NOPTA is not

The National Offshore Petroleum Titles Administrator (https://www.nopta.gov.au/) manages petroleum and greenhouse gas storage titles under the Offshore Petroleum and Greenhouse Gas Storage Act 2006. Subsea telecom cables sit in a different regime entirely. NOPTA is only relevant as situational context if a cable route happens to cross active petroleum titles, which can trigger consultation under the cable's own approval process. It is not a register of telecom cables and does not issue cable permits.

**Limits:** No single register covers a cable end to end. To map one cable fully you need: ACMA permit (federal water installation), EPBC referral (environmental), state coastal authority (state water segment), and local council (the landing station building). Cross-reference against TeleGeography's Submarine Cable Map (https://www.submarinecablemap.com/) for commercial cable detail.

---

## 13. Construction and trades registers

When a data centre is actually being built, it triggers building licences, electrical contractor licences, and sometimes plumbing permits. These registers can update before council DA portals because contractors lodge their own instruments.

#### **QBCC licence register (Queensland)**
URL: <https://www.qbcc.qld.gov.au/licence-search>

**What's accessible:** Search by company name, licence number, or individual name. Returns licence class (e.g. Builder Medium Rise, Builder Open), current status, and any disciplinary history.

**Search tips:** After you have a company name from your ASIC search, run a QBCC licence search. If a builder's licence has been issued but no DA appears on the council portal, either the DA is under a related entity name, or the work is exempt development (rare for data centres), or it is going through a state significant pathway.

#### **NSW - Service NSW builder licence check**
URL: <https://www.service.nsw.gov.au/transaction/check-building-licence>

**What's accessible:** Builder, contractor, and tradesperson licence verification. Search by licence number or name.

#### **Victoria - Victorian Building Authority (VBA)**
URL: <https://www.vba.vic.gov.au/check/individual-licence-registration>

**What's accessible:** Building practitioners, plumbers, and other registered trades. Search by name or licence number.

#### **Western Australia - Building and Energy (Plumbing, Building, Electrical)**
URL: <https://www.commerce.wa.gov.au/building-and-energy>

**What's accessible:** Building contractor registration, electrical workers licence search, plumbing contractor registration. Each has a separate public search.

**Search tips:** Use the electrical contractor search at <https://www.commerce.wa.gov.au/electricians/search-electrician> - particularly useful for finding which electrical contractor is engaged on a site.

#### **South Australia - CBS (Consumer and Business Services)**
URL: <https://www.cbs.sa.gov.au/check-licence-register>

**What's accessible:** Builders, trades, and property professionals registers.

#### **Tasmania - CBOS (Consumer, Building and Occupational Services)**
URL: <https://www.cbos.tas.gov.au/topics/licensing/practitioner-search>

#### **ACT - Access Canberra licence search**
URL: <https://www.accesscanberra.act.gov.au/s/licence-and-register-search>

#### **Northern Territory - Building Practitioners Board**
URL: <https://nt.gov.au/property/own-home/building-and-pool-safety/building-practitioners-board/registered-building-practitioners>

**Why it matters:** Where the register records address (QBCC is a notable exception that does record addresses), a builder's licence registration is often the first hard evidence of active construction, sometimes ahead of the DA appearing on a council portal. Where the register only records the practitioner, search by company name and assume intent.

---

## 14. Methodology - how to investigate one site

A worked sequence to take a parcel from "is something happening here" to "here is the documentary trail". Use this as the standard recipe.

### Step 1. Pick a parcel
Identify the parcel by address and lot/plan reference. Use Google Maps for the rough location, then the state planning spatial viewer (e.g. PlanWA, NSW Spatial Viewer) for the lot.

### Step 2. Title search
Run a paid title search at the state land registry (e.g. Landgate for WA). Returns the registered owner, mortgages, easements, and caveats. Cost is roughly \$20 to \$40 depending on state and what dealings you order.

### Step 3. ASIC search the owner
Take the registered owner from the title and search ASIC Connect at <https://connectonline.asic.gov.au/>. Get the ACN, registered office, officeholders, and parent company. Pay for an extract if you need historical changes.

### Step 4. Google Earth Pro historical imagery
Free desktop tool. Open the parcel and use the time slider to see how the site has changed over the last decade. Earthworks, foundations, transformers and chillers are visible from the air long before any official register acknowledges the project.

### Step 5. Council DA portal
Search the local council DA system for any application referencing the address, the lot/plan, or the owner's company name. Most Australian councils make application documents (plans, environmental reports, traffic assessments) downloadable.

### Step 6. Distributor network map
Open the relevant distributor's network map (e.g. Western Power iNOM, Ausgrid Rosetta, AusNet GridView) and look for the nearest zone substation. Capacity figures, where published, tell you whether the network can support a high-load tenant.

### Step 7. State water register
Search the state water register by holder name (from your ASIC step) and by location. Confirms whether any water entitlement is attached. Even a small bore licence is a useful breadcrumb.

### Step 8. EPBC referrals search
Search the EPBC Public Portal at <https://epbcpublicportal.environment.gov.au/all-referrals/> by region, project name, or proponent. If the project is large enough to trigger federal interest, the referral will be here with documents.

### Step 9. AEMO connection queue
Open AEMO's Generation Information page. While the queue is for generators, large data centre developments often co-locate with generation or storage and may appear there. Cross-check against any project name from earlier steps.

### Step 10. Cultural heritage and native title check
Search NNTT for native title claims over the parcel. Search the relevant state heritage register (AHIMS, AHIS, Vic Aboriginal Heritage Register, QLD Cultural Heritage Database) by lot/plan or coordinates. A site with overlay heritage interest will have longer approvals and conditions on construction.

### Step 11. EPA licence check
Search the relevant state EPA register by holder name and address. A site with no licence but a DA suggests speculative or pre-construction. A site with licences for combustion generation and diesel storage but no recent DA is likely operational.

### Step 12. Construction trades licence check
Particularly in QLD via QBCC, search the registered owner or any known builder for a licence linked to the address. Where the register only records the practitioner, search by company.

### Step 13. Read the EIS
If the project is state significant (NSW SSD, Victorian EES, QLD Coordinator-General, WA Significant Development Pathway), download the Environmental Impact Statement or equivalent. EISs are long but rich. Water demand, peak load, cooling system, and operational hours are usually disclosed.

### Step 14. Wayback Machine cross-check
At any point, if a document or webpage that was cited in your trail has been removed, search the Wayback Machine at <https://web.archive.org/>. Government planning portals and corporate newsrooms quietly remove content. The Internet Archive's snapshots are often the only surviving copy.

### Optional. Cross-check trade press
Once you have a project name, search DataCenterDynamics, Capacity Media, RenewEconomy, and iTnews for coverage. These often have better technical detail than mainstream press.

---

## Where to read the primary sources

| Source | Where | What it provides |
|---|---|---|
| Cyber and Infrastructure Security Centre | cisc.gov.au | SOCI Act regulatory hub |
| Department of Home Affairs | homeaffairs.gov.au | Critical infrastructure policy |
| Australian Cyber Security Centre | cyber.gov.au | IRAP, security advisories |
| Digital Transformation Agency | dta.gov.au | Whole-of-government digital |
| Australian Signals Directorate | asd.gov.au | Information Security Manual (ISM), Essential Eight |
| Security of Critical Infrastructure Act 2018 | legislation.gov.au | The SOCI Act itself |
| Office of National Intelligence | oni.gov.au | National intelligence coordination |
| Digital Industry Group Inc (DIGI) | digi.org.au | Digital industry peak body |
| AustLII (SOCI Act and related) | austlii.edu.au | Statutes and case law |
| Office of the Australian Information Commissioner | oaic.gov.au | Privacy overlay on data infrastructure |
| Bureau of Industry, Innovation and Science (cloud / data) | industry.gov.au | Industry capability and innovation |

## 15. Known gaps and workarounds

The following are statutorily or practically not public. Inference from indirect sources (marked accordingly) is the only route.

| Gap | Why not public | Workaround |
|---|---|---|
| FIRB Register of Foreign Ownership of Australian Assets | Statutorily non-public under the Foreign Acquisitions and Takeovers Act 1975 | FIRB annual reports (aggregate statistics) + ATO foreign ownership statistics + corporate announcements + ASIC officeholder search (directors often hint at parent) |
| CISC Register of Critical Infrastructure Assets | Offence to disclose registered information under the SOCI Act | Infer from Defence contracts on AusTender, tenant announcements (Microsoft, AWS press releases), AusTender category codes for secure compute, and IRAP certification status |
| Beneficial ownership register (federal) | Reform proposed but not yet implemented as of May 2026. Current law only requires corporate directors, not ultimate beneficial individuals | ASIC officeholder search (directors), PPSR financiers, trust structure inference via corporate filings, cross-border registry searches (e.g. UK Companies House if parent is UK) |
| Volumes on some water licences | In some states allocation volumes are public; in others, only the existence of a licence | State water register (section 3) to confirm existence and licence number; lodge FOI for volume if your jurisdiction permits |
| Small councils with no online DA portal | Many small rural councils have no searchable system | Direct phone call to council planning department + FOI; some small council DAs are handled by state major project portals |
| Defence and intelligence-tenant data centre locations | Redacted from procurement systems on national security grounds | Job ads (LinkedIn) for "Defence" or cleared roles at specific suburbs; FOI to Defence (usually heavily redacted); cross-reference with hosting certification listings |
| Network capacity at specific substations | Some distributors do not publish headroom (no iNOM equivalent in every state) | FOI to distributor; cross-reference with state planning portals for recent high-voltage connection applications; call the distributor's connection enquiries line and ask generally |
| Cultural heritage sensitive site detail | Some site records are confidential or de-identified (sacred sites, sensitive listings) | Public location-based search will tell you a site exists in an area without naming it; engage with the relevant land council or AAPA for sensitive matters |
| Subsea cable commercial terms | PPAs, IRUs and capacity sales are confidential | Inferred from financial disclosures, vendor announcements, parliamentary inquiry submissions, and consortium press releases |

---

## 16. Editorial notes on this document

This document intentionally excludes:

- **Press summaries.** Every leaf is a primary source you can open and search yourself.
- **Mainstream news as primary citation.** ABC, The Saturday Paper and similar are included for completeness but should always be cross-checked against a DA, EPA licence, parliamentary submission, or title search.
- **Commercial intelligence reports.** No paywalled vendor research, no proprietary databases.
- **Inference presented as fact.** Where a claim is probable but not confirmed, it is flagged as inference.

If you find a broken link, paste the page title into a search engine or use the Wayback Machine at <https://web.archive.org/>. Government URL structures change without notice; the underlying records usually still exist.
