"""Batch E: Big words glossary, sightseeing, fitness, school critique, follow the money."""
import json
from pathlib import Path

WEBSITE = Path(__file__).resolve().parent.parent
CONTENT = WEBSITE / 'content'

DOCS = {}

# ============================================================================
# BIG WORDS - PLAIN ENGLISH GLOSSARY
# ============================================================================
DOCS['big-words-plain-english'] = r'''# Big Words in Plain English - A Glossary for Reading Australian Government, Legal, Medical, and Financial Documents

The jargon Australians run into when they interact with government agencies, courts, banks, and health systems, in plain language. Sibling to the [easy-english-layer](doc.html?d=easy-english-layer), [critical-thinking](doc.html?d=critical-thinking), and [propaganda](doc.html?d=propaganda) documents.

Bureaucratic language can shut people out of decisions that affect them. This glossary translates the words you meet most often. It is not exhaustive; it covers the terms that appear repeatedly across government, legal, medical, financial, and civic contexts.

<div class="tldr-card">
  <div class="tldr-label">TL;DR - USING THIS GLOSSARY</div>
  <p class="tldr-summary">Search this page with Ctrl-F (or the search icon on your phone) for any term you need. Entries are alphabetical within each category. When a term appears in another entry, it is linked.</p>
</div>

## Section 1 - Government and civic

**Bill** - a proposed law that has not yet been passed by parliament. Once passed and signed, it becomes an Act.

**Bipartisan** - supported by both main parties. Sometimes indicates strong consensus; sometimes indicates weak opposition.

**Cabinet** - the senior ministers who run the government. Meets in secret. Decisions bind all its members ("cabinet solidarity").

**Compulsory voting** - Australia requires citizens to enrol and turn up to vote. See [aec-voting](doc.html?d=aec-voting).

**Consolidated Revenue Fund** - the pot of federal money that parliament controls. All federal spending comes from it.

**Constitution** - the founding document that sets out how Australia is governed. See [constitution](doc.html?d=constitution).

**Crown** - the technical legal name for the state. "The Crown" prosecutes criminal cases; "Crown land" is government-owned land.

**Delegated legislation** - rules made by a minister or agency under authority of a parent Act. Regulations, orders, determinations. Much of the actual detail of how laws work sits here.

**Enact** - to pass into law.

**Executive** - the branch of government that carries out laws. Prime Minister, Cabinet, ministers, public service.

**Federation** - the joining of separate colonies into one country. Australia federated on 1 January 1901.

**Governor-General** - the King's representative in Australia. Signs bills into law; opens parliament; formally appoints the Prime Minister.

**Green paper** - a government discussion document proposing options for a policy area.

**Legislature** - the branch of government that makes laws. Federal Parliament is Australia's legislature; each state also has one.

**Motion** - a formal proposal that parliament vote on something. If passed, it is "resolved."

**Parliamentary privilege** - immunity from being sued for defamation for things said in parliament. Allows MPs to speak frankly.

**PBO** - Parliamentary Budget Office. Independent body that costs policy proposals for MPs.

**PBS** - Pharmaceutical Benefits Scheme. Federal subsidy for medications. See [pbs-safety-net](doc.html?d=pbs-safety-net).

**Preselection** - the process by which a political party chooses who will run under its name at an election.

**Reserved powers** - powers of the Governor-General that are exercised without the Prime Minister's advice. Extremely rarely used; the 1975 dismissal is the famous case.

**Royal Assent** - the Governor-General's signature that turns a Bill into an Act.

**Second reading speech** - the speech a minister makes when introducing a Bill. Often the best plain-English explanation of what the law is meant to do.

**Sunset clause** - an expiry date built into a law. Automatically ceases at that date unless renewed.

**Westminster system** - the parliamentary system Australia inherited from Britain. Cabinet responsible to parliament, parliament to the electorate.

**White paper** - a formal government policy statement. Firmer than a green paper.

## Section 2 - Legal

**Affidavit** - a written statement sworn to be true, used as evidence in court.

**Amicus curiae** - "friend of the court." A person or group who is not a party to a case but files submissions to help the court understand a broader issue.

**Appeal** - asking a higher court to review a lower court's decision.

**Bail** - conditional release of someone charged with a crime pending trial.

**Beyond reasonable doubt** - the standard of proof in criminal cases. High threshold.

**Balance of probabilities** - the standard of proof in most civil cases. "More likely than not."

**Common law** - law developed by court decisions over time, rather than made by parliament. Australia has both statute and common law.

**Contempt of court** - disobeying a court order, or behaviour that undermines the court's authority. Can be punished by fine or imprisonment.

**Damages** - money awarded to compensate for a wrong done.

**Defamation** - saying (libel) or writing (slander) something false that harms someone's reputation. See [ahrc](doc.html?d=ahrc) and other docs.

**Discovery** - the pre-trial process where each party requests documents from the other.

**Duty of care** - a legal obligation to act reasonably to avoid harming others.

**Estoppel** - a doctrine that stops someone from asserting something inconsistent with what they said or did before, when others relied on it.

**Injunction** - a court order requiring someone to do or not do something.

**Judicial review** - the courts reviewing whether a government decision was lawful.

**Jurisdiction** - a court's authority to decide a matter. Territorial, subject-matter, or personal.

**Mediation** - a structured negotiation with a trained neutral third party. Often required before civil trial.

**Precedent** - previous court decisions that guide later decisions. Higher court decisions bind lower courts.

**Procedural fairness / natural justice** - the right to be heard before an adverse decision, and to have the decision-maker be unbiased.

**Prosecution** - the party bringing a criminal case (the Crown, effectively).

**Solicitor** - a lawyer who advises clients and prepares cases. Compare barrister (courtroom specialist).

**Standard of proof** - how sure the court must be. Beyond reasonable doubt (criminal), balance of probabilities (civil).

**Tort** - a civil wrong. Negligence, defamation, trespass, nuisance are all torts.

**Warranty** - a promise or guarantee, especially in contract law.

**Writ** - a formal written order from a court.

## Section 3 - Medical

**Adverse event** - any unwanted effect of a treatment. Not the same as "side effect" (which usually means predictable, minor). Adverse events can be minor or catastrophic.

**Aetiology** - the cause of a disease.

**Bilateral** - on both sides. "Bilateral hip pain" = both hips.

**Biopsy** - taking a small sample of tissue to examine under a microscope.

**Chronic** - long-lasting. Compare acute (short and severe).

**Comorbidity** - two or more diseases occurring together.

**Contraindicated** - a treatment should not be given because of a specific factor.

**Differential diagnosis** - the list of possible diseases that could explain symptoms, before investigation narrows it down.

**Endocrine** - relating to hormones and the glands that make them.

**Endoscopy** - looking inside the body with a camera on a tube.

**Etiology** - American spelling of aetiology. The cause of disease.

**Evidence-based medicine** - basing clinical decisions on the best available research evidence, along with clinical expertise and patient values.

**Idiopathic** - of unknown cause. "Idiopathic hypertension" = high blood pressure of unknown cause.

**Iatrogenic** - caused by medical treatment. An iatrogenic infection is one caused by the treatment itself.

**Metastasis** - the spread of cancer to a different part of the body from where it started.

**Morbidity** - illness or disease. Compare mortality (death).

**Mortality** - death, or death rate.

**Palliative care** - care focused on comfort and quality of life for people with serious illness. Not always end-of-life.

**Pathology** - the study of disease. Also the tests done on blood, tissue, or fluid to diagnose disease.

**Placebo** - a treatment with no active ingredient, used to compare against a real treatment in research or (rarely, ethically) to trigger the placebo effect in practice.

**Prognosis** - the likely course and outcome of a disease.

**Prophylactic** - preventive. A prophylactic antibiotic is given to prevent infection.

**Sequela** - a consequence of an earlier disease or injury. Chronic pain can be a sequela of a car accident.

**Systemic** - affecting the whole body. Compare local.

**Triage** - sorting patients by how urgently they need attention.

## Section 4 - Financial

**Amortisation** - spreading a debt payment over time. Or spreading the cost of an asset over its useful life.

**Annuity** - a stream of payments over time, often for life. Some superannuation payouts are structured as annuities.

**APRA** - Australian Prudential Regulation Authority. Regulates banks, insurers, super funds. See [apra](doc.html?d=apra).

**ASIC** - Australian Securities and Investments Commission. Regulates financial markets, companies, investment advice. See [asic](doc.html?d=asic).

**Capital gains** - the profit from selling an asset for more than you paid. Taxed, with discount if held over 12 months.

**Concessional contribution** - a super contribution taxed at 15% (rather than your marginal income tax rate). Employer contributions and salary sacrifice are concessional.

**CPI** - Consumer Price Index. A measure of inflation across a basket of goods and services. Published by ABS.

**Depreciation** - the loss of value of an asset over time.

**Diversification** - spreading investment across different assets to reduce risk.

**Dividend** - a payment from a company to its shareholders out of profits.

**Equity** - your ownership share of something. Home equity = your home's value minus your mortgage.

**Ex-dividend** - shares trading without the right to the next dividend. Price usually drops by roughly the dividend amount.

**Financial year** - the 12-month period governments and businesses use for reporting. Australian financial year runs 1 July to 30 June.

**Gearing** - borrowing to invest. Negative gearing means the investment costs more than it earns; positive gearing means it earns more.

**Gross** - before tax and deductions. Compare net.

**Hedge** - reducing risk by taking an offsetting position.

**Inflation** - the general rise in prices over time. Measured by CPI.

**Interest** - the cost of borrowing money, expressed as a percentage per year.

**Liability** - something you owe. Compare asset (something you own).

**Marginal tax rate** - the percentage of your next dollar of income that you pay in tax. Different from average tax rate.

**Net** - after tax and deductions. Compare gross.

**Non-concessional contribution** - a super contribution from after-tax income. Not taxed on entry (already been taxed).

**PAYG** - Pay As You Go. The system where tax is withheld from your wages each pay.

**Portfolio** - the collection of investments a person or fund holds.

**Prudential** - relating to financial stability and safety. APRA is the "prudential regulator" of banks.

**RBA** - Reserve Bank of Australia. Sets the cash rate; runs monetary policy. See [rba-monetary-policy](doc.html?d=rba-monetary-policy).

**Return** - what you get back on an investment, expressed as a percentage.

**Yield** - the income return on an investment, expressed as a percentage.

## Section 5 - Bureaucratic

**Agreement** - often a specific legal document, e.g. an Enterprise Agreement in industrial relations. Different from a general "agreement" in normal speech.

**Applicable** - relevant. "The applicable form" = the form for this situation.

**Assessment** - evaluation. Often means the specific process by which an agency reviews your circumstances.

**Compliance** - following the rules. "Compliance activity" from Centrelink means they are checking you meet requirements.

**Consultation** - asking for input before deciding. Sometimes real, sometimes performative.

**Determination** - a formal decision by a decision-maker with legal authority.

**Discretion** - the power of a decision-maker to choose within limits. "Discretionary" decisions are not automatic.

**Eligibility** - whether you meet the criteria to receive a benefit or service.

**Framework** - a general structure. "Regulatory framework" = the set of laws and rules that apply.

**Guidelines** - non-binding rules the agency generally follows. Sometimes stronger than they look.

**Legislated** - required by law. Compare policy (chosen by an agency).

**Mandatory** - required. Compare optional.

**Non-refundable** - you do not get it back. "Non-refundable deposit."

**Notice** - a formal written communication.

**Precedent** - what happened in similar cases before. Guides how the agency will treat yours.

**Prescribed** - specified in the rules. A "prescribed form" is the form the rules require you to use.

**Provision** - a specific part of a law or rule. "Provision (2) of section 10."

**Regulation** - a rule made under the authority of an Act. Has legal force.

**Repeal** - to cancel a law.

**Review** - a formal reconsideration. Internal review is by the same agency; external review is by a tribunal or court.

**Sunsetting** - automatically expiring after a set period.

**Suspend** - pause. Different from cancel.

**Threshold** - a level at which something applies. "Income threshold" for a benefit means income above which the benefit reduces or stops.

**Waive** - to give up a right or requirement. An agency may "waive" a debt if you meet criteria.

## Section 6 - Statistics and data

**Average** - usually means "mean" (add up all values, divide by count). See also median.

**Base rate** - the underlying frequency of something in a population. Ignoring the base rate is a common reasoning error.

**Correlation** - two things moving together. Does not by itself prove one causes the other.

**Confidence interval** - the range within which a true value probably falls. "95% confidence interval of 30-40%" means we are 95% sure the real number is in that range.

**Effect size** - how big a difference something makes. Often more important than whether the difference is "statistically significant."

**Gini coefficient** - a measure of inequality. 0 = perfect equality (everyone has the same), 1 = complete inequality (one person has everything). Australia's is about 0.32; Sweden's about 0.28.

**Margin of error** - the range around a poll or survey result within which the true number probably sits.

**Mean** - arithmetic average.

**Median** - the middle value when all values are sorted. Better than mean when there are extreme outliers (income and wealth data typically report median rather than mean).

**Percentile** - the percent of values below a given value. The 90th percentile of income is the level below which 90% of the population sits.

**Statistical significance** - the probability that a finding is not just random chance. Not the same as clinical or practical significance.

**Standard deviation** - a measure of how spread out values are around the mean.

## Section 7 - Where to read more

Books:
- Melvyn Bragg, *The Adventure of English* (Sceptre, 2003) - history of English language
- David Crystal, *Rediscover Grammar* - accessible grammar reference
- Australian Style Manual (Commonwealth, various editions) - the government's own style guide

Online:
- Plain English Foundation Australia (plainenglishfoundation.com)
- Merriam-Webster free online dictionary
- Australian National Dictionary Centre

## See also

- [Easy English Layer](doc.html?d=easy-english-layer)
- [Critical Thinking](doc.html?d=critical-thinking)
- [Propaganda](doc.html?d=propaganda)
- [Logical Fallacies](doc.html?d=logical-fallacies)
- [Statistics Literacy](doc.html?d=statistics-literacy)
- [Constitution](doc.html?d=constitution)
- [How to Use AustLII](doc.html?d=austlii-guide)
- [Multilingual Rescue Layer](doc.html?d=multilingual-rescue-layer)
- [Your Rights as an Australian](doc.html?d=your-rights-australian)
- [Mainstream Media Literacy](doc.html?d=mainstream-media-literacy)
'''

# ============================================================================
# SIGHTSEEING AUSTRALIA
# ============================================================================
DOCS['sightseeing-australia'] = r'''# Sightseeing in Australia - The Free and Low-Cost Things Worth Seeing

Australia's national parks, natural wonders, historic sites, and free cultural venues. What is genuinely worth the trip, what is overrated, and how to plan without spending a fortune. Sibling to the [walking-tracks-australia](doc.html?d=walking-tracks-australia), [community-events](doc.html?d=community-events), [transport-systems](doc.html?d=transport-systems), [cultural-institutions](doc.html?d=cultural-institutions), and [creative-industries](doc.html?d=creative-industries) documents.

Australia is one of the most beautiful and geographically varied countries in the world. Most of the best experiences are cheap or free if you know where to look. This document is an entry point to the sights worth planning around, without the airbrushed tourism-industry framing.

<div class="tldr-card">
  <div class="tldr-label">TL;DR - AUSTRALIAN SIGHTSEEING</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">Free or near-free experiences</div>
      <ul>
        <li>National parks (small entry fee; extraordinary landscapes)</li>
        <li>Coastal walks and beaches (free)</li>
        <li>State libraries, art galleries, museums (mostly free permanent collections)</li>
        <li>National capital institutions in Canberra (free)</li>
        <li>Botanic gardens (free in most cities)</li>
        <li>Community-run heritage sites (small fees)</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">Planning tips</div>
      <ul>
        <li>Visit shoulder seasons (spring, autumn) for better prices and fewer crowds</li>
        <li>Camp when practical; national park camping is cheap</li>
        <li>State parks passes save money for regular visitors</li>
        <li>Free walking tours in most capital cities</li>
        <li>Public transport day passes for city sightseeing</li>
      </ul>
    </div>
  </div>
</div>

## Section 1 - National parks worth planning around

Australia has 685 national parks. Some are legendary; some are extraordinary but less-known. A short list of the essential visits.

### 1.1 New South Wales

- **Blue Mountains** (Katoomba area) - dramatic sandstone cliffs, Aboriginal cultural sites, waterfalls. Free entry to most areas; some vehicle-entry fees.
- **Royal National Park** (south of Sydney) - the world's second oldest national park, established 1879. Coastal walks, waterfalls.
- **Kosciuszko** - Australia's highest mountain, alpine flora, summer walking.
- **Warrumbungle** - dark-sky preserve (best stargazing in Australia).

### 1.2 Victoria

- **Wilsons Promontory** - southernmost point of mainland Australia, granite peaks and beaches.
- **Grampians** (Gariwerd) - Aboriginal rock art, waterfalls, walks.
- **Great Otway** - rainforest, Twelve Apostles nearby.
- **Alpine National Park** - summer hiking, winter snow.

### 1.3 Queensland

- **Daintree Rainforest** - oldest tropical rainforest on Earth, meets the Great Barrier Reef.
- **Fraser Island (K'gari)** - largest sand island in the world.
- **Lamington** - subtropical rainforest, Antarctic beech, walking tracks.
- **Great Barrier Reef Marine Park** - not free (tours cost), but snorkelling from island bases is achievable on modest budget.

### 1.4 Northern Territory

- **Uluru-Kata Tjuta** - iconic, deeply culturally significant. Small entry fee (funds Anangu-owned management).
- **Kakadu** - vast wetlands and rock art. Aboriginal-managed.
- **Watarrka (Kings Canyon)** - rim walk is one of Australia's great short walks.
- **Litchfield** - waterfalls close to Darwin.

### 1.5 Western Australia

- **Kimberley region** - Bungle Bungle, Windjana Gorge, Mitchell Falls. Enormous distances; usually only accessible May-September (dry season).
- **Ningaloo** - whale sharks, corals, less crowded than Great Barrier Reef.
- **Karijini** - iron gorges. Extraordinary.
- **Cape Le Grand** - white sand beaches.
- **South West** - forests, wineries, coast (Denmark, Walpole, Margaret River).

### 1.6 South Australia

- **Flinders Ranges** - ancient rocks, walks, Aboriginal cultural sites.
- **Kangaroo Island** - wildlife (kangaroos, seals, wallabies, echidnas). Coorong.
- **Coorong** - long shallow lagoon, birds.

### 1.7 Tasmania

- **Cradle Mountain-Lake St Clair** - alpine walks, one of Australia's most beautiful landscapes.
- **Freycinet** - Wineglass Bay is famous for reason.
- **Southwest** - remote wilderness. Some accessible only by boat or plane.
- **Bruny Island** - accessible from Hobart by ferry, good day trip.

### 1.8 ACT

- **Namadgi** - alpine country south of Canberra, walking, wildflowers.
- **Tidbinbilla** - kangaroos, koalas, birds, deep-space tracking station.

## Section 2 - Free cultural institutions

Australia's public cultural institutions are largely free to enter for permanent collections. Temporary exhibitions often charge.

### 2.1 Canberra (free federal institutions)

- **National Gallery of Australia** - Australia's national art collection
- **National Museum of Australia** - Australian history and identity
- **Australian War Memorial** - one of the world's most affecting war memorials
- **National Library of Australia** - reading rooms, exhibitions
- **National Portrait Gallery** - Australian portraiture
- **Old Parliament House / Museum of Australian Democracy**
- **National Film and Sound Archive** - screenings, exhibitions
- **Questacon** - science museum for families (paid entry, worth it)

### 2.2 State galleries (all free permanent collections)

- **Art Gallery of NSW** (Sydney)
- **National Gallery of Victoria** (Melbourne - two sites)
- **Queensland Art Gallery / Gallery of Modern Art** (Brisbane)
- **Art Gallery of Western Australia** (Perth)
- **Art Gallery of South Australia** (Adelaide)
- **Tasmanian Museum and Art Gallery** (Hobart)
- **MONA** (Museum of Old and New Art, Hobart) - paid entry but extraordinary

### 2.3 State museums

Same list of cities as galleries; each state has a major museum with natural history, cultural history, and often Aboriginal cultural exhibits. Free entry to permanent collections in most.

## Section 3 - Coastal and urban walks

Free, healthy, beautiful. See [walking-tracks-australia](doc.html?d=walking-tracks-australia) for a fuller list.

### 3.1 Sydney

- Bondi to Coogee coastal walk
- Manly to Spit Bridge
- Hermitage Foreshore Track
- Royal National Park coastal walk
- The Rocks and harbour foreshore

### 3.2 Melbourne

- Yarra River walking track (through the city)
- Bayside walking trails (Brighton, St Kilda, Elwood)
- Werribee Park
- Dandenong Ranges (day trip)

### 3.3 Brisbane

- New Farm Park along the river
- Roma Street Parkland
- Mount Coot-tha lookout and gardens

### 3.4 Perth

- Kings Park (huge central park with harbour views)
- Cottesloe Beach
- Bibbulmun Track (starts near Perth, extends south)

### 3.5 Adelaide

- Adelaide Central Market (food, atmosphere, not walking as such)
- North Terrace cultural boulevard
- Torrens River paths

### 3.6 Hobart

- Salamanca Market (Saturdays)
- Mount Wellington drive and walks
- Battery Point historic precinct

### 3.7 Darwin

- Nightcliff foreshore
- Bicentennial Park (city centre)
- Casuarina Coastal Reserve

## Section 4 - Historic sites

### 4.1 Convict-era

- **Port Arthur** (Tasmania) - UNESCO World Heritage, powerfully preserved
- **Hyde Park Barracks** (Sydney) - convict history
- **Old Melbourne Gaol** - Ned Kelly and other stories
- **Fremantle Prison** (WA) - the last surviving major convict-built prison

### 4.2 Aboriginal cultural sites (approach respectfully; some restricted)

- **Uluru** - the base walk is culturally rich; the climb was closed in 2019 at Anangu request
- **Kakadu rock art** - Ubirr, Nourlangie
- **Grampians (Gariwerd)** - Bunjil's Shelter, Ngamadjidj
- **Blue Mountains** - Red Hands Cave, others
- **Kimberley** - Wandjina and Gwion Gwion art (some access restricted)

Many sites are managed by Aboriginal traditional owners. Guided tours by local Aboriginal guides provide context you cannot get by walking through alone. Search "Aboriginal cultural tour" in the region you are visiting.

### 4.3 Colonial and settlement

- **Sydney Rocks** - early colonial buildings
- **Sovereign Hill** (Ballarat) - gold rush recreation
- **Ballarat, Bendigo** - gold rush cities with preserved architecture

### 4.4 Immigration history

- **Immigration Museum** (Melbourne)
- **Migration Museum** (Adelaide)
- **Australian National Maritime Museum** (Sydney) - including migration and settlement

## Section 5 - Wildlife

Where to see wildlife without paying zoo entry:

### 5.1 Kangaroos and wallabies

- Anywhere rural at dawn/dusk
- Grampians, Wilsons Prom, Kangaroo Island
- Pebbly Beach (Murramarang NP, NSW) - wallabies on the sand

### 5.2 Koalas

- Kennett River (Great Ocean Road)
- Raymond Island (VIC - free ferry from Paynesville)
- Magnetic Island (QLD) - free but hot to walk in summer

### 5.3 Whales

- East coast: June-November (northward migration)
- West coast: same season
- Boat tours cost; watching from headlands is free (Byron Bay, Bermagui, Head of Bight in SA)

### 5.4 Birds

- Anywhere with wetlands - Kakadu, Coorong, Bool Lagoon, Melbourne suburbs
- Kimberley in wet season for waterbirds
- Every backyard has extraordinary birds Australians take for granted

### 5.5 Reef fish and corals

- Great Barrier Reef obviously; Cairns is the main gateway
- Ningaloo Reef (WA) offers similar experience with fewer crowds
- Rottnest Island (WA) has snorkelling accessible without boat
- Byron Bay, Sydney's northern beaches for temperate reef fish

## Section 6 - Free walking tours in cities

Several capital cities have "free" walking tours where guides work for tips. Booking online:

- Sydney: multiple providers
- Melbourne: I'm Free tours
- Brisbane: Free Walking Tours Brisbane
- Perth: Two Feet & A Heartbeat
- Adelaide: Adelaide Free Walking Tours
- Hobart: various

Tip appropriately if the tour was good ($20-50 per person is normal).

## Section 7 - Public transport day passes for city sightseeing

- Sydney: Opal card, capped at daily maximum, Sunday travel is $2.50 all-day
- Melbourne: myki, weekend saver caps
- Brisbane: Go card, similar capping
- Perth: SmartRider

Ferries in Sydney and Brisbane are transport that doubles as scenic tours. Manly ferry (Sydney), CityCat (Brisbane) are basically cheap harbour cruises.

## Section 8 - Camping and cheap accommodation

- **National park camping** - typically $10-30 per night. Book through state park websites.
- **Free camping** - Camps Australia app or WikiCamps lists free and cheap camping.
- **Hostels** - YHA has good coverage, dorm beds from $30-50/night.
- **House-sitting** - free accommodation in exchange for looking after pets/gardens. AussieHouseSitters, TrustedHousesitters.
- **Farm-stays** - often good value in regional areas.

## Section 9 - What is overrated

Honest opinions (yours may differ):

- The high-season crowds at Uluru are challenging; consider shoulder seasons
- Byron Bay is beautiful but has been priced beyond its charm in recent years
- Bondi is fine but comparable Sydney beaches are less crowded (Bronte, Tamarama, Coogee)
- Cairns as a tourist experience is fine but the surrounding rainforest and reef are the actual draw
- Some Great Ocean Road stops are photograph-only (Twelve Apostles); the walks are the real experience
- Wineries as an activity vary; the food-and-atmosphere ones outweigh the "we make good wine" ones for most visitors

## Section 10 - Where to plan

Official sources:
- Each state's tourism website
- Parks Australia (parksaustralia.gov.au) for federal parks
- State park services (National Parks NSW, Parks Victoria, etc.)
- Wet Tropics Management Authority (Queensland UNESCO areas)

Books and blogs:
- Lonely Planet Australia (updated regularly)
- WikiCamps app for camping
- Traveller sections of Nine and News Corp mastheads
- Regional Australia guides

## See also

- [Walking Tracks Australia](doc.html?d=walking-tracks-australia)
- [Community Events](doc.html?d=community-events)
- [Transport Systems](doc.html?d=transport-systems)
- [Cultural Institutions](doc.html?d=cultural-institutions)
- [Creative Industries](doc.html?d=creative-industries)
- [Environment Umbrella](doc.html?d=environment-umbrella)
- [Fitness Australia](doc.html?d=fitness-australia)
- [Aboriginal Self-Determination](doc.html?d=aboriginal-self-determination)
- [Frontier Wars / Contested History](doc.html?d=frontier-wars)
- [Producers Directory](producers.html)
'''

# ============================================================================
# FITNESS AUSTRALIA
# ============================================================================
DOCS['fitness-australia'] = r'''# Fitness in Australia - Cheap and Free Ways to Stay Strong

Movement is medicine. This is the practical guide to staying fit in Australia without paying a fortune to a gym. Sibling to the [walking-tracks-australia](doc.html?d=walking-tracks-australia), [body-literacy](doc.html?d=body-literacy), [mens-health-issues](doc.html?d=mens-health-issues), [chronic-diseases](doc.html?d=chronic-diseases), [reproductive-hormonal](doc.html?d=reproductive-hormonal), and [community-events](doc.html?d=community-events) documents.

Sedentary lifestyle is the biggest single modifiable risk factor for cardiovascular disease, type 2 diabetes, several cancers, dementia, and depression. Australians move less than any generation before us. This document lays out the practical, low-cost options for changing that.

<div class="tldr-card">
  <div class="tldr-label">TL;DR - FITNESS</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">The evidence-based basics</div>
      <ul>
        <li>Walk 30+ minutes most days (huge health returns)</li>
        <li>Strength train 2x per week (protects muscles and bones as you age)</li>
        <li>Some higher-intensity cardio 1-2x per week (heart, lung, metabolic)</li>
        <li>Move throughout the day, not just once for an hour</li>
        <li>Sleep, stress, and food matter as much as exercise</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">Cheapest ways to actually do it</div>
      <ul>
        <li>Walking outside is free</li>
        <li>parkrun is free every Saturday morning nationwide</li>
        <li>Outdoor gym equipment in most parks is free</li>
        <li>Council gyms are often $10-15 per visit or under $500/year</li>
        <li>Bodyweight training at home requires no equipment</li>
        <li>YouTube has thousands of free workout videos</li>
      </ul>
    </div>
  </div>
</div>

## Section 1 - What actually matters for health

Not all exercise is equal. The Australian Physical Activity Guidelines recommend:

- **Adults 18-64:** at least 150-300 minutes of moderate activity per week (or 75-150 vigorous), plus muscle strengthening on 2+ days per week
- **Adults 65+:** similar, with a specific focus on balance and preventing falls

The specific evidence-based components:

### 1.1 Aerobic (cardio)

Walking, running, cycling, swimming, dancing. Improves cardiovascular fitness, lowers blood pressure, improves insulin sensitivity, reduces depression risk.

The dose-response is steep at the low end. Going from zero exercise to 30 minutes of walking three times per week produces the largest health returns. Additional exercise beyond that continues to help but with diminishing returns.

### 1.2 Strength (resistance)

Using your muscles against resistance. Preserves and builds muscle mass, protects bones, improves insulin sensitivity, prevents falls in older adults, improves mood.

Strength training is the single most under-appreciated part of health in adults over 40. Muscle mass declines from age 30 onward without training (sarcopenia). Loss of muscle mass is directly linked to frailty, falls, and dependency in later life. Preventable with 2-3 sessions per week.

### 1.3 Flexibility and mobility

Stretching, yoga, dynamic mobility. Prevents injuries, reduces pain, maintains range of motion.

### 1.4 Balance

Standing on one foot exercises, tai chi, dance. Prevents falls in older adults. Should be included from age 60+.

### 1.5 High-intensity (HIIT)

Short bursts of very high effort. Very time-efficient for improving cardiovascular fitness and metabolic health. Two 20-minute HIIT sessions per week can provide substantial gains.

## Section 2 - Free and low-cost options

### 2.1 Walking

The most underrated exercise. Free. Requires no equipment (though good shoes help). Suitable for almost everyone.

Walking 30 minutes at brisk pace 5 days per week roughly halves cardiovascular mortality risk compared to sedentary living. This is one of the largest effects in preventive medicine.

Ideas:
- Walk to public transport rather than driving
- Walk on your lunch break
- Walk with a friend or partner (accountability + relationship)
- Walk while listening to podcasts, audiobooks, or music
- Walk your dog longer than the dog wants
- Walk to appointments and shops where practical
- Weekend walking - see [walking-tracks-australia](doc.html?d=walking-tracks-australia)

### 2.2 parkrun

Free 5km timed walk or run every Saturday morning at 8am (7am in summer for some events) across Australia. Over 400 locations.

- Free forever - just register once at parkrun.com.au
- Not a race - walkers, runners, prams, dogs on leads all welcome
- Community after run (usually coffee at a nearby cafe)
- Timing chip so you get your time
- Suitable for absolute beginners

Search "parkrun" plus your suburb to find the nearest event.

### 2.3 Outdoor gym equipment

Most Australian councils have installed outdoor exercise equipment in parks. Chin-up bars, dip stations, weighted-cable stations, sometimes ellipticals. Free.

Combined with a walk to and from the equipment, this covers cardio and strength.

### 2.4 Bodyweight training at home

No equipment needed:
- Push-ups (modify on knees or against a wall if new)
- Squats and lunges
- Planks and hollow body holds
- Pull-ups if you have a bar (or nearby park equipment)
- Burpees
- Mountain climbers
- Jumping jacks

Programs freely available:
- YouTube channels (hundreds of options)
- ATHLEAN-X (free workouts, good for over 40)
- The Body Coach TV (Joe Wicks, family-friendly)
- HASfit
- Yoga With Adriene (free yoga classes)

### 2.5 Public swimming pools

Council swimming pools typically $6-10 per adult entry. Some councils offer seniors, concession, family, and yearly membership rates.

### 2.6 Cycling

If you have a bike, cycling is a huge free workout. If you do not, second-hand bikes on Gumtree or Facebook Marketplace start around $100. Cycling infrastructure varies by city (Melbourne, Adelaide, Canberra strongest; Sydney improving).

### 2.7 Sport

Community sport is affordable in most areas. Netball, football (all codes), tennis, cricket, hockey, basketball. Adult leagues welcome all skill levels. Search "social" + sport + your area.

### 2.8 Dance and martial arts

Community centres often host classes at $10-15 per session. Zumba, ceilidh, ballroom, contemporary. Martial arts clubs (karate, judo, jiu-jitsu, taekwondo) often have community-priced beginner classes.

### 2.9 Yoga

- YouTube (free)
- Community classes at halls (typically $10-15)
- Some studios offer donation-based classes weekly

## Section 3 - Council gyms

Most Australian councils operate gyms significantly cheaper than commercial chains. Typical costs:

- Casual visit: $10-15
- Off-peak monthly membership: $40-60
- Full monthly membership: $50-80
- Yearly membership: $500-800

Compared to commercial chains at $80-120/month, council gyms are half the price. Facilities vary but often include:
- Cardio machines
- Weights areas
- Group fitness classes
- Swimming pool
- Sauna
- Personal training available

Look up your local council's leisure or aquatic centre.

## Section 4 - When you need help

### 4.1 Chronic disease and exercise

If you have a chronic condition (diabetes, heart disease, arthritis, some cancers), your GP can create a Chronic Disease Management Plan (formerly EPC) that gives you Medicare rebates for up to 5 visits per year to allied health, including exercise physiologists.

Exercise physiologists are university-trained (4-year Bachelor's degree) in exercise for medical conditions. Different from personal trainers (who are certificate-trained). Look up ESSA (Exercise & Sports Science Australia) directory.

### 4.2 Getting started when very unfit

If you have not exercised in years and have any health concerns:
- See your GP first for a checkup
- Start slowly and build up
- Walking is safest starting point
- Progress before adding intensity or complexity

### 4.3 Injury and recovery

- See a GP for anything acute that does not resolve
- Physiotherapy (Medicare-covered with CDM plan for chronic conditions; private otherwise) is invaluable
- Exercise physiologists for rehab
- Osteopaths and chiropractors are AHPRA-registered options for musculoskeletal issues

## Section 5 - What to eat around exercise

Volumes of nonsense exist on this. The evidence-based basics:

- Eat enough food overall (undereating is more common than people think)
- Protein at each meal supports muscle building and repair
- Whole foods over ultra-processed
- Drink water; extra sports drinks are unnecessary for most exercise
- Do not need supplements for general fitness

See [food-growing](doc.html?d=food-growing), [body-literacy](doc.html?d=body-literacy), and [chronic-diseases](doc.html?d=chronic-diseases) for related material.

## Section 6 - Sleep

Nearly as important as exercise for health. Australians average 7 hours per night, with a large fraction under 6. Chronic under-sleep undermines everything:
- Fat loss becomes much harder
- Muscle building slows
- Immune function decreases
- Mental health suffers
- Cardiovascular risk rises

Practical: consistent bedtime, dark bedroom, limit screens 60 minutes before bed, cool room, no caffeine after mid-afternoon for most people.

## Section 7 - Where to read more

Australian sources:
- Physical Activity Guidelines (Department of Health)
- ESSA (Exercise & Sports Science Australia)
- Sport Australia
- Heart Foundation Australia

Books:
- Kelly Starrett, *Built to Move* (Random House, 2023)
- Peter Attia, *Outlive* (Harmony, 2023)
- Kelly McGonigal, *The Joy of Movement* (Avery, 2019)
- Chris Beardsley, *Strength Is Specific* (independently published)

Free training resources:
- ATHLEAN-X on YouTube (Jeff Cavaliere, physical therapist)
- Renaissance Periodization on YouTube (evidence-based training)
- Stronger by Science (podcast and articles)

## See also

- [Walking Tracks Australia](doc.html?d=walking-tracks-australia)
- [Sightseeing Australia](doc.html?d=sightseeing-australia)
- [Body Literacy](doc.html?d=body-literacy)
- [Men's Health Issues](doc.html?d=mens-health-issues)
- [Reproductive Hormonal Health](doc.html?d=reproductive-hormonal)
- [Chronic Diseases](doc.html?d=chronic-diseases)
- [Cancer Patient Navigator](doc.html?d=cancer-patient-navigator)
- [Community Events](doc.html?d=community-events)
- [Medicare](doc.html?d=medicare)
- [Community Trade](community.html)
'''

# ============================================================================
# FOLLOW THE MONEY - UNEMPLOYMENT AND WEALTH TRANSFER
# ============================================================================
DOCS['follow-the-money-au'] = r'''# Follow the Money - Unemployment, Underemployment, and Who Benefits in Australia

The Australian labour market has doubled its rate of underemployment while headline unemployment has stayed low, wages have stagnated, and profits have grown. This document walks through the actual numbers and where the money went. Sibling to the [wealth-inequality-australia](doc.html?d=wealth-inequality-australia), [interest-rates](doc.html?d=interest-rates), [housing-affordability-younger](doc.html?d=housing-affordability-younger), [fair-work-deep](doc.html?d=fair-work-deep), [propaganda](doc.html?d=propaganda), and [manufactured-division](doc.html?d=manufactured-division) documents.

"Following the money" means examining who actually benefits from a set of economic outcomes. In Australia over the past 30 years, the pattern is clear: real wages have grown at about 1% per year; corporate profits have grown at 5-6% per year; capital gains on housing have grown at 5-6% per year; and the share of national income going to labour has fallen while the share going to capital has risen. This document lays out the specifics.

<div class="tldr-card">
  <div class="tldr-label">TL;DR - FOLLOW THE MONEY</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">The numbers</div>
      <ul>
        <li>Australian unemployment has stayed low (around 3.5-4.5%) since post-COVID</li>
        <li>Underemployment (people wanting more hours) sits around 6-7%</li>
        <li>Real wage growth: about 1% per year since 2000</li>
        <li>Corporate profits: about 6% per year growth</li>
        <li>Labour share of national income: falling since the 1970s</li>
        <li>Capital share: rising over the same period</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">Where to check yourself</div>
      <ul>
        <li>ABS Labour Force Survey (monthly)</li>
        <li>ABS Wage Price Index (quarterly)</li>
        <li>RBA Statement on Monetary Policy (quarterly)</li>
        <li>National Accounts (labour vs capital share)</li>
        <li>ACOSS annual poverty and inequality reports</li>
      </ul>
    </div>
  </div>
</div>

## Section 1 - What "unemployment doubled" actually means

Headline Australian unemployment is around 4%. This is historically low. Yet many Australians feel more precarious than the number suggests. Why?

### 1.1 The measurement

ABS defines unemployment as someone actively looking for work who has worked less than one hour in the survey reference week. This measure was designed in the 1970s when standard work was full-time and stable.

Modern precarity is not captured well by that measure. Someone working 8 hours a week at a casual job when they want 40 is not officially unemployed. Someone in an unstable gig-economy role that pays little is not officially unemployed. Someone told they must be "available" for work but not scheduled is not officially unemployed.

### 1.2 Alternative measures

- **Underemployment rate:** people working who want more hours. Currently around 6-7%. Has doubled or more since the 1980s.
- **Underutilisation rate:** unemployment + underemployment. Currently around 10-11%.
- **Long-term unemployment:** unemployment for over 12 months. Around 20% of the unemployed population.
- **Not in labour force but wants work:** discouraged workers who have given up. Not counted as unemployed.

The reasonable interpretation: the labour market is less precarious than 2020 or 2013 but has become more fragmented and unstable over decades in ways the headline number misses.

## Section 2 - Where wage growth went

Real wages (wages adjusted for inflation) in Australia:
- 1970s-1980s: real wage growth of about 2-3% per year on average
- 1990s: about 1.5-2% per year
- 2000s: about 1-1.5% per year
- 2010s: about 0.5-1% per year
- 2020s: negative in some years due to inflation outpacing wage growth

Meanwhile in the same period:
- Corporate profits after tax: grew at 5-6% per year on average
- Executive pay of ASX top 100 CEOs: grew from about 15x average worker to 60-80x
- Capital gains on housing: 5-6% per year real growth
- Share market returns: 6-7% per year real returns

The gap has compounded over 40 years.

## Section 3 - The labour share

Economists measure "labour share" (percentage of national income going to wages) vs "capital share" (percentage going to profits and rents).

In the 1970s, Australia's labour share was around 60%. Today it is around 50-52%. Capital share has correspondingly grown from around 40% to around 48-50%.

This is not marginal. A 10-percentage-point shift over 40 years, applied to a $2 trillion GDP, is $200 billion per year now flowing to capital that would have flowed to labour under the older distribution.

The pattern is not unique to Australia. Most rich countries have seen labour share fall. But the direction of the shift is consistent and material.

## Section 4 - What caused the shift

Multiple factors, in rough order of significance:

### 4.1 Declining union membership

Union membership in Australia has fallen from about 50% of workers in the 1970s to under 15% in the 2020s. Unions historically negotiated wage growth. Without them, individual workers have less power in wage bargaining.

Causes of union decline: legal changes making organising harder, structural shifts (manufacturing to services), cultural shifts, effective employer counter-strategies. See [actu-trade-unions](doc.html?d=actu-trade-unions).

### 4.2 Globalisation and offshoring

Manufacturing and services capable of being done overseas have moved to lower-wage countries. This is often called "the China shock" but affects services too. Australian workers in tradeable industries have less bargaining power because employers can move.

### 4.3 Casualisation

Casual work has grown as a share of employment. Casuals have less bargaining power and worse conditions on average than permanent employees. See [fair-work-deep](doc.html?d=fair-work-deep).

### 4.4 Corporate concentration

In many Australian industries, a few large firms dominate. Supermarkets, banks, hardware, insurance, and other sectors have become concentrated. Concentrated employers face less competition for workers and can offer lower wages without losing them.

### 4.5 Technology

Automation and digital tools have replaced some workers and given remaining workers less bargaining power (they can be replaced more easily).

### 4.6 Immigration policy

High immigration has kept the labour supply large. Employers argue this is necessary for skills; workers argue it suppresses wages. The evidence is mixed and depends on the specific sector.

### 4.7 Tax and welfare settings

Marginal tax rates on high income have fallen since the 1970s. Company tax has fallen. Capital gains tax discount was introduced (1999). Wage income is taxed more heavily than capital income for the same dollar amount. See [wealth-inequality-australia](doc.html?d=wealth-inequality-australia).

## Section 5 - Where the money went

Following the money means asking: who has more now?

### 5.1 Shareholders

The ASX has substantially outperformed wage growth over 40 years. Total shareholder returns (dividends plus capital gains) have averaged 8-10% per year vs wage growth of 1-2%. Households owning shares (directly or via super) have accumulated wealth much faster than households relying on wages alone.

### 5.2 Property owners

Australian house prices have grown at 5-6% real per year in capital cities over 40 years. Wages at 1-2%. Property owners have accumulated wealth much faster than renters at the same income levels.

### 5.3 Superannuation industry

The Australian super sector holds around $3.5 trillion in assets and grows at about 8-10% per year (contributions plus returns). It generates about $30-40 billion per year in fees. Some of this goes to member returns; a substantial share goes to fund managers, financial advisers, and adjacent industries.

### 5.4 Executives

Executive pay has grown much faster than average worker pay. In 1990, the average ASX top-100 CEO earned about 15x the average worker. Today, about 60-80x. The multiplier has quadrupled.

### 5.5 Property developers and construction sector owners

Housing supply constraints have inflated land values. Property developers acquiring land, subdividing, and building have accumulated substantial wealth. This is not a critique; it is an observation about where the value shifted.

### 5.6 Overseas capital

A substantial share of Australian corporate profits flows to overseas shareholders. Mining, banking, retail, and other sectors have significant foreign ownership. Dividends and capital gains flow offshore.

## Section 6 - Where the money did not go

- Real wage earners without significant property or super
- Renters
- People in insecure or casual work
- Younger workers just entering the market
- People in regional and rural areas outside mining
- Aboriginal and Torres Strait Islander communities
- Single parents
- People with disabilities

These groups have generally seen their real position weaken over 40 years relative to top decile Australians.

## Section 7 - The counter-argument

Defenders of the current distribution argue:
- Wages have still grown in real terms; the pie has grown
- Australians are richer than 40 years ago in absolute terms
- Housing wealth has expanded (though only for owners)
- Employment is high
- Welfare state has strengthened in some areas (Medicare, NDIS)

All of this is true. It is also true that the gains have not been evenly distributed and that the direction of trend has been more concentration at the top.

## Section 8 - What can change it

### 8.1 Policy levers

- Strengthening industrial relations (making unionisation easier, minimum wage growth)
- Adjusting tax on capital vs labour income
- Housing policy that constrains price growth
- Progressive taxation reform
- Investment in universal services (reducing wealth-dependency of outcomes)

### 8.2 Market pressures

- Full employment (low unemployment) gives workers more bargaining power
- Skills shortages in specific fields
- Union organising in growing sectors

### 8.3 Political shifts

- Government majority in favour of significant redistribution
- Public sentiment shift on inequality
- Generational shifts (younger voters less committed to current settings)

None of these is guaranteed. All are contested politically.

## Section 9 - What individuals can do

Given the structural picture, individual responses:

- **Understand your industrial rights.** Enterprise Bargaining Agreements, awards, unfair dismissal - see [fair-work-deep](doc.html?d=fair-work-deep).
- **Consider union membership** if you work in a unionised industry
- **Build capital income where possible** (super contributions, share investing, home ownership if achievable)
- **Skills that resist automation** (see [jobs-ai-cannot-replace](doc.html?d=jobs-ai-cannot-replace))
- **Vote on economic policy**, not just cultural signals
- **Do not internalise the message that your economic position is entirely about individual effort.** Some is; a lot is not.

## Section 10 - Where to read more

Primary sources:
- ABS Labour Force Survey (monthly)
- ABS Wage Price Index (quarterly)
- Productivity Commission reports
- RBA Statement on Monetary Policy

Books:
- Ross Garnaut, *Reset* (Black Inc, 2021)
- Andrew Leigh, *Fair Game* (Black Inc, 2018)
- David Peetz, *Brave New Workplace* (Allen & Unwin, 2019)
- Nick Dyrenfurth (ed.), *Getting the Blues* (Monash, 2020)
- Jim Stanford, *Economics for Everyone* (Pluto, 2015)

Australian analysis:
- Australia Institute
- Grattan Institute
- Centre for Future Work (Jim Stanford)

## See also

- [Wealth Inequality in Australia](doc.html?d=wealth-inequality-australia)
- [Housing Affordability for Younger Australians](doc.html?d=housing-affordability-younger)
- [Interest Rates](doc.html?d=interest-rates)
- [Home Loans - Australian Owned](doc.html?d=home-loans-australian)
- [Fair Work Deep Dive](doc.html?d=fair-work-deep)
- [ACTU / Trade Unions](doc.html?d=actu-trade-unions)
- [Superannuation](doc.html?d=superannuation)
- [Jobs AI Cannot Replace](doc.html?d=jobs-ai-cannot-replace)
- [Capitalism, Communism, Fascism](doc.html?d=capitalism-communism-fascism)
- [Propaganda](doc.html?d=propaganda)
- [Manufactured Division](doc.html?d=manufactured-division)
- [ABS Statistics](doc.html?d=abs-statistics)
- [RBA - Reserve Bank](doc.html?d=rba-monetary-policy)
'''

for slug, markdown in DOCS.items():
    escaped = json.dumps(markdown)
    js = f'window.DOCS=window.DOCS||{{}};window.DOCS["{slug}"]={escaped};\n'
    path = CONTENT / f'{slug}.js'
    path.write_text(js, encoding='utf-8')
    print(f'Wrote {slug}.js ({len(markdown.split()):,} words, {path.stat().st_size:,} bytes)')

print(f'\nBatch E: {len(DOCS)} docs')
