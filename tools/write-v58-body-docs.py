# -*- coding: utf-8 -*-
"""
v58 - Three Health & Body docs grounded in Kayla's downloaded books.
Writes content/<slug>.js files in the site's single-line JS-string format.
No em dashes (Kayla preference). Australian navigation focus. Cites authors.
"""
import io, os

CONTENT = os.path.join(os.path.dirname(__file__), '..', 'content')

DOCS = {}

# ============================================================
# 1. Hypermobility, EDS and HSD
# ============================================================
DOCS['hypermobility-eds'] = r"""# Hypermobility, EDS and HSD in Australia: The Diagnostic Odyssey and How to Navigate It

If your joints move further than most people's, you dislocate or sprain easily, you bruise without knowing why, and you have spent years being told your scattered symptoms are unrelated or "just anxiety", this is for you. This is a plain-language map of joint hypermobility, hypermobility spectrum disorder (HSD), and the Ehlers-Danlos syndromes (EDS): what they are, why a diagnosis in Australia so often takes a decade, and how to move through the system without losing yourself in it.

Last verified: July 2026. This is health literacy, not medical advice. It exists to help you understand the territory and ask better questions, not to replace a clinician who knows your body.

<div class="tldr-card">
  <div class="tldr-label">TL;DR</div>
  <p class="tldr-summary">Being bendy is common and often harmless. When hypermobility comes with pain, injuries, fatigue, and problems in other body systems, it can be a hypermobility spectrum disorder (HSD) or a hypermobile Ehlers-Danlos syndrome (hEDS). hEDS is diagnosed on a checklist of features (the 2017 international criteria), not a blood test, because the gene is not yet known. Twelve of the thirteen EDS types DO have genetic tests. In Australia the path is: GP first, then a rheumatologist and, where a rarer type is suspected, a clinical geneticist. Diagnosis changes little about treatment but a lot about being believed, being safe in surgery, and getting the right support. There is no cure. The people who do best build a small team (GP, physio who understands hypermobility, and pain or fatigue support) and learn to pace.</p>
</div>

## The one-minute version of the biology

Your connective tissue is the scaffolding of your whole body: it holds joints together, gives skin its stretch and recoil, lines your gut and blood vessels, and wraps every organ. Most of it is built from collagen. In the hypermobility conditions, that scaffolding is a little too stretchy or a little too fragile. That is why a "joint problem" so rarely stays a joint problem: the same tissue is everywhere, so the effects turn up everywhere. This is the single most important thing to understand, and the thing most people are never told. As the clinical handbook *Symptomatic: The Symptom-Based Handbook for the Ehlers-Danlos Syndromes and Hypermobility Spectrum Disorders* (edited by Clair A. Francomano and colleagues, 2022) puts it, these are multisystem conditions, and the scattered, seemingly unrelated symptoms are usually one story, not many.

## The spectrum: from "party trick" to disabling

There is a spectrum, and where you sit on it matters more than the label.

- **Asymptomatic generalised joint hypermobility.** Very common, especially in children, dancers, gymnasts, and many people of Asian, African and Middle Eastern heritage. Bendy joints, no trouble. Not a disease. Nothing to fix.
- **Hypermobility spectrum disorder (HSD).** Hypermobility that is causing problems: recurrent pain, subluxations (partial dislocations), injuries that will not settle, instability. HSD is diagnosed when you have symptomatic hypermobility but do not meet the full checklist for hEDS. It is not "EDS lite". It can be just as disabling.
- **Hypermobile Ehlers-Danlos syndrome (hEDS).** The most common EDS type. Symptomatic hypermobility PLUS a defined pattern of features (see below) PLUS a family or systemic picture, with other conditions ruled out.
- **The rarer EDS types.** Twelve other named types, including classical, vascular, kyphoscoliotic and others. These are rarer, and most have a known gene and a genetic test. **Vascular EDS (vEDS)** is the one that matters most to catch, because it affects blood vessel and organ walls and needs specialist monitoring. If a clinician suspects a rarer type, genetic testing is appropriate.

## The Beighton score: useful, and misunderstood

The **Beighton score** is a quick 9-point check of how far certain joints bend (little fingers back past 90 degrees, thumbs to forearm, elbows and knees hyperextending, palms flat on the floor with straight legs). It is a screening tool, not a diagnosis.

Two honest caveats your GP may not mention:
1. **A "normal" Beighton score does not rule anything out.** Flexibility decreases with age, and you can have significant HSD or hEDS with a low score today. The 2017 criteria include a five-part questionnaire about your history (Could you ever put your hands flat on the floor? Could you do the splits?) precisely because your past bendiness counts.
2. **A high Beighton score alone is not a diagnosis of anything.** Plenty of very bendy people are perfectly well.

## Why diagnosis in Australia takes so long

People with hEDS in surveys often report a decade or more between first symptoms and diagnosis, and many are misdiagnosed along the way. The reasons are structural, not personal:

- **The training gap.** Connective tissue disorders get very little time in most medical and physiotherapy training. Many clinicians have never been taught the 2017 criteria.
- **The symptoms scatter.** You see a gastroenterologist for the gut, a cardiologist for the racing heart, a psychologist for the anxiety, an orthopod for the shoulder, and nobody joins the dots.
- **The "heart-sink" trap.** A young person, often a woman, with many symptoms and normal basic tests is too often filed under anxiety or "medically unexplained". This is one of the most documented failures in this area, and it is worth naming plainly: being disbelieved is part of the illness experience for a huge number of people here.
- **No single test for the common type.** Because hEDS has no gene test yet, there is no scan or blood result to wave. That makes it easy to dismiss and hard to prove.

Naming this is not to make you cynical. It is so that when it happens, you know it is the system failing, not you being dramatic.

## Who diagnoses it, and the Australian pathway

There is no single "EDS clinic" system in Australia, so the path takes some steering.

1. **Start with a GP** who will take you seriously. You need a GP as your base and referral point regardless. If your current GP dismisses you, it is reasonable to find another. Ask directly: "Have you assessed anyone for hypermobility spectrum disorder or hypermobile EDS before?"
2. **Rheumatologist.** The specialist who most often confirms HSD or hEDS using the 2017 criteria. You need a GP referral. Public waits can be long; private is faster but has out-of-pocket costs. Ask the GP or the rheumatologist's rooms whether they have an interest in hypermobility, because not all do.
3. **Clinical geneticist / state genetics service.** Appropriate when a rarer, gene-testable EDS type is suspected (especially vascular EDS), or when the family history is striking. Every state and territory has a public clinical genetics service; referral is usually via a specialist. Genetic testing for the rarer types is available and, in appropriate cases, can be Medicare-funded or funded through the public genetics service.
4. **The comorbidity team, as needed.** Depending on your symptoms, this can include a cardiologist (for POTS/dysautonomia), a gastroenterologist (for dysmotility), an immunologist/allergist (for suspected mast cell activation), and a pain specialist.

A diagnosis rarely changes the day-to-day treatment much. What it changes is real anyway: you are believed, surgeons and anaesthetists know to take extra care, you can access the right physiotherapy, and you stop wasting years chasing each symptom alone.

## The comorbidities: the parts nobody warns you about

These travel with hypermobility often enough that a good clinician screens for them:

- **Dysautonomia and POTS** (postural orthostatic tachycardia syndrome): dizziness, racing heart on standing, brain fog, fainting. A tilt-table or a simple standing heart-rate/blood-pressure test can point to it. Often very manageable once named (salt, fluids, compression, graded exercise, sometimes medication).
- **Mast cell activation syndrome (MCAS)**: flushing, hives, unexplained allergic-type reactions, gut and food sensitivities. An emerging and sometimes over-claimed area, so it needs a careful immunologist rather than a supplement seller.
- **Gastrointestinal dysmotility**: reflux, bloating, constipation, slow stomach emptying.
- **Chronic pain and chronic fatigue**, which have their own guide on this site.
- **Anxiety**, which is common, partly because living in an unpredictable body is genuinely stressful, and partly through shared biology. It is a companion, not the cause.

## What actually helps

There is no cure, and anyone selling one is selling something. What genuinely helps is unglamorous and works:

- **Hypermobility-informed physiotherapy.** The single highest-value thing. Not generic stretching (you do not need more range), but careful strengthening to stabilise joints, done gently and progressively. A physio who does not understand hypermobility can make things worse, so ask.
- **Pacing.** Learning to spend energy in a sustainable way rather than the boom-and-bust cycle. See the chronic pain and fatigue guide on this site.
- **Pain management** as its own discipline, not just painkillers.
- **Protecting joints**: bracing when useful, good ergonomics, planning around your body rather than fighting it.
- **A symptom diary.** Tracking what happens and when makes appointments far more useful and helps you spot patterns. The *Ehlers-Danlos Syndrome Journal* (Cozy.eds Support) is one example of a structured tracker; a plain notebook works just as well.

## Money, work and support in Australia

- **Medicare and allied health.** If your condition is chronic, ask your GP about a **GP Management Plan and Team Care Arrangement** (chronic disease management). It gives you a small number of Medicare-subsidised allied health visits per calendar year (for example physiotherapy), which does not cover everything but helps.
- **NDIS.** If hypermobility causes substantial, permanent functional impairment, you may be eligible for the National Disability Insurance Scheme. It is not automatic and the application takes evidence and persistence. See the NDIS guide on this site.
- **Work.** You have rights to reasonable adjustments. See the disability discrimination and Fair Work material on this site.
- **The invisible-illness reality.** Because you often look well, you may face doubt at work, at Centrelink, and in waiting rooms. Documentation from your specialists is your strongest tool. Keep copies of everything.

## Support and further reading

- **The Ehlers-Danlos Society** (ehlers-danlos.com) publishes the international diagnostic criteria and plain-language explainers, and lists support resources.
- **Connective tissue and EDS peer support groups** exist across Australia, many state-based and many online. Peer groups are where the practical, local knowledge lives: which rheumatologist listens, which physio gets it.
- **Books:** *Symptomatic* (Francomano et al., 2022) is a clinical reference written around real cases and is dense but authoritative. It is the kind of book to take the relevant chapter of to an appointment, not to read cover to cover.

## The one thing to hold onto

You are not too complicated, too sensitive, or making it up. You may have a real, physical, multisystem condition that most clinicians were never trained to see. Finding the few who do see it, and building a small steady team, changes everything. Start with a GP who listens, ask for the rheumatology referral, and keep the records. The territory is hard, but it is navigable, and you are not the first to cross it.
"""

# ============================================================
# 2. Lymphatic system and lymphoedema
# ============================================================
DOCS['lymphatic-health'] = r"""# The Lymphatic System and Lymphoedema in Australia

The lymphatic system is the quiet half of your circulation: no pump, no headlines, and almost no time in health class. Yet when it fails, the result (lymphoedema) is lifelong, and it is one of the most under-recognised and under-treated conditions in the country. This is a plain-language guide to what the lymphatic system does, what lymphoedema is, how to tell it apart from other swelling, and how to find real, accredited help in Australia without falling for the "lymph detox" grift.

Last verified: July 2026. Health literacy, not medical advice. Sudden, painful, hot, or one-sided swelling can be a medical emergency (a clot or an infection), so that goes to a doctor or emergency department today, not to a search bar.

<div class="tldr-card">
  <div class="tldr-label">TL;DR</div>
  <p class="tldr-summary">The lymphatic system drains fluid, moves immune cells, and absorbs fats. When it cannot keep up, fluid builds in the tissues: lymphoedema. It is most common after cancer surgery or radiation that removed or damaged lymph nodes (for example after breast cancer), but it can also be primary (present from birth or developing later). Lymphoedema is chronic but very manageable with proper care: the gold standard is complete decongestive therapy (skin care, manual lymphatic drainage, compression, and exercise). In Australia, look for a practitioner accredited through the Australasian Lymphology Association, and check your state's compression garment subsidy scheme. Beware anything promising to "detox" or "cleanse" your lymph; real lymphoedema care is a clinical treatment, not a spa upsell.</p>
</div>

## What the lymphatic system actually does

Alongside your blood vessels runs a second, one-way network of thin vessels and hundreds of small filtering stations called lymph nodes. It does three big jobs:

1. **Fluid balance.** Your blood constantly leaks a little fluid into your tissues. The lymphatic system collects that fluid and returns it to the bloodstream. Without it, you would swell up. It moves roughly a couple of litres a day.
2. **Immune defence.** Lymph nodes are where immune cells meet invaders. This is why nodes swell when you are sick, and why "swollen glands" in your neck are your lymph nodes doing their job.
3. **Fat absorption.** Special lymph vessels in the gut carry absorbed fats from your food into circulation.

Unlike blood, lymph has no heart to push it. It moves by the squeeze of your muscles, the pulse of nearby arteries, and your breathing. That is why movement and deep breathing genuinely help lymph flow, and why being still for long periods lets fluid pool.

## Lymphoedema: what it is and what it is not

**Lymphoedema** is long-term swelling caused by the lymphatic system being unable to drain a body part. It usually affects an arm or a leg, but can affect the trunk, breast, head and neck, or genitals. Left unmanaged, the trapped, protein-rich fluid can, over time, make the tissue thicken and harden, so early treatment matters.

There are two broad kinds:

- **Secondary lymphoedema** (the common kind): caused by damage to the lymphatic system. In Australia the biggest single cause is **cancer treatment**, where surgery removes lymph nodes or radiotherapy scars them. After breast cancer surgery, for example, a meaningful proportion of people develop arm lymphoedema, sometimes years later. Other causes include severe infection, injury, or major surgery.
- **Primary lymphoedema** (rarer): the lymphatic system is malformed from birth. It can appear in infancy, at puberty, or in adulthood.

**What it is NOT, and often gets confused with:**

- **A blood clot (DVT).** Sudden, painful, hot, one-sided leg swelling can be a clot and is an emergency. Do not assume swelling is lymphoedema. Get it checked urgently.
- **Heart, kidney or liver swelling.** These usually cause swelling in both legs and have other signs. They need medical assessment.
- **Lipoedema.** A different, often-confused condition: a symmetrical build-up of painful fat tissue, usually legs and hips, mostly in women, that does not respond to dieting and is frequently misdiagnosed as obesity. It is not lymphoedema, though the two can coexist, and it deserves its own recognition.

## The red flag you must know: cellulitis

People with lymphoedema are prone to **cellulitis**, a bacterial skin infection in the swollen area. Signs are increasing redness, heat, pain, and feeling unwell or feverish. Cellulitis in a lymphoedema limb can escalate fast and sometimes needs urgent antibiotics or hospital care. Learn the signs, and treat any break in the skin of an affected limb seriously. Meticulous skin care is not vanity here; it is infection prevention.

## The real treatment: complete decongestive therapy

The internationally accepted gold standard is **complete decongestive therapy (CDT)**, also called complex lymphoedema therapy. It has four parts, and the parts work together:

1. **Skin care** to keep skin healthy and prevent infection.
2. **Manual lymphatic drainage (MLD):** a specific, very light, skin-stretching technique that encourages lymph to flow toward working drainage areas. The best known method is the one developed by **Emil and Estrid Vodder**, described in *Dr. Vodder's Manual Lymph Drainage: A Practical Guide* (Hildegard Wittlinger and colleagues). Done properly it is gentle and precise, nothing like a firm deep-tissue massage.
3. **Compression:** bandaging and then fitted compression garments to hold the reduction and stop fluid returning. This is the workhorse of long-term control.
4. **Exercise and movement:** muscle activity pumps lymph. Movement is treatment, not just general advice.

There is an intensive phase (to reduce the swelling) and a maintenance phase (to keep it down, largely through compression, self-massage, skin care and exercise you do at home). Self-management resources such as *The Lymphatic System Handbook* (Flavio Gazzola) can support the at-home maintenance phase, but they are a supplement to a trained practitioner, not a replacement, especially at the start.

## Finding real help in Australia

This is where people get lost, so here is the map:

- **The Australasian Lymphology Association (ALA)** maintains a **National Lymphoedema Practitioners Register** of clinicians (often physiotherapists, occupational therapists, or nurses) who have completed accredited lymphoedema training. Searching that register is the single most reliable way to find someone who actually knows CDT. If a practitioner is not accredited, ask where they trained.
- **Cancer-related lymphoedema** is often supported through cancer services and organisations. Your treating team, a breast care nurse, or Cancer Council resources can point you to lymphoedema services and clinics.
- **Compression garments** are expensive and needed for life, so check subsidies. Several states and territories run **compression garment subsidy or assistance schemes**, and eligibility and generosity vary by state. Ask your lymphoedema practitioner, who will know the local scheme, and see the postcode services guide on this site to find state health contacts.
- **Medicare and allied health.** If your lymphoedema is chronic, ask your GP about a **GP Management Plan and Team Care Arrangement**, which can subsidise a limited number of allied health visits per year.
- **NDIS.** In some cases of severe, permanent lymphoedema causing functional impairment, NDIS support may be relevant. See the NDIS guide on this site.

## The grift to walk past

Because "lymph" sounds mysterious and detox sounds healthy, the wellness industry has attached itself to your lymphatic system. Be clear-eyed:

- Your lymphatic system does not need "detoxing" or "cleansing". It is not clogged with toxins. Dry brushing, "lymphatic drainage" spa massages, and detox teas do not treat lymphoedema and can waste money you need for real garments and therapy.
- Vibration plates, magic supplements, and infrared wraps sold as lymph treatments have no good evidence for lymphoedema.
- Genuine MLD from an accredited practitioner is a real, gentle clinical technique. The problem is the word being borrowed by people with no training. Check the register.

If you do not have lymphoedema and simply want to support healthy lymph flow, the honest answer is free: move your body, breathe well, stay hydrated, and look after your skin. That is the whole list.

## The one thing to hold onto

Lymphoedema is lifelong, but it is not a life sentence of getting worse. People who get accredited care early, wear their compression, and learn their home routine often keep it stable and small for decades. The two moves that matter most: find a practitioner on the Australasian Lymphology Association register, and never ignore sudden hot painful swelling. Everything else follows from there.
"""

# ============================================================
# 3. Chronic pain, fibromyalgia, nerve pain (+ vagus nerve section)
# ============================================================
DOCS['chronic-pain-fibro'] = r"""# Chronic Pain, Fibromyalgia and Nerve Pain in Australia

Persistent pain is one of the most common and least understood health problems in the country, and one of the most disbelieved. If you live with fibromyalgia, sciatica, or nerve pain that will not settle, you have probably been told at some point that the tests are normal, so it must be stress. This guide is the opposite of that. It explains what modern pain science actually says, why "the scan is clear" does not mean "nothing is wrong", how the Australian pain system works, and what genuinely helps.

Last verified: July 2026. Health literacy, not medical advice. New, severe, or rapidly changing pain, pain with weakness, numbness in the saddle area, or loss of bladder or bowel control needs urgent medical assessment, not a website.

<div class="tldr-card">
  <div class="tldr-label">TL;DR</div>
  <p class="tldr-summary">Chronic pain (pain lasting beyond three months) is real even when scans are clear, because pain is produced by the nervous system, not just by tissue damage. Fibromyalgia is a disorder of pain processing (central sensitisation): the volume knob on pain and other signals is turned up. Sciatica is a symptom, not a disease: it is pain along the sciatic nerve, usually from an irritated or compressed nerve root, and most cases settle over weeks. In Australia the path runs through your GP, who can set up a chronic disease management plan for subsidised allied health, and, for complex cases, refer to a pain clinic (long public waits). What helps most is not usually a stronger painkiller: it is pain education, graded movement, pacing, sleep, and support to calm an overprotective nervous system. Australia is a world leader in exactly this approach.</p>
</div>

## The idea that changes everything: pain is a decision your nervous system makes

The old model said pain is a pain meter: damage in equals pain out, and more damage means more pain. Modern pain science has retired that model. Pain is produced by your brain and nervous system as a protective output, based on how much danger it thinks you are in. Tissue signals are one input, but so are stress, fear, past experience, sleep, and beliefs about what the pain means.

This is not "the pain is in your head" (the cruelest and most common misreading). It means the pain is real and is generated by a real, physical nervous system that has, in chronic pain, become over-protective: it sounds the alarm too loudly and too often, sometimes long after any injury has healed. Understanding this is not a consolation prize. It is, for many people, the first thing that actually reduces their pain, because a nervous system that feels less threatened turns the volume down.

Two Australian scientists, **Lorimer Moseley** and **David Butler**, did much of the work that made this mainstream, through pain education work known as *Explain Pain*. Their central finding is striking: understanding how pain works can itself reduce pain. Australia is, genuinely, a world centre for this.

## Fibromyalgia: the volume turned up on everything

**Fibromyalgia** is a condition of amplified pain processing, described as **central sensitisation**. The nervous system amplifies pain and other signals, so ordinary sensations become painful and pain spreads widely.

The typical picture:
- Widespread pain, on both sides and above and below the waist, present for months.
- Profound fatigue and unrefreshing sleep.
- "Fibro fog": problems with memory and concentration.
- Heightened sensitivity to noise, light, temperature, and touch.
- Often travels with IBS, headaches, anxiety or depression, and sometimes with hypermobility (see the EDS guide on this site).

**Diagnosis** is clinical. There is no blood test or scan for fibromyalgia itself. Doctors use criteria (updated by the American College of Rheumatology) based on how widespread the pain is and how severe the associated symptoms are, after ruling out other causes such as thyroid problems, inflammatory arthritis, and vitamin deficiencies. The lack of a test is why it is so often dismissed, and why a diagnosis, when it finally comes, is such a relief: it is not that nothing is wrong, it is that the wrong is in the pain system itself. Natasha McGee's plain-language book *Fibromyalgia vs Sciatic Nerve Pain* is one accessible lay introduction to living with both, though for anything clinical your treating team comes first.

## Sciatica and nerve pain: a symptom, not a diagnosis

**Sciatica** is pain that travels along the path of the sciatic nerve, from the lower back or buttock down the leg, often with tingling, numbness or weakness. It is a **symptom**, usually caused by irritation or compression of a nerve root in the lower spine (for example by a disc bulge) or, less often, by the piriformis muscle pressing on the nerve.

Two things worth knowing:
- **Most sciatica settles.** The large majority of cases improve over weeks with movement, time, and simple pain relief. Scans often show disc bulges in people with no pain at all, so an abnormal scan does not always explain the pain, and surgery is the exception, not the rule.
- **Neuropathic pain is different.** Pain from the nerve itself (burning, electric, shooting, pins and needles) is called neuropathic pain and responds to different treatments than ordinary muscle or joint pain. Standard painkillers often work poorly on it; specific nerve-pain medicines sometimes help. This is worth naming to your doctor because it changes the plan.

The **red flags** that mean go to an emergency department now: numbness in the saddle or genital area, loss of bladder or bowel control, or rapidly worsening leg weakness. These are rare but serious.

## How the Australian pain system actually works

Here is the practical path, in order:

1. **Your GP is the hub.** Every pathway starts and returns here. A GP who takes persistent pain seriously is worth changing practices to find.
2. **A chronic disease management plan.** For pain lasting beyond three months, ask your GP about a **GP Management Plan and Team Care Arrangement**. It subsidises a limited number of allied health visits per calendar year through Medicare (for example physiotherapy, exercise physiology, or psychology). It does not cover everything, but it is money most people in pain leave on the table.
3. **Allied health.** Physiotherapists and exercise physiologists for graded movement; psychologists for the very real mental load of chronic pain (not because it is imaginary, but because pain and mood share nervous-system wiring, and a calmer system hurts less).
4. **Pain specialists and multidisciplinary pain clinics.** For complex or severe cases, a GP can refer to a pain medicine specialist or a public pain management program. These programs, which combine medical, physiotherapy and psychological care, have the best evidence for chronic pain. The catch is access: public pain clinic waiting lists can be very long, so ask your GP to refer early rather than as a last resort.
5. **The mental health pathway** runs in parallel: a GP Mental Health Treatment Plan gives subsidised psychology sessions. See the mental health guide on this site.

## Medication: useful, limited, and changing

Medicines have a place, but the honest picture is that no pill fixes chronic pain, and some cause harm over time:

- **Simple analgesics and anti-inflammatories** help some pain, especially flares, but are limited for long-term nerve or widespread pain.
- **Opioids** are now used far more cautiously in Australia after years of evidence that they work poorly for chronic non-cancer pain and carry real risks of dependence and, paradoxically, increased pain sensitivity. Regulations have tightened. If you are on long-term opioids, that is a conversation to have gently and without shame with your doctor, not a reason for panic.
- **Nerve-pain medicines** (certain antidepressants and anticonvulsants used at pain doses) can help neuropathic and fibromyalgia pain for some people. They are trials, not guarantees, and need a doctor's guidance.

## What actually helps most

The strongest evidence points, frustratingly and hopefully, away from the quick fix:

- **Pain education.** Understanding how pain works genuinely reduces it. Start with *Explain Pain* concepts and the free resources from the Australian pain science community.
- **Graded movement and pacing.** Gentle, gradually increasing activity, planned so you do not crash. Boom-and-bust makes chronic pain worse; steady pacing settles the system. Rest is not the cure; graded return to movement is.
- **Sleep.** Poor sleep amplifies pain and pain wrecks sleep. Breaking that loop is high-value. See the sleep guide on this site.
- **Psychological support.** Not to "fix your thinking", but because skills to calm an over-alarmed nervous system (and to carry the load of a disbelieved illness) measurably reduce pain and suffering.
- **The basics**: movement, sunlight, connection, and not facing it alone.

## The vagus nerve and nervous-system regulation: what is real and what is oversold

Because chronic pain, fibromyalgia and dysautonomia all involve a nervous system stuck in "high alert", the **vagus nerve** has become a wellness buzzword. Here is the honest split.

**What is reasonable:** the vagus nerve is the main highway of the "rest and digest" branch of your nervous system. Slow breathing, especially long exhales, gentle movement, cold exposure, humming and singing, and good sleep genuinely shift you toward that calmer state, and a calmer nervous system does tend to hurt less and function better. These cost nothing and are worth doing. Popular introductions such as Will Elledge's *Vagus Nerve* can be a readable starting point for the general idea.

**What is oversold:** "polyvagal theory", the framework behind a lot of vagus-nerve content, is a hypothesis, not established fact, and much of what is sold in its name (special devices, expensive "vagus nerve stimulators" for home use, supplements, courses promising to cure fibromyalgia or trauma by "toning your vagus") runs well ahead of the evidence. Medical vagus nerve stimulation is a real, regulated treatment for specific conditions like some epilepsy, delivered by specialists; the consumer gadgets and programs borrowing the name are a different thing. Keep the free, sensible practices. Keep your wallet closed to anyone promising a cure through your vagus nerve.

## The thing that gets left out: being believed

For a huge number of people, the hardest part of chronic pain is not the pain. It is being doubted, by doctors, by Centrelink, by employers, by family. If that is you: it is not a character flaw to want to be believed, and the disbelief is a documented failure of the system, not evidence that you are exaggerating. Keep your records. Bring a support person to appointments. Find the clinicians who understand modern pain science, because they exist and they will not think you are making it up.

## The one thing to hold onto

Chronic pain is real, it is produced by a real nervous system, and it can change. The most powerful tools are not the ones sold hardest: they are understanding your pain, moving gently and steadily, sleeping, and getting a team around you through your GP. Australia leads the world in exactly this science. Ask your GP for a management plan today, and start with learning how pain actually works. A less frightened nervous system is a less painful one.
"""

# ============================================================
# Write files in the site's single-line JS-string format
# ============================================================
def to_js(slug, body):
    # Escape backslashes, double-quotes, then newlines -> \n (single line)
    s = body.replace('\\', '\\\\').replace('"', '\\"')
    s = s.replace('\r\n', '\n').replace('\n', '\\n')
    return 'window.DOCS=window.DOCS||{};window.DOCS["%s"]="%s";' % (slug, s)

written = []
for slug, body in DOCS.items():
    path = os.path.join(CONTENT, slug + '.js')
    js = to_js(slug, body.strip())
    io.open(path, 'w', encoding='utf-8', newline='').write(js)
    words = len(body.split())
    written.append((slug, words, len(js)))

for slug, words, size in written:
    print('wrote content/%s.js  (%d words, %d bytes)' % (slug, words, size))
