# -*- coding: utf-8 -*-
"""trauma-and-recovery (NEW) — in-depth trauma guide from the MENTAL HEALTH HELP
shelf + 3 BPD books folded in as a section (per Kayla). Single-spine standard,
honest evidence tiers, nervous-system material handled 'honest and validating'
(polyvagal contested / practices useful), real links, no em dashes.
Verified live: C-PTSD ICD-11 not DSM-5; polyvagal contested (Grossman et al vs
Porges, impasse) but clinically useful; Blue Knot 1300 657 380; Phoenix Australia;
BPD services Spectrum/Project Air/Aus BPD Foundation; DBT strong evidence for BPD."""
import io, os
CONTENT = os.path.join(os.path.dirname(__file__), '..', 'content')

def to_js(slug, body):
    s = body.strip().replace('\\', '\\\\').replace('"', '\\"')
    s = s.replace('\r\n', '\n').replace('\n', '\\n')
    return 'window.DOCS=window.DOCS||{};window.DOCS["%s"]="%s";' % (slug, s)

DOCS = {}

DOCS['trauma-and-recovery'] = r"""# Trauma, the Nervous System, and Recovery

For most of history, people carrying the weight of terrible things were told to pull themselves together. Get over it. It is in the past. Stop dwelling. Trauma was read as weakness of character, a failure of willpower. We now understand something very different: trauma is not a flaw in you, it is a normal response of the body and the nervous system to something overwhelming, and it can be healed. This guide is about what trauma actually is, why it lives in the body, and the paths back to feeling safe, the ones that are well proven, and the ones that are promising but still being tested. It holds one steady line: your reactions make sense, and healing is real.

**If you are in danger right now, call 000.** For free, confidential, 24 hour support: **Lifeline on 13 11 14** (crisis and suicide), **1800RESPECT on 1800 737 732** (family violence and sexual assault), and **13YARN on 13 92 76** (First Nations). For childhood and complex trauma, the **Blue Knot Helpline on 1300 657 380** (9am to 5pm, 7 days). If you need to leave this page quickly, use the **Quick Exit** button, or press Escape twice.

**Abbreviation key**
- **PTSD**: Post-Traumatic Stress Disorder
- **C-PTSD**: Complex PTSD, from prolonged or repeated trauma
- **BPD**: Borderline Personality Disorder (also called Emotionally Unstable Personality Disorder)
- **DSM-5 / ICD-11**: the two main manuals used to define diagnoses (American, and the World Health Organization's)
- **CBT / DBT / ACT / EMDR**: common evidence-based therapies, explained below
- **GP**: general practitioner; **MHTP**: Mental Health Treatment Plan, the Medicare pathway to therapy

## 1. What people carried, and how it got dismissed

Soldiers came home from wars and could not sleep, and were called cowards. Children grew up in frightening homes, learned to survive it, and were told as adults that it "wasn't that bad." People who lived through assault, accidents, disasters, medical harm, and years of control were expected to simply move on, and when they could not, they were treated as weak, dramatic, or broken.

The truth is the opposite. What looks like weakness is the nervous system doing exactly what it is built to do: protecting you from a threat it has not yet been told is over. That understanding is not soft. It is the foundation of modern trauma care, and it is why the work is not "toughen up," but "help the body learn it is safe now."

## 2. What trauma actually is

Trauma is not the event itself. It is what the event did to your nervous system, and whether you were able to move through it or got stuck in it. Two people can go through the same thing and be affected completely differently. That is not about strength. It is about what support you had, what else you were carrying, and how your body coped in the moment.

It comes in more than one shape:

- **Acute trauma**, from a single overwhelming event: a crash, an assault, a disaster, a sudden loss.
- **Chronic trauma**, from something repeated: ongoing violence, bullying, or abuse.
- **Complex or developmental trauma**, from prolonged harm, often in childhood, often by the very people who were meant to keep you safe.

There is also a useful distinction between "big-T" trauma (the obvious, life-threatening kind) and "little-t" trauma (a steady drip of smaller wounds, humiliation, neglect, instability, that add up to something just as real).

**PTSD and Complex PTSD.** Post-Traumatic Stress Disorder is the recognised diagnosis for the aftermath of trauma: flashbacks, nightmares, being constantly on edge, and avoiding reminders. There is an honest wrinkle worth knowing. **Complex PTSD**, which adds deep problems with managing emotions, a harsh negative self-image, and difficulty in relationships, is a formal diagnosis in the World Health Organization's manual (the **ICD-11**), but it is **not** a separate diagnosis in the American manual (the DSM-5), which folds it into PTSD. That is why many survivors of long-term abuse feel that "PTSD" does not quite describe them. It often does not. If that is you, the term you may be looking for is complex trauma, and it is real, even where one manual has not caught up.

## 3. Why it lives in the body

When your brain senses danger, it does not stop to think. It acts, through the body, in one of four ways: **fight, flight, freeze, or fawn** (fawn is appeasing the threat to survive it, which is very common in people who grew up walking on eggshells). These are automatic and fast, and they are meant to switch off once the danger passes.

Trauma is, in a sense, that switch getting stuck. The body stays braced. This is where the popular phrase "the body keeps the score" comes from (the title of Bessel van der Kolk's well-known book). You might live in **hyperarousal**, wired, panicky, unable to rest, or swing into **hypoarousal**, numb, foggy, shut down, or bounce between the two. A helpful idea here is the **window of tolerance** (from psychiatrist Dan Siegel): the zone where you can feel your feelings without being flooded or going numb. Trauma narrows that window. Healing widens it again.

None of this is you being dramatic or broken. It is biology. And biology can be worked with.

## 4. The nervous system and regulation: what helps, and what is still argued about

Here is a topic where honesty matters, because it is everywhere in wellness books and it is a genuine mix of the real and the overstated.

A lot of trauma healing today talks about **regulating the nervous system**, and about the **vagus nerve** and **polyvagal theory** (the idea, from Stephen Porges, that different branches of the vagus nerve run our states of safety, danger, and shutdown). The plain truth is two things at once:

- **The practices genuinely help many people.** Slow breathing with a long exhale, humming or singing, cold water on the face, gentle movement, orienting to your surroundings, feeling your feet on the floor: these calm the body for a lot of people, and there is nothing woo about trying them. If they help you feel steadier, that is real and worth doing.
- **The grand theory behind them is scientifically contested.** A large group of researchers has argued that the core neuroscience of polyvagal theory does not hold up, and that it should not be taught as established fact. Porges disputes this, and the debate is at a standstill. What survives the argument is this: the *language* of safety and regulation, and the *practices*, have real clinical value, even if the exact mechanism is not settled.

So use what calms you, freely and without guilt. Just hold it the honest way: **these are tools for regulation, alongside proper care, not a cure on their own**, and be wary of anyone selling a "vagus nerve hack" as a fix for serious trauma. The same goes for breathwork and somatic practices: helpful for many, not a replacement for treatment when trauma is severe.

## 5. The therapies that help, most proven first

You do not have to know these by heart. This is a map so you can ask for the right thing and recognise it when it is offered.

**Strongest evidence for trauma and PTSD:**
- **Trauma-focused CBT** (Cognitive Behavioural Therapy), including **Cognitive Processing Therapy** and **Prolonged Exposure**: structured ways of safely processing the memory and the beliefs it left behind.
- **EMDR** (Eye Movement Desensitisation and Reprocessing): using side-to-side eye movements or taps while recalling the memory, to help the brain file it as past. It is recommended in Australia's national PTSD guidelines.

**Strong general evidence:**
- **CBT** for anxiety and depression, **DBT** (Dialectical Behaviour Therapy) for intense emotions and self-harm, and **ACT** (Acceptance and Commitment Therapy) for living by your values alongside hard feelings.

**Promising and widely valued, but still being proven:**
- **Somatic approaches** (Somatic Experiencing, Sensorimotor Psychotherapy), **Internal Family Systems** ("parts" work, from Richard Schwartz's *No Bad Parts*), and developmental-trauma models like **NARM**. Many people and therapists find these powerful, and the evidence is growing, but it is not yet as settled as the therapies above. Treat them as good complements, chosen with a qualified therapist, not as proven stand-alone cures.

The single most important factor in any of these is not the brand. It is whether you feel safe with the person. You are allowed to try someone, and to leave and try another, until you do.

A word on the popular voices in this space. Books like van der Kolk's *The Body Keeps the Score* and Gabor Mate's *The Myth of Normal* have helped millions feel understood, and their core message, that trauma is a response and not a defect, is sound and humane. Some of their broader claims (for example, that trauma explains most physical illness) go further than the evidence, so read them for the compassion and the framing, and keep the firm, proven care as your foundation.

## 6. When it is Borderline Personality Disorder

Some people who lived through early trauma end up with a pattern that has one of the most stigmatised names in mental health: **Borderline Personality Disorder** (increasingly called Emotionally Unstable Personality Disorder). It deserves to be said plainly and kindly, because the stigma does real harm.

BPD is marked by very intense emotions that rise fast and take a long time to settle, a deep fear of being abandoned, unstable and stormy relationships, a shaky sense of who you are, impulsive behaviour, and sometimes self-harm or suicidal feelings. The classic book title, *I Hate You, Don't Leave Me*, captures the push-and-pull of it. It is far more often diagnosed in women, and that label has too often been used to dismiss women who are, underneath, carrying untreated trauma. Most people with BPD have a history of childhood trauma, neglect, or having their feelings constantly invalidated.

Here is the part that matters most: **BPD is very treatable, and people recover.** The strongest-evidence treatment is **DBT** (Dialectical Behaviour Therapy), built specifically for it, which teaches concrete skills for riding out big emotions. **Schema therapy** and **mentalisation-based therapy** also help. This is not a life sentence, and it is not a character flaw. It is a survivable, treatable response to pain.

In Australia, specialist help includes **[Spectrum](https://www.spectrumbpd.com.au)** (Victoria's statewide personality disorder service), the **[Project Air Strategy](https://www.uow.edu.au/project-air/)** (NSW, with free skills resources), and the **[Australian BPD Foundation](https://www.bpdfoundation.org.au)** (national information, coping skills, and support). Your GP can refer you toward DBT through a Mental Health Treatment Plan.

## 7. Things you can do today

None of these replace therapy for serious trauma, but they help you cope and widen your window of tolerance while you get support.

- **Grounding when you are flooded:** name five things you can see, four you can hear, three you can touch, two you can smell, one you can taste. It pulls you back into the present.
- **The long exhale:** breathe in for four, out for six or more. A longer out-breath is one of the fastest ways to signal safety to the body.
- **Cold water** on your face or wrists can settle a spinning system.
- **Move:** walking, shaking out your hands, stretching. Trauma is stored energy, and gentle movement helps discharge it.
- **Anchor the basics:** sleep, food, routine, and daylight are not trivial. A regulated body starts with a rested one (see `sleep-health`).
- **Reach one person.** Isolation deepens trauma. Connection, even a little, is medicine.
- **Be patient and kind with yourself.** Healing is not linear. A hard day is not a relapse, it is a wave.

## 8. Getting real help in Australia

**Start here, free and confidential, any time**
- **Lifeline**, [lifeline.org.au](https://www.lifeline.org.au) or 13 11 14, crisis and suicide support.
- **Blue Knot Helpline**, [blueknot.org.au](https://blueknot.org.au) or 1300 657 380, specialist support for childhood and complex trauma.
- **1800RESPECT**, [1800respect.org.au](https://www.1800respect.org.au) or 1800 737 732, for trauma from family violence or sexual assault.
- **Beyond Blue**, [beyondblue.org.au](https://www.beyondblue.org.au) or 1300 22 4636, and **13YARN** on 13 92 76 for First Nations support.

**The Medicare pathway.** Your GP can write a **Mental Health Treatment Plan**, giving you up to **10 subsidised sessions** a year with a psychologist or eligible therapist. Ask specifically for someone **trauma-informed**, and if BPD is in the picture, ask about **DBT**. See `mental-health` for the full walk-through, and [Phoenix Australia](https://www.phoenixaustralia.org), the national centre for post-traumatic mental health, for trustworthy information and the Australian PTSD guidelines.

**Free and low-cost.** Community health centres, [headspace](https://www.headspace.org.au) for ages 12 to 25, university psychology clinics, and Blue Knot's fact sheets. If money is part of the stress, a free financial counsellor can help (see `financial-counselling`).

## 9. Where the record stands

The change here has been quiet but enormous. Within a couple of generations, trauma has gone from a mark of weakness to a recognised, treatable injury of the nervous system, and "trauma-informed care" is now the stated approach across hospitals, schools, courts, and community services. The World Health Organization has formally recognised complex trauma. There are proven therapies, specialist services, and real recovery.

**What is still contested.** The science of the nervous system is younger than the confidence of some who sell it, so polyvagal theory and many "somatic" and vagus-nerve claims remain debated, useful in practice, shaky as settled science. The word "trauma" itself has been stretched, in pop culture, to cover almost any bad experience, which can blur the serious, diagnosable condition into everyday hurt. And access remains unequal: the best trauma therapy is often expensive or has long waits, which is its own injustice.

**Where the record stands.** People said, for a very long time, that they could not just get over it, and they were told that was a failing. We now know their bodies were telling the truth. The nervous system that would not settle was not broken, it was still trying to protect them. The work, and the hope, is that healing is genuinely possible, that it is happening for people every day, and that no one should have to carry it alone or be shamed for carrying it at all.

## See also, and last verified

**See also in this folder**
- `narcissistic-abuse-recovery` (trauma from abuse and coercive control)
- `mental-health` (crisis lines, the Medicare pathway, choosing a therapist)
- `neurodivergence` (trauma often sits alongside autism and ADHD)
- `manipulation-and-gaslighting` and `grief` (related wounds)
- `chronic-pain-fibro`, `burnout`, and `sleep-health` (how the body carries stress)
- `suicide-support` (if things feel unbearable)

**Primary sources to check for the current position**
- Blue Knot Foundation, National Centre for Complex Trauma, [blueknot.org.au](https://blueknot.org.au)
- Phoenix Australia, national PTSD guidelines, [phoenixaustralia.org](https://www.phoenixaustralia.org)
- Australian BPD Foundation, [bpdfoundation.org.au](https://www.bpdfoundation.org.au)
- Project Air Strategy for Personality Disorders, [uow.edu.au/project-air](https://www.uow.edu.au/project-air/)
- World Health Organization ICD-11 (for complex PTSD), [who.int](https://www.who.int)

**Last verified:** July 2026
"""

for slug, body in DOCS.items():
    path = os.path.join(CONTENT, slug + '.js')
    io.open(path, 'w', encoding='utf-8', newline='').write(to_js(slug, body))
    print('wrote content/%s.js (%d words)' % (slug, len(body.split())))
