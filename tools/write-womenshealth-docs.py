# -*- coding: utf-8 -*-
"""Write two women's-health docs to the Two-Truths 11-part standard.
Single-line JS-string format. No em dashes (Kayla preference).
Primary sources only. Deaths/legislation/inquiries/diagnostic-delay included.
No fabricated case numbers or dates."""
import io, os
CONTENT = os.path.join(os.path.dirname(__file__), '..', 'content')

def to_js(slug, body):
    s = body.strip().replace('\\', '\\\\').replace('"', '\\"')
    s = s.replace('\r\n', '\n').replace('\n', '\\n')
    return 'window.DOCS=window.DOCS||{};window.DOCS["%s"]="%s";' % (slug, s)

# ======================================================================
# DOC 2: Endometriosis, Adenomyosis and PCOS
# ======================================================================
ENDO = r"""# Endometriosis, Adenomyosis and PCOS in Australia: The Under-Diagnosed Layer

## 1. What people reported, and what came of it

For generations, girls and women said their periods were not normal, that the pain doubled them over, ruled their lives, and stole their fertility, and they were told it was just bad periods, or a low pain threshold, or in their heads. Some doctors listened. Most did not, and the average wait for an endometriosis diagnosis is still measured in years. This document records what they reported, how it was dismissed, and what has since been put on the record.

Women named the pain; they were disbelieved; and eventually the country did something almost no other had done, releasing a national action plan and, in 2018, a federal apology for how the system had failed them. Endometriosis, adenomyosis, and PCOS are now recognised conditions, though care and access are still uneven and much of the biology is still unknown.

This document follows the evidence and keeps one honest line: what is **established**, kept clearly apart from what is **still only reported**. It is not medical advice. It is here to help you name what is happening in your body, ask sharper questions, and find the doors that open.

**Abbreviation key**

| Short | Meaning |
|---|---|
| Endo | Endometriosis |
| Adeno | Adenomyosis |
| PCOS | Polycystic ovary syndrome |
| PoP | Persistent pelvic pain |
| GnRH | Gonadotropin-releasing hormone (a class of hormonal treatment) |
| IUD | Intrauterine device (the hormonal "Mirena" is one) |
| TVUS | Transvaginal ultrasound (specialised, not the standard scan) |
| MRI | Magnetic resonance imaging |
| MBS | Medicare Benefits Schedule |
| PBS | Pharmaceutical Benefits Scheme |
| RANZCOG | Royal Australian and New Zealand College of Obstetricians and Gynaecologists |
| AIHW | Australian Institute of Health and Welfare |
| ALSWH | Australian Longitudinal Study on Women's Health |

---

## 2. What the conditions actually are

They are three different conditions that often overlap and are often confused. Getting the names right is the first step to being taken seriously.

**Endometriosis** is when tissue similar to the lining of the uterus grows *outside* the uterus, on the ovaries, the pelvic wall, the bowel, the bladder, and occasionally further afield. Each cycle it inflames and bleeds with nowhere to go, causing scarring, adhesions (organs sticking together), and pain. It is not a heavy period. It is a whole-body inflammatory disease.

**Adenomyosis** is when similar tissue grows *into* the muscular wall of the uterus itself. It causes heavy, painful periods and an enlarged, tender, "boggy" uterus. It was invisible for generations because it could historically only be confirmed by examining a uterus after hysterectomy.

**PCOS** is a hormonal and metabolic condition, and its name is misleading: it is not really about "cysts," and you do not need cysts to have it. It involves irregular or absent ovulation, higher levels of androgens (which can cause acne, excess hair, or scalp hair loss), and very often insulin resistance. It is a leading cause of infertility and a lifelong metabolic condition, not only a reproductive one.

| Symptom | What people actually describe |
|---|---|
| Pelvic pain | "Pain that doubles me over, not just at my period but all month." |
| Flooding / heavy bleeding | "Through a pad and tampon in an hour, clots, scared to leave the house." |
| Exhaustion | "Wiped out for days around my cycle, like a battery pulled out." |
| Pain with sex or bowel movements | Deep pain, often dismissed or never asked about |
| Bloating ("endo belly") | "Flat in the morning, six months pregnant by night." |
| Irregular or absent periods (PCOS) | Cycles months apart, or none, and no answers |
| Acne, excess hair, hair loss (PCOS) | Androgen effects, often treated as only cosmetic |
| Infertility | Often the moment the condition is finally taken seriously |

---

## 3. Scale and impact in Australia

**Endometriosis.** The National Action Plan uses the figure of **at least 1 in 9** Australian women and those assigned female at birth. Long-term Australian data (the ALSWH, drawn on by the AIHW) suggests that by their late 40s closer to **1 in 7** are affected. Either way it is well over **800,000 Australians**, more than diabetes in the same group, and it is still under-recognised.

**PCOS** affects an estimated **8 to 13 percent** of reproductive-age women, and international guideline work suggests a large majority are undiagnosed or wait years for answers.

**Adenomyosis** has no reliable prevalence figure precisely because it is so under-diagnosed. Estimates among those with significant symptoms run as high as 1 in 5.

**Diagnostic delay.** For endometriosis the average delay in Australia is commonly cited at around **6.5 to 7 years** from first symptoms to diagnosis. That is not a rounding error. It is years of pain treated as normal.

**Economic impact.** Endometriosis alone is estimated to cost the Australian economy **several billion dollars a year** in healthcare and lost productivity, most of it carried invisibly by individuals reducing hours, changing jobs, or leaving work.

**Serious outcomes and mortality (the honest version).** These conditions are rarely written on a death certificate, so "deaths" is the wrong lens, and the absence of that data is itself part of the dismissal. What is real:

- **Endometriosis** carries a modestly raised risk of certain **ovarian cancers** (specific subtypes), and severe disease involving the bowel or ureters can threaten organs and require major surgery.
- **PCOS** raises the long-term risk of **type 2 diabetes, cardiovascular disease, and endometrial (uterine) cancer** (the last from long stretches without ovulation, which leaves the uterine lining unprotected). These are the outcomes that shorten lives, quietly, decades later.
- **Mental health** is the heaviest hidden toll. Chronic pain plus years of not being believed drives depression, anxiety, and raised suicide risk. If you are in that place, the crisis lines at the top of this page are for you, right now.

---

## 4. Diagnosis pathways

**Endometriosis.** For decades the only way to confirm it was **laparoscopy** (keyhole surgery). That is changing. **Specialised transvaginal ultrasound and MRI** can now detect many cases, and current guidance (RANZCOG and international 2023 guidelines) says treatment can start on the basis of symptoms and imaging, without waiting for surgery. Two cautions worth knowing: a **standard** pelvic ultrasound often looks "normal" even with significant endometriosis, and surgery is still important for many people, both to diagnose deeper disease and to treat it.

**Adenomyosis.** Increasingly diagnosed on **MRI or specialised ultrasound**, rather than only after hysterectomy.

**PCOS.** Diagnosed using the **Rotterdam criteria**: two of three of (1) irregular or absent ovulation, (2) signs of high androgens (clinical or on a blood test), (3) polycystic ovaries on ultrasound, after excluding other causes. The 2023 international guideline (below) refined this and said ultrasound is not needed if the other two are present.

**The barriers, named plainly:**

| Barrier | What it looks like |
|---|---|
| "It's just bad periods" | Severe pain normalised from adolescence |
| Standard ultrasound "normal" | The usual scan misses most endometriosis |
| GP knowledge gaps | Short consults, no referral, no imaging |
| Cost | Specialist gap fees, MRI, and excision surgery are expensive |
| "Just lose weight" (PCOS) | Weight-focused dismissal that skips diagnosis and care |
| "Just have a baby" | Pregnancy wrongly offered as a cure |
| Gendered and cultural dismissal | Women's pain under-treated; taboo keeps people silent |

---

## 5. Treatment and management

There is **no cure** for endometriosis, and management is long-term. Anyone promising a cure is selling something.

**Endometriosis and adenomyosis:**
- **Pain management**, taken seriously, including referral to a persistent-pain service where needed.
- **Hormonal treatments** to quiet the cycle: the combined pill (often taken continuously), progestogens, the hormonal **Mirena IUD**, and GnRH medications for some.
- **Excision surgery** by a skilled specialist to remove endometriosis (not just burn the surface). Access and cost are real barriers, and quality varies.
- **Pelvic physiotherapy** and multidisciplinary care for the muscle and nerve pain that builds up over years.
- **Hysterectomy** can resolve adenomyosis, but does not guarantee an end to endometriosis, which lives outside the uterus.

**PCOS:**
- Care for the **whole condition**, not just fertility: managing insulin resistance, screening for diabetes and heart risk, and mental health support.
- **Metformin**, the pill for cycle regulation and endometrial protection, and anti-androgen treatments where appropriate.
- **Ovulation induction** (for example letrozole) when trying to conceive.
- The international guideline stresses care that avoids weight-stigma and does not reduce PCOS to a lecture about dieting.

**The gaps:** too few skilled excision surgeons, long public waitlists, high out-of-pocket costs, and patchy menstrual-health education so people do not know their pain is abnormal in the first place.

---

## 6. Government supports

- **Medicare and GP care.** A **GP Chronic Condition Management Plan** (MBS items 965/967, which replaced the old GP Management Plan on 1 July 2025) can subsidise allied health (pelvic physio, dietitian, psychology). Also from **1 July 2025, new MBS items 125 and 126** fund **longer gynaecology consultations for complex conditions** including endometriosis, and gynaecology rebates were increased, aimed squarely at the short-consult problem.
- **Endometriosis and Pelvic Pain Clinics.** Federally funded and GP-led, **33 clinics** now operate across Australia, at least one in every Primary Health Network region. Ask your GP for a referral to the nearest one.
- **PBS.** Several hormonal treatments used for these conditions are subsidised.
- **Fertility support.** Medicare covers part of the cost of IVF and related treatment, with significant out-of-pocket gaps and state-by-state variation.
- **Workplace rights.** There is **no dedicated menstrual or pelvic-pain leave** in the national minimum standards, but the **Fair Work Act 2009** gives you personal/carer's leave and the right to request flexible working arrangements, and the **Sex Discrimination Act 1984 (Cth)** protects against sex-based discrimination. Some employers now offer **reproductive health leave** (the Queensland public service introduced it in 2024 to 2025), and the idea is spreading.
- **DSP and NDIS.** Rarely relevant, but severe, disabling chronic pain can, with strong evidence, support a claim. See `dispute-processes`.

| Support | Governing law / program | Reality check |
|---|---|---|
| GP care plan (965/967); longer gynae items (125/126) | Medicare (from 1 July 2025) | Ask for them; they fund real, longer consults |
| Pelvic Pain Clinics | Federal program; 33 clinics nationwide | Free multidisciplinary care; get a referral |
| Subsidised medicines | PBS | Covers many hormonal treatments |
| Flexible work / no discrimination | Fair Work Act 2009; Sex Discrimination Act 1984 | Rights, not favours; get adjustments in writing |
| Reproductive health leave | Emerging (some employers, QLD public service) | Not universal yet; ask what your workplace offers |

---

## 7. Red flags and known gaps

| Situation | Why it matters | What to do |
|---|---|---|
| Pain dismissed as "normal" for years | Drives the 6.5 to 7 year delay | Keep a pain-and-cycle diary; ask directly about endo and adeno |
| Standard ultrasound came back "normal" | The usual scan misses most endometriosis | Ask for specialised (endo-protocol) TVUS or MRI, or specialist referral |
| Flooding, clots, soaking through hourly | Can cause anaemia and is not "just heavy" | See a GP; ask about adenomyosis and treatment options |
| "Just lose weight" is the only PCOS advice | Skips diagnosis and long-term risk screening | Ask for diabetes and heart-risk screening and full assessment |
| Told pregnancy will cure it | It will not; it can delay needed care | Seek proper diagnosis and treatment regardless |
| Surgery that only "burned the surface" | Recurrence is more likely | Ask about excision by a specialist endometriosis surgeon |
| Dark thoughts from unrelenting pain | Suicide risk rises with chronic pain and dismissal | Call Lifeline 13 11 14; you deserve to be believed |

---

## 8. Practical actions checklist

**This week**
- [ ] Start a **pain, bleeding and cycle diary**. Note pain levels across the whole month, not just your period.
- [ ] Book a **long GP consult** and say plainly: *"I think this could be endometriosis, adenomyosis or PCOS. Can we investigate properly?"*
- [ ] Write down how symptoms affect **work, sleep, sex, and daily life**.

**This month**
- [ ] Ask for the right **imaging** (endo-protocol ultrasound or MRI) or a **specialist referral**, not just a standard scan.
- [ ] Ask for a referral to an **Endometriosis and Pelvic Pain Clinic**.
- [ ] For PCOS, ask for **diabetes and heart-risk screening**, not only cycle advice.
- [ ] If fertility matters to you, ask about **timelines and options** early.
- [ ] Keep **copies of every scan, referral, and letter**.

---

## 9. Where the science and the system stand

**A national reckoning.** In 2018 Australia released the **National Action Plan for Endometriosis**, the first of its kind, and the **federal Health Minister (Greg Hunt) delivered a national apology** for the way the medical system had failed women with the disease. Funding for research (through the Medical Research Future Fund) and for the pelvic pain clinics followed. This is a rare, documented case of a health system admitting a failure and beginning to fix it.

**The shift away from surgery-only diagnosis.** Guidelines now accept imaging-and-symptom diagnosis, which should shorten the wait, though standard scans still miss disease and access to skilled imaging is uneven.

**Australia leading on PCOS.** The **2023 International Evidence-Based Guideline for PCOS** was led by **Monash University** in Melbourne. It is now the global standard, and it pushed hard against weight-stigma and for treating PCOS as a whole-body condition.

**The open uncertainties.** What causes endometriosis, why it varies so much, and why there is no cure are all still genuinely unknown. Research funding remains small next to the scale of the disease. Adenomyosis is still under-studied. Saying "we do not yet know" is more honest than any tidy single-cause story.

---

## 10. Word on the street: what people report

This section is deliberately kept **separate from the confirmed facts above.** These are patterns widely reported in Australian patient groups and advocacy, lived experience rather than settled science. They are here because dismissing lived experience is the exact failure this document is trying not to repeat.

- **"It's just bad periods."** The most common story: pain normalised from the teenage years, sometimes by doctors, sometimes by family, until fertility or collapse forced the issue.
- **"Have a baby, it'll fix it."** Reported constantly, and wrong. Pregnancy is not a treatment, and being told so wastes years.
- **The emergency-department dismissal.** People describe arriving in severe pain and being sent home without investigation.
- **"Just lose weight."** For PCOS, many report this being the beginning and end of the medical conversation, with no screening and no diagnosis.
- **The relief of being believed.** The other recurring theme is the turning point: finding one GP, one clinic, or one specialist who took it seriously, and how much changed after that.

Recording these is not the same as certifying them. It is keeping the line between reported and proven visible, and refusing to hide either side of it.

---

## 11. See also, and last verified

**See also in this folder**
- `reproductive-hormonal` (broader women's gynaecological health)
- `menopause` (the next hormonal transition, and the same dismissal patterns)
- `chronic-pain-fibro` (persistent pain and central sensitisation)
- `giving-birth`, `medicare`, `pbs` (fertility, cover, and subsidised medicines)
- `mental-health` (crisis lines and the GP mental health pathway)
- `dispute-processes` (appealing a support knock-back)

**Primary sources to check for the current position**
- National Action Plan for Endometriosis (2018) and the Department of Health, [health.gov.au](https://www.health.gov.au)
- AIHW and the Australian Longitudinal Study on Women's Health (prevalence), [aihw.gov.au](https://www.aihw.gov.au)
- RANZCOG clinical guidance, [ranzcog.edu.au](https://ranzcog.edu.au)
- 2023 International Evidence-Based Guideline for PCOS (Monash University), [monash.edu](https://www.monash.edu)
- Endometriosis Australia and the Pelvic Pain Foundation of Australia (support), [endometriosisaustralia.org](https://endometriosisaustralia.org)
- Services Australia (Medicare, PBS, fertility support), [servicesaustralia.gov.au](https://www.servicesaustralia.gov.au)

**Where the record stands.** Endometriosis, adenomyosis, and PCOS are common, serious conditions that women named, and were dismissed about, for years, and the data on their true cost is still thin. Some of what women said is now recognised in a national plan, an apology, and dedicated clinics; other parts, including the biology and the long-term harms, are still being worked out. The work is to keep believing pain the first time it is spoken, and to make the care that exists easy to reach.

**Last verified:** July 2026
"""

# ======================================================================
# DOC 3: Menopause
# ======================================================================
MENO = r"""# Menopause in Australia: Practical Navigation, HRT, Workplace Rights, and Support in 2026

## 1. What people reported, and what came of it

For decades, women said the years around menopause were doing something real to their bodies and minds, the flushes, the sleepless nights, the brain fog that made them fear dementia, the rage nobody warned them about, and they were told it was just their age, or handed antidepressants, or pushed quietly out of their jobs. Some doctors listened. Most did not. This document records what they reported, how it was dismissed, and what has since been put on the record.

The pattern here includes a scientific wrong turn that women paid for. A misread study in 2002 frightened a generation off hormone therapy that, for most women near menopause, is safe and effective. It took twenty years to correct, and only recently did a Senate inquiry, new PBS medicines, and a Medicare menopause assessment start to catch the system up.

This document follows the evidence and keeps one honest line: what is **established**, kept clearly apart from what is **still only reported**. It is not medical advice. It is here to help you name what is happening, weigh your options, and find care that actually helps.

**Abbreviation key**

| Short | Meaning |
|---|---|
| MHT | Menopausal hormone therapy (the current term for "HRT") |
| HRT | Hormone replacement therapy (the older name for MHT) |
| Peri | Perimenopause (the transition before menopause) |
| POI | Premature ovarian insufficiency (menopause before 40) |
| WHI | Women's Health Initiative (the large 2002 US study) |
| VMS | Vasomotor symptoms (hot flushes and night sweats) |
| CVD | Cardiovascular disease (heart disease and stroke) |
| GSM | Genitourinary syndrome of menopause (vaginal and bladder symptoms) |
| FSH | Follicle-stimulating hormone (a blood test, unreliable in peri) |
| GPMP | GP Management Plan (chronic disease care under Medicare) |
| DSP | Disability Support Pension |
| PBS | Pharmaceutical Benefits Scheme |
| MBS | Medicare Benefits Schedule |
| NES | National Employment Standards |
| AIHW | Australian Institute of Health and Welfare |
| ALSWH | Australian Longitudinal Study on Women's Health |
| RANZCOG | Royal Australian and New Zealand College of Obstetricians and Gynaecologists |

---

## 2. What it actually is

Menopause is not a single day, and it is not a disease. It is a transition, and the language matters.

- **Perimenopause** is the transition itself, when hormone levels swing and cycles become irregular. It often starts in the **40s** and can last anywhere from about **4 to 10 years**. Most symptoms happen here, while periods are still coming, which is exactly why they get missed.
- **Menopause** is the point **12 months after your last period**. In Australia the average age is around **51**.
- **Postmenopause** is everything after.
- **Premature ovarian insufficiency (POI)** is menopause **before 40**, and "early menopause" is between 40 and 45. These need treatment, usually to at least the average age of menopause, to protect the heart and bones.
- **Surgical or medical menopause** happens abruptly after the ovaries are removed or damaged (for example by cancer treatment), and the symptoms can be sudden and severe.

| Symptom | What people actually describe |
|---|---|
| Hot flushes / night sweats (VMS) | "Soaking the sheets, changing my top three times a night." |
| Sleep loss | "Awake at 3am every night, then wrecked all day." |
| Brain fog | "I lost a word mid-meeting and thought I had dementia." |
| Mood, anxiety, rage | "A flatness and a fury nobody warned me about." |
| Joint and muscle aches | "Everything hurts and I don't know why." |
| Vaginal dryness / bladder (GSM) | Pain with sex, recurrent urine infections, rarely asked about |
| Palpitations, headaches | Often mistaken for something else entirely |
| Loss of confidence | The quiet symptom that ends careers |

Around **8 in 10** women get symptoms, and for roughly **1 in 5** they are severe enough to disrupt daily life and work.

---

## 3. Scale and impact in Australia

**Everyone, eventually.** Every woman who lives long enough reaches menopause, and at any time an estimated **4 to 5 million Australian women** are in the peri or postmenopausal years. The **45 to 55** age band is one of the fastest-growing parts of the workforce.

**Workforce impact.** Symptoms such as brain fog, exhaustion, broken sleep, and anxiety hit exactly when many women are at the senior point of their careers. The result, documented in the Senate inquiry, is reduced hours, missed promotions, and women leaving work altogether. That lost income compounds into the **superannuation gap**, so menopause quietly widens the retirement-savings gap between women and men.

**Serious outcomes and mortality (the honest version).** Menopause is not a cause of death, so "deaths" is the wrong lens, but the loss of estrogen matters for the long game:

- **Cardiovascular disease** is the **leading cause of death in Australian women**, and heart risk rises after menopause as estrogen's protective effect falls away.
- **Osteoporosis** accelerates after menopause, and the fractures it causes carry real mortality in older women (a hip fracture is a genuinely dangerous event later in life).
- **Early menopause and POI**, left untreated, raise the long-term risk of heart disease, osteoporosis, and possibly dementia. This is why treatment to the average age of menopause is standard care, not optional.
- **Mental health.** Perimenopause is a recognised window of raised risk for depression, and severe symptoms, especially when they are dismissed, can bring people to crisis. Suicide risk in the midlife years is higher than many people realise, and being disbelieved makes it worse. If you are in that place, the crisis lines at the top of this page are for you, right now.

Under-treatment, in other words, has a real if hidden long-term toll, on top of the daily suffering.

---

## 4. Diagnosis pathways

For a woman in the typical age range, menopause is **diagnosed on symptoms and cycle changes**, not on a blood test. An **FSH blood test is unreliable in perimenopause** because hormones swing day to day, and a "normal" result does not rule anything out. Blood tests do matter for **POI and early menopause** (usually repeated FSH tests) and to check for other causes such as thyroid problems.

**The barriers, named plainly:**

| Barrier | What it looks like |
|---|---|
| "It's just your age" | Symptoms waved away with no plan |
| Misdiagnosis as anxiety or depression | Antidepressants offered instead of assessing MHT |
| The FSH trap | A "normal" blood test used to deny perimenopause |
| Short consults | No time to work through options in a standard appointment |
| MHT fear left over from 2002 | Doctor or patient still frightened by the old WHI headlines |
| Cost and product shortages | Gap fees, and MHT supply problems in recent years |

---

## 5. Treatment and management (including MHT)

**The science that was misread, then corrected.** In 2002 the large US **Women's Health Initiative (WHI)** trial reported raised risks with hormone therapy. The headlines were **over-interpreted**, HRT use collapsed around the world, and a generation of women were left to suffer or were refused treatment. Later reanalysis told a more careful story: for **most healthy women under 60, or within about 10 years of menopause**, the benefits of MHT (symptom relief and bone protection, and probably heart benefit) **outweigh the risks**, and the risks are smaller and more age-dependent than the 2002 coverage suggested. In plain terms: any added **breast-cancer** risk is small and mainly linked to longer-term use of **combined** (oestrogen plus progestogen) therapy; **tablets carry more clot risk than patches or gels**; and MHT meaningfully **protects bone**. Your own personal and family history decides the balance. This is the menopause version of a pattern this library keeps finding: the evidence was wrong or misread, patients paid for it, and it took years to correct.

**Menopausal hormone therapy (MHT), in plain terms:**
- **Estrogen** as a patch, gel, spray, or tablet. Patches and gels through the skin carry a lower clot risk than tablets for many women.
- **Progestogen** is needed as well if you still have a uterus, to protect the uterine lining. **Micronised progesterone** is a body-identical option.
- **Vaginal estrogen** for dryness and bladder symptoms (GSM) is low-dose, low-risk, and can be used by many women who cannot take whole-body MHT.
- **Tibolone** and, for some women, **testosterone** for low libido (used off-label, as there is no TGA-registered testosterone product at female doses).
- **A caution:** compounded "bioidentical" hormones are **not recommended** by the major bodies, because they are not regulated or quality-controlled the way registered MHT is.

**Non-hormonal options** exist and matter for women who cannot or choose not to use MHT: certain antidepressants (SSRIs/SNRIs) for hot flushes, cognitive behavioural therapy, newer targeted medications, and practical management of sleep, exercise, and alcohol.

**MHT is individualised.** Personal and family history (for example certain cancers or clotting) shapes what is safe. The point is a real conversation, not a flat "no."

**What is overhyped.** Be wary of expensive supplements, compounded "bioidentical" hormone pellets, "detoxes," and clinics that promise to "balance your hormones" for a fee. Most over-the-counter menopause supplements have weak or no evidence behind them. Save your money and energy for the treatments that are actually shown to work. One common mix-up worth clearing up: there is no "hormone banking" that prevents menopause, and egg freezing is about fertility, not menopause symptoms.

---

## 6. Government supports

- **PBS.** From **1 March 2025**, three menopausal hormone therapies were listed on the PBS: estradiol (sold as **Estrogel**), progesterone (**Prometrium**), and combined **Estrogel Pro**. These were the **first new MHT listings in over twenty years**, cutting the cost for around 150,000 women. Ask your GP or pharmacist what is now subsidised.
- **Medicare.** From **1 July 2025** there is a dedicated **menopause and perimenopause health assessment** (MBS items **695 and 19000**): a consult of at least 20 minutes, available once a year, covering premature ovarian insufficiency, early menopause, perimenopause, and menopause. It came with GP education and work toward national clinical guidelines.
- **A GP care plan for ongoing symptoms.** On **1 July 2025** the old GP Management Plan (item 721) and Team Care Arrangement (723) were replaced by a single **GP Chronic Condition Management Plan** (MBS item **965** to prepare, **967** to review). It can subsidise allied health, for example a psychologist, dietitian, or an exercise physiologist who understands menopause. Ask your GP to set one up.
- **The Senate inquiry.** In 2024 the **Senate Community Affairs References Committee** reported on **"Issues related to menopause and perimenopause,"** recommending action on Medicare, MHT access, workplace support, and public education. Several of the 2025 measures flow from it.
- **Workplace rights.** There is **no menopause-specific leave** in the National Employment Standards, but the **Fair Work Act 2009** provides personal/carer's leave and the right to request flexible working arrangements, and the **Sex Discrimination Act 1984 (Cth)** and age-discrimination law protect against being pushed out. Some Australian employers now have **menopause workplace policies or leave**, and the Senate inquiry pushed for national workplace guidance.
- **DSP and Centrelink.** Menopause on its own rarely qualifies for the **Disability Support Pension**, but where symptoms are genuinely disabling, treatment-resistant, and well-documented, income support can be worth exploring, and **JobSeeker with medical certificates** can bridge a hard patch. See `dispute-processes`.
- **Public versus private care.** Most menopause care happens in general practice. Specialist menopause clinics and endocrinologists exist, but public services can carry long waitlists and private care carries gap fees. A **menopause-literate GP** is usually the most reachable door, and worth changing practices to find.
- **Superannuation.** Because menopause can drive women out of work early, it feeds the retirement-savings gap. If you reduce hours or leave, get advice on protecting your super. See `superannuation`.

| Support | Governing law / program | Reality check |
|---|---|---|
| Subsidised MHT | PBS (from 1 March 2025) | Estrogel, Prometrium, Estrogel Pro; ask what is covered |
| Menopause health assessment | Medicare items 695 / 19000 (from 1 July 2025) | A funded 20-minute consult, once a year; ask your GP |
| GP Chronic Condition Management Plan | Medicare items 965 / 967 | Subsidised allied health; replaced the old 721/723 |
| Flexible work / no discrimination | Fair Work Act 2009; Sex Discrimination Act 1984 | Rights, not favours; get adjustments in writing |
| Workplace menopause policy | Emerging (some employers) | Not universal; ask what your workplace offers |
| Income support (severe cases) | Social Security Act 1991 (DSP, JobSeeker) | Rarely for menopause alone; needs strong documentation |
| Protecting retirement savings | Superannuation system | Get advice before cutting hours or leaving |

---

## 7. Red flags and known gaps

| Situation | Why it matters | What to do |
|---|---|---|
| "It's just your age," no plan offered | Leaves treatable symptoms untreated | Ask directly about MHT and a menopause health assessment |
| Offered antidepressants without discussing MHT | Common misstep for menopausal mood and flushes | Ask whether MHT is appropriate for you first |
| A "normal" FSH used to deny perimenopause | FSH is unreliable in peri | Diagnosis is clinical; ask for a symptom-based assessment |
| Menopause before 40 (POI) not treated | Raises heart, bone, and dementia risk | This needs specialist care and usually MHT to about age 51 |
| New bleeding after menopause | Can signal something serious | See a GP promptly; postmenopausal bleeding is always investigated |
| Pushed out or managed out at work | May be unlawful discrimination | Document it; see Fair Work and the Sex Discrimination Act; get advice |
| Compounded "bioidentical" hormones sold as safer | Unregulated and not recommended | Use TGA-registered MHT and a proper prescriber |
| Severe symptoms, dark thoughts, unable to cope | Perimenopause raises depression and suicide risk | Call Lifeline 13 11 14 now; ask for urgent help; you deserve care |

---

## 8. Practical actions checklist

**This week**
- [ ] Start a **symptom diary** (flushes, sleep, mood, brain fog, cycle changes). Patterns make appointments count.
- [ ] Book a **long GP consult** or ask specifically for a **menopause health assessment**.
- [ ] Note how symptoms affect **work, sleep, relationships, and confidence**.

**This month**
- [ ] Have the **MHT conversation** on the current evidence, not the 2002 headlines. Ask about patches and gels, and vaginal estrogen if you have GSM.
- [ ] Ask your pharmacist what MHT is now **on the PBS**.
- [ ] If you are under 45 with menopausal symptoms, ask about **POI or early menopause** and specialist referral.
- [ ] If work is affected, learn your **flexible-work and anti-discrimination rights** and get any adjustment in writing.
- [ ] If you reduce hours, get advice on protecting your **superannuation**.

---

## 9. Where the science and the system stand

**The WHI reappraisal.** The correction of the 2002 story is now mainstream: for most women near menopause, MHT is a reasonable and often very effective option, and the blanket fear it caused did real harm. Fear left over in some clinics is itself now a barrier.

**The Senate inquiry (2024).** The Senate Community Affairs References Committee's report on menopause and perimenopause put the issue on the national agenda and drove policy. It is a solid primary source for the current direction.

**The 2025 measures.** New PBS listings for MHT, a Medicare menopause health assessment, GP education, and work on national guidelines all landed in the 2025 period. Recognition on paper has genuinely improved.

**The open questions.** Access still depends on finding a menopause-literate GP, testosterone for women remains off-label without a registered product, national workplace protection is still patchy, and MHT supply has been unreliable. And POI and surgical menopause remain under-supported. Progress is real and incomplete at the same time.

---

## 10. Word on the street: what people report

This section is deliberately kept **separate from the confirmed facts above.** These are patterns widely reported by Australian women in support groups and in submissions to the Senate inquiry, lived experience rather than settled science. They are here because dismissing women's experience is the exact failure this document is trying not to repeat.

- **"I thought I was losing my mind."** The most common story is brain fog and anxiety arriving with no warning, and women fearing early dementia before anyone mentions menopause.
- **"Just your age."** Being waved away, or handed antidepressants, without menopause ever being named.
- **The rage and grief nobody mentions.** Many describe mood changes far beyond "moody," and the shock of not being warned.
- **The turning point.** The other recurring theme is relief: finding a menopause-literate GP or clinic, starting the right treatment, and feeling like themselves again, and the anger that it was so hard to find.
- **Work shame.** Women describe hiding symptoms at work, dropping hours, or leaving, rather than disclose something still treated as embarrassing.

Recording these is not the same as certifying them. It is keeping the line between reported and proven visible, and refusing to hide either side of it.

---

## 11. See also, and last verified

**See also in this folder**
- `reproductive-hormonal` (broader women's hormonal health)
- `endometriosis-pcos` (earlier hormonal conditions, same dismissal patterns)
- `chronic-pain-fibro` (overlapping pain and fatigue)
- `mental-health` (crisis lines and the GP mental health pathway)
- `superannuation` (protecting retirement savings if work is affected)
- `medicare`, `pbs` (assessments and subsidised medicines)
- `dispute-processes` (appealing an income-support knock-back)

**Primary sources to check for the current position**
- Senate Community Affairs References Committee, *"Issues related to menopause and perimenopause"* (2024), [aph.gov.au](https://www.aph.gov.au)
- Australasian Menopause Society (clinical information), [menopause.org.au](https://www.menopause.org.au)
- Jean Hailes for Women's Health (plain-language guidance), [jeanhailes.org.au](https://www.jeanhailes.org.au)
- Department of Health and Services Australia (PBS, Medicare, 2025 measures), [health.gov.au](https://www.health.gov.au) / [servicesaustralia.gov.au](https://www.servicesaustralia.gov.au)
- AIHW (women's health data), [aihw.gov.au](https://www.aihw.gov.au)

**Where the record stands.** Menopause is a universal transition that medicine under-served for decades, denying effective treatment on the strength of one misread study and pushing women out of work in silence, with real long-term costs to hearts, bones, and retirement savings. A Senate inquiry, new PBS and Medicare support, and a corrected understanding of hormone therapy have shifted the ground since 2023. The work is to close the distance between that progress and the woman still being told it is just her age.

**Last verified:** July 2026
"""

for slug, body in [('endometriosis-pcos', ENDO), ('menopause', MENO)]:
    path = os.path.join(CONTENT, slug + '.js')
    io.open(path, 'w', encoding='utf-8', newline='').write(to_js(slug, body))
    print('wrote content/%s.js (%d words)' % (slug, len(body.split())))
