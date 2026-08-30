# -*- coding: utf-8 -*-
"""Batch 2 of the Two-Truths health rewrites/additions.
  rare-genetics (rewrite), dental-health (rewrite), mens-health-issues (rewrite),
  womens-gynae-health (NEW).
11-section standard + 'Where to Get Help - State by State'. Collapsible headings
are handled by doc.html. No em dashes. Primary sources only. No fabricated cites."""
import io, os
CONTENT = os.path.join(os.path.dirname(__file__), '..', 'content')

def to_js(slug, body):
    s = body.strip().replace('\\', '\\\\').replace('"', '\\"')
    s = s.replace('\r\n', '\n').replace('\n', '\\n')
    return 'window.DOCS=window.DOCS||{};window.DOCS["%s"]="%s";' % (slug, s)

DOCS = {}

# ======================================================================
# DOC 2: Rare Genetic Conditions
# ======================================================================
DOCS['rare-genetics'] = r"""# Rare Genetic Conditions in Australia: Diagnosis, Support, NDIS Access, and Navigation in 2026

## 1. What families reported, and what came of it

For years, parents said something was different about their child and that no one could tell them what, and they were told they were anxious, or overreacting, or that it was just developmental delay, while they moved from specialist to specialist without an answer. Some clinicians listened. Most had never seen the condition. This document records what families reported, how it was dismissed, and what genomic medicine can now put on the record.

The shared experience is the **diagnostic odyssey**: years, sometimes decades, before a rare condition is named, because each one is so rare that almost no clinician recognises it. What has changed is real. Whole-genome sequencing can now end an odyssey in a single test, Australia has strong genomics programs and a national rare-disease plan, and funded carrier screening and a 2025 law banning genetic discrimination in life insurance are catching the system up. Much still has no cure, only management.

This document follows the evidence and keeps one honest line: what is **established**, kept clearly apart from what is **still only reported**. It is not medical advice. It is here to help you push for a diagnosis, understand the tests, and find the supports that exist.

**Abbreviation key**

| Short | Meaning |
|---|---|
| Rare disease | In Australia, broadly a condition affecting fewer than about 5 in 10,000 people |
| WES / WGS | Whole exome / whole genome sequencing (broad genetic tests) |
| RCS | Reproductive carrier screening (testing prospective parents) |
| NDIS | National Disability Insurance Scheme |
| LSDP | Life Saving Drugs Program (funds some rare-disease medicines) |
| PBS | Pharmaceutical Benefits Scheme |
| RVA | Rare Voices Australia (the national peak body) |
| GP | General practitioner |
| MBS | Medicare Benefits Schedule |

---

## 2. What rare genetic conditions actually are

A **rare disease** is usually defined in Australia as one affecting fewer than about **5 in 10,000 people** (roughly 1 in 2,000). There are thousands of them. Individually rare, together common: an estimated **2 million Australians** live with one, roughly **1 in 12 people**. About **80 percent are genetic**, and about **half of those affected are children**.

"Genetic" does not always mean inherited. A condition can be passed down, or it can arise from a new change (a "de novo" variant) that no parent carried. Some are caused by a single gene, others by chromosomes or complex combinations.

**One example: FBXO11-related syndrome.** A single rare condition shows how this works. Changes in the **FBXO11** gene, usually **de novo** (new in the child, carried by neither parent), cause a syndrome that doctors call **IDDFBA** (intellectual developmental disorder with dysmorphic facies and behavioural abnormalities). Its features vary enormously from child to child, and can include developmental and speech delay, intellectual disability from mild to severe, behavioural differences (including autism and ADHD-like traits), low muscle tone, distinctive facial features, and, in some children, seizures, differences in growth or head size, feeding or gut problems, and vision, hearing, or organ differences. No two children are affected in exactly the same way, most of these features are absent in any given child, and there is no cure, only management and support. It was described in the medical literature only in recent years, which is typical: a great many rare conditions have been "nameable" for less than a decade. It is one of thousands, and it shows the whole pattern in miniature, a new genetic change, wide variability, and a family navigating a system built for common conditions.

**A snapshot of the range.** FBXO11 is one example among thousands, and they are astonishingly varied. This table shows how different "a rare genetic condition" can be, from de novo to inherited, from a single gene to a whole extra chromosome, and from untreatable to very treatable.

| Condition | Cause | What it shows |
|---|---|---|
| FBXO11-related syndrome (IDDFBA) | A new (de novo) change in the FBXO11 gene | A recently named, highly variable neurodevelopmental syndrome |
| Rett syndrome | Usually a de novo change in MECP2 (mostly girls) | Typical early development, then regression; a de novo pattern like FBXO11 |
| Fragile X syndrome | An inherited repeat expansion in FMR1 | The most common inherited cause of intellectual disability; on Medicare carrier screening |
| Down syndrome | An extra copy of chromosome 21 (trisomy 21) | "Genetic" is not always one gene; this is a whole extra chromosome |
| 22q11.2 deletion (DiGeorge) | A tiny missing piece of chromosome 22 | Heart, immune and learning effects, and very variable |
| Duchenne muscular dystrophy | A change in the DMD gene (X-linked, mostly boys) | A progressive muscle-wasting condition, with new treatments emerging |
| Cystic fibrosis | Two changes in the CFTR gene (recessive) | Once fatal in childhood; modern CFTR medicines have transformed it |
| Spinal muscular atrophy (SMA) | Loss of the SMN1 gene (recessive) | On Medicare carrier screening, and once untreatable, now has gene therapy |
| Phenylketonuria (PKU) | A change in the PAH gene (recessive) | Caught by the newborn heel-prick and managed by diet, the classic screen-and-treat win |
| Wilson disease | A change in the ATP7B gene (recessive) | A copper build-up disorder that is treatable when found early |
| Huntington disease | An inherited repeat expansion in HTT (adult onset) | Adult onset, where predictive testing raises hard choices |
| Marfan syndrome | A change in the FBN1 gene (dominant) | A connective-tissue condition, a reminder that rare-genetic is not only neurological |

There are thousands more. To look up any specific condition, [MedlinePlus Genetics](https://medlineplus.gov/genetics/) and [OMIM](https://omim.org) are reputable references (plain-language and technical), and your state clinical genetics service, [Rare Voices Australia](https://rarevoices.org.au) and [SWAN Australia](https://swanaus.org.au) can help you find condition-specific support.

The defining shared experience is not any one symptom, it is the **diagnostic odyssey**: the long, exhausting search for a name, which in Australia averages around **5 to 7 years** and sometimes runs to decades, because each individual condition is so rare that most clinicians have never seen it.

| Experience | What families actually describe |
|---|---|
| The odyssey | "Twelve specialists in five years and still no name for it." |
| Being disbelieved | "They kept telling me I was an anxious mother." |
| The de novo shock | "Nobody in either family has this. It started with our child." |
| Isolation | "There are maybe forty people in the world with this." |
| The relief and grief of diagnosis | A name at last, and a new set of hard questions |

---

## 3. Scale and impact in Australia

**Numbers.** Around **2 million Australians**, about 1 in 12, live with a rare disease. Most are genetic. Most rare diseases have no cure.

**Children and mortality.** Rare diseases fall heavily on children, and many are life-limiting. Internationally it is reported that a significant share of children with a rare disease **do not reach their fifth birthday**, and rare diseases are a leading cause of death in early childhood. Australia does not count this well, and that gap in the data is part of the problem.

**The economic and human toll.** Families carry enormous costs: travel to specialists, tests not covered, lost work to caregiving, and the mental-health weight of uncertainty. The odyssey itself, years without answers, is a harm in its own right.

**Mental health.** The strain on parents, carers, and affected adults is heavy, and isolation makes it worse. If you are in that place, the crisis lines at the top of this page are for you, right now.

---

## 4. Diagnosis pathways

**Genomic testing changed everything.** **Whole exome and whole genome sequencing** can now find answers that were once impossible, sometimes ending an odyssey in a single test. Access is improving but uneven: some tests are Medicare-funded for specific situations, some are done through public clinical genetics services, and some still happen only through research studies or out of pocket.

**The pathway:**
1. **GP or paediatrician** for referral. Persistence matters; ask directly for a **clinical genetics referral**.
2. **State clinical genetics service.** Every state and territory has one. This is the hub for assessment, testing, and **genetic counselling**.
3. **Genomic testing** where appropriate (WES/WGS), interpreted by specialists.
4. **Genetic counselling**, to understand results, inheritance, and what they mean for you and family.

**Reproductive carrier screening.** Since **1 November 2023, Medicare funds reproductive carrier screening** for **cystic fibrosis, spinal muscular atrophy, and fragile X syndrome**, for people planning or in early pregnancy. This came out of the "Mackenzie's Mission" research project and is a real, funded step forward. Separately, **newborn screening** (the newborn heel-prick blood test) checks every Australian baby for a set of serious conditions soon after birth, and the panel is being expanded.

**When testing does not find an answer.** For families who remain undiagnosed after standard testing, **Undiagnosed Diseases Programs** (run through **Australian Genomics** and state services) specifically take on the hardest, longest cases, and **SWAN Australia** (Syndromes Without A Name) supports families living with no diagnosis at all.

**The barriers, named plainly:**

| Barrier | What it looks like |
|---|---|
| The odyssey | Years and many specialists before a genetics referral |
| Test access and cost | Some genomic tests not funded; long waits |
| "It's too rare to bother" | Clinicians unfamiliar; families dismissed |
| Distance | Genetics services concentrated in capital cities |
| After diagnosis, then what | A name but few treatments and thin support |

---

## 5. Treatment and management

Most rare genetic conditions have **no cure**, and honesty about that matters. What helps is coordinated, condition-specific care and support for the whole person and family.

- **Multidisciplinary care**, coordinated where possible, so families are not left to stitch together a dozen specialists alone.
- **Condition-specific treatments** where they exist, including some remarkable new gene and enzyme therapies for a small but growing number of conditions.
- **Genetic counselling**, for understanding inheritance, family planning, and cascade testing of relatives.
- **Symptom and function support**: allied health, equipment, and therapies, often funded through the NDIS.
- **Peer connection**, which families consistently describe as one of the most valuable things of all.

**The funding of expensive medicines.** The **Life Saving Drugs Program (LSDP)** funds certain very expensive medicines for specific rare, life-threatening conditions that are not on the general PBS. Some rare-disease drugs are also PBS-listed. Access is condition-specific and can involve advocacy.

---

## 6. Government supports

- **NDIS.** Access is based on **functional impairment**, how the condition affects daily life, **not the diagnosis label alone**. Many rare genetic conditions causing permanent, significant disability are supported through the **NDIS Act 2013**, and some conditions sit on lists that streamline access with a confirmed diagnosis, but you still need **strong evidence of how the condition affects everyday function**. That distinction is where many applications succeed or fail.
- **Medicare.** Funds specialist care, some genetic tests, and reproductive carrier screening for CF, SMA, and fragile X (from November 2023).
- **Life Saving Drugs Program and PBS.** Fund certain rare-disease medicines.
- **Centrelink.** Carer Payment and Carer Allowance for those caring for a child or adult with high needs; the Disability Support Pension where criteria are met.
- **The National Strategic Action Plan for Rare Diseases (2020).** Australia's first national rare-disease framework, a genuine policy milestone that guides system change.
- **Genetic discrimination and insurance.** After years of a voluntary industry moratorium, in **2025 Parliament passed** the Treasury Laws Amendment (Genetic Testing Protections in Life Insurance) legislation, making it **unlawful** for life insurers to use adverse genetic test results to refuse or limit cover. This matters: fear of insurance discrimination had stopped people getting tested, and 97 percent of submissions to the consultation supported a total ban.

| Support | Governing law / program | Reality check |
|---|---|---|
| Disability supports | NDIS Act 2013 | Strong for permanent conditions; evidence is everything |
| Specialist and genetic testing | Medicare (MBS) | Improving; some tests still not funded |
| Expensive rare medicines | Life Saving Drugs Program; PBS | Condition-specific; may need advocacy |
| Carer income support | Social Security Act 1991 | Carer Payment/Allowance; DSP where eligible |
| Genetic privacy | Life-insurance ban passed 2025 | Makes testing safe from insurance discrimination |

---

## 7. Red flags and known gaps

| Situation | Why it matters | What to do |
|---|---|---|
| Years of symptoms, no diagnosis | The odyssey delays care and support | Ask directly for a clinical genetics referral |
| "It's probably nothing / you're anxious" | Parents, especially mothers, dismissed | Document everything; seek a second opinion |
| Test offered only privately or via research | Cost and access barriers | Ask the genetics service what is Medicare-funded |
| Diagnosis given, no support plan | Families left alone after the name | Connect with Rare Voices Australia and condition groups |
| NDIS knock-back | Rare conditions can confuse assessors | Provide detailed evidence; request review |
| Fear that testing hurts your insurance | Real historic barrier | Note the 2024 move to ban genetic discrimination |

---

## 8. Practical actions checklist

**This week**
- [ ] Write a clear **timeline of symptoms** and every specialist seen so far.
- [ ] Ask your GP or paediatrician directly for a **clinical genetics referral**.
- [ ] Connect with **Rare Voices Australia**, and **SWAN Australia** if you are still undiagnosed, and search for a **condition-specific group**.

**This month**
- [ ] At the genetics service, ask what **genomic testing** is available and what Medicare funds.
- [ ] Ask about **genetic counselling** for you and family.
- [ ] Look for a **condition-specific registry or group** (for example Simons Searchlight runs cohorts for FBXO11 and many other genes) to connect with other families and research.
- [ ] If there is disability, start an **NDIS** conversation with **functional-impact evidence** ready, not just the diagnosis.
- [ ] Check whether **Carer Payment or Carer Allowance** applies to you.
- [ ] Keep **copies of every result, referral, and report** in one folder.

---

## 9. Where the science and the system stand

**Genomics is transforming diagnosis.** Whole genome and exome sequencing are ending odysseys that used to last a lifetime, and Australia has strong clinical genetics services and research (including work that led to funded carrier screening).

**Policy is catching up.** The **National Strategic Action Plan for Rare Diseases (2020)**, funded carrier screening (2023), and the **2025 law banning genetic discrimination in life insurance** are real, sequential steps. Recognition on paper is genuinely better.

**The open gaps.** Access to testing and new therapies is uneven and expensive, support after diagnosis is thin, distance disadvantages regional families, and Australia still does not count rare-disease outcomes (including deaths) well. Progress and unmet need are true at once.

---

## 10. Word on the street: what people report

This section is deliberately kept **separate from the confirmed facts above.** These are patterns widely reported by Australian rare-disease families and advocates, lived experience rather than settled science.

- **The fight to be believed.** Parents, especially mothers, describe being labelled anxious for years before a genetic cause was found.
- **The odyssey exhaustion.** Families describe the search itself as traumatic, separate from the condition.
- **The power of peers.** Finding even a handful of other families with the same ultra-rare condition is described as life-changing.
- **The postcode gap.** Regional and remote families report far harder access to genetics services and therapies.
- **The insurance fear.** People describe delaying testing for fear it would be used against them for life insurance, which is exactly what the 2024 reform aims to fix.

Recording these is not the same as certifying them. It is keeping the line between reported and proven visible.

---

## 11. Where to get help, state by state

Everywhere in Australia, the door is your **GP or paediatrician, then the state clinical genetics service**. Genetic counselling and testing run through those public services.

**National, wherever you live**
- **Rare Voices Australia:** the national peak body, for information and connection, [rarevoices.org.au](https://rarevoices.org.au).
- **SWAN Australia** (Syndromes Without A Name): support for families who are undiagnosed or have an ultra-rare condition, [swanaus.org.au](https://swanaus.org.au).
- **Australian Genomics** and your **state clinical genetics service:** the testing and research backbone, [australiangenomics.org.au](https://www.australiangenomics.org.au).
- **Condition-specific registries and groups:** international registries such as **Simons Searchlight** run cohorts for FBXO11 and many other genes, connecting families and driving research; plus condition-specific Facebook groups.
- **Genetic Support Network / genetic counselling:** through your state service.
- **NDIS:** [ndis.gov.au](https://www.ndis.gov.au). **Carer Gateway:** 1800 422 737.

| State / Territory | Clinical genetics service (public entry) | Notes |
|---|---|---|
| NSW | Statewide clinical genetics services via [NSW Health](https://www.health.nsw.gov.au) | Services in Sydney and networked regional access |
| [VIC](https://www.health.vic.gov.au) | Victorian Clinical Genetics Services (Murdoch Children's) and adult services | Strong research and testing links |
| [QLD](https://www.health.qld.gov.au) | Genetic Health Queensland (Royal Brisbane) | Statewide referral hub |
| [WA](https://www.health.wa.gov.au) | Genetic Services of WA (King Edward Memorial / PCH) | Statewide, including telehealth to regions |
| [SA](https://www.sahealth.sa.gov.au) | SA Clinical Genetics Service (Women's and Children's) | Statewide referrals |
| [TAS](https://www.health.tas.gov.au) | Tasmanian Clinical Genetics Service | Often networked with mainland services |
| [ACT](https://www.health.act.gov.au) | ACT Genetic Service (Canberra Health) | Referral into specialist testing |
| NT | Referral via [NT Health](https://health.nt.gov.au), often to interstate genetics services | Distance is a real barrier; telehealth used |

---

## 12. See also, and last verified

**See also in this folder**
- `ndis` (accessing disability supports)
- `carer-payment` (income support for carers)
- `medical-specialist-navigator` (how referrals work)
- `medicare`, `pbs` (cover and medicines)
- `mental-health` (crisis lines and support)
- `dispute-processes` (appealing an NDIS knock-back)

**Primary sources to check for the current position**
- National Strategic Action Plan for Rare Diseases (2020), Department of Health, [health.gov.au](https://www.health.gov.au)
- Rare Voices Australia, [rarevoices.org.au](https://rarevoices.org.au); SWAN Australia, [swanaus.org.au](https://swanaus.org.au)
- Australian Genomics (genomic testing and research), [australiangenomics.org.au](https://www.australiangenomics.org.au)
- Condition look-up: [MedlinePlus Genetics](https://medlineplus.gov/genetics/) (plain language) and [OMIM](https://omim.org) (technical)
- Services Australia (Medicare reproductive carrier screening, carer payments), [servicesaustralia.gov.au](https://www.servicesaustralia.gov.au)
- Life Saving Drugs Program, [health.gov.au](https://www.health.gov.au)
- Your state clinical genetics service

**Where the record stands.** Rare genetic conditions are common in total, often devastating, frequently undiagnosed for years, and still poorly counted, especially the deaths of children. Genomics, funded carrier screening, a national plan, and a 2025 ban on genetic discrimination in life insurance are real progress that families fought for. The work is to shorten the odyssey, fund the tests and therapies evenly, and never again leave a family alone with a name and no support.

**Last verified:** July 2026
"""

# ======================================================================
# DOC 3: Dental Health
# ======================================================================
DOCS['dental-health'] = r"""# Dental Health in Australia: Why It Is Hard, What Help Exists

## 1. What people found, and what it costs them

For as long as Medicare has existed, Australians have said the same thing about the dentist: they cannot afford it, so they go only when it is agony. That was never hidden. It has been documented for decades, and still dental sits outside Medicare, so cost and years-long waitlists lock millions out. This document records what people experience, why the system is built this way, and what help actually exists.

The pattern here is a **designed gap** rather than a silenced discovery. When Medicare began in 1984 it left most dental care out, and every attempt to close that gap since has been created and then cut. The harm is not contested: untreated teeth feed heart disease and diabetes, and infection can turn dangerous. What has changed is that putting dental into Medicare is now a serious national debate rather than a fringe idea.

This document keeps one honest line: what is **established**, kept clearly apart from what is **still only reported**. It is not dental advice. It is here to help you find the help that exists and understand why it is so hard.

**Abbreviation key**

| Short | Meaning |
|---|---|
| CDBS | Child Dental Benefits Schedule (Medicare funding for eligible children) |
| Public dental | State-run, means-tested dental services |
| Concession card | Pensioner Concession Card, Health Care Card, etc. |
| ADA | Australian Dental Association |
| DVA | Department of Veterans' Affairs |
| MBS | Medicare Benefits Schedule |
| GP | General practitioner |

---

## 2. What the problem actually is

Australia's health system has a hole shaped exactly like your mouth. When **Medicare** was created in 1984 it covered doctors and hospitals but **excluded most dental care**. That single decision means that, for most adults, seeing a dentist is a **private, out-of-pocket cost**, unlike seeing a GP.

The result is predictable. Cost drives people to delay care until a small problem becomes a big, painful, expensive one. A filling becomes a root canal becomes an extraction becomes an infection. And because oral health is connected to the rest of the body, the damage does not stay in the mouth.

| Reality | What people actually describe |
|---|---|
| Cost avoidance | "I only go when it is agony, because I can't afford check-ups." |
| The waitlist | "Two years on the public list for a denture." |
| DIY dentistry | "I pulled my own tooth. I had no choice." |
| The shame | "I stopped smiling in photos." |
| The spiral | "One tooth I couldn't afford to fix cost me five later." |

---

## 3. Scale and impact in Australia

**Cost is the barrier.** Large national surveys (AIHW) consistently find that a big share of Australians, roughly **1 in 3 adults**, avoid or delay dental care because of cost, and many say cost stopped recommended treatment.

**The waitlists.** Public dental care exists but is rationed. Waits for non-urgent public dental care can run to **years** in many areas.

**Serious outcomes and mortality (the honest version).** Teeth are not cosmetic. Poor oral health is linked to **cardiovascular disease and diabetes**, and untreated dental infection can turn dangerous:

- A spreading dental abscess can cause **serious, occasionally life-threatening infection** (including a condition called Ludwig's angina that can block the airway). Deaths from untreated dental infection are rare but real and documented.
- **Oral cancers** are a serious risk, more common with smoking and heavy alcohol, and better survived when caught early at a check-up.
- Poor oral health is both a **cause and a marker** of wider ill health and disadvantage.

So "just a toothache" is sometimes exactly that, and sometimes the start of something serious. Cost should not be the reason it goes unchecked, but too often it is.

---

## 4. Getting care: the pathways

There is no single door, so here are the real ones.

1. **Child Dental Benefits Schedule (CDBS).** Under the **Dental Benefits Act 2008**, Medicare funds basic dental for **eligible children** (roughly 2 to 17) in families receiving Family Tax Benefit Part A or certain payments, up to a capped amount over two calendar years. The cap is **indexed each year**: around **$1,132** for a cap period starting in 2025 and **$1,158** from 2026. This is real money most eligible families do not fully use. Check eligibility and use it.
2. **Public dental (adults).** Run by each state and territory, generally for **concession-card holders**. Emergency care is prioritised; general care is waitlisted.
3. **Dental schools and hospitals.** University dental schools offer **low-cost treatment** by supervised students. Excellent value, longer appointments.
4. **DVA and some seniors schemes.** Veterans and some seniors have specific entitlements.
5. **Private, with a plan.** Most adults pay privately. Ask about **payment plans**, and be cautious with high-interest dental finance.

---

## 5. Prevention and management

The cheapest dental care is the care you never need, and prevention is genuinely powerful here.

- **The basics that work:** brushing twice daily with fluoride toothpaste, cleaning between teeth, limiting sugar and acidic drinks, not smoking, moderating alcohol.
- **Fluoridated water**, where available, measurably reduces decay across a population (see `fluoridation-policy` for the full, sourced picture).
- **Regular check-ups** catch problems, and oral cancers, while they are small and cheap to fix. If cost is the barrier, a dental school or public service is better than nothing.
- **Do not ignore pain, swelling, or bleeding.** These are the signals not to wait.

| Approach | Status |
|---|---|
| Fluoride toothpaste, flossing, less sugar | Strongly effective, cheap |
| Regular check-ups | Catch problems and cancers early |
| Ignoring pain due to cost | Understandable, but the expensive path |
| High-interest dental finance | Use with great caution |
| "Whitening" and cosmetic focus over health | Health first; cosmetics later |

---

## 6. Government supports and the policy fight

- **CDBS** (children), under the **Dental Benefits Act 2008**, is the main Commonwealth dental payment.
- **Public dental services** are funded jointly by the Commonwealth and states/territories and delivered by the states, means-tested via concession cards.
- **The Medicare exclusion** sits in the design of the **Health Insurance Act** and Medicare itself. Dental has been outside Medicare since 1984, and the history of Commonwealth dental programs is one of schemes created and then cut.
- **The reform debate.** Adding dental to Medicare (sometimes called "Denticare"), starting with pensioners and concession-card holders, is now a serious, costed national debate. A 2023 Senate inquiry examined the case for universal access to dental care. Whether and how it happens is unresolved, but it is firmly on the agenda.

| Support | Who | Reality check |
|---|---|---|
| CDBS | Eligible children ~2 to 17 | ~$1,150 over 2 years (indexed yearly); underused |
| Public dental | Concession-card adults | Real, but waitlisted; emergencies prioritised |
| Dental schools | Anyone | Low-cost, supervised, longer visits |
| DVA / seniors schemes | Veterans, some seniors | Specific entitlements; ask |
| Medicare general dental | Not covered for most adults | The core gap driving the whole problem |

---

## 7. Red flags and known gaps

| Situation | Why it matters | What to do |
|---|---|---|
| Facial swelling, fever with a toothache | Can signal spreading infection | Seek urgent care (hospital ED if severe); do not wait |
| A mouth ulcer or patch not healing in 3 weeks | Possible oral cancer sign | Get it checked promptly |
| Avoiding the dentist for years over cost | Small problems become big ones | Use CDBS (kids), public dental, or a dental school |
| Not knowing you have a concession entitlement | Missing free/subsidised care | Check public dental eligibility with your card |
| High-interest dental loan pushed on you | Debt trap | Ask about payment plans; compare options |
| Kids missing out on CDBS | Free money left unused | Check eligibility and book |

---

## 8. Practical actions checklist

**This week**
- [ ] Check whether your children are eligible for the **CDBS** (if you get Family Tax Benefit A or certain payments).
- [ ] If you hold a **concession card**, look up your state's **public dental** eligibility and waitlist.
- [ ] If you are in pain with **swelling or fever**, treat it as urgent.

**This month**
- [ ] Find your nearest **dental school or public clinic** for lower-cost care.
- [ ] Book a **check-up** (prevention is the cheapest care).
- [ ] If offered treatment, ask for a **written quote** and about **payment plans** before agreeing.

---

## 9. Where the policy and system stand

**A designed-in gap.** The exclusion of dental from Medicare is not an accident of biology; it is a policy choice from 1984 that has never been fully reversed. Commonwealth dental schemes have come and gone, which is why access feels so unstable.

**The case is now mainstream.** The push to bring dental into Medicare, starting with the most disadvantaged, is a serious national debate backed by a 2023 Senate inquiry and costed proposals. Reform is genuinely possible, and genuinely not yet done.

**The open questions.** How to fund universal dental, in what order, and how fast, are unresolved. Meanwhile the existing supports (CDBS, public dental, dental schools) are real and under-used, which is the practical point for anyone reading this today.

---

## 10. Word on the street: what people report

This section is deliberately kept **separate from the confirmed facts above.** These are widely reported experiences, lived reality rather than settled data.

- **"I only go when it is unbearable."** Cost-driven avoidance is the dominant story.
- **The public waitlist despair.** People describe waiting years, or paying privately in the end because they could not wait.
- **DIY dentistry.** Reports of people pulling their own teeth or using hardware-store fixes are disturbingly common and speak to desperation, not choice.
- **The shame spiral.** Many describe hiding their teeth, avoiding photos, and how it affected work and confidence.
- **The underused help.** Many did not know about CDBS, dental schools, or their public dental entitlement until someone told them.

Recording these is not the same as certifying them. It is keeping the line between reported and proven visible.

---

## 11. Where to get help, state by state

The pattern everywhere: **public dental for concession-card holders** (waitlisted, emergencies first), **CDBS** for eligible kids, and **dental schools** for low-cost care for anyone.

**National, wherever you live**
- **CDBS:** check eligibility via Services Australia / myGov, [servicesaustralia.gov.au](https://www.servicesaustralia.gov.au).
- **Australian Dental Association "find a dentist":** [ada.org.au](https://ada.org.au).
- **University dental schools:** low-cost supervised care (most states have one).
- **Emergency:** severe swelling or fever with dental pain is a hospital emergency department matter.

| State / Territory | Public dental service | Notes |
|---|---|---|
| NSW | [NSW Health](https://www.health.nsw.gov.au) public dental / oral health services | Concession-card based; call for waitlist and emergencies |
| [VIC](https://www.health.vic.gov.au) | Dental Health Services Victoria (and community clinics) | Priority access for some groups |
| QLD | [Queensland Health](https://www.health.qld.gov.au) oral health services | Statewide public clinics |
| [WA](https://www.health.wa.gov.au) | WA Dental Health Services | Concession-based; vouchers for some private care |
| [SA](https://www.sahealth.sa.gov.au) | SA Dental | Public clinics and school dental |
| [TAS](https://www.health.tas.gov.au) | Oral Health Services Tasmania | Concession-based public care |
| [ACT](https://www.health.act.gov.au) | ACT Dental Health Program | Public clinics for eligible residents |
| NT | [NT Health](https://health.nt.gov.au) oral health services | Includes remote and community programs |

---

## 12. See also, and last verified

**See also in this folder**
- `medicare` (what Medicare does and does not cover)
- `concession-cards` (the cards that unlock public dental)
- `fluoridation-policy` (the sourced picture on water fluoride)
- `financial-counselling` (free help if dental debt is crushing you)
- `cancer-patient-navigator` (if an oral cancer is found)

**Primary sources to check for the current position**
- Services Australia, Child Dental Benefits Schedule, [servicesaustralia.gov.au](https://www.servicesaustralia.gov.au)
- AIHW oral health and dental care reports, [aihw.gov.au](https://www.aihw.gov.au)
- Your state or territory public dental service
- Australian Dental Association, [ada.org.au](https://ada.org.au)
- Parliament of Australia (2023 Senate inquiry into dental services), [aph.gov.au](https://www.aph.gov.au)

**Where the record stands.** Dental care sits outside Medicare, so cost and waitlists lock millions of Australians out, and untreated mouths quietly harm whole bodies. This is a documented, designed gap, not a mystery. Real help exists and is under-used, and putting dental into Medicare is now a serious national debate. The work is to use every door open today, and to close the 1984 gap for good.

**Last verified:** July 2026
"""

# ======================================================================
# DOC 4: Men's Health
# ======================================================================
DOCS['mens-health-issues'] = r"""# Men's Health in Australia: The Things Men Face That Are Under-Treated

## 1. What men face, and what the silence costs

Men in Australia die younger, take their own lives about three times as often as women, and reach the health system later, when problems are harder to fix, and for a long time the response was that this was just how men are. Men were told, and told themselves, to toughen up and say nothing. This document records what men actually face, what that silence costs, and what genuinely helps.

The pattern here is **under-service hiding behind stoicism**. Most people who die by suicide in Australia are men, yet men's mental-health support still does not match that scale. Prostate, testicular, and bowel cancers are common and often very treatable, yet men reach care late. What has changed is real: a national men's health strategy, Movember-funded research, and Men's Sheds have started to shift both the services and the culture.

This document keeps one honest line: what is **established**, kept clearly apart from what is **still only reported**. It is not medical advice. It is here to name what men face and point to help that works.

**Abbreviation key**

| Short | Meaning |
|---|---|
| GP | General practitioner |
| PSA | Prostate-specific antigen (a blood test) |
| CVD | Cardiovascular disease (heart disease and stroke) |
| ED | Erectile dysfunction |
| MensLine | National telephone and online counselling for men (1300 78 99 78) |
| AMSA | Australian Men's Shed Association |
| DSP | Disability Support Pension |

---

## 2. What men actually face

Men's health is not one issue, it is a pattern: serious conditions that are common, treatable, and too often reached late because men were not encouraged, or did not feel able, to seek help early.

- **Mental health and suicide.** The biggest, most under-treated issue. Most people who die by suicide in Australia are men.
- **Heart disease.** The leading cause of death, and it often arrives without warning in men who never got checked.
- **Prostate cancer.** The most commonly diagnosed cancer in Australian men, with a real but nuanced screening debate.
- **Testicular cancer.** Uncommon overall but one of the most common cancers in **young men**, and highly curable when caught early.
- **Bowel cancer.** Common and very screen-able, yet men return the free screening test at lower rates.
- **The "low testosterone" and ED marketing trap.** Real conditions exist, but a marketing industry sells expensive fixes; get proper assessment.

| Issue | What men actually describe |
|---|---|
| The silence | "I didn't want to worry anyone, so I said nothing for two years." |
| Reaching help late | "By the time I went, it had spread." |
| The stoicism cost | "I thought asking for help meant I'd failed." |
| The turning point | "One honest chat with a mate got me to the GP." |

---

## 3. Scale and impact in Australia

**Life expectancy.** Australian men live, on average, about **four years less** than women (**81.1 years versus 85.1**, ABS 2022 to 2024).

**Suicide.** This is the starkest number. **More than three-quarters** of suicide deaths in Australia are men (about **76 percent** in 2024), and suicide is the **leading cause of death for men aged 15 to 44**. Men are less likely to seek help and more likely to die by more lethal means. This is the crisis at the centre of men's health.

**Other deaths.** Men make up the large majority of **workplace fatalities** and **drug-overdose deaths**, and a majority of the road toll.

**Cancer.** Prostate cancer is the most diagnosed cancer in men; bowel cancer is common and screen-able; testicular cancer hits young men and is highly curable early.

If you are struggling, the crisis lines at the top of this page are for you, right now. **Lifeline 13 11 14** and **MensLine 1300 78 99 78** are there day and night.

---

## 4. Diagnosis pathways and check-ups

The single biggest lever in men's health is **turning up earlier**. Most of what kills men is treatable if found in time.

1. **Get a regular GP.** A relationship with one GP is the foundation. If you have not been in years, book a general check.
2. **Know your numbers.** Blood pressure, cholesterol, blood sugar: simple checks that catch heart and diabetes risk early.
3. **Cancer screening.** Do the free **bowel screening test** when it arrives in the mail (it saves lives and men underuse it). Discuss **PSA testing** for prostate cancer with your GP (see below). Know how to check your **testicles** and act on any lump.
4. **Mental health.** You can see a GP for a **Mental Health Treatment Plan** that subsidises psychology sessions. Asking is strength, not weakness.

**The PSA nuance.** The **PSA blood test** for prostate cancer is genuinely debated: it can catch cancer early, but it can also lead to over-diagnosis and treatment of cancers that would never have caused harm. The right answer is an **informed conversation with your GP** about your risk and your values, not a blanket yes or no.

**The barriers, named plainly:**

| Barrier | What it looks like |
|---|---|
| "She'll be right" | Symptoms ignored until serious |
| No regular GP | No one tracking the warning signs |
| Help-seeking seen as weakness | Especially for mental health |
| Underusing free screening | Bowel test left in the drawer |
| Marketing over medicine | "Low T" and ED clinics selling fixes |

---

## 5. Treatment and management

- **Mental health.** GP Mental Health Treatment Plans subsidise psychology; **MensLine, Lifeline, and Beyond Blue** offer immediate support; and men consistently report that talking, once started, helps more than they expected.
- **Heart disease.** Highly manageable with early detection: blood pressure, cholesterol, lifestyle, and medication where needed.
- **Prostate cancer.** Options range from active surveillance (watching low-risk cancers) to surgery or radiation, decided with specialists; not every prostate cancer needs aggressive treatment.
- **Testicular cancer.** Usually very treatable, often curable, especially caught early.
- **ED and low testosterone.** Can be signs of treatable underlying conditions (including heart disease and diabetes), so get properly assessed rather than buying a quick fix online.

| Approach | Status |
|---|---|
| Early check-ups and known numbers | The highest-value thing men can do |
| GP Mental Health Treatment Plan | Subsidised psychology; ask for it |
| Free bowel screening | Proven lifesaver; do the test |
| Informed PSA discussion | Better than blanket yes/no |
| Online "T-boosters" and quick ED fixes | Get assessed properly first |

---

## 6. Government supports

- **Medicare.** GP care, Mental Health Treatment Plans (subsidised psychology), the free **National Bowel Cancer Screening Program**, and specialist referrals.
- **The National Men's Health Strategy 2020-2030.** The Commonwealth framework guiding men's health policy and funding.
- **Men's Sheds.** Community spaces (supported by the **Australian Men's Shed Association**) that quietly do enormous mental-health good through connection and purpose.
- **Crisis and counselling lines.** MensLine 1300 78 99 78, Lifeline 13 11 14, Beyond Blue 1300 22 4636, and after a suicide attempt or loss, dedicated supports.
- **Centrelink.** JobSeeker with medical certificates, the Disability Support Pension where criteria are met, and workers' compensation for injury.

| Support | Program | Reality check |
|---|---|---|
| Subsidised psychology | Medicare Mental Health Treatment Plan | Ask your GP; it is your right |
| Bowel cancer screening | National program (free, by mail) | Do the test; men underuse it |
| Men's Sheds | AMSA and local sheds | Connection and purpose; genuinely helpful |
| Crisis support | MensLine, Lifeline, Beyond Blue | Free, day and night |
| Income support | Social Security Act 1991 | JobSeeker, DSP where eligible |

---

## 7. Red flags and known gaps

| Situation | Why it matters | What to do |
|---|---|---|
| Thoughts of suicide or not coping | The central men's health crisis | Call Lifeline 13 11 14 or MensLine 1300 78 99 78 now |
| Chest pain, breathlessness, arm/jaw pain | Possible heart attack | Call 000 immediately |
| A lump on a testicle | Possible testicular cancer (very curable early) | See a GP promptly |
| Blood in stool, or a positive bowel test | Possible bowel cancer | See a GP; do not delay follow-up |
| "Toughing out" symptoms for months | Late presentation costs lives | Book a GP; earlier is everything |
| Buying "low T" or ED fixes online | May mask serious disease | Get properly assessed first |

---

## 8. Practical actions checklist

**This week**
- [ ] If you do not have one, find a **regular GP** and book a general check-up.
- [ ] If the **bowel screening kit** is in a drawer, do it and send it back.
- [ ] If you are struggling, call **MensLine 1300 78 99 78** or **Lifeline 13 11 14**, or tell one person.

**This month**
- [ ] Get your **blood pressure, cholesterol, and blood sugar** checked.
- [ ] Have the **PSA conversation** with your GP if you are in the relevant age range.
- [ ] Ask about a **Mental Health Treatment Plan** if your head is not right.
- [ ] Consider a local **Men's Shed** for connection.

---

## 9. Where the science and the system stand

**A real strategy, real research.** The **National Men's Health Strategy 2020-2030** and Movember-funded research have put men's health, including men's mental health and suicide, on the national agenda in a way that did not exist a generation ago.

**The PSA debate is honest uncertainty.** Prostate screening genuinely balances early detection against over-treatment, and guidance favours informed, individual decisions. That is science being honest, not indecisive.

**The open gaps.** Men's mental-health services still do not match the scale of male suicide, help-seeking culture is shifting slowly, and men in regional areas, and some groups of men, carry far higher risk. Progress and unmet need are true at once.

---

## 10. Word on the street: what people report

This section is deliberately kept **separate from the confirmed facts above.** These are widely reported patterns, lived experience rather than settled data.

- **"I didn't want to be a burden."** The most common reason men give for staying silent, especially about mental health.
- **The mate who made the difference.** Men repeatedly credit one friend, partner, or workmate for getting them to help.
- **Reaching care late.** Stories of symptoms ignored for months or years until they became serious.
- **The Men's Shed effect.** Men describe sheds as somewhere they could talk sideways, shoulder to shoulder, in a way they never could face to face.
- **The marketing trap.** Men report spending money on "testosterone" and ED products before anyone checked their heart.

Recording these is not the same as certifying them. It is keeping the line between reported and proven visible.

---

## 11. Where to get help, state by state

The doors are national first: a **GP**, the **crisis lines**, and a **local Men's Shed**. Public specialist care runs through GP referral in every state.

**National, wherever you live**
- **MensLine Australia:** 1300 78 99 78, counselling for men, [mensline.org.au](https://mensline.org.au).
- **Lifeline:** 13 11 14. **Beyond Blue:** 1300 22 4636.
- **Australian Men's Shed Association:** find a shed, [mensshed.org](https://mensshed.org).
- **Prostate Cancer Foundation of Australia** and **Movember** for information and support.
- **National Bowel Cancer Screening Program:** free test by mail.

| State / Territory | Public specialist access | Notes |
|---|---|---|
| NSW | GP referral into [NSW Health](https://www.health.nsw.gov.au) services | Men's Sheds statewide |
| [VIC](https://www.health.vic.gov.au) | GP referral into Victorian public services | Strong Men's Shed network |
| QLD | GP referral; [Queensland Health](https://www.health.qld.gov.au) | Regional men's health programs |
| WA | GP referral; [WA Health](https://www.health.wa.gov.au) | Men's Sheds including regional |
| SA | GP referral; [SA Health](https://www.sahealth.sa.gov.au) | Community men's health services |
| TAS | GP referral; [Tasmanian Health Service](https://www.health.tas.gov.au) | Rural outreach |
| ACT | GP referral; [Canberra Health Services](https://www.health.act.gov.au) | Local sheds and services |
| NT | GP referral; [NT Health](https://health.nt.gov.au) | Includes remote men's health programs |

---

## 12. See also, and last verified

**See also in this folder**
- `mental-health` (crisis lines and the GP mental health pathway)
- `suicide-support` (crisis support, pathways, and care)
- `cancer-patient-navigator` (navigating a cancer diagnosis)
- `medicare` (what is covered, and the plans to ask for)
- `foundations` (sleep, movement, connection)

**Primary sources to check for the current position**
- National Men's Health Strategy 2020-2030, Department of Health, [health.gov.au](https://www.health.gov.au)
- AIHW men's health and suicide data; ABS life expectancy, [aihw.gov.au](https://www.aihw.gov.au) / [abs.gov.au](https://www.abs.gov.au)
- National Bowel Cancer Screening Program, [health.gov.au](https://www.health.gov.au)
- Prostate Cancer Foundation of Australia, [prostate.org.au](https://www.prostate.org.au)
- MensLine Australia, [mensline.org.au](https://mensline.org.au)

**Where the record stands.** Australian men die younger and by suicide far more often, reach care late, and stay under-served in mental health, largely because of a culture that told them to tough it out. A national strategy, real research, Men's Sheds, and better cancer awareness are genuine progress. The work is to get men through the door earlier, and to match men's mental-health support to the scale of the loss.

**Last verified:** July 2026
"""

# ======================================================================
# DOC 5: Women's Gynaecological Health (NEW)
# ======================================================================
DOCS['womens-gynae-health'] = r"""# Women's Gynaecological Health in Australia: The Broader Under-Served Layer

## 1. What people reported, and what came of it

Beyond the conditions that finally get talked about, women have long reported another layer of gynaecological problems, fibroids, prolapse, incontinence, vulval and bladder pain, recurrent infection, heavy bleeding, and been told it was normal, embarrassing, or imaginary. Some doctors listened. Most did not. This document records what women reported, how it was dismissed, and what the pelvic-mesh disaster forced onto the record.

The pattern is written most clearly in **mesh**. Women said the implants marketed to fix prolapse and incontinence were destroying them; they were disbelieved for years; and then a Senate inquiry, a Federal Court finding against the manufacturer, and the withdrawal of most mesh products said they had been right all along. The rest of this layer, common and treatable, is still held back mostly by shame and silence rather than by any lack of effective care.

This document follows the evidence and keeps one honest line: what is **established**, kept clearly apart from what is **still only reported**. It is not medical advice. It is here to name what is happening and find care that takes it seriously.

**Abbreviation key**

| Short | Meaning |
|---|---|
| HMB | Heavy menstrual bleeding |
| POP | Pelvic organ prolapse |
| SUI | Stress urinary incontinence |
| IC / BPS | Interstitial cystitis / bladder pain syndrome |
| GSM | Genitourinary syndrome of menopause |
| UTI | Urinary tract infection |
| Mesh | Transvaginal mesh (a surgical implant, now largely withdrawn) |
| Pelvic floor physio | Physiotherapy specialising in pelvic-floor muscles |

---

## 2. What these conditions actually are

This is a cluster of separate conditions that share one thing: they involve the pelvis, and they are chronically under-served.

- **Fibroids:** very common non-cancerous growths in the uterus that can cause heavy bleeding, pain, and pressure.
- **Pelvic organ prolapse (POP):** when the bladder, uterus, or bowel bulge into the vaginal wall, often after childbirth, causing a dragging heaviness.
- **Incontinence (SUI and urge):** leaking with coughing or exercise, or a sudden desperate urge. Extremely common and extremely treatable, yet hidden by shame.
- **Vulvodynia:** chronic unexplained vulval pain, often burning, frequently dismissed for years.
- **Interstitial cystitis / bladder pain syndrome (IC/BPS):** chronic bladder pain and urgency without infection.
- **Chronic pelvic pain:** persistent pelvic pain, often with several overlapping causes.
- **Recurrent UTIs:** repeated urinary infections, which deserve investigation rather than endless single-course antibiotics.
- **GSM:** vaginal dryness, irritation, and urinary symptoms from falling oestrogen, easily treated and rarely raised (see `menopause`).
- **Heavy menstrual bleeding (HMB):** periods heavy enough to cause anaemia and rule daily life.

| Condition | What women actually describe |
|---|---|
| Heavy bleeding / fibroids | "Flooding through everything, planning my life around the bathroom." |
| Prolapse | "A dragging heaviness, like something is falling out." |
| Incontinence | "I stopped running, stopped trampolining with my kids." |
| Vulvodynia | "Burning pain for years and every test 'normal'." |
| Bladder pain (IC/BPS) | "Constant urgency and pain, but no infection they can find." |

---

## 3. Scale and impact in Australia

**Common, and hidden.** These conditions are not rare. **Fibroids** are very common by midlife. **Incontinence** affects a large share of women, especially after childbirth and around menopause. **Prolapse** is common enough that many women will experience some degree of it. Yet shame keeps them undiscussed and under-treated.

**The mesh catastrophe.** The clearest proof of how badly this layer was neglected is **transvaginal mesh**. Marketed to fix prolapse and incontinence, it caused severe, sometimes permanent harm to many women, chronic pain, erosion, and disability. Women were disbelieved for years.

**Serious outcomes and mortality (the honest version).** Most of these conditions are not directly fatal, but the harm is real: **heavy bleeding causes anaemia**, chronic pelvic and bladder pain drives depression and, for some, suicidal distress, and surgical harm (as with mesh) has been life-altering and, in the worst cases, contributed to deaths. The mental-health toll of years of dismissal runs right through this layer. If you are in that place, the crisis lines at the top of this page are for you, right now.

---

## 4. Diagnosis pathways

The common thread is that **normal test results do not mean nothing is wrong**, and that a clinician who takes pelvic symptoms seriously is worth finding.

1. **GP first**, ideally one experienced in women's health. Describe symptoms plainly, including the ones that feel embarrassing.
2. **Targeted investigation:** ultrasound for fibroids and prolapse assessment; urine testing and, for recurrent UTIs, proper work-up rather than repeat guesses; examination for prolapse and vulval pain.
3. **Referral where needed:** gynaecologist, urogynaecologist (pelvic floor and bladder), or a pelvic pain service.
4. **Pelvic floor physiotherapy**, which is a frontline treatment for incontinence and prolapse and is often underused.

**The barriers, named plainly:**

| Barrier | What it looks like |
|---|---|
| "That's just normal after kids" | Prolapse and incontinence dismissed |
| "Your tests are normal" | Vulvodynia and IC/BPS missed for years |
| Endless antibiotics for UTIs | Recurrent infections never properly investigated |
| Embarrassment | Symptoms never raised, on either side |
| Post-mesh caution and confusion | Fear of surgery; uncertainty about options |

---

## 5. Treatment and management

There is genuinely effective, often non-surgical, treatment for most of this, which is what makes the neglect so frustrating.

- **Incontinence and prolapse:** **pelvic floor physiotherapy** is frontline and effective; **pessaries** (supportive devices) help prolapse; surgery is an option, now with much more caution and informed consent after mesh.
- **Fibroids and heavy bleeding:** hormonal options including the **Mirena IUD**, medications, **uterine artery embolisation**, myomectomy, or hysterectomy depending on goals.
- **Vulvodynia and chronic pelvic pain:** multidisciplinary care, including pelvic physio, pain management, and sometimes nerve-targeted treatment.
- **IC/BPS:** bladder-focused management and specialist care.
- **Recurrent UTIs:** proper investigation and prevention strategies rather than repeat antibiotics alone.
- **GSM:** low-dose **vaginal oestrogen** is safe for most women and highly effective (see `menopause`).

| Approach | Status |
|---|---|
| Pelvic floor physiotherapy | Frontline for incontinence and prolapse; underused |
| Pessaries for prolapse | Effective, non-surgical option |
| Mirena / medical options for HMB | Often avoids surgery |
| Vaginal oestrogen for GSM | Safe for most; very effective |
| Mesh surgery | Now used with great caution and full consent |
| "Just live with it" | The dismissal this whole doc pushes back on |

---

## 6. Government supports and the mesh reckoning

- **Medicare** funds GP care, specialist referrals, ultrasounds, and many procedures. A **GP Management Plan** can subsidise pelvic floor physiotherapy.
- **Endometriosis and Pelvic Pain Clinics** (federally funded) also help with chronic pelvic pain (see `endometriosis-pcos`).
- **Continence support:** the **National Continence Helpline (1800 33 00 66)** and continence physiotherapy services; some funding schemes help with continence products.
- **The pelvic mesh reckoning (documented).** A **2018 Senate inquiry** examined the harm done to Australian women by transvaginal mesh. The **TGA removed most mesh products** from the market (from 2017). In **2019 the Federal Court found Johnson & Johnson's subsidiary Ethicon liable** (the Gill v Ethicon class action brought by affected women), a finding upheld on appeal. In **2025 South Australia became the first Australian government to formally apologise** to mesh-injured women; a national apology has still not been delivered. This is a documented case of women's pain being believed, slowly and incompletely, after enormous damage.
- **Workplace and income:** flexible work under the **Fair Work Act 2009**, and income support where symptoms are disabling.

| Support | Program / law | Reality check |
|---|---|---|
| Physio and allied health | Medicare GP Management Plan | Subsidised sessions; ask for it |
| Chronic pelvic pain care | Endometriosis and Pelvic Pain Clinics | Free multidisciplinary care |
| Continence help | National Continence Helpline 1800 33 00 66 | Advice and product schemes |
| Mesh redress | 2018 inquiry; 2019 court finding; 2025 SA apology | Recognition after major harm |

---

## 7. Red flags and known gaps

| Situation | Why it matters | What to do |
|---|---|---|
| Flooding periods, tiredness | Heavy bleeding causes anaemia | See a GP; ask about fibroids and treatment |
| "It's normal after kids" for leaking or heaviness | Treatable conditions dismissed | Ask for pelvic floor physio and assessment |
| Vulval or bladder pain, tests "normal" | Vulvodynia and IC/BPS are real | Seek a clinician who knows these conditions |
| Repeated UTIs, only ever given antibiotics | Underlying cause missed | Ask for proper investigation |
| Considering or living with mesh complications | Serious, documented harm | Seek a specialist mesh/urogynae clinic; know your rights |
| Despair from years of dismissal | Chronic pelvic pain raises distress | Call Lifeline 13 11 14; you deserve to be believed |

---

## 8. Practical actions checklist

**This week**
- [ ] Write down your symptoms plainly, **including the embarrassing ones**, and how they affect daily life.
- [ ] Book a **long GP appointment** with someone experienced in women's health.
- [ ] If leaking or heaviness is the issue, ask specifically about **pelvic floor physiotherapy**.

**This month**
- [ ] Ask for the right **investigation** (ultrasound, proper UTI work-up, prolapse or vulval assessment), not reassurance.
- [ ] For chronic pelvic pain, ask about an **Endometriosis and Pelvic Pain Clinic** referral.
- [ ] For continence issues, call the **National Continence Helpline (1800 33 00 66)**.
- [ ] If mesh is involved, seek a **specialist urogynae/mesh service** and keep all records.

---

## 9. Where the science and the system stand

**Mesh changed the conversation.** The 2018 inquiry, the product withdrawals, the 2019 Federal Court finding against Ethicon, and the first government apology (South Australia, 2025) are a documented arc: women's pain, long dismissed, recognised slowly and still incompletely, after catastrophic harm. It is both a warning and a precedent.

**Effective care exists and is underused.** Pelvic floor physiotherapy, pessaries, vaginal oestrogen, and modern heavy-bleeding treatments work well and often avoid surgery, yet shame and lack of awareness keep women from them.

**The open gaps.** Vulvodynia, IC/BPS, and chronic pelvic pain remain under-researched and slow to diagnose, access to urogynaecology is uneven, and the whole layer still suffers from being treated as embarrassing rather than medical. Progress and neglect are true at once.

---

## 10. Word on the street: what women report

This section is deliberately kept **separate from the confirmed facts above.** These are widely reported patterns, lived experience rather than settled data.

- **"I thought it was just part of being a woman."** The most common story: serious, treatable symptoms accepted as normal for years.
- **The mesh betrayal.** Women describe raising agony after mesh surgery and being disbelieved until the harm was undeniable.
- **The shame barrier.** Incontinence and prolapse in particular go unspoken, even to doctors, for years.
- **The antibiotic merry-go-round.** Recurrent-UTI sufferers describe course after course with no one asking why.
- **The relief of pelvic physio.** Many describe being amazed that a treatment existed at all, and angry no one told them sooner.

Recording these is not the same as certifying them. It is keeping the line between reported and proven visible.

---

## 11. Where to get help, state by state

The pattern everywhere: **GP first**, then a gynaecologist, urogynaecologist, pelvic floor physiotherapist, or pelvic pain clinic. Continence help is available nationally by phone.

**National, wherever you live**
- **National Continence Helpline:** 1800 33 00 66 (free advice and services), [continence.org.au](https://www.continence.org.au).
- **Endometriosis and Pelvic Pain Clinics:** federally funded, ask your GP for a referral.
- **Australian Physiotherapy Association "find a physio":** for a pelvic-floor physiotherapist.
- **Jean Hailes for Women's Health:** plain-language information, [jeanhailes.org.au](https://www.jeanhailes.org.au).

| State / Territory | Public specialist access | Notes |
|---|---|---|
| NSW | GP referral into [NSW Health](https://www.health.nsw.gov.au) gynae/urogynae services | Pelvic pain clinics in metro and some regional areas |
| VIC | GP referral into [Victorian public women's health services](https://www.health.vic.gov.au) | The Royal Women's and networked services |
| QLD | GP referral; [Queensland Health](https://www.health.qld.gov.au) women's services | Statewide public clinics |
| WA | GP referral; [WA Health](https://www.health.wa.gov.au) (KEMH and others) | Statewide women's health services |
| SA | GP referral; [SA Health](https://www.sahealth.sa.gov.au) (Women's and Children's) | Public gynae and continence services |
| TAS | GP referral; [Tasmanian Health Service](https://www.health.tas.gov.au) | May involve travel for subspecialty care |
| ACT | GP referral; [Canberra Health Services](https://www.health.act.gov.au) | Access to gynae and continence care |
| NT | GP referral; [NT Health](https://health.nt.gov.au) | Complex cases may be referred interstate |

---

## 12. See also, and last verified

**See also in this folder**
- `endometriosis-pcos` (endometriosis, adenomyosis, PCOS)
- `menopause` (GSM, vaginal oestrogen, the hormonal transition)
- `reproductive-hormonal` (broader women's hormonal health)
- `chronic-pain-fibro` (overlapping chronic pain)
- `giving-birth` (pelvic floor and birth)
- `mental-health` (crisis lines and support)

**Primary sources to check for the current position**
- Senate Community Affairs References Committee, pelvic mesh inquiry (2018), [aph.gov.au](https://www.aph.gov.au)
- Therapeutic Goods Administration, transvaginal mesh actions, [tga.gov.au](https://www.tga.gov.au)
- Continence Foundation of Australia / National Continence Helpline, [continence.org.au](https://www.continence.org.au)
- Jean Hailes for Women's Health, [jeanhailes.org.au](https://www.jeanhailes.org.au)
- AIHW women's health data, [aihw.gov.au](https://www.aihw.gov.au)

**Where the record stands.** A whole layer of women's gynaecological health, fibroids, prolapse, incontinence, vulval and bladder pain, recurrent infection, and heavy bleeding, stays hidden by shame and dismissal, and the mesh disaster showed the cost of not believing women. A landmark inquiry, court findings, the withdrawal of the products, a first government apology, and genuinely effective care have shifted the ground. The work is to treat this layer as medical rather than embarrassing, and to make the care that already works easy to reach.

**Last verified:** July 2026
"""

for slug, body in DOCS.items():
    path = os.path.join(CONTENT, slug + '.js')
    io.open(path, 'w', encoding='utf-8', newline='').write(to_js(slug, body))
    print('wrote content/%s.js (%d words)' % (slug, len(body.split())))
