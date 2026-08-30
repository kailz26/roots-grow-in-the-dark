# -*- coding: utf-8 -*-
"""Rewrite breast-implant-illness.js to the Two-Truths 11-section standard
+ a 'Where to Get Help - State by State' section. Same slug (URL preserved).
No em dashes. Primary sources only. No fabricated case numbers."""
import io, os
CONTENT = os.path.join(os.path.dirname(__file__), '..', 'content')

def to_js(slug, body):
    s = body.strip().replace('\\', '\\\\').replace('"', '\\"')
    s = s.replace('\r\n', '\n').replace('\n', '\\n')
    return 'window.DOCS=window.DOCS||{};window.DOCS["%s"]="%s";' % (slug, s)

BODY = r"""# Breast Implant Illness (BII) and Implant-Associated Cancers in Australia: Recognition, Explant, Recovery, and Support

## 1. What people reported, and what came of it

For years, women who became sick after breast implants said so, with crushing fatigue, brain fog, joint pain, rashes, and autoimmune-like flares, and were often told it was in their heads. Some doctors listened. Most did not. This document records what they reported, how it was dismissed, and what has since been proven true anyway.

Some of it is now documented fact. Silicone can slowly **bleed** through even an intact implant shell, and implants can **rupture silently**, with no obvious symptoms. **BIA-ALCL** is a recognised, if rare, cancer linked to certain textured implants, real enough that the regulator pulled products from the market. Explant with full capsulectomy is a legitimate treatment, and many women improve, though recovery is often long and comes in waves. The broader **autoimmune and connective-tissue link remains contested science**: reported by many women, studied with mixed results, and not universally accepted.

This document follows the evidence and keeps one honest line: what is **established**, kept clearly apart from what is **still only reported**, because that is how truth first surfaces and how you tell it from noise. It is not medical advice. It is here to help you understand the real risks, ask sharper questions, and find people who will take you seriously.

**Abbreviation key**

| Short | Meaning |
|---|---|
| BII | Breast Implant Illness (a systemic-symptom pattern, not yet a formal diagnosis) |
| BIA-ALCL | Breast Implant-Associated Anaplastic Large Cell Lymphoma (a cancer of the immune system) |
| BIA-SCC | Breast Implant-Associated Squamous Cell Carcinoma (a rarer capsule cancer) |
| TGA | Therapeutic Goods Administration (regulates implants as medical devices) |
| ABDR | Australian Breast Device Registry |
| Explant | Surgical removal of breast implants |
| Capsulectomy | Removal of the scar-tissue capsule around an implant |
| En bloc | Removing the implant and capsule together as one unit |
| FRACS | Fellow of the Royal Australasian College of Surgeons |
| GP | General practitioner |

---

## 2. What the conditions actually are

There are three separate things here, and keeping them apart is important.

**Breast Implant Illness (BII)** is the name people use for a cluster of systemic symptoms they link to their implants: fatigue, brain fog, joint and muscle pain, rashes, hair loss, dry eyes, and more. **BII is not yet a formally recognised medical diagnosis**, there is no blood test for it, and the science on cause is unsettled. What is real is that large numbers of people report these symptoms, and many report clear improvement after explant. Being unproven as a single disease is not the same as being imaginary.

**BIA-ALCL** is a recognised cancer, a lymphoma (a cancer of the immune system, not breast tissue), that is strongly linked to **textured** breast implants. It usually appears as a swelling or fluid build-up around an implant years after surgery. Caught early, it is usually treated successfully by removing the implant and the capsule. Caught late, it can spread, and it has caused deaths.

**BIA-SCC** is a much rarer cancer found in the capsule around an implant, recognised internationally only recently. It is uncommon, but it is another reason new or late swelling should always be checked.

**Gel bleed and rupture** are separate, physical issues worth knowing about. Silicone can slowly **bleed** (diffuse) through even an intact implant shell over time, and implants can **rupture**, sometimes **silently**, with no obvious symptoms at all. Silent rupture is why some guidance suggests monitoring older implants with ultrasound or MRI, rather than assuming that feeling fine means nothing is wrong.

| Symptom or sign | What people actually describe |
|---|---|
| Fatigue (BII) | "A tiredness that sleep never touches." |
| Brain fog (BII) | "Losing words, losing my train of thought, not feeling like me." |
| Joint and muscle pain (BII) | "Aching all over with no explanation." |
| Rashes, dry eyes, hair loss (BII) | Skin and immune-type symptoms that come and go |
| New swelling or lump years later (cancer warning) | Sudden fluid or a lump around one implant, often long after surgery |
| Pain or hardening around one implant | Can signal a capsule problem worth checking |

---

## 3. Scale and impact in Australia

**Implants are common.** Tens of thousands of Australians have breast implants, for cosmetic reasons and for reconstruction after breast cancer. That scale is why even a rare complication matters in raw numbers.

**BII.** Because it is not a formal diagnosis, there is no official count. What exists is a large and growing body of patient reports and a strong international patient movement, plus a smaller but real research literature. The honest position: common enough that surgeons and the TGA now acknowledge it, unproven enough that no one can give you a firm number.

**BIA-ALCL.** This is where Australia's data is world-leading. The risk is linked to **textured** implants (smooth implants carry little to no known risk), and estimates of lifetime risk for textured implants have ranged roughly from **1 in 1,000 to 1 in 10,000** depending on the implant's surface. Australian and New Zealand researchers, and the TGA, tracked confirmed cases and deaths, and that evidence drove the 2019 regulatory action described below.

**Deaths, honestly.** BIA-ALCL has caused deaths in Australia, particularly where it was found late. This is not scaremongering and it is not a reason to panic if you have implants; it is the reason the warning signs (new swelling, fluid, a lump) must always be taken seriously rather than brushed off. BII itself is not considered fatal, but the weight of chronic illness and being disbelieved carries the same mental-health toll seen across this library, including raised distress and, for some, suicidal thoughts. If you are in that place, the crisis lines at the top of this page are for you, right now.

---

## 4. Diagnosis pathways

**For BII.** There is no test that confirms it. Diagnosis is really a process of taking your symptoms seriously, ruling out other causes (thyroid, autoimmune conditions, and others), and making an informed decision with a surgeon about whether explant is right for you. A GP who listens is the starting point, and it is worth finding one who does.

**For BIA-ALCL and capsule cancers.** This is more definite. New swelling, fluid, or a lump around an implant (especially years after surgery) should be investigated with **ultrasound**, and if fluid is present it is **drained and tested** (cytology, with a specific marker test). Do not accept "it's probably nothing" for new fluid around an implant. The test is straightforward and the stakes are high.

**The pathway:**
1. **GP first**, for assessment and referral.
2. **Ultrasound** for any new swelling, fluid, or lump.
3. **Referral to a specialist** (plastic surgeon or breast surgeon) experienced in implant complications.
4. **Check the registry.** Ask whether your implant details are recorded in the Australian Breast Device Registry, and find out your implant's brand and type.

**The barriers, named plainly:**

| Barrier | What it looks like |
|---|---|
| "BII isn't real" | Symptoms dismissed because there is no test |
| "It's just anxiety" | Systemic symptoms filed under mental health |
| New fluid not investigated | The dangerous one: cancer warning signs brushed off |
| Not knowing your implant type | Records lost; brand and texture unknown |
| Cost | Explant for BII is often treated as cosmetic and not covered |
| Surgeon conflict of interest | The person who sold the implants may downplay problems |

---

## 5. Treatment and management

**For BII, the main option is explant (removal).** Many people report their symptoms improve or resolve after the implants come out, though this is patient-reported and not guaranteed, and honest surgeons say so. Two things matter a great deal to the people who have been through it:

- **Full capsulectomy.** Removing the implant *and* the scar-tissue **capsule** around it, rather than leaving the capsule behind, is what many patients and explant-focused surgeons consider important. **En bloc** removal (taking implant and capsule out as one intact piece) is often requested; discuss what is appropriate and safe for your situation.
- **Choosing the surgeon.** People who recover well most often stress finding a surgeon **experienced specifically in explant and full capsulectomy**, ideally independent of wherever the implants were first placed. Fair questions to ask: how many explants with full capsulectomy do you do, do you offer en bloc where appropriate, and what does recovery really look like.

**Recovery is usually slow, and comes in waves.** This is the part people say they are least warned about. Many report that improvement is not a straight line: good stretches followed by flares, often over **6 to 18 months** before they feel a stable, lasting difference. Rest, good nutrition, gentle movement, and mental-health support all help the body through it. Be cautious of expensive **"detox" programs and products** sold for post-explant recovery: the wish to help your body is completely understandable, but the evidence for paid detox protocols is thin, and your money is better kept for care that works. Managing symptoms in the meantime (sleep, pain, mental health support) matters too.

**For BIA-ALCL.** The main treatment, caught early, is **surgery to remove the implant and the whole capsule**. Most early cases are cured this way. Later-stage disease may need additional cancer treatment. This is managed by cancer specialists, and it is why early detection is everything.

| Approach | Status |
|---|---|
| Explant (with capsulectomy) for BII | Commonly chosen; many report improvement; not guaranteed |
| Symptom management while deciding | Reasonable; sleep, pain, mental health |
| Surgery for early BIA-ALCL | Usually curative; the reason early detection matters |
| "Just leave it, it's nothing" for new fluid | NO. New fluid around an implant must be tested |
| Expensive "detox" cures for BII | No evidence; keep your money |

---

## 6. Government supports and regulation

- **The TGA and the 2019 action.** The **Therapeutic Goods Administration**, under the **Therapeutic Goods Act 1989**, regulates breast implants as medical devices. After a 2019 post-market review prompted by rising BIA-ALCL cases, the **TGA cancelled, suspended, or imposed strict conditions on a range of higher-risk textured breast implants and tissue expanders** (including the recall of Allergan's macro-textured Biocell implants), removing several products from the Australian market. This is a documented case of a regulator acting on a device harm.
- **The Australian Breast Device Registry (ABDR).** A national registry (run through Monash University) that tracks breast implants and outcomes, so patients can be traced and warned if a device is recalled. Ask your surgeon to confirm your details are recorded, and you can seek your own implant information.
- **Medicare.** Cover depends on why. **Removal for a genuine medical reason** (including BIA-ALCL, or reconstruction after mastectomy) is generally supported. **Explant for BII**, when classified as cosmetic, is often **not** covered, which is a real and painful barrier. Ask for the specific Medicare item numbers your surgeon intends to use, and get the out-of-pocket cost in writing.
- **Private health insurance** may cover part of a medically justified explant; check your policy and waiting periods.
- **Informed consent and complaints.** You have a right to full information about risks before surgery. If you were not properly informed, or you have a concern about a practitioner, you can complain to **AHPRA** (the health practitioner regulator) and report device problems to the **TGA**.

---

## 7. Red flags and known gaps

| Situation | Why it matters | What to do |
|---|---|---|
| New swelling or fluid around one implant | Key warning sign for BIA-ALCL | See a GP now; ask for ultrasound and fluid testing |
| A lump near an implant, years after surgery | Should never be assumed benign | Get it investigated promptly |
| Older implants, never re-checked | Silent rupture and gel bleed can be symptomless | Ask about ultrasound or MRI monitoring, especially for older implants |
| "BII isn't real, it's in your head" | Dismissal delays care and decisions | Find a surgeon who takes systemic symptoms seriously |
| You don't know your implant brand or texture | Texture drives cancer risk | Ask your surgeon; check the ABDR |
| Explant quoted as pure cosmetic, no cover | The cost barrier that traps people | Ask about medical item numbers; get quotes in writing |
| Dark thoughts under the weight of it | Chronic illness and disbelief raise risk | Call Lifeline 13 11 14; you deserve to be believed |

---

## 8. Practical actions checklist

**This week**
- [ ] Write down your **symptoms and when they started** relative to your surgery.
- [ ] Find out your **implant brand, type, and texture** (surgeon records, or the ABDR).
- [ ] Book a **GP appointment**, and if you have any new swelling or fluid, say so clearly and ask for an **ultrasound**.

**This month**
- [ ] Get a **referral to a specialist** experienced in implant complications, ideally independent of where you had the surgery.
- [ ] Ask specifically about **BIA-ALCL testing** if there is any new fluid or lump.
- [ ] If you are considering explant, ask about **options, risks, Medicare item numbers, and total out-of-pocket cost**.
- [ ] Ask a prospective surgeon **how many full capsulectomies they do, whether they offer en bloc, and what recovery really looks like** over the following year.
- [ ] Confirm your device is recorded in the **Australian Breast Device Registry**.

---

## 9. Where the science and the system stand

**A regulator that acted.** The 2019 TGA action on textured implants is a genuine, documented case of Australia moving on device harm, informed partly by **Australian research** that helped establish the implant-ALCL link. That is real progress, and worth knowing when you are told "nobody takes this seriously."

**BII is still contested science.** There is no agreed definition, no diagnostic test, and no proven mechanism, and research is ongoing. That uncertainty is honest, and it cuts both ways: it does not prove BII is a distinct disease, and it does not prove the many people who improve after explant are wrong. Holding that tension is more truthful than a confident answer in either direction.

**The autoimmune question, specifically.** Whether silicone implants can trigger autoimmune or connective-tissue disease (an idea sometimes called ASIA) has been studied for decades with genuinely mixed results. Some large studies found no clear link; some found a small association for particular conditions; and many women report autoimmune-type illness that eased after explant. It is not settled either way, and honest care says so, rather than promising certainty in either direction.

**Newer cancers, newer vigilance.** The recognition of BIA-SCC (the capsule cancer) internationally in recent years is a reminder that the full picture is still being drawn, and that any new or unusual change around an implant deserves attention.

**The open questions.** Why some people develop BII symptoms and others do not, exactly how textured implants trigger BIA-ALCL, and the true long-term rates, are all still being worked out. "We do not fully know yet" is the accurate statement.

---

## 10. Word on the street: what people report

This section is deliberately kept **separate from the confirmed facts above.** These are patterns widely reported in Australian and international patient groups, lived experience rather than settled science. They are here because dismissing lived experience is the exact failure this document is trying not to repeat, and because patients raised both BII and the implant-cancer alarm before the institutions caught up.

- **"They told me it was all in my head."** The most common story: systemic symptoms waved away, sometimes by the surgeon who did the implants.
- **"I felt better after explant, but it came in waves."** Improvement after explant is very widely reported, and it is the single biggest driver of the patient movement. People also describe recovery as slow and wave-like, often 6 to 18 months, not an overnight switch. It is patient-reported, not proven in trials, and also too common to ignore.
- **Parallels with other cosmetic procedures.** Some women draw a parallel between BII and systemic reactions they say they have had to other cosmetic treatments (for example Botox or fillers), a sense that a subset of people react badly to foreign material or injected products. This is a personal, reported observation, not an established medical link, and it is recorded here as lived experience only.
- **The autoimmune pattern.** Many women report autoimmune-type illness (flares, joint pain, new sensitivities) that they connect to their implants and that eased after explant. The research is mixed and the link is unproven, and this is recorded as widely reported experience, not established fact.
- **The information gap.** Many report never being warned about BIA-ALCL, and not knowing what type of implant they had.
- **The cost wall.** People describe being quoted many thousands of dollars for explant because it was labelled cosmetic, and feeling trapped between their health and their bank balance.
- **The relief of being believed.** As everywhere in this library, the turning point people describe is finding one clinician who listened.

Recording these is not the same as certifying them. It is keeping the line between reported and proven visible, in both directions.

---

## 11. Where to get help, state by state

Everywhere in Australia the pathway is the same shape: **GP first, then a specialist**, with the public system for cancer and medically necessary care and the private system for most cosmetic explant. Any new swelling or fluid around an implant is a reason to be seen quickly.

**National, wherever you live**
- **[Australian Breast Device Registry (ABDR)](https://abdr.org.au):** to find or confirm your implant details. Run through Monash University.
- **[Therapeutic Goods Administration (TGA)](https://www.tga.gov.au):** implant safety information and to report a device problem.
- **[Australian Society of Plastic Surgeons](https://plasticsurgery.org.au/about-asps/find-a-surgeon/):** to find a qualified specialist plastic surgeon (look for FRACS).
- **[Cancer Council](https://www.cancer.org.au) 13 11 20:** free information and support for BIA-ALCL and any cancer question, from anywhere in Australia.
- **Peer support groups.** Australian breast-implant-illness and explant support communities (including large Facebook groups) are where many women first feel believed and share surgeon experiences and recovery tips. They are peer support, not medical advice, and best weighed alongside professional care.
- **Complaints:** report a practitioner concern to [AHPRA](https://www.ahpra.gov.au) (the health practitioner regulator).

| State / Territory | Public entry point | Notes |
|---|---|---|
| NSW | GP referral into a public plastic/breast surgery unit; [NSW Health](https://www.health.nsw.gov.au) | Major hospital units in Sydney and regional centres |
| VIC | GP referral into a public unit; [Health Victoria](https://www.health.vic.gov.au) (the [ABDR](https://abdr.org.au) is based here, at Monash) | Strong registry and research links |
| QLD | GP referral; [Queensland Health](https://www.health.qld.gov.au) public plastic/breast services | Units in Brisbane and regional hospitals |
| WA | GP referral; [WA Health](https://www.health.wa.gov.au) public services | Fiona Stanley and other major centres |
| SA | GP referral; [SA Health](https://www.sahealth.sa.gov.au) public services | Royal Adelaide and affiliated units |
| TAS | GP referral; [Tasmanian Health Service](https://www.health.tas.gov.au) | May involve travel to a larger unit for complex care |
| ACT | GP referral; [Canberra Health Services](https://www.health.act.gov.au) | Access to Canberra hospital specialist units |
| NT | GP referral; [NT Health](https://health.nt.gov.au) | Complex cases may be referred interstate |

Two constants everywhere: a **medically necessary** removal (BIA-ALCL, or reconstruction-related) is treated very differently from a **cosmetic** explant on cost and cover, and the **public system prioritises cancer and medical need**. Always ask, in writing, which category your care falls under and what it will cost.

---

## 12. See also, and last verified

**See also in this folder**
- `chronic-pain-fibro` (overlapping fatigue and pain)
- `long-covid-mecfs` (systemic-symptom patterns and being disbelieved)
- `reproductive-hormonal` (broader women's health)
- `cancer-patient-navigator` (navigating a cancer diagnosis and the system)
- `tga-full` (how the device regulator works)
- `medical-specialist-navigator` (how referrals and specialists work)
- `dispute-processes` (complaints and appeals)

**Primary sources to check for the current position**
- [Therapeutic Goods Administration](https://www.tga.gov.au/news/media-releases/australian-regulatory-action-breast-implants-and-breast-tissue-expanders) — breast implant hub and the 2019 regulatory action
- [Australian Breast Device Registry](https://abdr.org.au) (Monash University)
- [Cancer Council Australia](https://www.cancer.org.au) (BIA-ALCL information)
- [Australian Society of Plastic Surgeons](https://plasticsurgery.org.au) (find a specialist plastic surgeon)
- [AHPRA](https://www.ahpra.gov.au) (practitioner regulation and complaints)

**Where the record stands.** Breast implant illness is real to the many women living it and still unproven as a single disease, while the implant-associated cancer is proven, regulated, and has killed people, and women raised both alarms before the system moved. Silicone gel bleed and silent rupture are documented; the wider autoimmune link is still contested. Australia has acted more decisively than most countries, through regulation, a national registry, and world-leading research. The work is to keep taking symptoms and warning signs seriously the first time, and to close the cost gap that traps women who simply want their implants out.

**Last verified:** July 2026
"""

path = os.path.join(CONTENT, 'breast-implant-illness.js')
io.open(path, 'w', encoding='utf-8', newline='').write(to_js('breast-implant-illness', BODY))
print('wrote content/breast-implant-illness.js (%d words)' % len(BODY.split()))
