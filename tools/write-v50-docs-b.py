"""Batch B: IVF, maternal mortality, apps for food, jobs AI can't do, housing affordability."""
import json
from pathlib import Path

WEBSITE = Path(__file__).resolve().parent.parent
CONTENT = WEBSITE / 'content'

DOCS = {}

# ============================================================================
# IVF DEEP DIVE
# ============================================================================
DOCS['ivf-australia'] = r'''# IVF in Australia - Access, Cost, Success Rates, Regulation

The Australian assisted reproduction landscape. What IVF actually is, who can access it, what it costs, what success rates look like honestly, how Medicare and private cover interact, and the ethical and legal framework. Sibling to the [fertility-postnatal](doc.html?d=fertility-postnatal), [reproductive-hormonal](doc.html?d=reproductive-hormonal), [endocrine-disruptors](doc.html?d=endocrine-disruptors), and [medical-specialist-navigator](doc.html?d=medical-specialist-navigator) documents.

Australia has one of the highest per-capita IVF utilisation rates in the world. The industry has grown into a multi-billion dollar sector with two listed companies (Virtus Health, Monash IVF) and a network of smaller clinics. Success rates are often marketed optimistically and honestly described less often. This document lays out the practical, medical, and financial facts without industry spin.

<div class="tldr-card">
  <div class="tldr-label">TL;DR - IVF IN AUSTRALIA</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">The basics</div>
      <ul>
        <li>Approximately 1 in 18 Australian babies is now born through IVF or related assisted reproductive technology</li>
        <li>Typical out-of-pocket cost per cycle: $4,000 to $6,000 after Medicare rebates</li>
        <li>Total cost per cycle to the system: approximately $10,000 to $15,000</li>
        <li>Live-birth success rate per cycle drops sharply with maternal age</li>
        <li>Medicare covers most IVF for medical infertility; there is no upper limit on Medicare-eligible cycles</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">Before you start</div>
      <ul>
        <li>Get a full pre-cycle workup including AMH, sperm analysis, imaging</li>
        <li>Ask for clinic-specific success rates by age band, not the marketing average</li>
        <li>Ask about all costs upfront including add-ons (PGT, ICSI, embryo storage)</li>
        <li>Consider a second opinion before starting</li>
        <li>Understand the emotional and physical demands, not just the money</li>
      </ul>
    </div>
  </div>
</div>

## Section 1 - What IVF actually is

IVF stands for in vitro fertilisation. The steps of a standard cycle:

1. **Ovarian stimulation.** The patient takes hormone injections (usually FSH and LH derivatives) for about 8-14 days to stimulate multiple eggs to mature at once (normally one per month).
2. **Egg retrieval.** Under sedation, a doctor uses ultrasound-guided needle aspiration through the vaginal wall to collect the mature eggs.
3. **Fertilisation.** In the laboratory, sperm and eggs are combined. Either standard IVF (sperm swim to the egg) or ICSI (a single sperm is injected into each egg by micropipette).
4. **Embryo culture.** Fertilised eggs develop in the lab for 3-6 days. The strongest embryos are selected.
5. **Embryo transfer.** One embryo (usually) is transferred to the uterus by thin catheter. This part is not sedated and takes about 15 minutes.
6. **Wait.** Blood test at 10-14 days to check for pregnancy.
7. **If successful.** Ultrasound at 6-7 weeks to confirm heartbeat. If unsuccessful, discuss whether to try again.

The above is a "fresh transfer" cycle. Many cycles now freeze embryos and transfer them in a subsequent cycle ("frozen embryo transfer" or FET). FET has become more common because it separates the ovarian stimulation from the transfer, giving the body time to recover, and produces similar or better outcomes in some patients.

## Section 2 - Who accesses IVF in Australia

The Australian IVF population has changed over 40 years:

- **1980s** - primarily couples with tubal infertility, average maternal age about 32
- **2000s** - broader indications, average maternal age about 35
- **2020s** - includes single women using donor sperm, same-sex couples using donor gametes and surrogacy, egg freezing for future use, and couples with unexplained infertility. Average maternal age about 36

Reasons for growth include:
- Later average age of first childbirth
- Improved medical outcomes (Medicare coverage of same-sex and single-parent cycles since 2018)
- Endocrine disruption and other environmental factors affecting fertility (see [endocrine-disruptors](doc.html?d=endocrine-disruptors))
- Declining sperm counts documented globally over 50 years
- Cultural normalisation (IVF is no longer secret or stigmatised)

## Section 3 - Success rates - the honest version

Clinic marketing tends to quote optimistic numbers. The regulator (VARTA in Victoria; equivalent oversight elsewhere) publishes actual per-cycle live-birth rates. The Australian and New Zealand Assisted Reproduction Database (ANZARD) reports:

Rough per-cycle live-birth rates by maternal age (fresh embryo transfer):

- Under 30: about 30-35% per cycle
- 30-34: about 25-30% per cycle
- 35-37: about 20-25% per cycle
- 38-40: about 15-20% per cycle
- 41-42: about 8-12% per cycle
- 43-44: about 3-5% per cycle
- 45+: below 3% per cycle

These are per-cycle rates. Cumulative rates (after 3-4 cycles) are higher but still show the age effect strongly.

Important qualifiers:
- The numbers above are national averages; specific clinics vary significantly
- Rates include only cycles that reached transfer (cycles cancelled earlier are excluded from some published rates)
- Frozen embryo transfer rates are often similar or slightly better than fresh transfer
- Donor egg cycles (using younger donor eggs) show much higher rates regardless of the recipient's age
- Rates for specific conditions (severe male-factor, poor ovarian reserve, endometriosis) will differ from the age-based average

Ask any prospective clinic for their **clinic-specific rate for your age band and specific medical indication**. Do not accept the general marketing rate.

## Section 4 - What it costs

### 4.1 Out-of-pocket costs

For a person with a Medicare card and no private health cover, typical out-of-pocket costs per fresh cycle in 2024:

- Initial consultation and workup: $500 to $1,500 (partial Medicare rebate)
- Full cycle (stimulation, retrieval, transfer): $4,000 to $6,000 out of pocket
- Frozen embryo transfer subsequent cycle: $1,500 to $3,000 out of pocket
- ICSI (if male factor infertility): additional $1,000 to $1,500
- Pre-implantation genetic testing (PGT): $700 to $2,000 per embryo tested
- Embryo storage: about $300 to $600 per year
- Donor sperm: about $1,500 to $3,000 per straw
- Donor egg (Australian): about $8,000 to $12,000 all in

### 4.2 Medicare coverage

Australia's Medicare rebate for IVF is more generous than in most comparable countries:
- No cap on the number of cycles Medicare will cover
- Eligibility requires medical infertility (broadly defined)
- The rebate covers a substantial portion of the medical fees, but not the full clinic charge

The Extended Medicare Safety Net kicks in after out-of-pocket medical costs reach a threshold in a calendar year (around $2,500 for most patients as of 2024). After the threshold, further out-of-pocket costs are refunded at 80%.

### 4.3 Private health cover

Some private health policies cover part of the clinic day-fee for the retrieval procedure (as a hospital admission). Not all policies do; check yours specifically. Private cover does not usually cover the medical procedure itself (Medicare does).

### 4.4 Bulk-billing clinics

A small number of "bulk-billing IVF clinics" have opened since 2018 (Adora Fertility, some others). These reduce out-of-pocket costs substantially by charging closer to the Medicare rebate rate. Trade-offs include less choice of specialist, standardised protocols (may not suit complex cases), and sometimes longer wait times. For straightforward cases, these can be much cheaper.

## Section 5 - Add-on treatments

The industry offers many "add-on" procedures marketed as improving success rates. The evidence for these varies widely.

Evidence-based add-ons (some clinical support):
- **ICSI** for genuine male factor infertility
- **PGT-A** (aneuploidy screening) for women over 37 or with recurrent implantation failure
- **Endometrial receptivity testing** in specific recurrent implantation failure cases
- **Time-lapse embryo imaging** in some contexts

Weak evidence add-ons (contested):
- Embryo glue
- Assisted hatching (most cases)
- Endometrial scratch
- Intralipid infusions
- Steroids for immune modulation

The Cochrane Reviews (independent evidence-based medicine group) have found many popular add-ons have insufficient evidence. Some clinics charge substantial fees for treatments that may not improve outcomes. Ask specifically what the evidence base is for any add-on offered.

## Section 6 - Regulation

Australian IVF operates under:
- Federal law: Medicare Benefits Schedule (funding), Therapeutic Goods Act (drugs and devices)
- State law: Assisted Reproductive Treatment Acts (Victoria, WA, SA, NSW, Queensland have specific state laws)
- Professional oversight: RANZCOG (specialists), Fertility Society of Australia and New Zealand
- Reporting: ANZARD (research and outcome reporting)

Australia was one of the first countries to have a national code of practice for IVF (1982). It remains among the more tightly regulated jurisdictions internationally.

### 6.1 Donor gametes

Australian law generally requires:
- Non-anonymous donation (children can access donor information at 18)
- No commercial payment to donors (reasonable expenses only)
- Screening for genetic and infectious conditions
- Records kept indefinitely

Some Australians travel overseas for anonymous donation or paid donor arrangements not available in Australia. The child born from that arrangement may face difficulty accessing donor information later.

### 6.2 Surrogacy

Australian law generally:
- Allows altruistic (unpaid) surrogacy in most states
- Prohibits commercial surrogacy in all states
- Recognises the surrogate as the legal mother at birth; a parentage order transfers parentage
- Some Australians travel overseas for commercial surrogacy (India historically, US, other jurisdictions). Legal recognition of the child in Australia can be complex.

### 6.3 Embryo research and disposal

Australia allows research on embryos created but not used for reproduction, under specific licences. Frozen embryos not used are eventually disposed of, donated to research (if consented), or donated to another couple (if consented). Storage costs continue until a decision is made.

## Section 7 - The emotional cost

Research on IVF patients consistently shows:
- Anxiety and depression rates significantly above the general population
- Relationship strain during and after cycles
- Grief with unsuccessful cycles that can be similar to miscarriage grief
- Social isolation ("everyone else seems to conceive easily")
- Ambivalence about when to stop

Support resources:
- Access Australia (national infertility patient support)
- Pink Elephants Support Network (miscarriage and pregnancy loss)
- Clinic-based counsellors (usually included in initial cycle costs)
- Beyond Blue (general mental health, not IVF-specific)
- Lifeline in crisis

Give yourself permission to stop. Many patients continue past the point where success is realistic. Others stop too early. There is no universal right answer. A clinic that is a good clinical partner will discuss this openly.

## Section 8 - What to ask before you start

At the initial consultation, ask specifically:

1. What is your clinic's live-birth success rate for someone in my age band and with my specific indication? (Not the marketing average.)
2. What is the total cost of a typical cycle for me, including all add-ons you would recommend? Written itemisation.
3. What are the medical alternatives to IVF for my specific diagnosis? (Sometimes tubal surgery, ovulation induction, or IUI is a first step.)
4. How many cycles do you recommend before we discuss stopping or changing approach?
5. What is your policy on multiple embryo transfer? (Most Australian clinics now do single embryo transfer to reduce multiple pregnancy risk.)
6. What genetic testing do you offer, and what is the evidence base?
7. What are the risks of ovarian hyperstimulation syndrome for someone with my profile?
8. Who is my treating specialist and who covers when they are away?

Get a second opinion before starting, particularly for complex cases. Different clinics have genuinely different approaches.

## Section 9 - The bigger picture

IVF is remarkable technology. Millions of babies exist because of it. It is also expensive, emotionally difficult, and imperfect.

Population-level fertility decline is documented globally. Sperm counts have declined about 50% in 50 years (Levine et al., *Human Reproduction Update*, 2023). Endocrine disruptors (phthalates, BPA, PFAS, pesticides) are one contributing factor - see [endocrine-disruptors](doc.html?d=endocrine-disruptors), [phthalates](doc.html?d=phthalates), and related docs. Later average age of childbearing is another. Some of the demand for IVF exists because the biological baseline of fertility has fallen.

None of that means individual patients should not use IVF. It does mean the growing IVF industry is symptom as well as solution. Reducing environmental toxin exposure, addressing lifestyle factors, and starting families earlier (where possible) all reduce IVF demand at the population level, but do not resolve individual cases where infertility has already occurred.

## Section 10 - Where to read more

Primary sources:
- ANZARD Annual Report (Assisted Reproductive Technology in Australia and New Zealand, University of New South Wales)
- Fertility Society of Australia and New Zealand (FSANZ) guidelines
- VARTA (Victorian Assisted Reproductive Treatment Authority) - excellent public information
- RANZCOG position statements
- Cochrane Reviews on specific IVF interventions

Books:
- Sarah Franklin, *Biological Relatives: IVF, Stem Cells and the Future of Kinship* (Duke, 2013) - anthropological perspective
- Robert Norman, *Deep Roots: The Biology of Infertility* - specialist perspective
- Dr Devora Lieberman, *A Modern Guide to Pregnancy and Fertility*

Australian journalism worth reading:
- Julie Robotham (former SMH health reporter) archive
- Melissa Fyfe long-form on Australian IVF industry

## See also

- [Fertility and Postnatal](doc.html?d=fertility-postnatal)
- [Reproductive Hormonal Health](doc.html?d=reproductive-hormonal)
- [Women's Gyno Issues](doc.html?d=womens-gyno-issues-deep)
- [Giving Birth](doc.html?d=giving-birth)
- [Endocrine Disruptors](doc.html?d=endocrine-disruptors)
- [Microplastics](doc.html?d=microplastics)
- [Phthalates](doc.html?d=phthalates)
- [BPA and Bisphenols](doc.html?d=bpa-bisphenols)
- [Medical Specialist Navigator](doc.html?d=medical-specialist-navigator)
- [Medicare](doc.html?d=medicare)
- [PBS](doc.html?d=pbs-safety-net)
'''

# ============================================================================
# MATERNAL MORTALITY COMPARISON
# ============================================================================
DOCS['maternal-mortality-comparison'] = r'''# Maternal Mortality - How Australia Compares, and What Norway and Denmark Do Differently

Maternal mortality rates in Australia compared to Norway, Denmark, Sweden, Finland, and the OECD average. What the numbers actually mean, why Nordic countries have some of the lowest rates in the world, and what specific policies contribute to that outcome. Sibling to the [giving-birth](doc.html?d=giving-birth), [fertility-postnatal](doc.html?d=fertility-postnatal), [medicare](doc.html?d=medicare), and [department-of-health](doc.html?d=department-of-health) documents.

Death in pregnancy, childbirth, or the postpartum year is rare in modern Australia but not zero. The rate varies substantially by country in ways that reflect health system design, social supports, and inequality. This document walks through what the data says and what the countries with the best outcomes do that Australia does not.

<div class="tldr-card">
  <div class="tldr-label">TL;DR - MATERNAL MORTALITY</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">The numbers (per 100,000 live births)</div>
      <ul>
        <li>Norway: about 2</li>
        <li>Sweden: about 3</li>
        <li>Denmark: about 4</li>
        <li>Finland: about 3</li>
        <li>Australia: about 6</li>
        <li>United Kingdom: about 10</li>
        <li>United States: about 22 (highest in the rich world)</li>
        <li>Global average: about 220</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">What Nordic countries do differently</div>
      <ul>
        <li>Universal healthcare with genuinely universal coverage</li>
        <li>Midwifery-led continuous care through pregnancy</li>
        <li>Free public antenatal care starting early in pregnancy</li>
        <li>Paid parental leave that starts before birth</li>
        <li>Lower inequality (Gini coefficient significantly below Australia)</li>
        <li>Robust postnatal follow-up (up to 12 weeks in some countries)</li>
      </ul>
    </div>
  </div>
</div>

## Section 1 - What "maternal mortality" measures

The WHO definition: the death of a woman while pregnant or within 42 days of termination of pregnancy, from any cause related to or aggravated by the pregnancy or its management.

Reported as a rate per 100,000 live births. Different countries use slightly different definitions (some include up to 12 months post-birth as "late maternal mortality"). Care with comparisons is warranted, but the broad pattern is robust.

The data source for Australia: the Australian Institute of Health and Welfare (AIHW) publishes maternal mortality reports every 3-5 years.

## Section 2 - Where Australia sits

The AIHW's most recent triennium report (2016-2018) records a maternal mortality ratio of approximately 6 deaths per 100,000 live births. Historically Australia has averaged 5-8 per 100,000 over the past two decades. Some individual years spike higher due to small numbers (Australia has around 300,000 births per year, so even 20 deaths shifts the rate significantly).

Key features of Australian maternal mortality:
- Aboriginal and Torres Strait Islander women die at approximately 2 to 3 times the rate of non-Indigenous women
- Cardiovascular disease is now the leading cause (overtaking haemorrhage decades ago)
- Suicide is a significant contributor if late maternal mortality (up to 12 months) is included
- Obstetric haemorrhage, pre-eclampsia, and thromboembolism remain important
- Geographic remoteness increases risk (limited access to specialists in rural areas)

## Section 3 - The Nordic outcomes

Norway, Sweden, Finland, and Denmark consistently record maternal mortality rates among the lowest in the world, typically 2-5 per 100,000. Iceland is even lower some years but has such small population numbers that rates fluctuate more.

The Nordic countries also record among the world's lowest rates for:
- Infant mortality
- Preterm birth
- Postpartum depression rates that go untreated
- Emergency caesarean rates

These outcomes cluster together. Countries that do well on one usually do well on others because the underlying causes are shared.

## Section 4 - What Nordic countries do that Australia does not

### 4.1 Free antenatal care starting at 8-10 weeks

In Norway and Denmark, every pregnant woman is offered antenatal care from about 8-10 weeks, entirely free at the point of use. Uptake is close to 100%. There is no financial deterrent to early engagement. Early engagement catches conditions early (gestational diabetes, pre-eclampsia risk, mental health, family violence).

Australia has universal Medicare-covered antenatal care but with variations:
- Private obstetrician model requires out-of-pocket payments (often $3,000 to $6,000)
- Public hospital antenatal clinics are free but wait times and continuity of care vary
- Home-birth midwifery is generally not funded by Medicare
- Regional and remote areas have thin services

The gap is not that Australia does not offer care; it is that access varies by geography and by whether you can afford private care.

### 4.2 Midwifery-led continuous care as the default

In Norway, Denmark, Sweden, and the UK, "midwife-led continuity of care" is standard. The same midwife (or small team of midwives) provides care through pregnancy, birth, and early postpartum. Obstetricians handle complications; midwives handle the ~70% of pregnancies that are uncomplicated.

Evidence (Cochrane Review, updated multiple times) shows continuity-of-care models are associated with:
- Fewer interventions in labour
- Lower emergency caesarean rates
- Better birth experience reporting
- Lower rates of postnatal depression
- Similar or better clinical outcomes for baby

Australia has some midwifery-led continuity of care (MGP - Midwifery Group Practice - in some public hospitals) but it is not the default and many hospitals do not offer it or offer limited places. Most Australian public hospital care is "fragmented" - different providers at each appointment.

### 4.3 Paid parental leave that starts before birth

Nordic countries typically provide:
- Norway: 49 weeks at 100% pay OR 59 weeks at 80% pay, shareable between parents
- Sweden: 480 days at up to 80% of income, shareable
- Denmark: 52 weeks at high replacement rate

Australia's Paid Parental Leave provides 22 weeks (2024) at the national minimum wage. This is a substantial expansion from earlier settings but still well below Nordic levels. The gap matters because economic stress during pregnancy is associated with worse outcomes.

### 4.4 Comprehensive postnatal follow-up

Denmark's health visitor programme sends a nurse to visit every new mother approximately 6-8 times in the baby's first year, free of charge, at home. Norway has similar arrangements. Sweden's *barnavårdscentral* system provides free child and maternal health checks routinely.

Australia's Child Health Nurse service exists in every state but the frequency and depth of visits varies. The federal Nurse Family Partnership programme reaches some vulnerable families but is not universal. Postpartum depression screening and follow-up is inconsistent across states.

### 4.5 Lower baseline inequality

Nordic countries have Gini coefficients (a measure of inequality) around 0.25 to 0.28. Australia's is around 0.32. Lower inequality correlates with better health outcomes across many measures, including maternal mortality. Some of this is direct (poorer people have worse health) and some is systemic (more egalitarian societies invest more in universal services).

### 4.6 Cultural and workplace supports

- Nordic countries have stronger workplace protections for pregnant workers
- Longer paid leave for fathers and non-birthing partners
- Universal childcare from a young age
- Strong social norms around involved fatherhood
- Less stigma around asking for help with mental health

## Section 5 - The Aboriginal and Torres Strait Islander gap in Australia

Aboriginal and Torres Strait Islander women die in childbirth at 2 to 3 times the rate of non-Indigenous women. The reasons documented in AIHW reports:

- Higher rates of chronic conditions entering pregnancy (diabetes, cardiovascular disease, rheumatic heart disease)
- Later engagement with antenatal care
- Geographic remoteness (many Indigenous communities are far from specialist services)
- Historical and ongoing trauma affecting engagement with the health system
- Culturally unsafe care experiences
- Poverty and housing insecurity

Closing this gap is an explicit priority of federal and state health policies. Progress has been slow. Aboriginal Community Controlled Health Organisations (ACCHOs) have demonstrated better outcomes when adequately funded. See [closing-the-gap](doc.html?d=closing-the-gap) and [aboriginal-self-determination](doc.html?d=aboriginal-self-determination).

## Section 6 - The United States comparison

Worth including because Australia is often compared to the US on health system debates, and the US does badly on this metric.

The US maternal mortality rate is about 22 per 100,000. For Black American women, the rate exceeds 55 per 100,000 - among the worst in the developed world. The US spends more per capita on healthcare than any country while producing worse maternal outcomes than most middle-income countries.

The reasons:
- No universal healthcare (about 8% of Americans have no health insurance)
- Highly fragmented care with poor continuity
- Substantial racial inequality in access and treatment
- Weak postnatal follow-up
- Rural hospital closures affecting rural mothers particularly
- High baseline rates of chronic disease

Australia does substantially better than the US. It is still a distance behind Norway and Denmark.

## Section 7 - What Australia is doing about it

- The Woman-centred Care National Strategic Direction (federal policy since 2019) endorses midwifery-led continuity
- Some states have expanded Midwifery Group Practice (MGP) places
- Free public antenatal care through public hospitals (universal Medicare, not universal service)
- Perinatal Anxiety and Depression Australia (PANDA) provides free national helpline
- Beyond Blue perinatal depression screening rolled out in most states
- The Aboriginal Family Birthing Program in South Australia is one of the best-evidenced improvements
- Rural obstetric telehealth expanded during and after COVID

Progress is real but incremental. The gap to Nordic outcomes closes slowly.

## Section 8 - What individuals can do

If you are pregnant or planning:

- Engage with care early (before 10 weeks if possible)
- Ask about Midwifery Group Practice (MGP) at your local public hospital - if available and it appeals, request it
- Take mental health seriously through pregnancy, postpartum, and up to 12 months after birth
- Know the "danger signs" of pre-eclampsia (severe headache, upper right abdominal pain, visual changes, sudden swelling)
- Know the danger signs of postpartum haemorrhage (soaking a pad in under an hour) and thromboembolism (chest pain, one-sided leg swelling)
- Do not defer symptoms because you feel like you should not "bother" the midwife or doctor
- Aboriginal and Torres Strait Islander women: consider whether an ACCHO-based option is available and appeals

## Section 9 - The bigger frame

Maternal mortality is a proxy for how well a country cares for its most vulnerable moment. Countries that do well are countries that have built universal, continuous, accessible care and that keep economic inequality low. Countries that do badly have gaps in coverage, uneven quality, and larger inequality.

Australia is in a middle position. Better than most of the world. Behind Norway and Denmark. Not because Australians are less competent doctors and midwives - the clinical training is excellent - but because the system design has more gaps and the inequality is larger.

Closing that gap is a policy choice. Nordic outcomes are not a genetic feature of Nordic people. They are the outcome of decisions Australia could make.

## Section 10 - Where to read more

Australian primary sources:
- AIHW, Maternal Deaths in Australia (triennium reports)
- Australian Commission on Safety and Quality in Health Care
- Australian College of Midwives Position Statements

International sources:
- WHO Global Maternal Mortality Report
- OECD Health at a Glance (annual)
- Lancet Commission on Maternal Health

Nordic health system comparison:
- Marmot Review series (UK, but applicable comparative context)
- Nordic Council of Ministers, Health System Reports

Books:
- Sarah B. Hrdy, *Mothers and Others* (Harvard, 2009)
- Rachel Reed, *Reclaiming Childbirth as a Rite of Passage* (Word Witch, 2021)
- Milli Hill, *The Positive Birth Book*

## See also

- [Giving Birth in Australia](doc.html?d=giving-birth)
- [Fertility and Postnatal](doc.html?d=fertility-postnatal)
- [Reproductive Hormonal Health](doc.html?d=reproductive-hormonal)
- [Women's Gyno Issues Deep Dive](doc.html?d=womens-gyno-issues-deep)
- [Medicare](doc.html?d=medicare)
- [Department of Health](doc.html?d=department-of-health)
- [Aboriginal Self-Determination](doc.html?d=aboriginal-self-determination)
- [Closing the Gap](doc.html?d=closing-the-gap)
- [AIHW](doc.html?d=aihw)
- [Wealth Inequality in Australia](doc.html?d=wealth-inequality-australia)
'''

# ============================================================================
# APPS FOR SAFE FOOD AND PRODUCTS
# ============================================================================
DOCS['apps-safe-food-products'] = r'''# Apps for Checking What's Actually in Your Food and Products

A short reference to the mobile apps Australians use to scan barcodes and look up ingredients in food, cosmetics, and household products. What each app actually does, where its ratings come from, and the honest limits. Sibling to the [endocrine-disruptors](doc.html?d=endocrine-disruptors), [cosmetics-chemistry](doc.html?d=cosmetics-chemistry), [household-chemistry](doc.html?d=household-chemistry), [food-growing](doc.html?d=food-growing), and [body-literacy](doc.html?d=body-literacy) documents.

The chemistry of everyday products (food, cosmetics, cleaning, personal care) is documented across dozens of docs on this site. That knowledge is only useful if you can apply it at the supermarket. These apps make that possible in about five seconds per product.

<div class="tldr-card">
  <div class="tldr-label">TL;DR - PRODUCT CHECKING APPS</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">Quick picks</div>
      <ul>
        <li><strong>Yuka</strong> - food and cosmetics, French, well-designed, free</li>
        <li><strong>EWG Healthy Living</strong> - US-based, focused on cosmetics and food additives</li>
        <li><strong>Think Dirty</strong> - cosmetics specifically, Canadian</li>
        <li><strong>Clearya</strong> - browser extension that flags ingredients as you shop online</li>
        <li><strong>Open Food Facts</strong> - open-source, community-driven, no algorithm to distrust</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">The honest caveats</div>
      <ul>
        <li>Not every Australian product is in every database</li>
        <li>Ratings are based on ingredient lists, which may not tell the whole story</li>
        <li>Some rating methodologies are opaque or occasionally too harsh</li>
        <li>Newer product formulations may lag in the database</li>
        <li>Free apps often have upgrade prompts</li>
      </ul>
    </div>
  </div>
</div>

## Section 1 - Yuka

The best-known and probably most-used app internationally. French origin (Marseille, 2017). Free with an optional paid tier.

**What it does:**
- Scan a barcode with your phone camera
- App looks up the product in its database
- Returns a colour-coded rating (excellent, good, poor, bad) based on:
  - Nutritional value (for food)
  - Presence of additives
  - Organic status
  - For cosmetics: ingredient risk assessment based on regulatory bodies and peer-reviewed studies

**Strengths:**
- Fast, clear, colour-coded results
- Explains WHY a product is rated low
- Suggests alternatives from the same category
- No ads, no data selling (this is their stated position; verify per your comfort)
- Available in English, French, Spanish, several other languages
- Growing Australian product coverage

**Limits:**
- Not every Australian brand is in the database (getting better)
- Rating algorithm can be strict on additives that are widely considered safe
- Cannot tell you about individual sensitivities (personal allergies, specific medical needs)
- Requires phone with camera and mobile data

**Cost:** Free. Premium is around $18-25/year for offline mode and history features.

## Section 2 - EWG Healthy Living

From the Environmental Working Group (US non-profit, environmental health advocacy). Free.

**What it does:**
- Scan barcodes or search
- Rates cosmetics on a 1-10 scale (1 best, 10 worst)
- Rates food based on nutritional profile and additive content
- Extensive database of cosmetic ingredients

**Strengths:**
- Backed by the EWG Skin Deep database (well-established, since 2004)
- Detailed ingredient-by-ingredient breakdowns
- Good for cosmetics specifically
- Non-profit funding model (not selling data)

**Limits:**
- Skewed toward American products
- Rating methodology criticised by some cosmetic scientists as overly precautionary
- Australian-specific products less well represented

**Cost:** Free.

## Section 3 - Think Dirty

Canadian. Focused specifically on personal care and cosmetics. Free with paid upgrade.

**What it does:**
- Scan barcode of a cosmetic or personal care product
- Get a 1-10 rating (10 worst)
- See specific ingredients flagged and why
- Learn about "clean" alternatives

**Strengths:**
- Focused specifically on cosmetics (not spread thin)
- Nice interface
- Includes context on why an ingredient is concerning

**Limits:**
- Some products missing from database
- Recommendations sometimes lean toward specific "clean" brand partnerships
- Less strong on Australian-market products

**Cost:** Free with optional premium.

## Section 4 - Clearya

Browser extension (not a phone app). Works in Chrome, Edge, Firefox.

**What it does:**
- When you shop online (Amazon, Sephora, other cosmetic sites), it scans product ingredient lists automatically
- Flags concerning ingredients in a small overlay
- Does not require you to scan; works passively

**Strengths:**
- Best if you shop online for cosmetics
- Free, no signup required for basic use
- Cites the studies behind ingredient concerns

**Limits:**
- Only works on supported sites
- Does not help in physical stores
- Does not currently support Australian retailers as strongly as US ones

**Cost:** Free.

## Section 5 - Open Food Facts

Open-source community-driven database. Non-profit (French origin, global community). Free.

**What it does:**
- Scan a barcode
- See ingredients, nutritional data, additives, ingredient origins
- Contribute new products and correct errors yourself
- Available via app, website (openfoodfacts.org), and API

**Strengths:**
- No corporate ownership
- Data is licensed open (you can download it and check for yourself)
- Actively maintained by volunteers
- Increasingly good Australian coverage as volunteers upload local products
- The underlying data source that Yuka and others rely on for many products

**Limits:**
- Interface less polished than Yuka
- Depends on community contributions (spotty coverage in some categories)
- No ranking or "traffic light" simplification in the same way

**Cost:** Free.

## Section 6 - Australian-specific tools

### 6.1 FoodSwitch

Australian, developed by the George Institute for Global Health and Bupa. Free.

**What it does:**
- Scan supermarket food
- Shows Health Star Rating
- Suggests healthier alternatives in same category
- Specific to Australian and NZ products

**Strengths:**
- Best Australian-market coverage
- Uses the government Health Star Rating scheme
- Trusted institutional development

**Limits:**
- Focused only on food (not cosmetics or household)
- Health Star Rating is criticised by nutritionists for weighting choices that suit food industry lobbyists

### 6.2 Fooducate

Not Australian, but includes food from many markets. Similar to Yuka's food arm.

## Section 7 - How to actually use these apps

For food:

1. Yuka or Open Food Facts as your primary
2. FoodSwitch for Australian brands specifically
3. Use the "healthier alternatives" suggestions to build a mental shopping list over time
4. Do not stress about every marginal choice; focus on the products you buy repeatedly

For cosmetics and personal care:

1. Yuka or EWG Healthy Living as your primary
2. Focus on products that go on your skin daily for years (moisturisers, deodorants, sunscreens)
3. Skip the perfect-clean rabbit hole; just move away from the highest-concern products
4. See the [cosmetics-chemistry](doc.html?d=cosmetics-chemistry) doc for the underlying knowledge

For cleaning and household:

1. Yuka has begun rating cleaning products
2. See the [household-chemistry](doc.html?d=household-chemistry) doc
3. Prioritise ventilation and use less product, not necessarily "cleaner" product

## Section 8 - The honest limits

These apps are useful but they are not medicine, not gospel, and not always right.

- **Ingredient lists do not tell the whole story.** Two products with the "same" ingredient list can differ in quality of sourcing, contamination levels, manufacturing.
- **Ratings are averages.** Your individual sensitivities may make a product rated "good" bad for you (or vice versa).
- **Some algorithm choices are debatable.** Yuka rates nitrite as concerning even in traditionally cured products where the risk is well-established. Some cosmetic scientists argue EWG is overly precautionary on certain ingredients.
- **Product formulations change.** A rating today may not reflect the same product in a year.
- **New products lag.** The apps rely on databases that take time to update.
- **"Natural" is not automatically safe.** Poison ivy is natural. Rating shouldn't turn on marketing.

Use these apps as one input among several. Not as an oracle. The knowledge in the underlying chemistry docs on this site is the actual foundation; the apps just make it faster to apply at the supermarket.

## Section 9 - What to do without an app

If you do not want another app on your phone:

- **Read ingredient lists.** The shorter, the better. Recognisable words are usually better than long chemistry.
- **First five ingredients matter most.** Ingredient lists are ordered by weight. What is in the first few is what you are mostly buying.
- **"Fragrance" or "parfum"** can hide dozens of undisclosed ingredients including phthalates. Products without added fragrance are usually a safer default.
- **Country of origin** matters. EU-regulated cosmetics ban about 1,400 ingredients. Australia bans about 11. Australian products following EU standards voluntarily are usually safer.
- **Certifications:** ACO (Australian Certified Organic), COSMOS, EWG Verified, Made Safe are meaningful. "Natural" without certification is marketing.

## Section 10 - Where to read more

App methodology and independent reviews:
- Yuka's published methodology at yuka.io
- EWG Skin Deep database methodology at ewg.org
- Open Food Facts contributor guidelines

Australian-specific context:
- Cancer Council Australia on cosmetics
- Choice magazine reviews of these apps and product categories
- ACCC on product labelling requirements

Books:
- Alice Hart-Davis, *The Tweakments Guide* - cosmetic industry
- Ella Sofia Toft, *Clean Beauty* - accessible overview
- Michael Pollan, *In Defense of Food* (Penguin, 2008) - the classic on reading ingredient lists

## See also

- [Cosmetics and Personal Care Chemistry](doc.html?d=cosmetics-chemistry)
- [Household Chemistry](doc.html?d=household-chemistry)
- [Clothing Chemistry](doc.html?d=clothing-chemistry)
- [Period Products Chemistry](doc.html?d=period-products-chemistry)
- [Endocrine Disruptors](doc.html?d=endocrine-disruptors)
- [BPA and Bisphenols](doc.html?d=bpa-bisphenols)
- [Phthalates](doc.html?d=phthalates)
- [Microplastics](doc.html?d=microplastics)
- [Pesticides Umbrella](doc.html?d=pesticides-umbrella)
- [Body Literacy](doc.html?d=body-literacy)
- [Food Growing](doc.html?d=food-growing)
'''

for slug, markdown in DOCS.items():
    escaped = json.dumps(markdown)
    js = f'window.DOCS=window.DOCS||{{}};window.DOCS["{slug}"]={escaped};\n'
    path = CONTENT / f'{slug}.js'
    path.write_text(js, encoding='utf-8')
    print(f'Wrote {slug}.js ({len(markdown.split()):,} words, {path.stat().st_size:,} bytes)')

print(f'\nBatch B: {len(DOCS)} docs')
