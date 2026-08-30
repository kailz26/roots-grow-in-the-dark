# -*- coding: utf-8 -*-
"""Write the Long COVID / ME-CFS doc to the Two-Truths standard (11-part spec).
Single-line JS-string format. No em dashes (Kayla preference).
Primary sources only. Deaths/legislation/inquiries included. No fabricated citations."""
import io, os
CONTENT = os.path.join(os.path.dirname(__file__), '..', 'content')

BODY = r"""# Long COVID and ME/CFS in Australia: What We Know, What We Don't, and How to Navigate the System in 2026

## 1. What people reported, and what came of it

For years, people who could not recover after a virus said something was seriously wrong, that rest did not fix it and pushing through made it worse, and they were told they were unfit, anxious, or imagining it. Some doctors listened. Most did not. This document records what patients reported, how it was dismissed, and what has since been proven true anyway.

The pattern here is stark. Patients said graded exercise made them worse; they were disbelieved for years; and in 2021 that treatment was formally withdrawn because they were right. Post-exertional malaise, once waved away, is now the defining feature of the illness. Other parts of the picture, including the full toll of Long COVID and any longer post-vaccination syndromes, are still being counted and still contested.

This document follows the evidence and keeps one honest line: what is **established** is kept clearly apart from what is **still only reported**, because that line is how you tell truth from noise. It is not medical advice. It is a map to help you name what is happening, ask sharper questions, and find the few doors that open.

**Abbreviation key**

| Short | Meaning |
|---|---|
| LC | Long COVID (post-COVID-19 condition) |
| ME/CFS | Myalgic Encephalomyelitis / Chronic Fatigue Syndrome |
| PEM | Post-exertional malaise (the delayed "crash" after activity) |
| GET | Graded exercise therapy (a treatment now discredited for ME/CFS) |
| CBT | Cognitive behavioural therapy |
| POTS | Postural orthostatic tachycardia syndrome (a form of dysautonomia) |
| DSP | Disability Support Pension |
| NDIS | National Disability Insurance Scheme |
| GPMP | GP Management Plan (chronic disease care under Medicare) |
| ART | Administrative Review Tribunal (replaced the AAT on 14 October 2024) |
| AIHW | Australian Institute of Health and Welfare |
| ABS | Australian Bureau of Statistics |
| TGA | Therapeutic Goods Administration |
| DAEN | Database of Adverse Event Notifications (TGA) |
| RACGP | Royal Australian College of General Practitioners |
| NICE | UK National Institute for Health and Care Excellence |

---

## 2. What the conditions actually are

**Long COVID** (the World Health Organization calls it "post-COVID-19 condition") is the label for symptoms that continue, or first appear, at least three months after a COVID infection and last at least two months, with no other explanation. It is not one illness. More than 200 different symptoms have been reported. The most common are crushing fatigue, breathlessness, brain fog (trouble with memory, words, and concentration), a racing heart on standing, disturbed sleep, and pain.

**ME/CFS** is an older, closely related condition that can follow many infections (glandular fever and other viruses), not just COVID. Its defining feature is **post-exertional malaise (PEM)**: a delayed crash, often 12 to 48 hours after physical, mental, or emotional effort, that can last days, weeks, or longer, and is completely out of proportion to what was done. A large share of people with Long COVID also meet the criteria for ME/CFS, which is why the two are mapped together here.

The single most important idea, and the one most often missed: **this is not deconditioning, and it is not "in your head."** In ME/CFS, and in a large part of Long COVID, pushing through and exercising more makes people worse, not better. That is the opposite of almost all other health advice, and getting it wrong causes lasting harm.

| Symptom | What people actually describe |
|---|---|
| Post-exertional malaise (PEM) | "I walked to the letterbox and was bedbound for three days." The cardinal ME/CFS symptom. |
| Fatigue | Bone-deep exhaustion that rest and sleep do not fix. |
| Cognitive dysfunction | "Brain fog": losing words mid-sentence, unable to read or follow a conversation. |
| Dysautonomia / POTS | Racing heart, dizziness, or fainting when upright. |
| Unrefreshing sleep | Waking as tired as you went to bed. |
| Pain | Widespread muscle and joint pain, headaches, nerve pain. |
| Other | Breathlessness, gut problems, temperature dysregulation, sensory overload. |

Severity runs from mild (working, with major difficulty) to very severe (bedbound, unable to tolerate light, sound, or being moved, and in the worst cases unable to eat without a feeding tube). The very severe group is real, and often invisible, and it is where people die. That is covered in the next section, because it is almost never counted.

---

## 3. Scale and impact in Australia

**The official picture.** Analysing the Omicron wave, the **Australian Bureau of Statistics** estimated that roughly **5 percent of Australian adults who caught COVID still had symptoms three months later**. Across tens of millions of infections, that is a very large number of people. Measured a different way, against the **whole population** rather than only the infected, Australian modelling has put the share still affected long-term at roughly **0.7 to 3.4 percent**, depending on the wave and the definition used. The figures differ because they count different things; either way the number runs into the **hundreds of thousands**. The **Australian Institute of Health and Welfare** and the Department of Health have both acknowledged Long COVID as a genuine and continuing burden on the population and the workforce.

**The pre-existing baseline.** Before COVID, patient organisations, led by **Emerge Australia** (the national ME/CFS body), estimated that **around 250,000 Australians already lived with ME/CFS**, most of them undiagnosed. COVID has almost certainly pushed that number far higher.

**Workforce and economic impact.** Long COVID removed workers from the economy at scale. The heaviest labour-force loss fell on **working-age adults, roughly the 30 to 49 group**, people who had been healthy and employed and who suddenly could not work full-time or at all. The 2023 federal inquiry (below) heard extensive evidence of lost productivity, lost income, and the flow-on cost to families and the welfare system. There is no single agreed dollar figure, and that measurement gap is itself part of the problem.

**Deaths, and why almost nobody counts them.** This is the hardest and most hidden part.

- **ME/CFS is rarely recorded as a cause of death**, even when severe illness leads directly to it. The landmark case is **Maeve Boothby O'Neill**, a young English woman who died in 2021 aged 27 after being unable to eat; the 2024 inquest into her death was the first in England to formally examine severe ME/CFS as a cause of death, and the coroner issued a Prevention of Future Deaths report warning that services were failing the most severely ill. It is a UK case, but it matters here because Australia has the same blind spot: **we do not systematically count deaths in which severe ME/CFS or Long COVID complications played a part.**
- **Suicide risk is elevated.** A 2016 study published in **The Lancet** (Roberts and colleagues) found that people diagnosed with chronic fatigue syndrome had no overall increase in death rates but a **significantly raised risk of death by suicide.** The burden of the illness, plus years of not being believed, is lethal for some people. If you are in that place, the crisis lines at the top of this page are for you, right now.
- **Long COVID and later mortality.** Large international cohort studies have linked the period after a COVID infection to raised risk of heart, clotting, and other serious events. Long COVID is seldom written on a death certificate, so the true toll is blurred.

The honest position: the official numbers are real and large, the argument that they still undercount is credible, and the death data barely exists. Nobody has a precise count of any of it, and that absence is not neutral. It shapes how seriously the system responds.

---

## 4. Diagnosis pathways

There is **no single blood test or scan** that confirms Long COVID or ME/CFS. Diagnosis is clinical: a doctor recognises the pattern and rules out other causes (thyroid problems, anaemia, sleep apnoea, heart conditions, and others). That absence of a test is exactly why so many people are dismissed.

**The pathway, step by step:**

1. **Your GP is the hub.** Everything starts here. A GP who takes persistent post-viral illness seriously is worth changing practices to find. Ask directly: *"Have you diagnosed Long COVID or ME/CFS before? Do you assess for post-exertional malaise?"*
2. **Rule-out tests.** A reasonable first round of bloods and checks to exclude other causes. **Normal results do not mean nothing is wrong.** They help confirm it is this.
3. **Referral where needed.** To a Long COVID clinic (several opened in major public hospitals from 2022, though some have since closed or narrowed, which the federal inquiry warned against), or to specialists for specific symptoms: cardiology for POTS, respiratory for breathlessness, neurology, immunology.
4. **The diagnostic criteria.** For ME/CFS, clinicians use established criteria (the 2015 US Institute of Medicine criteria, or the Canadian Consensus Criteria) that put PEM at the centre.

**The barriers, named plainly:**

| Barrier | What it looks like |
|---|---|
| "Your tests are normal" | Being told nothing is wrong because standard bloods are clear |
| Misfiling as anxiety or depression | Real mood strain treated as the cause, not the consequence |
| No PEM assessment | The cardinal symptom never asked about |
| Clinic closures and waitlists | The referral leads nowhere; months of waiting |
| Gendered dismissal | Women, who are the majority of patients, more often told it is stress |
| Cost | Multiple long consults and specialist gap fees add up fast when you cannot work |

---

## 5. Treatment and management

There is **no cure**, and anyone selling one is selling something. What genuinely helps is unglamorous, and one thing that was recommended for years is now known to harm.

**The corrected mistake (a real, documented failure, and a real improvement).** For years the standard advice for ME/CFS was **graded exercise therapy (GET)**: steadily increase activity to "recondition" the body. It rested partly on the UK **PACE trial** (published in The Lancet in 2011), which reported CBT and GET as effective. The trial was later heavily criticised; after a **UK information tribunal ordered release of its underlying data in 2016**, independent reanalysis found far weaker results than first claimed. In 2021 the UK's **NICE guideline NG206** formally **removed GET** as a treatment for ME/CFS and cautioned that CBT is not a cure. This matters in Australia because the old advice is still sometimes given here. **If a clinician tells you to push through and exercise more, that is out of date and can be harmful for PEM.**

**What actually helps:**

- **Pacing.** Learning your "energy envelope" and staying inside it, so you avoid the boom-and-bust crashes. This is the single most important skill. A heart-rate monitor can help you catch overexertion before the crash lands.
- **Rest without guilt**, especially early, and especially in the days after any exertion.
- **Symptom-by-symptom management:** treating POTS (fluids, salt, compression garments, sometimes medication), sleep, and pain each on their own terms.
- **Support for the mental load**, not because the illness is psychological, but because grief, uncertainty, and disbelief are heavy, and a calmer nervous system copes better.

| Approach | Evidence / status |
|---|---|
| Pacing / energy management | Best-supported practical strategy; the core of good care |
| Treating POTS, sleep, pain individually | Reasonable, symptom-led |
| Graded exercise therapy (GET) | NO. Removed by NICE in 2021 for ME/CFS; can cause lasting harm |
| "Just push through it" | Harmful advice for post-exertional malaise |
| Expensive "cures," unproven infusions, detoxes | No good evidence; keep your money |

**The gap:** there is still no proven, widely available treatment that reverses the illness. Australian biomedical research exists but is under-funded relative to the scale. Most good care is management, not repair. Saying so plainly is more honest than false hope.

---

## 6. Government supports

This is where an exhausted person loses the most ground, so here is the map, with the laws behind each door.

- **Medicare and a GP Management Plan (GPMP).** For a chronic condition, ask your GP about a **GP Management Plan and Team Care Arrangement**. It subsidises a limited number of allied health visits per calendar year (for example psychology, or an exercise physiologist who understands pacing rather than GET).
- **Disability Support Pension (DSP).** Governed by the **Social Security Act 1991** and assessed against the **Impairment Tables**. Long COVID and ME/CFS can qualify, but the rule that a condition be **"fully diagnosed, fully treated and fully stabilised"** is a genuine hurdle for fluctuating illness. Strong specialist documentation is your best tool. Expect that you may need to appeal.
- **NDIS.** Governed by the **NDIS Act 2013**, which asks for **permanent and significant** disability. Eligibility for ME/CFS and Long COVID is contested and inconsistent, because these conditions fluctuate. Some people are accepted; many are knocked back first time and succeed on review. It is worth trying with good evidence, and worth not taking the first "no" as final.
- **Centrelink JobSeeker with medical certificates**, plus exemptions from mutual obligations, as interim support while you pursue the above.
- **Workplace rights.** Under the **Fair Work Act 2009** you may request flexible working arrangements (reduced hours, working from home, a safe graded return). Under the **Disability Discrimination Act 1992 (Cth)** it is unlawful to discriminate against you because of disability, including a disability that fluctuates, and employers must consider reasonable adjustments. Get any agreed adjustment in writing.

| Support | Governing law | Reality check |
|---|---|---|
| GP Management Plan | Health Insurance Act (Medicare) | Easiest win; subsidised allied health. Ask for it. |
| DSP | Social Security Act 1991 | Possible but hard; "stabilised" rule fights fluctuation; documentation is everything |
| NDIS | NDIS Act 2013 | Contested; first-time knock-backs common; review often succeeds |
| JobSeeker + medical certificates | Social Security Act 1991 | Interim support while you pursue DSP or NDIS |
| Flexible work / no discrimination | Fair Work Act 2009; Disability Discrimination Act 1992 | Rights, not favours; get adjustments in writing |

---

## 7. Red flags and known gaps

| Situation | Why it matters | What to do |
|---|---|---|
| Told to "exercise through it" | Harmful for PEM; out of date | Cite NICE 2021; ask for pacing; consider another clinician |
| Diagnosis dismissed as "just anxiety" | Common failure; delays support | Ask for the PEM criterion to be assessed; bring your activity diary |
| New chest pain, fainting, severe breathlessness | Could be a serious cardiac or clot issue, not just LC | Seek urgent medical care; do not assume it is Long COVID |
| Very severe: unable to eat, drink, or tolerate care | Life-threatening; the Boothby O'Neill gap | Escalate hard; this is an emergency, not "deconditioning" |
| Dark thoughts, feeling you cannot go on | Suicide risk is raised in this illness | Call Lifeline 13 11 14 now; you are not a burden |
| DSP or NDIS knocked back | First "no" is often not the end | Request review; appeal to the ART; get stronger specialist evidence |
| Long COVID clinic closed or full | Documented access gap | Ask GP for individual specialist referrals instead |
| No death or severity data collected | System underrates the illness | Support Emerge Australia's advocacy; document your own severity |

---

## 8. Practical actions checklist

Written for someone who is exhausted. Small steps.

**This week**
- [ ] Start a simple **symptom-and-activity diary**. Note what you did and how you felt 24 to 48 hours later. This reveals your PEM pattern and makes every appointment more useful.
- [ ] Book a **long GP consult** so there is time to be heard.
- [ ] Write down your **three worst symptoms** and exactly how they limit daily life.

**This month**
- [ ] Ask your GP for a **GP Management Plan** and reasonable rule-out tests.
- [ ] Connect with **Emerge Australia** for information and peer support.
- [ ] If you cannot work, get **medical certificates** and start **JobSeeker** while you pursue DSP or NDIS.
- [ ] Keep **copies of everything**. Documentation is your strongest tool in every system.

**If you are knocked back**
- [ ] Ask for the decision in writing and the reasons.
- [ ] Get a stronger specialist letter that speaks to permanence and impact on bad days.
- [ ] Lodge a review, and if needed appeal to the **Administrative Review Tribunal**. See `dispute-processes`.

---

## 9. Where the science and the system stand

**The federal inquiry.** On **19 April 2023** the **House of Representatives Standing Committee on Health, Aged Care and Sport** tabled its report into Long COVID and repeated COVID infections, titled **"Sick and tired: Casting a long shadow."** It made **nine recommendations**, including nationally consistent data collection, living clinical guidelines, GP education, and dedicated research funding. Australia's **National Clinical Evidence Taskforce** produced living clinical guidance for COVID-19 that includes the post-COVID period. Recognition on paper improved. Implementation on the ground has lagged, and some clinics that opened have since closed.

**The science that was corrected.** The GET story (Section 5) is a real case of the evidence being wrong, being challenged (including through a tribunal-ordered data release in the UK in 2016), and being formally reversed by NICE in 2021. It is a reminder that "the current guideline" is not always right, and that patients who said GET harmed them were correct before the institutions caught up.

**Appeals and the tribunal.** DSP and NDIS knock-backs are reviewed internally and then externally. From **14 October 2024 the Administrative Appeals Tribunal was replaced by the Administrative Review Tribunal (ART)**, which now hears these appeals. Outcomes for ME/CFS and Long COVID have gone both ways; strong medical evidence is decisive.

**The vaccine-injury policy landscape (documented facts).** Australia established a **COVID-19 Vaccine Claims Scheme** to compensate people for recognised, serious vaccine-related injuries; that scheme **closed to new claims on 30 September 2024** (claims lodged by that date are still being assessed). The **TGA** monitors and publishes adverse-event reports through its **Database of Adverse Event Notifications (DAEN)**. Specific serious harms, including **myocarditis and rare clotting events (such as TTS after the AstraZeneca vaccine)**, are formally acknowledged. These are matters of public record, separate from the contested, under-studied question of longer post-vaccination syndromes, which is dealt with honestly in the next section.

**The open uncertainties.** What causes the illness to persist (viral persistence, immune dysregulation, microclotting, autonomic damage, and other theories are all under study), why some recover and others do not, and whether any treatment can reverse it, are all still genuinely unknown. Saying "we do not yet know" is more honest than any confident single-cause story, from any direction.

---

## 10. Word on the street: what people report

This section is deliberately kept **separate from the confirmed facts above.** These are patterns widely reported by patients in Australian support groups and in submissions to the inquiry. They are lived experience, not settled science. They are recorded here because dismissing lived experience is one of the failures this document is trying not to repeat, and because some things patients report early are later confirmed (GET harm was one).

- **The disbelief is the theme.** By far the most common thing people describe is not a symptom but an experience: being doubted, by doctors, by Centrelink, by employers, by family. Many say the fight to be believed was harder than the illness.
- **The crash.** People describe pushing to attend a wedding or a work day and then "paying for it" with a week in bed. This lived description of PEM often arrives before any clinician names it.
- **The financial cliff.** Reports of savings gone, relationships strained, and the terror of a DSP or NDIS knock-back recur constantly.
- **The vaccination question.** A minority of people report Long-COVID-like symptoms (fatigue, POTS, brain fog) that they trace to a COVID vaccination rather than an infection. This is widely discussed in patient communities and remains an area of genuine uncertainty and active advocacy. What is on the public record is in Section 9: real, serious injuries are acknowledged and were compensated, and the TGA monitors adverse events. What is **not** established is a full accounting of longer, harder-to-measure post-vaccination syndromes. The honest line, in both directions: recognised injuries are real and were compensated; the broader post-vaccination picture is contested and under-studied; and neither dismissing people nor overstating certainty serves the truth.

Recording these is not the same as certifying them. It is keeping the line between reported and proven visible, and refusing to hide either side of it.

---

## 11. See also, and last verified

**See also in this folder**
- `chronic-pain-fibro` (chronic pain, fibromyalgia, nerve pain, central sensitisation)
- `hypermobility-eds` (POTS and dysautonomia often travel with these)
- `mental-health` (crisis lines and the GP mental health pathway)
- `ndis`, `medicare`, `pbs` (the support systems in detail)
- `vaccine-injury-compensation` (the COVID-19 Vaccine Claims Scheme, documented)
- `dispute-processes` (how to appeal a DSP or NDIS knock-back through the ART)

**Primary sources to check for the current position**
- House Standing Committee on Health, Aged Care and Sport, *"Sick and tired: Casting a long shadow"* (2023), [aph.gov.au](https://www.aph.gov.au)
- Australian Bureau of Statistics and AIHW (Long COVID prevalence and health data), [abs.gov.au](https://www.abs.gov.au) / [aihw.gov.au](https://www.aihw.gov.au)
- National Clinical Evidence Taskforce / RACGP clinical guidance, [racgp.org.au](https://www.racgp.org.au)
- NICE guideline NG206 (2021), [nice.org.uk](https://www.nice.org.uk)
- Emerge Australia (patient support and advocacy), [emerge.org.au](https://emerge.org.au)
- TGA Database of Adverse Event Notifications (DAEN), [tga.gov.au](https://www.tga.gov.au)
- Services Australia (DSP, JobSeeker, Vaccine Claims Scheme), [servicesaustralia.gov.au](https://www.servicesaustralia.gov.au)

**Where the record stands.** Long COVID and ME/CFS are real, physical, disabling conditions that patients described, and were disbelieved about, for years, and the data on their true toll (especially deaths) still barely exists. Some of what patients said is now documented fact, including the harm of graded exercise; other parts are still being fought over. The work is to keep believing people while the evidence catches up to them, and to close the distance between what is known and what people can actually reach.

**Last verified:** July 2026
"""

def to_js(slug, body):
    s = body.strip().replace('\\', '\\\\').replace('"', '\\"')
    s = s.replace('\r\n', '\n').replace('\n', '\\n')
    return 'window.DOCS=window.DOCS||{};window.DOCS["%s"]="%s";' % (slug, s)

path = os.path.join(CONTENT, 'long-covid-mecfs.js')
io.open(path, 'w', encoding='utf-8', newline='').write(to_js('long-covid-mecfs', BODY))
print('wrote content/long-covid-mecfs.js (%d words)' % len(BODY.split()))
