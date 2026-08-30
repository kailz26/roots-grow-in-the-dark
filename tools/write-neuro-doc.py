# -*- coding: utf-8 -*-
"""neurodivergence (NEW) — umbrella tying autism + ADHD + AuDHD together, adding
masking, burnout, and the neurodiversity-affirmative view. Complements the
existing focused adhd-australia + autism-australia docs (cross-links, no repeat).
Single-spine standard, real links, no em dashes. Verified live: adult dx waits
12-18mo/~$1000-1400, NSW 2-stage GP pathway (Stage 2 ~mid-late 2026), QLD slower;
free screeners ASRS/AQ-10/RAADS-R (screening not diagnosis); NDIS autism L2/L3
auto-eligible, L1 functional, ADHD not listed, Oct 2024 reforms functional-impact."""
import io, os
CONTENT = os.path.join(os.path.dirname(__file__), '..', 'content')

def to_js(slug, body):
    s = body.strip().replace('\\', '\\\\').replace('"', '\\"')
    s = s.replace('\r\n', '\n').replace('\n', '\\n')
    return 'window.DOCS=window.DOCS||{};window.DOCS["%s"]="%s";' % (slug, s)

DOCS = {}

DOCS['neurodivergence'] = r"""# Neurodivergence: Autism, ADHD, and AuDHD, in Plain Language

For generations, neurodivergent people were called lazy, difficult, dreamy, too much, too sensitive, or just plain naughty. Children were punished for the way their brains work. Adults were told to try harder, sit still, make more eye contact, stop fidgeting, stop overthinking. Most of all, they learned to hide, to perform a version of themselves that looked "normal," at enormous private cost. We now understand something better: these are differences in how a brain is wired, not defects, not diseases, and not anyone's fault. With understanding and the right support, neurodivergent people do not just cope, they thrive. This guide explains autism, ADHD, and the two together (AuDHD) in plain words, from a neurodiversity-affirmative view, and gives you the honest picture of getting support in Australia.

**If you are struggling right now, you are not alone.** Neurodivergent people face higher rates of anxiety, depression, and burnout, often from a lifetime of being misunderstood, not from being neurodivergent itself. For free, confidential support: **Lifeline on 13 11 14**, **Beyond Blue on 1300 22 4636**, and **13YARN on 13 92 76** (First Nations). In an emergency, call 000.

**Abbreviation key**
- **ND**: neurodivergent, a brain that works differently from the "typical"
- **ADHD**: Attention Deficit Hyperactivity Disorder
- **AuDHD**: having both autism and ADHD
- **ASD**: Autism Spectrum, the clinical term; many autistic people simply say "autistic"
- **RSD**: Rejection Sensitive Dysphoria, an intense reaction to perceived rejection, often described in ADHD
- **NDIS**: National Disability Insurance Scheme
- **GP**: general practitioner (your regular doctor)

## 1. What neurodivergent people were told, and what we now know

The old story was that there was one right kind of brain, and everything else was a fault to be corrected. Kids who could not sit still were "disruptive." Kids who lined up their toys and hated loud rooms were "odd." Girls who daydreamed and people-pleased were simply "shy" or "away with the fairies," and slipped through completely.

The new understanding, called **neurodiversity**, is that human brains naturally vary, the way heights or personalities vary, and that autistic and ADHD brains are a normal part of that range. They come with real strengths and real challenges. The goal is not to make a neurodivergent person pretend to be neurotypical. It is to understand how their brain actually works and build a life that fits it.

## 2. What "neurodivergent" means

"Neurodivergent" is an umbrella word for brains that work differently from the typical, most often autism and ADHD, but also things like dyslexia and dyspraxia. "Neurotypical" describes brains that fit the usual mould.

Two things worth knowing:

- **Language is personal.** Many autistic adults prefer "autistic person" (identity-first) rather than "person with autism," because it is part of who they are, not an add-on. Many say "ADHDer." Ask people what they prefer, and follow their lead.
- **The affirmative view.** This guide takes a neurodiversity-affirmative approach: neurodivergence is a difference to understand and support, not purely a disorder to fix. That does not mean pretending the hard parts away. It means holding both the strengths and the struggles as true at once.

## 3. Autism

Autism is a lifelong way of experiencing the world. It commonly shows up as:

- **Communicating and socialising differently:** finding small talk and unwritten social "rules" confusing or exhausting, taking things literally, being very direct.
- **Sensory differences:** lights, sounds, textures, and crowds can be overwhelming or even painful, while some sensations are soothing. **Stimming** (rocking, hand movements, repeating sounds) is a natural way to self-regulate.
- **A need for predictability:** routines and sameness feel safe, and sudden change can be genuinely distressing.
- **Deep, focused interests:** intense passion for particular topics, which is a strength, not a symptom to be discouraged.

It is a spectrum, which does not mean a straight line from "a little" to "a lot," but a mix where each person is strong in some areas and needs support in others. And it is worth saying plainly, because parents are still made to feel guilty: **autism is not caused by vaccines or by parenting.** The study that started the vaccine myth was found to be fraudulent and was withdrawn. You did not cause this, and neither did a needle. Autism has been there from the start, and it is part of who your child is.

## 4. ADHD

ADHD is less a "deficit of attention" and more a **difference in how attention and motivation are regulated**. The attention is there, it just does not switch on and off to order. Common experiences:

- **Attention that will not be forced,** paired with **hyperfocus**, the ability to disappear into something interesting for hours.
- **Executive function challenges:** trouble starting tasks, planning, organising, remembering, and judging time (often called "time blindness").
- **Impulsivity and restlessness,** which in adults, and especially in women, is often felt as an inner engine that will not idle, rather than obvious hyperactivity.
- **Big, fast emotions,** including what many describe as **Rejection Sensitive Dysphoria**: a wave of pain at feeling criticised or left out. It is not an official diagnosis, but it is a very real experience for many.

ADHD in adults is frequently missed, and girls and women are missed most of all, because they tend to daydream quietly rather than bounce off the walls.

## 5. AuDHD: both at once

Having **both autism and ADHD** is common, and it has its own name now, AuDHD. It can feel like an internal tug-of-war: the autistic part craves routine and sameness, while the ADHD part craves novelty and gets bored. One part wants the plan, the other keeps changing it. This is confusing to live with and easy to miss, because the two can mask each other, the ADHD impulsivity hiding the autistic need for structure, and the other way around. If you have always felt like two contradictory people in one body, this may be why.

## 6. Masking, and burnout

**Masking** is the exhausting work of hiding your neurodivergent traits to seem "normal": forcing eye contact, scripting conversations in advance, suppressing stims, copying other people's mannerisms. Many neurodivergent people, especially women and anyone diagnosed late, have masked so long and so well that they lost track of who they are underneath. Devon Price's book *Unmasking Autism* speaks to exactly this.

Masking has a cost, and the cost is **burnout**: a deep exhaustion, loss of skills you used to have, and a shutdown of your ability to cope, from running your nervous system in performance mode for too long. Autistic burnout is real and can take a long time to recover from. The way out is not more masking. It is understanding, rest, and building a life where you are allowed to be yourself.

This is also why a **late diagnosis** so often brings two feelings at once: grief for the years spent believing you were broken, and deep relief at finally having an explanation that was never "you are the problem."

## 7. Strengths and challenges, honestly

The affirmative view is not toxic positivity. It does not pretend the hard parts do not exist. It holds both.

- **Real strengths** many neurodivergent people share: intense focus and passion, creativity, spotting patterns others miss, deep honesty, a strong sense of fairness, thinking differently in ways the world badly needs.
- **Real challenges** that also deserve support: sensory overwhelm, executive function, exhaustion, anxiety, and navigating a world built for a different kind of brain.

Both lists are true. A neurodivergent person is not a bundle of deficits, and they are also not a superhero who needs no help. They are a person whose brain has a shape, like everyone's.

## 8. Getting diagnosed in Australia, the honest picture

This is the part nobody sugar-coats well, so here it is straight.

**It is hard to access.** A private adult assessment with a psychiatrist or psychologist often means a **wait of 12 to 18 months**, longer in the regions, and a **cost commonly around 1,000 to 1,400 dollars or more**. Public options exist but waits are long. This is a real injustice, and it is not your fault if it is out of reach.

**The rules are changing, state by state.** Because of these delays, reforms are underway to let trained GPs play a bigger role. In New South Wales, a two-stage pathway began in September 2025: first, trained GPs can continue a psychiatrist's ADHD prescription, and a later stage (expected mid to late 2026) is planned to let them diagnose and start medication themselves. Queensland has a similar but slower rollout. There is still no single national standard, so what is possible depends on where you live and on finding a GP who has done the training.

**Free self-screeners can be a useful first step, but they are not a diagnosis.** The **ASRS** (for ADHD), and the **AQ-10** and **RAADS-R** (for autism) are free, validated screening questionnaires. A high score is a reason to seek a proper assessment, not a diagnosis in itself, and scores can be raised by anxiety, depression, or trauma rather than neurodivergence. Treat them as a signpost, never the destination.

**Do you even need a formal diagnosis?** For many adults, self-identification is valid and enough for self-understanding and self-compassion. A formal diagnosis matters most when you need medication, NDIS access, or formal adjustments at work or study. It is a personal choice, and either path is legitimate.

## 9. Support, adjustments, and the NDIS

**The NDIS.** Access here is uneven and worth understanding. An **autism Level 2 or Level 3** diagnosis generally meets the access criteria automatically. **Level 1** autism means you must show how it affects daily life. **ADHD on its own is not on the NDIS lists** and rarely qualifies by itself, though it can form part of a functional-impairment case. Since the reforms of October 2024, the NDIS looks less at the label and more at **functional impact** for everyone, so good documentation matters. See `ndis` for how to apply, plan, and appeal.

**Adjustments at work and study.** You have a right to reasonable adjustments under disability discrimination law: flexible hours, quiet spaces, written instructions, extra time, noise-cancelling headphones, and more. You do not always need a formal diagnosis to ask for what helps.

**Practical strategies that help.** External structure (lists, alarms, visual planners, body-doubling), breaking tasks into tiny steps, managing your sensory environment, protecting sleep and downtime, and self-regulation tools (many of the same nervous-system practices in `trauma-and-recovery`). The goal is to work with your brain, not against it.

## 10. Where the record stands

The shift here has been fast and real. In a single generation, autism and ADHD have moved from "naughty" and "defective" toward being understood as natural variations of the human mind, the neurodiversity-affirmative view is now mainstream in much of the field, and a wave of adults, especially women missed as children, are finally getting answers.

**What is still hard, and still argued about.** Diagnosis is expensive and slow, which locks many people out. There is a lazy backlash that says "everyone is a bit ADHD now," which dismisses real struggle. There are genuine debates about identity versus disorder, about self-diagnosis, and about where support should be aimed. And services have not caught up with the demand the new understanding uncovered.

**Where the record stands.** People spent their lives being told they were lazy, rude, broken, or not trying hard enough, when the truth was simply that their brains were built differently and the world was not built for them. Naming that is not an excuse, it is a key. It turns "what is wrong with me" into "this is how I work, and here is what I need." That change, from shame to understanding, is quietly giving a lot of people their lives back.

## See also, and last verified

**See also in this folder**
- `adhd-australia` (the focused ADHD guide: diagnosis, treatment, school and work)
- `autism-australia` (the focused autism guide)
- `trauma-and-recovery` (trauma and the nervous system, which often sit alongside neurodivergence)
- `mental-health` (crisis lines, the Medicare pathway, choosing a therapist)
- `narcissistic-abuse-recovery` (neurodivergent people are often targeted by controlling people)
- `ndis` and `sleep-health`

**Primary sources to check for the current position**
- NDIS access and autism, [ndis.gov.au](https://www.ndis.gov.au)
- Reframing Autism and the neurodiversity-affirmative movement, [reframingautism.org.au](https://reframingautism.org.au)
- ADHD Australia and the Australian ADHD Professionals Association, [adhdaustralia.org.au](https://www.adhdaustralia.org.au) and [aadpa.com.au](https://aadpa.com.au)
- Amaze (autism information, Victoria and national), [amaze.org.au](https://www.amaze.org.au)

**Last verified:** July 2026
"""

for slug, body in DOCS.items():
    path = os.path.join(CONTENT, slug + '.js')
    io.open(path, 'w', encoding='utf-8', newline='').write(to_js(slug, body))
    print('wrote content/%s.js (%d words)' % (slug, len(body.split())))
