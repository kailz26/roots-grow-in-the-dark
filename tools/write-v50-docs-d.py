"""Batch D: Medical education critique, acupuncture + functional medicine, jobs AI can't do."""
import json
from pathlib import Path

WEBSITE = Path(__file__).resolve().parent.parent
CONTENT = WEBSITE / 'content'

DOCS = {}

# ============================================================================
# MEDICAL EDUCATION - HOW DOCTORS ARE TAUGHT
# ============================================================================
DOCS['medical-education-critique'] = r'''# How Doctors Are Trained in Australia - The Curriculum, Its Strengths, Its Blind Spots

The Australian medical training pipeline, what doctors actually learn (and do not learn), how pharmaceutical industry influence shows up, and where the "treat symptoms, not causes" critique lands honestly. Sibling to the [ahpra-full](doc.html?d=ahpra-full), [medical-specialist-navigator](doc.html?d=medical-specialist-navigator), [tga-pharma](doc.html?d=tga-pharma), [pbs-safety-net](doc.html?d=pbs-safety-net), [chronic-diseases](doc.html?d=chronic-diseases), and [body-literacy](doc.html?d=body-literacy) documents.

Doctors are extraordinarily well-trained in acute care and life-saving medicine. Australian doctors are among the best in the world at handling a heart attack, a car accident, a stroke, an infection, an emergency birth complication. They are less well-trained in chronic disease prevention, nutrition, environmental health, mental health beyond basic prescribing, and the psychosocial factors that shape long-term outcomes. This document lays out what the curriculum actually covers and what it does not, without either dismissing modern medicine or pretending the training is complete.

<div class="tldr-card">
  <div class="tldr-label">TL;DR - MEDICAL EDUCATION</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">What Australian doctors learn a lot about</div>
      <ul>
        <li>Acute care - saving lives in emergencies</li>
        <li>Pharmacological treatment of diagnosed conditions</li>
        <li>Surgical technique</li>
        <li>Diagnostic reasoning within existing categories</li>
        <li>Medical research methodology</li>
        <li>Evidence-based medicine framework</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">What they learn less about</div>
      <ul>
        <li>Nutrition (often less than 20 hours in a 6-year degree)</li>
        <li>Environmental medicine and toxicology</li>
        <li>Chronic disease prevention through lifestyle</li>
        <li>The endocrine effects of common environmental chemicals</li>
        <li>Herbal medicine, acupuncture, other traditional practices</li>
        <li>The economic incentives shaping their own profession</li>
      </ul>
    </div>
  </div>
</div>

## Section 1 - The training pipeline

Becoming a doctor in Australia takes 10-15 years from starting high school:

**Undergraduate medical degree** - 5-6 years for direct-entry programs (from high school), 4 years for graduate-entry programs (after an undergraduate degree in something else)
- Years 1-2: anatomy, physiology, biochemistry, microbiology, pharmacology, pathology
- Years 3-4: clinical placements across major specialties (medicine, surgery, obstetrics, paediatrics, psychiatry, general practice)
- Years 5-6: further clinical placements, integrated learning

**Internship** - one year of supervised practice in a hospital, rotating through major departments

**Residency** - typically 1-2 years further supervised practice

**Specialty training** - vocational training with a Royal College:
- GP: 3-4 years with RACGP or ACRRM
- Surgery: 5-7 years with RACS
- Physician: 6+ years with RACP (internal medicine specialists)
- Psychiatry: 5 years with RANZCP
- Other specialties: 5-7 years typically

Total: from starting Year 12 to becoming a specialist, 10-15 years, sometimes longer.

## Section 2 - What the curriculum covers

### 2.1 The strong areas

Australian medical training is genuinely world-class in:

- **Acute medicine.** Emergency response, resuscitation, diagnosis of life-threatening conditions.
- **Anatomy and physiology.** Deep understanding of how the human body normally functions.
- **Pathology.** How disease processes work at cellular and organ level.
- **Pharmacology.** Mechanism of action of drugs, dosing, interactions, contraindications.
- **Diagnostic reasoning.** Systematic differential diagnosis from symptoms and tests.
- **Evidence-based medicine.** How to read and evaluate research.

Where a doctor's training shines is when a patient walks in with a defined disease process that fits recognised categories: acute infection, cardiovascular disease, cancer, trauma, endocrine dysfunction, autoimmune disease, mental illness meeting DSM criteria.

### 2.2 The thinner areas

- **Nutrition.** Australian medical schools typically include 15-25 hours of nutrition in a 6-year degree. This has been documented in Australian and international surveys. For comparison, dietitians study nutrition for 4-year degrees.
- **Physical activity as medicine.** Some coverage, mostly in general practice context.
- **Mental health beyond diagnosis and prescribing.** Cognitive-behavioural principles are taught; deeper psychotherapy training is limited to psychiatry.
- **Environmental medicine.** Coverage of endocrine disruptors, air quality, indoor toxicants, occupational exposures varies enormously between medical schools.
- **Traditional and complementary medicine.** Rarely covered in depth. Some acknowledgement that it exists, limited engagement with the evidence base or clinical utility.
- **The economics of healthcare.** How pharmaceutical companies market to doctors, how the PBS listing process works, how private health insurance affects care.
- **Communication and self-awareness.** More attention than in previous decades; still not central.

### 2.3 The 15-minute consult

The Australian Medicare Benefits Schedule structures GP consultations around time bands:
- Standard consult (item 23): 5-19 minutes
- Long consult (item 36): 20-39 minutes
- Prolonged (item 44): 40+ minutes

A GP earns roughly the same per minute at the short end. The economic incentive is toward short consultations. Chronic conditions with lifestyle factors, complex psychosocial situations, and root-cause investigations do not fit into 15 minutes. This is not a training deficiency; it is a system-level pressure that shapes what doctors can offer within the current structure.

## Section 3 - The "bandaid vs root cause" critique

The core of Kayla's framing is: doctors prescribe medications that manage symptoms without addressing underlying causes. Is this true?

Partially true. With qualifications.

### 3.1 Where it is accurate

- **Type 2 diabetes** is largely a lifestyle-driven condition. Metformin manages blood sugar; addressing weight, exercise, and diet can reverse the underlying disease. Standard GP practice tends toward the medication.
- **Hypertension** often responds to sodium reduction, weight loss, and stress management. Standard care leads with medication.
- **Chronic pain** has many contributors (physical, psychological, social). Standard care often leads with pain medication.
- **Reflux, IBS, and gut issues** are often addressed with proton pump inhibitors or symptom management without systematic dietary investigation.
- **Depression and anxiety** are often treated with SSRIs without adequate access to psychological therapy (Medicare rebated psychology sessions are limited).
- **Menstrual and hormonal issues** are often addressed with hormonal contraception without investigation of underlying endocrine or lifestyle factors.

### 3.2 Where it needs qualification

- **Some conditions are not caused by lifestyle** and require medication permanently (Type 1 diabetes, most cancers, most autoimmune conditions, most psychiatric conditions).
- **Doctors are constrained by time**, not just training. Even the doctor who wants to investigate root causes may not have the appointment time.
- **Patients often want a prescription** and a fast solution, not a lifestyle overhaul. Doctors respond to what patients ask for.
- **Some "root cause" claims are wrong.** Not every chronic condition has a lifestyle root cause. Some claims that a specific supplement or diet cures a condition are not evidence-based.

The honest reality: modern Australian medicine is very good at treating disease that has already occurred. It is less oriented toward preventing disease from occurring. That orientation reflects training, economic incentives, and patient expectations. Not conspiracy.

## Section 4 - Pharmaceutical industry influence

This is documented, not conspiracy theory.

### 4.1 What is known

Pharmaceutical companies:
- Spend on marketing to doctors (samples, lunches, sponsored conferences, sponsored education)
- Fund a substantial share of medical research
- Employ medical liaison staff to visit GPs and specialists
- Sponsor patient advocacy groups
- Lobby government on PBS listings and regulatory decisions

Australian regulation includes:
- Medicines Australia Code of Conduct (industry self-regulation)
- Disclosure requirements for company-doctor financial relationships
- TGA regulation of what claims companies can make

Multiple independent studies have documented that pharmaceutical marketing influences prescribing patterns. Doctors who accept industry gifts are more likely to prescribe those companies' products. This is a robust finding.

### 4.2 What that does not mean

It does not mean every doctor is captured by pharma. Many doctors specifically refuse industry contact. It does not mean prescribed medications are usually the wrong choice. It does not mean the industry is a "conspiracy."

It does mean influence exists and is documented. Reading commercial pharmaceutical claims with the same critical scepticism you would apply to any other advertisement is appropriate.

### 4.3 What patients can do

- Ask your doctor if they have received any industry payments related to a medication being prescribed
- Read the consumer medicines information (CMI) for anything you are prescribed
- Look up the medication independently (NPS MedicineWise, Australian Prescriber journal, Cochrane Reviews)
- Ask about non-pharmacological options and where the evidence supports them
- Ask whether the medication addresses cause or symptom
- Get a second opinion for important long-term prescribing decisions

## Section 5 - Where the critique goes wrong

Some criticisms of Australian medical training are accurate. Others are exaggerated, misinformed, or actively harmful.

### 5.1 The vaccine straw man

"Doctors are trained to push vaccines" implies doctors receive training that overstates vaccine benefits or ignores risks. This is not accurate. Vaccine training in Australian medical schools covers:
- Mechanism of action for each vaccine
- Efficacy data with confidence intervals
- Known adverse effects with frequencies
- Contraindications
- The vaccine injury compensation scheme (see [vaccine-injury-compensation](doc.html?d=vaccine-injury-compensation))
- Vaccine hesitancy communication frameworks

Doctors receive substantial education on vaccines because vaccines have prevented major public health disasters (smallpox, polio, measles, diphtheria, pertussis at scale). Individual vaccines have specific risk-benefit calculations. Some vaccines are strongly recommended universally; some are only for specific risk groups; some are optional. This is nuanced, not simple.

Being critical about specific vaccine decisions is legitimate. Dismissing all vaccine science as pharma capture is not.

### 5.2 The contraception straw man

"Doctors push the pill on everyone" implies systematic overprescription of hormonal contraception. Reality is more nuanced:

- Hormonal contraception is genuinely effective at preventing pregnancy and is often prescribed for that reason
- It is also prescribed for period pain, PCOS, acne, endometriosis, and other conditions with variable evidence
- Alternative contraceptive options (IUDs, condoms, fertility awareness) exist and are increasingly discussed
- Side effect profiles are known and covered in training

A legitimate critique: hormonal contraception has been used to manage symptoms of underlying gynaecological conditions (endometriosis, PCOS) rather than investigating and addressing the underlying cause. This has been raised by patients, gynaecologists, and researchers - see [womens-gyno-issues-deep](doc.html?d=womens-gyno-issues-deep) and [reproductive-hormonal](doc.html?d=reproductive-hormonal). The critique is real; the framing that all contraception prescribing is a plot is not.

## Section 6 - Reform inside the profession

Movement inside Australian medicine reflects awareness of these issues:

- **Lifestyle medicine** as a specialty is growing (Australasian Society of Lifestyle Medicine)
- **Integrative medicine** is more accepted than a generation ago
- **Nutrition training** is being expanded in some medical schools
- **Environmental health** is a growing area of academic focus
- **Trauma-informed care** is increasingly incorporated
- **Deprescribing** - actively reducing medications where appropriate - is a growing practice movement

Some senior clinicians actively work to expand what medical training covers. Change is slow because medical education has centuries of institutional inertia and safety concerns (undertrained doctors kill people). But it is happening.

## Section 7 - Working with your doctor

Given the constraints doctors work under, how to get the most from the system:

- **Come prepared.** List your specific symptoms, when they started, what makes them better or worse.
- **Ask about causes, not just treatments.** "What is causing this?" "Are there underlying factors we could address?" This changes the conversation.
- **Ask about lifestyle options** with the same seriousness as medication.
- **If a chronic condition, ask about a longer appointment.** Item 36 or 44 costs more but allows time to actually address a complex problem.
- **Get a second opinion for major decisions.** Not to disrespect the first doctor, but to test the reasoning.
- **Consider a lifestyle-oriented GP** if you have chronic conditions. Some GPs specialise in lifestyle medicine.
- **Do not dismiss your GP's expertise.** They have skills you do not. Trust with verification is the right stance.

## Section 8 - Complementary practitioners

There is space in Australian healthcare for practitioners outside the medical model:

- **Dietitians** are university-trained (4-year degrees), Medicare-covered for many conditions, evidence-based
- **Exercise physiologists** are university-trained, Medicare-covered for chronic conditions
- **Psychologists** have Medicare coverage under Mental Health Care Plans
- **Osteopaths** and **chiropractors** are registered under AHPRA
- **Acupuncturists** are registered under AHPRA (Chinese Medicine Board)
- **Naturopaths** are self-regulated (not AHPRA-registered); training varies enormously
- **Herbalists** similar to naturopaths in regulation

The AHPRA-registered practitioners have known training standards. The unregistered ones range from excellent to dangerous. Verify credentials, get recommendations, and consider evidence base for specific claims.

See [acupuncture-functional-medicine](doc.html?d=acupuncture-functional-medicine) for the specific case of acupuncture and functional medicine.

## Section 9 - Where to read more

Books critical of aspects of modern medicine:
- Ben Goldacre, *Bad Pharma* (Fourth Estate, 2013)
- Peter Gøtzsche, *Deadly Medicines and Organised Crime* (Radcliffe, 2013)
- Marcia Angell, *The Truth About the Drug Companies* (Random House, 2004)
- David Healy, *Pharmageddon* (California, 2012)

Books defending modern medicine while acknowledging problems:
- Atul Gawande, *Being Mortal* (Metropolitan, 2014)
- Siddhartha Mukherjee, *The Emperor of All Maladies* (Scribner, 2010)
- Ranjana Srivastava, *A Better Death* (Simon & Schuster Australia, 2019)

Australian voices:
- Australian Prescriber (independent journal, free, evidence-based)
- Cochrane Australia
- NPS MedicineWise
- Choosing Wisely Australia (choosingwisely.org.au)

## See also

- [AHPRA in Full](doc.html?d=ahpra-full)
- [Medical Specialist Navigator](doc.html?d=medical-specialist-navigator)
- [TGA - Therapeutic Goods Administration](doc.html?d=tga-pharma)
- [PBS Safety Net](doc.html?d=pbs-safety-net)
- [Medicare](doc.html?d=medicare)
- [Chronic Diseases](doc.html?d=chronic-diseases)
- [Body Literacy](doc.html?d=body-literacy)
- [Acupuncture and Functional Medicine](doc.html?d=acupuncture-functional-medicine)
- [Vaccine Injury Compensation](doc.html?d=vaccine-injury-compensation)
- [Women's Gyno Issues Deep Dive](doc.html?d=womens-gyno-issues-deep)
- [Reproductive Hormonal Health](doc.html?d=reproductive-hormonal)
- [Endocrine Disruptors](doc.html?d=endocrine-disruptors)
- [Department of Health](doc.html?d=department-of-health)
'''

# ============================================================================
# ACUPUNCTURE AND FUNCTIONAL MEDICINE
# ============================================================================
DOCS['acupuncture-functional-medicine'] = r'''# Acupuncture and Functional Medicine in Australia - What They Are, What the Evidence Says, How to Find Practitioners

Australian traditional Chinese medicine (acupuncture, Chinese herbal medicine), functional medicine, and integrative practitioners. The regulatory framework, the honest evidence base for specific conditions, and how to find qualified practitioners. Sibling to the [medical-education-critique](doc.html?d=medical-education-critique), [ahpra-full](doc.html?d=ahpra-full), [body-literacy](doc.html?d=body-literacy), [chronic-diseases](doc.html?d=chronic-diseases), and [medical-specialist-navigator](doc.html?d=medical-specialist-navigator) documents.

Australia regulates acupuncture and Chinese medicine practitioners through AHPRA (Australian Health Practitioner Regulation Agency). Functional medicine is not separately regulated; practitioners come from medical, naturopathic, or other backgrounds. This document lays out who does what, what has evidence support and what does not, and how to make informed decisions about integrative and complementary care.

<div class="tldr-card">
  <div class="tldr-label">TL;DR - ACUPUNCTURE + FUNCTIONAL MEDICINE</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">What's regulated in Australia</div>
      <ul>
        <li>Acupuncture: AHPRA-registered under Chinese Medicine Board</li>
        <li>Chinese herbal medicine: AHPRA-registered</li>
        <li>Chinese medicine dispensers: AHPRA-registered</li>
        <li>Functional medicine: no separate registration; practitioners hold other credentials</li>
        <li>Naturopathy: not AHPRA-registered; varies by practitioner</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">Where evidence supports these approaches</div>
      <ul>
        <li>Acupuncture for chronic pain, migraine, tension headache (some evidence)</li>
        <li>Acupuncture for nausea (chemotherapy-induced, post-surgery, pregnancy)</li>
        <li>Some Chinese herbal formulations for specific conditions</li>
        <li>Functional medicine root-cause approach for complex chronic conditions</li>
        <li>Dietary intervention for gut, autoimmune, metabolic conditions</li>
      </ul>
    </div>
  </div>
</div>

## Section 1 - Acupuncture in Australia

### 1.1 What acupuncture is

Acupuncture involves the insertion of thin needles at specific points on the body. The traditional Chinese medicine (TCM) explanation is that this affects the flow of "qi" through "meridians." The Western biomedical explanation is that acupuncture stimulates the nervous system, releases endogenous opioids, and modulates pain perception and inflammation. Both explanations are used; they are not mutually exclusive.

### 1.2 Registration in Australia

Since 2012, acupuncturists in Australia are registered by the Chinese Medicine Board of Australia (part of AHPRA). Registered practitioners:
- Complete a minimum 4-year Bachelor degree in Chinese Medicine or Health Science (Acupuncture)
- Maintain continuing professional education
- Follow a code of conduct including scope-of-practice limits
- Can be complained about to AHPRA

To check a practitioner's registration: search the AHPRA Public Register at ahpra.gov.au

### 1.3 What conditions are supported by evidence

The evidence base is stronger for some conditions than others. The Cochrane Reviews and Australian NHMRC evidence-based assessments have found:

**Reasonable evidence of benefit:**
- Chronic low back pain
- Chronic neck pain
- Chronic tension-type headache
- Migraine prevention
- Nausea and vomiting (post-surgery, chemotherapy-induced, pregnancy - with careful practitioner choice for pregnancy)
- Some knee osteoarthritis pain
- Some fibromyalgia symptoms

**Emerging or mixed evidence:**
- Insomnia
- Anxiety and depression (as adjunct, not replacement for other treatment)
- Some infertility contexts (as adjunct to IVF)
- Post-stroke rehabilitation
- Chemotherapy-induced peripheral neuropathy

**Insufficient or contested evidence:**
- Many other claims made for acupuncture
- Weight loss
- Smoking cessation (though sometimes used as part of behavioural programs)
- Direct treatment of most non-pain conditions

### 1.4 How Medicare and private cover work

- Medicare provides limited rebate for acupuncture performed by a doctor (registered GP with acupuncture training) under a Chronic Disease Management Plan
- Most acupuncture visits are not Medicare-rebated
- Private health insurance extras cover often includes acupuncture (varies by policy)
- Typical cost per session: $80-$180

### 1.5 What to expect at a visit

- Detailed intake covering current concerns, health history, sleep, digestion, energy
- Pulse and tongue examination (part of traditional Chinese diagnosis)
- Needle insertion at multiple points (typically 6-20 needles for 20-30 minutes)
- Often minimal sensation; sometimes a mild ache at insertion or a dull heaviness
- May be combined with heat (moxibustion), massage, or cupping
- Course of treatment usually 6-10 sessions to assess response

## Section 2 - Chinese herbal medicine

### 2.1 What it is

Chinese herbal medicine (Zhong Yao) uses combinations of plant, mineral, and (historically) animal substances prescribed for specific patterns of illness. Prescriptions are typically customised to the individual rather than one-size-fits-all.

### 2.2 Registration

Chinese herbal practitioners are AHPRA-registered under the same Chinese Medicine Board. Dispensers are also registered.

### 2.3 Evidence and safety

- Some formulations have RCT-level evidence for specific conditions (e.g., certain formulations for hot flushes, some for IBS)
- Many traditional formulations have not been rigorously tested
- Herbal medicines can interact with pharmaceutical drugs; always tell your doctor and your Chinese medicine practitioner about everything you take
- Quality control varies. Look for TGA-listed products (AUST L numbers)
- Some historical formulations contained endangered animal parts or heavy-metal-contaminated minerals - these should not be used and reputable Australian practitioners do not use them

## Section 3 - Functional medicine

### 3.1 What it is

Functional medicine is a framework for practice, not a licensed profession. It emphasises:
- Finding underlying causes of chronic conditions rather than treating symptoms
- Comprehensive testing (often including nutritional, hormonal, gut microbiome, environmental exposure)
- Personalised treatment plans emphasising lifestyle, diet, and targeted supplementation
- Extended appointment times (60-90 minutes typical)
- Ongoing coaching and follow-up

The framework was developed in the US in the 1990s (Institute for Functional Medicine, Jeffrey Bland and colleagues). It has spread internationally.

### 3.2 Who practises functional medicine in Australia

- **GPs with additional training** (usually through the Australasian College of Nutritional and Environmental Medicine, ACNEM, or the Institute for Functional Medicine, IFM)
- **Integrative medicine specialists** (medical doctors with additional training)
- **Naturopaths** with functional medicine training
- **Chiropractors and osteopaths** with additional training
- **Nutritionists and dietitians** working within functional frameworks

Because the term is not regulated, it is used by both highly qualified integrative doctors and by practitioners with minimal training. Ask specifically what a "functional medicine practitioner" is qualified as underneath the label.

### 3.3 What conditions functional medicine is most used for

- Chronic fatigue (including ME/CFS, long COVID)
- Fibromyalgia
- Autoimmune conditions
- Chronic gastrointestinal symptoms (IBS, SIBO, gut dysbiosis)
- Endocrine and hormonal issues (PCOS, thyroid, adrenal fatigue conceptualisations)
- Chronic environmental sensitivities
- Mold-related illness (contested diagnosis)
- Metabolic and cardiovascular conditions
- Neurological symptoms without clear conventional diagnosis

### 3.4 The honest evidence picture

- Some functional medicine claims are well-supported (diet influencing microbiome, environmental exposures affecting endocrine function, sleep and stress affecting overall health)
- Some are supported by emerging evidence (specific dietary protocols for autoimmune conditions, elimination diets for identifying triggers)
- Some are contested or not well supported (adrenal fatigue as a distinct diagnosis, most heavy metal detoxification protocols, extensive food sensitivity testing)
- Some tests offered privately have limited clinical utility (many "wellness panels")

The framework is legitimate. Individual practitioners vary in how evidence-based their specific recommendations are.

### 3.5 Cost

Functional medicine is generally not Medicare-covered. Initial appointments typically $400-$800, follow-ups $200-$400. Extensive testing (which is often recommended) can cost thousands. Some private health insurance provides limited cover; check specific policies.

## Section 4 - Naturopathy in Australia

### 4.1 What it is

Naturopathy is a broad term covering practitioners who use nutrition, herbs, and lifestyle interventions to support health. Training varies from short courses to Bachelor-level degrees.

### 4.2 Regulation

Naturopathy is NOT AHPRA-registered in Australia. Practitioners are self-regulated through voluntary professional associations (ARONAH, ANPA). This means:
- Anyone can call themselves a naturopath
- Quality varies enormously
- No standard scope-of-practice limits
- No AHPRA complaint mechanism (though voluntary associations have their own)

### 4.3 What to look for

- **Qualifications:** Bachelor of Health Science (Naturopathy) is a 4-year degree. Anything less rigorous should be viewed with caution.
- **Professional association membership:** ARONAH-accredited is currently the strictest voluntary standard.
- **Scope awareness:** A good naturopath will refer to a GP for anything outside their scope
- **Evidence engagement:** A good naturopath will explain the evidence basis for recommendations, not just tradition or anecdote
- **Reasonable claims:** Anyone claiming to cure cancer, autism, or serious mental illness with supplements is not a good practitioner

## Section 5 - Integrative doctors

Some Australian GPs and specialists practise "integrative medicine" - combining conventional medical training with elements from complementary approaches. These practitioners:

- Are AHPRA-registered medical doctors (safety-regulated)
- Have additional training in nutrition, herbal medicine, or other modalities
- Can prescribe conventional medicines
- Can refer for imaging and tests
- Are Medicare-eligible for their consultations (though not necessarily for all recommendations)

To find integrative doctors:
- Australasian College of Nutritional and Environmental Medicine (ACNEM) directory
- Australasian Integrative Medicine Association (AIMA) directory

## Section 6 - What to be cautious about

Regardless of the modality:

- **Cancer diagnosis and treatment.** Do not skip evidence-based cancer treatment for complementary alternatives. Complementary care as adjunct is different from alternative in place of proven treatment.
- **Serious mental illness.** Bipolar, schizophrenia, severe depression require evidence-based treatment.
- **Serious acute conditions.** Heart attack, stroke, sepsis, severe injury need conventional acute care.
- **Vaccine-preventable childhood illness.** The immunisation schedule prevents deaths.
- **Expensive testing without clinical utility.** Many "wellness" test panels find "abnormalities" that do not affect treatment decisions.
- **Practitioners who dismiss your GP entirely.** A good complementary practitioner works alongside conventional care, not against it.
- **Anyone promising cures for conditions considered incurable by mainstream medicine.**

## Section 7 - How to work integratively

If you want to combine conventional and complementary care:

1. **Keep your GP informed** about everything you are doing
2. **Tell every practitioner about all your medications and supplements** - interactions are real
3. **Use conventional care for what it does best** (acute, diagnosed, life-threatening)
4. **Use complementary care for what it does best** (prevention, chronic wellness, some specific conditions)
5. **Do not spend beyond your means** - complementary care is expensive out of pocket
6. **Set outcome criteria before starting** ("I will give this 3 months, and if my symptom hasn't improved by 30%, I will reassess")
7. **Read the evidence yourself** for major decisions

## Section 8 - When to be worried about a practitioner

Red flags:
- Guarantees cure
- Uses fear or urgency to sell more sessions or supplements
- Sells the products they prescribe (financial conflict of interest)
- Refuses to communicate with your other treating practitioners
- Dismisses conventional medicine entirely
- Cannot explain the evidence for their recommendations
- Charges very expensive fees for extensive tests without clinical rationale
- Recommends stopping prescribed medication without consulting the prescriber

If you observe these, walk away.

## Section 9 - Where to read more

Australian sources:
- AHPRA Public Register (ahpra.gov.au) for Chinese medicine practitioners
- Chinese Medicine Board of Australia (chinesemedicineboard.gov.au)
- Australasian College of Nutritional and Environmental Medicine (acnem.org)
- Australasian Integrative Medicine Association (aima.net.au)
- Institute for Functional Medicine (ifm.org)

Books:
- Ted Kaptchuk, *The Web That Has No Weaver* (Contemporary, 2000) - accessible on Chinese medicine
- Mark Hyman, *Ultra-Metabolism* and various - functional medicine popular writing
- Ben Goldacre, *Bad Science* (Fourth Estate, 2008) - critical perspective, useful counterweight
- Edzard Ernst, *Trick or Treatment* (Norton, 2008) - critical evidence review of complementary medicine

Journals:
- Journal of Alternative and Complementary Medicine
- Cochrane Reviews on specific interventions
- BMJ Evidence-Based Medicine

## See also

- [Medical Education Critique](doc.html?d=medical-education-critique)
- [AHPRA in Full](doc.html?d=ahpra-full)
- [Body Literacy](doc.html?d=body-literacy)
- [Chronic Diseases](doc.html?d=chronic-diseases)
- [Medical Specialist Navigator](doc.html?d=medical-specialist-navigator)
- [Medicare](doc.html?d=medicare)
- [PBS Safety Net](doc.html?d=pbs-safety-net)
- [Reproductive Hormonal Health](doc.html?d=reproductive-hormonal)
- [Cancer Patient Navigator](doc.html?d=cancer-patient-navigator)
- [Endocrine Disruptors](doc.html?d=endocrine-disruptors)
- [Fertility and Postnatal](doc.html?d=fertility-postnatal)
- [Free Pathways](free-pathways.html)
'''

# ============================================================================
# JOBS AI CAN'T DO
# ============================================================================
DOCS['jobs-ai-cannot-replace'] = r'''# Jobs AI Cannot Do - The Practical Guide to Human-Skill Work

The Australian occupations that AI is least likely to replace in the next 20 years, why they resist automation, what training pathways exist, and how to think about career choices in an age of accelerating technology. Sibling to the [coding-tech-pathways](doc.html?d=coding-tech-pathways), [artificial-intelligence](doc.html?d=artificial-intelligence), [navigating-ai-practical](doc.html?d=navigating-ai-practical), [apprenticeships](doc.html?d=apprenticeships), and [tafe-and-vet](doc.html?d=tafe-and-vet) documents.

AI is very good at knowledge work you can do sitting at a desk. It is bad at work that requires physical hands, direct human contact, judgement in messy environments, and accountability that only a human can accept. This document lays out the categories of work that resist automation, why they resist, and how to enter them.

<div class="tldr-card">
  <div class="tldr-label">TL;DR - AI-RESISTANT WORK</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">Categories that resist automation</div>
      <ul>
        <li>Skilled trades (electrician, plumber, carpenter, mechanic, builder)</li>
        <li>Healthcare hands-on (nurses, physios, midwives, dentists, aged care)</li>
        <li>Personal services (hairdressers, beauticians, massage, chefs)</li>
        <li>Physical service (removalists, cleaners, gardeners, farmers)</li>
        <li>Human judgement roles (teachers, therapists, social workers, chaplains)</li>
        <li>Creative and craft (some, not all - depends on how it is monetised)</li>
        <li>Care work (early childhood educators, disability support, aged care)</li>
        <li>Emergency response (police, fire, ambulance, SES)</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">Why they resist</div>
      <ul>
        <li>Require physical dexterity in variable environments</li>
        <li>Require reading humans in real time</li>
        <li>Require accountability humans want to place on humans</li>
        <li>Require legal and professional responsibility</li>
        <li>Require presence, not just information</li>
      </ul>
    </div>
  </div>
</div>

## Section 1 - Why some jobs resist automation

Understanding the underlying pattern lets you make judgement calls about your own field or one you are considering.

### 1.1 The dexterity boundary

Current robotics is far behind current AI. A robot that can fold laundry reliably in a home environment does not yet exist commercially. A robot that can install electrical wiring in the messy back of a house being renovated does not exist. Physical tasks in variable environments are extraordinarily hard for machines. This is not going to change quickly.

Even in factories, robotic assembly works because the environment is engineered to be uniform. Human houses, gardens, roads, and workplaces are not engineered for robots. Every one is different.

### 1.2 The reading-humans boundary

An experienced nurse can tell in seconds when a patient is going downhill. An experienced teacher can tell within minutes which student in the room is actually struggling. An experienced chaplain can sit with dying patients in a way that matters. These skills draw on tens of thousands of hours of observing humans and are very hard to replicate.

AI can process what people say to it. It cannot sit with them, notice what they are not saying, and respond with presence. That gap is enormous and persistent.

### 1.3 The accountability boundary

For legal and moral reasons, some decisions must be made by an accountable human:
- A doctor prescribing controlled substances
- A lawyer defending a client at trial
- A teacher grading a student's work that determines future opportunities
- A social worker making a child protection decision
- A judge sentencing someone to prison

Even where AI could theoretically inform the decision, someone must be accountable when it goes wrong. Legal frameworks assume this. It will not change quickly.

### 1.4 The presence boundary

Some jobs require being physically there. Firefighter, paramedic, midwife, plumber, electrician, aged care worker. AI cannot be in the house when the ceiling leaks or in the room when someone is dying.

### 1.5 The trust boundary

Even where AI could theoretically do a task, some clients or patients prefer humans:
- Some prefer a human hairdresser even if a machine could cut hair
- Some prefer a human therapist even if a chatbot could provide CBT worksheets
- Some prefer a human doctor even for a routine consultation
- This preference is durable and reflects real human need

## Section 2 - The skilled trades

Australia has an ongoing skills shortage in trades. Wages are strong. Work is physical but rewarding. Entry is usually through an apprenticeship.

### 2.1 High-demand trades in Australia

- **Electricians** - especially with renewable energy specialisation (solar, batteries, EV chargers)
- **Plumbers** - always in demand, more so with water efficiency and gas transition work
- **Carpenters and builders** - housing supply pressure means chronic need
- **Automotive mechanics** - EV transition creating new specialisations
- **Bricklayers, tilers, stonemasons** - traditional trades with persistent demand
- **HVAC (heating, ventilation, air conditioning)** technicians
- **Metal fabrication and welders**
- **Landscape gardeners and arborists**

### 2.2 Pathway

Australian apprenticeship model:
- Get accepted by a licensed employer
- Combine on-the-job training (paid, at award rates for apprentices) with off-the-job study at TAFE or a Registered Training Organisation
- Complete typically 3-4 years
- Sit trade certification exams
- Register with the relevant state authority

Adult apprenticeship is possible - you are not limited to signing up straight out of school. Many trades welcome mature entrants, particularly those with life skills and reliability.

See [apprenticeships](doc.html?d=apprenticeships) for the full framework.

### 2.3 The economics

- First-year apprentice: often below minimum wage but includes free training
- Fully qualified tradesperson: $80,000-$150,000+ depending on trade and location
- Own business owner: substantially higher potential
- Downside: physical demands accumulate over decades; body maintenance matters

## Section 3 - Healthcare hands-on

### 3.1 Roles that resist automation

- **Registered Nurses** - clinical judgement, hands-on care, patient advocacy
- **Enrolled Nurses** - direct patient care, medication administration
- **Midwives** - continuous presence during birth
- **Physiotherapists** - hands-on assessment and treatment
- **Occupational Therapists** - person-in-environment assessment
- **Dental practitioners** - hands-on procedures
- **Radiographers and sonographers** - though radiologists' reading may be increasingly AI-assisted
- **Paramedics** - emergency response
- **Personal care attendants** - direct physical care
- **Massage therapists and manual therapists**

### 3.2 Pathways

- Nursing: 3-year Bachelor of Nursing at university, or 18-month Diploma of Enrolled Nursing at TAFE (leading to registered nursing bridging later)
- Physiotherapy, OT: 4-year Bachelor degrees
- Paramedicine: 3-year Bachelor of Paramedicine plus internship
- Aged care and disability support: Certificate III (typically 6-12 months TAFE)
- Massage therapy: Diploma programs (varies)

Some of these carry HELP debt through university. Certificate-level pathways can lead into higher qualifications with employer support later.

### 3.3 Sector demand

Ageing population plus NDIS plus mental health growth means healthcare demand in Australia will grow substantially for at least two decades. Employment security is strong.

## Section 4 - Personal services

Services that require the human touch, literally.

### 4.1 Roles

- Hairdressers and barbers
- Beauty therapists
- Nail technicians (chemistry aware - see [cosmetics-chemistry](doc.html?d=cosmetics-chemistry))
- Chefs and cooks in restaurants
- Bartenders
- Massage therapists
- Personal trainers
- Wedding celebrants
- Funeral directors and celebrants
- Photographers (specifically wedding, portrait, event)

### 4.2 Why they resist

Customers want humans to touch their hair, do their nails, cook their food, mark their life events. Even where a machine could technically do the task, the presence of a human is part of what is being purchased.

### 4.3 Pathways

Most require:
- Certificate III or IV at TAFE (typically 6-24 months)
- Apprenticeship or traineeship where available
- Building a client base through good work and word of mouth

Self-employment is common in this category. Business skills are as important as technical skills.

## Section 5 - Care work

Direct human care.

### 5.1 Roles

- Early childhood educators
- Aged care workers
- Disability support workers
- Youth workers
- Community services workers
- Foster carers
- Nannies and family day care

### 5.2 Why they resist

Care is fundamentally about relationship. The child, older person, or person with disability wants a specific human they know, not a rotating cast or a robot. Continuity of care matters clinically and emotionally.

### 5.3 Pathways

- Certificate III or IV at TAFE (typically 6-18 months)
- Working with Children Check and Police Check required
- Often supported by employer while you train
- Chronic under-payment is a real problem in this sector; wages are rising but slowly

### 5.4 The honest tension

Care work is undervalued economically despite being critical socially. Advocating for better pay and conditions is part of the job. Sector unionisation is one path.

## Section 6 - Human judgement work

Where the human accountability matters.

### 6.1 Roles

- Teachers (primary, secondary, early childhood)
- Social workers
- Psychologists and counsellors
- Occupational therapists
- Lawyers (particularly in trial work and negotiation)
- Judges (unlikely to be replaced)
- Chaplains and religious ministers
- Community mediators

### 6.2 Why they resist

The value they add is in judgement, not information delivery. AI can provide legal templates but not represent you in family court with the pattern of moves that matches a specific opposing counsel. AI can provide therapy worksheets but not sit with grief.

### 6.3 Pathways

Most require university degrees (3-6 years). Social work and psychology are notable for accepting mature-age entrants and career changers.

## Section 7 - Emergency response

### 7.1 Roles

- Paramedics
- Firefighters (career and volunteer)
- Police (including specialist units)
- SES (State Emergency Service, mostly volunteer)
- Marine rescue
- Search and rescue

### 7.2 Why they resist

Situations are unpredictable, unstable, and involve rapid judgement about human safety. Automation supports the work (better vehicles, better sensors, better dispatch) but the frontline stays human.

### 7.3 Pathways

Vary by service. Volunteer entry paths exist for firefighting, SES, and marine rescue - a way to test whether the work suits you. Paid roles typically require specific training programs administered by the state or federal service.

## Section 8 - Creative and craft work

More complicated. AI can generate some categories of creative output. It can not (currently) do:

- Live performance
- Original creative work that responds to specific context
- Craft that requires physical skill (ceramics, glass, woodwork, leather, weaving)
- Bespoke made-to-measure clothing
- Physical fine art (though the market for this may shrink as AI images spread)
- Storytelling in specific traditions (First Nations storytelling, oral history)
- Music teaching, art teaching, craft teaching

Some creative work is under real threat:
- Commercial illustration for advertising
- Stock photography
- Basic graphic design
- Basic copywriting for marketing
- Some journalism

The livelihoods most at risk are those where the client wants generic content rather than specific human vision. If your work is specific to your voice, your body, your locality, your people, it is much more durable.

## Section 9 - What to think about when choosing

1. **Is this task done by humans on humans?** More resistant.
2. **Is it physical in a variable environment?** More resistant.
3. **Does the customer want a human because they want a human?** More resistant.
4. **Is judgement required, particularly with legal or ethical stakes?** More resistant.
5. **Can it be done sitting at a desk with no physical presence needed?** Less resistant.
6. **Can it be routinised into predictable inputs and outputs?** Less resistant.
7. **Is the customer paying for the specific human, or for the output?** If the human, more resistant.

## Section 10 - The bigger picture

Australia's economy is going to change significantly over the next 20 years as AI matures. Some jobs will disappear. Some new jobs will appear. Trades, healthcare, care work, and skilled human services are among the most durable categories.

None of this means you should not do knowledge work. Millions of Australians will continue in professional careers alongside AI tools. It means having a hand skill or a human-facing skill as either your primary work or a backup is a genuinely sensible move.

Historically, industrial revolutions have destroyed some jobs and created others. This is likely to continue. The transitions have often been painful for the people caught in them. Government policy response matters. Individual planning also matters.

## Section 11 - Where to read more

Australian sources:
- MySkills.gov.au for apprenticeships and traineeships
- Australian Government Job Outlook (labourmarketinsights.gov.au)
- National Skills Commission reports
- Council of Australian Governments skills strategies

Books:
- Daniel Susskind, *A World Without Work* (Metropolitan, 2020)
- Kai-Fu Lee, *AI Superpowers* (Houghton Mifflin, 2018)
- Ross Douthat, *The Decadent Society* (Simon & Schuster, 2020) - broader context
- David Graeber, *Bullshit Jobs* (Simon & Schuster, 2018) - critique of knowledge work
- Matthew Crawford, *Shop Class as Soulcraft* (Penguin, 2009) - defence of trades

Australian context:
- Grattan Institute reports on labour market
- Committee for Economic Development of Australia (CEDA)

## See also

- [Coding and Tech Skills Pathways](doc.html?d=coding-tech-pathways)
- [Artificial Intelligence](doc.html?d=artificial-intelligence)
- [Navigating AI](doc.html?d=navigating-ai-practical)
- [Apprenticeships](doc.html?d=apprenticeships)
- [Education (Adult Learning)](doc.html?d=education)
- [HECS-HELP](doc.html?d=hecs-help)
- [Fair Work Deep Dive](doc.html?d=fair-work-deep)
- [Housing Affordability for Younger Australians](doc.html?d=housing-affordability-younger)
- [Wealth Inequality in Australia](doc.html?d=wealth-inequality-australia)
- [Community Trade](community.html)
- [Creative Industries Australia](doc.html?d=creative-industries)
- [Leadership and Board Service Pathways](doc.html?d=leadership-board-pathways)
'''

for slug, markdown in DOCS.items():
    escaped = json.dumps(markdown)
    js = f'window.DOCS=window.DOCS||{{}};window.DOCS["{slug}"]={escaped};\n'
    path = CONTENT / f'{slug}.js'
    path.write_text(js, encoding='utf-8')
    print(f'Wrote {slug}.js ({len(markdown.split()):,} words, {path.stat().st_size:,} bytes)')

print(f'\nBatch D: {len(DOCS)} docs')
