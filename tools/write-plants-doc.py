# -*- coding: utf-8 -*-
"""medicines-from-plants (NEW) — the herbal roots of modern medicine, and how to
use plant medicine safely. Single-spine standard, 11 sections + State-by-State.
Collapsible headings handled by doc.html. No em dashes. Primary sources verified
live (WHO plant-drug share, TGA AUST L/R, TGA St John's Wort alert, NSW HCCC).
Plant-drug origins are textbook pharmacognosy (Tier 1). Popular herbal self-help
books are NOT cited as authority."""
import io, os
CONTENT = os.path.join(os.path.dirname(__file__), '..', 'content')

def to_js(slug, body):
    s = body.strip().replace('\\', '\\\\').replace('"', '\\"')
    s = s.replace('\r\n', '\n').replace('\n', '\\n')
    return 'window.DOCS=window.DOCS||{};window.DOCS["%s"]="%s";' % (slug, s)

DOCS = {}

DOCS['medicines-from-plants'] = r"""# Medicines Come From Plants: The Herbal Roots of Modern Medicine, and How to Use Plant Medicine Safely

## 1. What people always knew, and what came of it

Long before there were laboratories, every culture on earth kept a pharmacy in the hedgerow. People chewed **willow bark** for pain and fever. They used **foxglove** for the swelling of a failing heart, **cinchona bark** for the fevers of malaria, the **opium poppy** for agony, and **sweet wormwood** for fevers that would not break. This knowledge was gathered over thousands of years, passed down by healers, midwives, herbalists, and First Nations peoples, and it worked often enough to survive.

As medicine professionalised through the 1800s and 1900s, a lot of that knowledge was pushed aside as folklore, superstition, or "old wives' tales." And here is the part that is rarely said plainly: at the very same time it was being dismissed, chemists were pulling the active compounds straight out of those same plants and turning them into the blockbuster drugs of modern medicine. The plant knowledge was taken. The credit, and later the profit, did not always follow it home.

This document records what plants actually gave us, what the evidence now shows about herbal medicine, and how to use plant medicine safely today. The honest line runs through all of it: plant medicine is real and powerful, which is exactly why it deserves to be used **alongside and informed, never instead of**, proven care when the stakes are serious.

**Abbreviation key**
- **TGA**: Therapeutic Goods Administration (Australia's medicines regulator)
- **ARTG**: Australian Register of Therapeutic Goods
- **AUST L / AUST R**: the two label codes for medicines (explained in Section 8)
- **WHO**: World Health Organization
- **NCI**: (US) National Cancer Institute
- **HCCC**: Health Care Complaints Commission (NSW)
- **GP**: general practitioner (your regular doctor)

## 2. The plants behind your medicine cabinet

This is not a metaphor. A large share of the drugs on a hospital ward began as a plant. Here are the well-documented ones.

| The medicine | The plant it came from | What people used the plant for | What it became |
|---|---|---|---|
| **Aspirin** | Willow bark and meadowsweet (salicin) | Pain and fever, for centuries | The salicylate painkillers; the name "aspirin" even comes from meadowsweet's old name, *Spiraea* |
| **Morphine and codeine** | Opium poppy | Pain and sleep | The backbone of hospital pain relief |
| **Digoxin** | Foxglove (*Digitalis*) | "Dropsy," the swelling of heart failure | A heart-failure and heart-rhythm drug still used today |
| **Quinine** | Cinchona bark (used by Quechua peoples of the Andes) | Malarial fever | Antimalarials, and the ancestor of chloroquine and hydroxychloroquine |
| **Artemisinin** | Sweet wormwood (*qinghao*), from a 4th-century Chinese text | Fever | The frontline malaria drug; its rediscovery won Tu Youyou the **2015 Nobel Prize in Medicine** |
| **Metformin** | French lilac / goat's rue (*Galega*) | Symptoms we would now call diabetes | The most prescribed type 2 diabetes drug in the world |
| **Paclitaxel (Taxol)** | Pacific yew tree | (Discovered by screening, not folk use) | A major breast, ovarian, and lung cancer chemotherapy |
| **Vincristine and vinblastine** | Madagascar periwinkle | Traditional uses in several cultures | Chemotherapy that helped make childhood leukaemia and Hodgkin lymphoma survivable |
| **Atropine** | Deadly nightshade (belladonna) | Cosmetic and poison | Used in eye surgery, slow heart rhythms, and as a poisoning antidote |
| **Galantamine** | Snowdrop and daffodil | Folk use in eastern Europe | An Alzheimer's medication |
| **Colchicine** | Autumn crocus | Joint pain and gout, for 2,000 years | Still a standard gout medicine |
| **Capsaicin** | Chilli | Food and folk pain relief | Prescription and pharmacy pain creams |

The pattern is impossible to miss. The hedgerow pharmacy was not wrong. It was the first draft of the pharmacy you walk into today.

## 3. How much of modern medicine really comes from plants

The honest answer is "a lot, and it depends how you count." The figures below come from the World Health Organization and from natural-product research reviews, and they are worth stating carefully rather than rounding up into a slogan.

- The WHO has estimated that around **25 percent** of modern medicines are derived from plants. ([WHO, via natural-product reviews](https://pmc.ncbi.nlm.nih.gov/articles/PMC3560124/))
- When you include **all** natural sources, not just plants, the share rises to roughly **35 percent or more**: plants (about 25 percent), microorganisms such as moulds and soil bacteria (about 13 percent, this is where penicillin and many antibiotics come from), and animals (about 3 percent). Some reviews put the natural-product contribution to new drugs over the last few decades closer to **half**.
- About **11 percent** of the roughly 250 medicines the WHO considers essential are derived **exclusively** from flowering plants.
- The WHO has also estimated that around **80 percent** of people in developing countries still rely on traditional, largely plant-based medicine for primary health care.

One honest nuance: "from plants" usually means the **knowledge and the starting molecule** came from a plant. Many of these drugs are now made in a factory (fully synthesised) or built from a plant molecule and then modified (semi-synthetic). Aspirin has not been squeezed out of willow bark for over a century. But the plant is where the trail began, and drug companies are still out there **bioprospecting**, screening rainforest, reef, and soil organisms for the next one.

## 4. The pattern you may have noticed: public discovery, private profit

There is a real, documented story underneath a lot of plant medicine, and it is not a conspiracy theory. It is how the money often moves.

- **Taxol (paclitaxel)** was found through a **publicly funded** United States National Cancer Institute program that screened thousands of plants in the 1960s. Taxpayer-backed science found it in the Pacific yew. A private company then developed and commercialised it, and it went on to earn **billions** of dollars a year at its peak.
- **Artemisinin**, the malaria drug, came out of a **Chinese government** wartime research program (Project 523). Public money, traditional knowledge, and a state laboratory, not a private lab, made that discovery.
- **Metformin**, taken by millions, traces back to a **folk remedy** (French lilac) that no one owned and no one was paid for.

So the thing many people sense is broadly true: a great deal of the foundational discovery is paid for by the public or handed down for free by traditional knowledge, while the **pricing and the profit** sit with private companies. That does not mean companies do nothing. Turning a promising molecule into a safe, standardised, mass-produced medicine takes real work, trials, and money. But the story that "big pharma invents everything from scratch" is not the whole truth, and the gap between who discovers and who charges is a fair thing to be angry about. The economics of that gap, including how the Pharmaceutical Benefits Scheme shields Australians from the worst of it, get their own document (see `drug-pricing` when it lands, and `pharma-power`).

## 5. "Natural" does not mean "safe": the power cuts both ways

Here is the twist that Section 2 sets up. The very plants that gave us medicine are also some of the most dangerous things you can put in your body.

Foxglove, the source of a life-saving heart drug, will **stop your heart** at the wrong dose. Deadly nightshade is called deadly for a reason. The poppy that gives us morphine also gives us heroin. Autumn crocus, the gout plant, can kill. The line between a medicine and a poison is almost always the **dose**, and dose is precisely what modern pharmacy added: it took a wild plant whose strength changed from paddock to paddock and season to season, and turned it into a pill that is the same every single time.

This is the heart of the safety message, and it is not anti-herb, it is pro-you:

- **"Natural" is a marketing word, not a safety guarantee.** Arsenic, hemlock, and snake venom are all natural.
- **Wild and home-prepared herbs vary enormously in strength.** The same plant, dried differently or grown in different soil, can be weak one time and dangerous the next.
- **Strong enough to heal means strong enough to harm.** A herb that genuinely does something in your body can also genuinely interact, overdose, or poison.

Respecting plant medicine means respecting that power, not pretending it is gentle because it grew in the ground.

## 6. Herb and drug interactions: the ones that actually matter

A herb powerful enough to help is powerful enough to clash with your prescriptions. This is where real harm happens quietly, because people often do not think to mention a "natural" product to their doctor.

**St John's Wort** is the headline example, and the TGA has issued a formal safety alert about it. It speeds up the liver enzymes that break down many drugs, which **lowers the blood level and the effect** of medicines you may be depending on, including:

- the **contraceptive pill** (there are documented unplanned pregnancies)
- **warfarin** (a blood thinner)
- **digoxin** (a heart drug)
- some **HIV** medicines, some **cancer** medicines, immune-suppressing drugs after a transplant, and certain **antidepressants** (risk of serotonin excess)

([TGA safety advice on St John's Wort](https://www.tga.gov.au/safety/safety-monitoring-and-information/safety-alerts/st-johns-wort-important-interactions-between-st-johns-wort-hypericum-perforatum-preparations-and-prescription-medicines))

Others worth knowing: **ginkgo, garlic, ginger, and fish oil** can add to the bleeding risk of blood thinners; **grapefruit** (not a herb, but the same mechanism in reverse) can push some drug levels dangerously high; **kava** has been linked to liver harm. The single safest habit in this whole document: **tell your GP and pharmacist everything you take, and bring the actual bottles.** They are not there to judge you. They are there to stop two things you are taking from cancelling each other out, or stacking up.

## 7. What the evidence actually says: the honest ledger

The truth is neither "herbs are useless" nor "herbs cure everything." It is that **some plant medicines have real evidence, many do not, and the packaging rarely tells you which.** Being able to tell the difference is the whole skill.

**Plant medicines with at least reasonable supporting evidence** (used sensibly, and still worth mentioning to your doctor):

- **Peppermint oil** for irritable bowel symptoms
- **Ginger** for nausea, including in pregnancy and with motion sickness
- **Psyllium** (a plant fibre) for constipation and IBS, and **senna** as a proven laxative (both already sit inside pharmacy products)
- **Capsaicin** cream (from chilli) for some nerve and joint pain
- **St John's Wort** for mild to moderate depression, where reviews have found it can help, but only with the serious interaction warning above

**Popular but weak, mixed, or unproven** for the claims made about them:

- **Turmeric / curcumin** for joint pain (some positive trials, poor absorption, results mixed)
- **Cranberry** for urinary infections (modest at best, mostly for prevention in some people, not a treatment)
- **Echinacea** for colds (evidence is weak and inconsistent)
- Most products marketed for "detox," "immune boosting," "cleansing," or "cellular" anything

The point is not to sneer at the first list or the people who use the second. It is that a plant either has evidence behind a specific claim or it does not, and "it's natural" is not evidence. Which brings us to how Australia actually regulates this, because the label is trying to tell you something.

## 8. How herbal medicine is regulated in Australia: the label trap

This is one of the most useful things a person can learn, and almost nobody is taught it. In Australia, complementary medicines carry one of two codes, and they mean very different things. ([TGA: listed vs registered complementary medicines](https://www.tga.gov.au/resources/guidance/understanding-listed-and-registered-complementary-medicine-regulation))

**AUST L (Listed).** This is the code on the vast majority of vitamins, herbal products, and supplements on the shelf. It means:

- the product may only contain **pre-approved low-risk ingredients**, and it is checked for **safety and quality**
- but the TGA does **not** check whether it actually **works**. The company simply certifies that it holds evidence. That evidence is not assessed before the product goes on sale.

So an **AUST L** number means "unlikely to hurt you," **not** "proven to do what the front of the box says."

**AUST R (Registered).** This is a higher bar. It means the TGA has done a **full pre-market assessment of safety, quality, AND whether it works** (efficacy). Registered products carry a "TGA assessed" claim you can trust more.

Read the label. **AUST L equals safety-checked. AUST R equals safety-and-works-checked.** That one distinction will protect you from a lot of expensive disappointment. The TGA can and does pull unsafe products and fine companies for false advertising, so reporting a dodgy product is worth doing (see the resources below).

A note on practitioners: **Chinese medicine practitioners** are formally registered and regulated in Australia (through Ahpra). Many other titles, "naturopath," "herbalist," "nutritionist," are **not** protected, which means anyone can use them regardless of training. That matters most in the next section.

## 9. Where plant medicine goes dangerously wrong

There is one line that separates plant medicine as a genuine help from plant medicine as a genuine danger: **alongside versus instead of.**

Using ginger for your nausea while you have chemotherapy is alongside. Being told to **skip** the chemotherapy because a herb or a "cleanse" will cure the cancer is instead of, and instead of is where people die. This is not a hypothetical. Regulators act on it.

In 2019 the NSW **Health Care Complaints Commission permanently banned** a prominent natural-health presenter from providing any health service, paid or unpaid, after finding she made dangerous claims, including that cancer is a fungus that can be treated with **bicarbonate of soda**, and that discouraged people from mainstream cancer treatment, antibiotics, and vaccines. ([HCCC public statement](https://www.hccc.nsw.gov.au/decisions-orders/media-releases/2019/mrs-barbara-o-neill-breaches-of-code-of-conduct-permanent-prohibition-order)) The Commission's concern was blunt: this kind of advice **misleads vulnerable people** and can cost them their lives.

The TGA has separately warned for years about **black salve**, a corrosive paste sold as a "natural cancer cure," which does not cure cancer and has left people with serious burns and disfigurement while the real disease spread underneath.

None of this means herbs are the enemy. It means the danger is specific and nameable:

- **delaying or replacing proven treatment** for a serious disease (cancer, infection, diabetes, heart disease) with an unproven remedy
- trusting a **"cure"** that a real doctor is somehow hiding from you
- taking advice from someone selling the product, with no evidence beyond testimonials

Hold the line and plant medicine stays your ally: **alongside and informed, never instead of, proven care for anything serious.**

## 10. How to use plant medicine wisely

- **Tell your GP and pharmacist everything you take**, prescription and "natural," and bring the bottles. This one habit prevents most of the harm.
- **Prefer AUST L or AUST R products from reputable Australian sellers.** Be very wary of unlabelled imported remedies, some have been found contaminated with heavy metals, or spiked with undeclared pharmaceuticals like steroids or blood thinners.
- **Introduce one new thing at a time**, so if you react, you know what did it.
- **Be extra careful, and check first, if you are** pregnant or breastfeeding, on prescription medicines, heading for surgery, giving something to a child, or managing a serious illness.
- **Red flags in a claim:** "cure," "miracle," "detox," "what doctors don't want you to know," "instead of," a secret proprietary blend, testimonials instead of trials, and urgency ("act now").
- **Green flags:** it names the actual active ingredient, points to real studies, tells you what it will **not** do, and warns you about interactions. Honest sellers tell you the limits.

## 11. How to weigh a plant-medicine claim: a quick toolkit

When you meet a bold claim, run it through five questions:

1. **Who is telling me this, and are they selling it?** A person profiting from the product is not a neutral source.
2. **What is the evidence, a trial or a testimonial?** "It worked for my aunt" is a story, not proof.
3. **Does it tell me the risks and the interactions,** or only the benefits? Silence about risk is a warning.
4. **Is it "alongside" or "instead of" my real treatment?** Instead of is the danger word.
5. **Can I check it with a source that is not selling anything?** Use the TGA, [Healthdirect](https://www.healthdirect.gov.au), the [NPS MedicineWise information now hosted by Healthdirect](https://www.healthdirect.gov.au), Memorial Sloan Kettering's plain-language ["About Herbs" database](https://www.mskcc.org/cancer-care/diagnosis-treatment/symptom-management/integrative-medicine/herbs), or [Cochrane](https://www.cochrane.org) reviews.

If a claim survives all five, it may be worth trying alongside your normal care. If it fails on question 4, walk away.

## Where to Get Help and Trusted Advice, State by State

Most of the best help here is **national**. Save these first.

- **Poisons Information Centre: 13 11 26** (call from anywhere in Australia, 24 hours) for any suspected poisoning, overdose, or bad reaction to a plant, herb, or supplement. Program it into your phone now.
- **In an emergency, call 000.**
- **[Healthdirect](https://www.healthdirect.gov.au) or 1800 022 222** for free health advice, including whether something you have taken is a problem.
- **[Therapeutic Goods Administration](https://www.tga.gov.au)** to check a product's AUST L / AUST R status and to **report a problem or a dodgy claim**.

For local services, complementary-medicine questions, and reporting harm to a practitioner, start with your state or territory health service.

| State / Territory | Where to start | Notes |
|---|---|---|
| NSW | [NSW Health](https://www.health.nsw.gov.au); complaints to the [Health Care Complaints Commission](https://www.hccc.nsw.gov.au) | The HCCC investigates dangerous health advice |
| VIC | [Victorian Department of Health](https://www.health.vic.gov.au); complaints to the [Health Complaints Commissioner](https://hcc.vic.gov.au) | Covers registered and unregistered practitioners |
| QLD | [Queensland Health](https://www.health.qld.gov.au); complaints to the [Office of the Health Ombudsman](https://www.oho.qld.gov.au) | Statewide advice and complaints |
| WA | [WA Department of Health](https://www.health.wa.gov.au); complaints to [HaDSCO](https://www.hadsco.wa.gov.au) | Health and Disability Services Complaints Office |
| SA | [SA Health](https://www.sahealth.sa.gov.au); complaints to the [Health and Community Services Complaints Commissioner](https://www.hcscc.sa.gov.au) | Statewide services |
| TAS | [Tasmanian Department of Health](https://www.health.tas.gov.au); [Health Complaints Commissioner Tasmania](https://www.healthcomplaints.tas.gov.au) | May involve travel for specialist care |
| ACT | [ACT Health](https://www.health.act.gov.au); complaints to the [ACT Human Rights Commission](https://hrc.act.gov.au) | Health services complaints |
| NT | [NT Health](https://health.nt.gov.au); complaints to the [Health and Community Services Complaints Commission](https://www.hcscc.nt.gov.au) | Complex cases may be referred interstate |

Every state and territory is also covered by the national **Poisons Information Centre on 13 11 26**, so that number works no matter where you are.

## 12. See also, and last verified

**See also in this folder**
- `acupuncture-functional-medicine` (complementary therapies and the evidence)
- `food-growing` and food-as-medicine material (growing and using plants at home)
- `cancer-patient-navigator` (proven cancer care, and where "alongside" fits)
- `tga-pharmacovigilance` (how medicines and supplements are watched for harm)
- `drug-pricing` and `pharma-power` (who discovers, who profits, and why medicines cost what they do)
- `chronic-diseases` (using support therapies alongside real treatment)

**Primary sources to check for the current position**
- Therapeutic Goods Administration, listed and registered complementary medicines, [tga.gov.au](https://www.tga.gov.au)
- Therapeutic Goods Administration, St John's Wort interaction alert, [tga.gov.au](https://www.tga.gov.au)
- World Health Organization on traditional medicine and plant-derived drugs, [who.int](https://www.who.int)
- NSW Health Care Complaints Commission decisions, [hccc.nsw.gov.au](https://www.hccc.nsw.gov.au)
- Memorial Sloan Kettering "About Herbs" database, [mskcc.org](https://www.mskcc.org/cancer-care/diagnosis-treatment/symptom-management/integrative-medicine/herbs)

**Where the record stands.** Plants are not an alternative to modern medicine. They are its foundation. A quarter or more of the drugs that save lives every day came out of the hedgerow pharmacy that healers, midwives, and First Nations peoples built over thousands of years, and that knowledge was too often dismissed as folklore even as it was being turned into patents and profits. The honest position is not to swing to the opposite fringe and treat any herb as a cure. It is to give plant medicine the same seriousness we give any medicine: the right dose, known interactions, honest evidence, and the discipline to use it **alongside and informed, never instead of**, proven care when a life is on the line.

**Last verified:** July 2026
"""

for slug, body in DOCS.items():
    path = os.path.join(CONTENT, slug + '.js')
    io.open(path, 'w', encoding='utf-8', newline='').write(to_js(slug, body))
    print('wrote content/%s.js (%d words)' % (slug, len(body.split())))
