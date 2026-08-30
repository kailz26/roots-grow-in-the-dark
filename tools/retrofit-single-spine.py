# -*- coding: utf-8 -*-
"""Retrofit the 8 health docs from the "Two Truths" frame to the single-spine
whistleblower arc: what people reported -> how it was dismissed/silenced ->
what is now on the record -> what is still contested. Centres lived/patient
knowledge; keeps the established-vs-reported honest line; drops the symmetric
"system is also improving" reassurance. Edits the generator .py files in place.
No em dashes."""
import io, os, re

TOOLS = os.path.dirname(__file__)

# Each job: generator file, the raw-string locator that precedes the doc body,
# the new section-1 heading, the new opening, the new closing paragraph.
JOBS = []

def job(fname, locator, heading, opening, closing, extras=None):
    JOBS.append(dict(fname=fname, locator=locator, heading=heading,
                     opening=opening.strip(), closing=closing.strip(),
                     extras=extras or []))

# ---------------------------------------------------------------- long covid
job('write-longcovid-doc.py', 'BODY = r"""',
'## 1. What people reported, and what came of it',
'''For years, people who could not recover after a virus said something was seriously wrong, that rest did not fix it and pushing through made it worse, and they were told they were unfit, anxious, or imagining it. Some doctors listened. Most did not. This document records what patients reported, how it was dismissed, and what has since been proven true anyway.

The pattern here is stark. Patients said graded exercise made them worse; they were disbelieved for years; and in 2021 that treatment was formally withdrawn because they were right. Post-exertional malaise, once waved away, is now the defining feature of the illness. Other parts of the picture, including the full toll of Long COVID and any longer post-vaccination syndromes, are still being counted and still contested.

This document follows the evidence and keeps one honest line: what is **established** is kept clearly apart from what is **still only reported**, because that line is how you tell truth from noise. It is not medical advice. It is a map to help you name what is happening, ask sharper questions, and find the few doors that open.''',
'''**Where the record stands.** Long COVID and ME/CFS are real, physical, disabling conditions that patients described, and were disbelieved about, for years, and the data on their true toll (especially deaths) still barely exists. Some of what patients said is now documented fact, including the harm of graded exercise; other parts are still being fought over. The work is to keep believing people while the evidence catches up to them, and to close the distance between what is known and what people can actually reach.''')

# ------------------------------------------------------------ endometriosis
job('write-womenshealth-docs.py', 'ENDO = r"""',
'## 1. What people reported, and what came of it',
'''For generations, girls and women said their periods were not normal, that the pain doubled them over, ruled their lives, and stole their fertility, and they were told it was just bad periods, or a low pain threshold, or in their heads. Some doctors listened. Most did not, and the average wait for an endometriosis diagnosis is still measured in years. This document records what they reported, how it was dismissed, and what has since been put on the record.

Women named the pain; they were disbelieved; and eventually the country did something almost no other had done, releasing a national action plan and, in 2018, a federal apology for how the system had failed them. Endometriosis, adenomyosis, and PCOS are now recognised conditions, though care and access are still uneven and much of the biology is still unknown.

This document follows the evidence and keeps one honest line: what is **established**, kept clearly apart from what is **still only reported**. It is not medical advice. It is here to help you name what is happening in your body, ask sharper questions, and find the doors that open.''',
'''**Where the record stands.** Endometriosis, adenomyosis, and PCOS are common, serious conditions that women named, and were dismissed about, for years, and the data on their true cost is still thin. Some of what women said is now recognised in a national plan, an apology, and dedicated clinics; other parts, including the biology and the long-term harms, are still being worked out. The work is to keep believing pain the first time it is spoken, and to make the care that exists easy to reach.''')

# ---------------------------------------------------------------- menopause
job('write-womenshealth-docs.py', 'MENO = r"""',
'## 1. What people reported, and what came of it',
'''For decades, women said the years around menopause were doing something real to their bodies and minds, the flushes, the sleepless nights, the brain fog that made them fear dementia, the rage nobody warned them about, and they were told it was just their age, or handed antidepressants, or pushed quietly out of their jobs. Some doctors listened. Most did not. This document records what they reported, how it was dismissed, and what has since been put on the record.

The pattern here includes a scientific wrong turn that women paid for. A misread study in 2002 frightened a generation off hormone therapy that, for most women near menopause, is safe and effective. It took twenty years to correct, and only recently did a Senate inquiry, new PBS medicines, and a Medicare menopause assessment start to catch the system up.

This document follows the evidence and keeps one honest line: what is **established**, kept clearly apart from what is **still only reported**. It is not medical advice. It is here to help you name what is happening, weigh your options, and find care that actually helps.''',
'''**Where the record stands.** Menopause is a universal transition that medicine under-served for decades, denying effective treatment on the strength of one misread study and pushing women out of work in silence, with real long-term costs to hearts, bones, and retirement savings. A Senate inquiry, new PBS and Medicare support, and a corrected understanding of hormone therapy have shifted the ground since 2023. The work is to close the distance between that progress and the woman still being told it is just her age.''')

# ------------------------------------------------------------------- BII
job('write-bii-doc.py', 'BODY = r"""',
'## 1. What people reported, and what came of it',
'''For years, women who became sick after breast implants said so, with crushing fatigue, brain fog, joint pain, rashes, and autoimmune-like flares, and were often told it was in their heads. Some doctors listened. Most did not. This document records what they reported, how it was dismissed, and what has since been proven true anyway.

Some of it is now documented fact. Silicone can slowly **bleed** through even an intact implant shell, and implants can **rupture silently**, with no obvious symptoms. **BIA-ALCL** is a recognised, if rare, cancer linked to certain textured implants, real enough that the regulator pulled products from the market. Explant with full capsulectomy is a legitimate treatment, and many women improve, though recovery is often long and comes in waves. The broader **autoimmune and connective-tissue link remains contested science**: reported by many women, studied with mixed results, and not universally accepted.

This document follows the evidence and keeps one honest line: what is **established**, kept clearly apart from what is **still only reported**, because that is how truth first surfaces and how you tell it from noise. It is not medical advice. It is here to help you understand the real risks, ask sharper questions, and find people who will take you seriously.''',
'''**Where the record stands.** Breast implant illness is real to the many women living it and still unproven as a single disease, while the implant-associated cancer is proven, regulated, and has killed people, and women raised both alarms before the system moved. Silicone gel bleed and silent rupture are documented; the wider autoimmune link is still contested. Australia has acted more decisively than most countries, through regulation, a national registry, and world-leading research. The work is to keep taking symptoms and warning signs seriously the first time, and to close the cost gap that traps women who simply want their implants out.''',
extras=[
  # Section 2: add gel bleed / rupture after the BIA-SCC paragraph
  ('**BIA-SCC** is a much rarer cancer found in the capsule around an implant, recognised internationally only recently. It is uncommon, but it is another reason new or late swelling should always be checked.',
   '**BIA-SCC** is a much rarer cancer found in the capsule around an implant, recognised internationally only recently. It is uncommon, but it is another reason new or late swelling should always be checked.\n\n**Gel bleed and rupture** are separate, physical issues worth knowing about. Silicone can slowly **bleed** (diffuse) through even an intact implant shell over time, and implants can **rupture**, sometimes **silently**, with no obvious symptoms at all. Silent rupture is why some guidance suggests monitoring older implants with ultrasound or MRI, rather than assuming that feeling fine means nothing is wrong.'),
  # Section 7: red-flag row for silent rupture
  ('| A lump near an implant, years after surgery | Should never be assumed benign | Get it investigated promptly |',
   '| A lump near an implant, years after surgery | Should never be assumed benign | Get it investigated promptly |\n| Older implants, never re-checked | Silent rupture and gel bleed can be symptomless | Ask about ultrasound or MRI monitoring, especially for older implants |'),
  # Section 9: autoimmune-specific contested paragraph
  ('**Newer cancers, newer vigilance.**',
   '**The autoimmune question, specifically.** Whether silicone implants can trigger autoimmune or connective-tissue disease (an idea sometimes called ASIA) has been studied for decades with genuinely mixed results. Some large studies found no clear link; some found a small association for particular conditions; and many women report autoimmune-type illness that eased after explant. It is not settled either way, and honest care says so, rather than promising certainty in either direction.\n\n**Newer cancers, newer vigilance.**'),
  # Section 10: word-on-the-street autoimmune bullet
  ('- **The information gap.** Many report never being warned about BIA-ALCL, and not knowing what type of implant they had.',
   '- **The autoimmune pattern.** Many women report autoimmune-type illness (flares, joint pain, new sensitivities) that they connect to their implants and that eased after explant. The research is mixed and the link is unproven, and this is recorded as widely reported experience, not established fact.\n- **The information gap.** Many report never being warned about BIA-ALCL, and not knowing what type of implant they had.'),
])

# --------------------------------------------------------------- rare genetics
job('write-health-batch2.py', 'DOCS[\'rare-genetics\'] = r"""',
'## 1. What families reported, and what came of it',
'''For years, parents said something was different about their child and that no one could tell them what, and they were told they were anxious, or overreacting, or that it was just developmental delay, while they moved from specialist to specialist without an answer. Some clinicians listened. Most had never seen the condition. This document records what families reported, how it was dismissed, and what genomic medicine can now put on the record.

The shared experience is the **diagnostic odyssey**: years, sometimes decades, before a rare condition is named, because each one is so rare that almost no clinician recognises it. What has changed is real. Whole-genome sequencing can now end an odyssey in a single test, Australia has strong genomics programs and a national rare-disease plan, and funded carrier screening and a coming ban on genetic discrimination are catching the system up. Much still has no cure, only management.

This document follows the evidence and keeps one honest line: what is **established**, kept clearly apart from what is **still only reported**. It is not medical advice. It is here to help you push for a diagnosis, understand the tests, and find the supports that exist.''',
'''**Where the record stands.** Rare genetic conditions are common in total, often devastating, frequently undiagnosed for years, and still poorly counted, especially the deaths of children. Genomics, funded carrier screening, a national plan, and a coming ban on genetic discrimination are real progress that families fought for. The work is to shorten the odyssey, fund the tests and therapies evenly, and never again leave a family alone with a name and no support.''')

# ------------------------------------------------------------------- dental
job('write-health-batch2.py', 'DOCS[\'dental-health\'] = r"""',
'## 1. What people found, and what it costs them',
'''For as long as Medicare has existed, Australians have said the same thing about the dentist: they cannot afford it, so they go only when it is agony. That was never hidden. It has been documented for decades, and still dental sits outside Medicare, so cost and years-long waitlists lock millions out. This document records what people experience, why the system is built this way, and what help actually exists.

The pattern here is a **designed gap** rather than a silenced discovery. When Medicare began in 1984 it left most dental care out, and every attempt to close that gap since has been created and then cut. The harm is not contested: untreated teeth feed heart disease and diabetes, and infection can turn dangerous. What has changed is that putting dental into Medicare is now a serious national debate rather than a fringe idea.

This document keeps one honest line: what is **established**, kept clearly apart from what is **still only reported**. It is not dental advice. It is here to help you find the help that exists and understand why it is so hard.''',
'''**Where the record stands.** Dental care sits outside Medicare, so cost and waitlists lock millions of Australians out, and untreated mouths quietly harm whole bodies. This is a documented, designed gap, not a mystery. Real help exists and is under-used, and putting dental into Medicare is now a serious national debate. The work is to use every door open today, and to close the 1984 gap for good.''')

# ---------------------------------------------------------------- men's health
job('write-health-batch2.py', 'DOCS[\'mens-health-issues\'] = r"""',
'## 1. What men face, and what the silence costs',
'''Men in Australia die younger, take their own lives about three times as often as women, and reach the health system later, when problems are harder to fix, and for a long time the response was that this was just how men are. Men were told, and told themselves, to toughen up and say nothing. This document records what men actually face, what that silence costs, and what genuinely helps.

The pattern here is **under-service hiding behind stoicism**. Most people who die by suicide in Australia are men, yet men's mental-health support still does not match that scale. Prostate, testicular, and bowel cancers are common and often very treatable, yet men reach care late. What has changed is real: a national men's health strategy, Movember-funded research, and Men's Sheds have started to shift both the services and the culture.

This document keeps one honest line: what is **established**, kept clearly apart from what is **still only reported**. It is not medical advice. It is here to name what men face and point to help that works.''',
'''**Where the record stands.** Australian men die younger and by suicide far more often, reach care late, and stay under-served in mental health, largely because of a culture that told them to tough it out. A national strategy, real research, Men's Sheds, and better cancer awareness are genuine progress. The work is to get men through the door earlier, and to match men's mental-health support to the scale of the loss.''')

# ------------------------------------------------------- women's gynae (broader)
job('write-health-batch2.py', 'DOCS[\'womens-gynae-health\'] = r"""',
'## 1. What people reported, and what came of it',
'''Beyond the conditions that finally get talked about, women have long reported another layer of gynaecological problems, fibroids, prolapse, incontinence, vulval and bladder pain, recurrent infection, heavy bleeding, and been told it was normal, embarrassing, or imaginary. Some doctors listened. Most did not. This document records what women reported, how it was dismissed, and what the pelvic-mesh disaster forced onto the record.

The pattern is written most clearly in **mesh**. Women said the implants marketed to fix prolapse and incontinence were destroying them; they were disbelieved for years; and then a Senate inquiry, a court finding against the manufacturer, and a national apology said they had been right all along. The rest of this layer, common and treatable, is still held back mostly by shame and silence rather than by any lack of effective care.

This document follows the evidence and keeps one honest line: what is **established**, kept clearly apart from what is **still only reported**. It is not medical advice. It is here to name what is happening and find care that takes it seriously.''',
'''**Where the record stands.** A whole layer of women's gynaecological health, fibroids, prolapse, incontinence, vulval and bladder pain, recurrent infection, and heavy bleeding, stays hidden by shame and dismissal, and the mesh disaster showed the cost of not believing women. A landmark inquiry, court findings, an apology, and genuinely effective care have shifted the ground. The work is to treat this layer as medical rather than embarrassing, and to make the care that already works easy to reach.''')


def transform(fname, locator, heading, opening, closing, extras):
    path = os.path.join(TOOLS, fname)
    text = io.open(path, encoding='utf-8').read()
    i = text.find(locator)
    if i < 0:
        print('  LOCATOR NOT FOUND in %s: %s' % (fname, locator)); return text, False
    start = i + len(locator)
    end = text.find('"""', start)
    content = text[start:end]

    # opening: from "## 1. Two truths" up to (not incl.) "**Abbreviation key**"
    new_content, n1 = re.subn(
        r'## 1\. Two truths.*?\n\n\*\*Abbreviation key\*\*',
        lambda m: heading + '\n\n' + opening + '\n\n**Abbreviation key**',
        content, count=1, flags=re.DOTALL)
    # closing: the "**Two-truths summary.** ..." paragraph before "**Last verified:"
    new_content, n2 = re.subn(
        r'\*\*Two-truths summary\.\*\* .*?\n\n(?=\*\*Last verified:)',
        lambda m: closing + '\n\n',
        new_content, count=1, flags=re.DOTALL)

    n3 = 0
    for old, new in extras:
        if old in new_content:
            new_content = new_content.replace(old, new, 1); n3 += 1
        else:
            print('  EXTRA NOT FOUND in %s: %s...' % (fname, old[:50]))

    text = text[:start] + new_content + text[end:]
    io.open(path, 'w', encoding='utf-8', newline='').write(text)
    return text, (n1 == 1 and n2 == 1 and n3 == len(extras))


by_file = {}
for j in JOBS:
    ok = transform(**j)[1]
    by_file.setdefault(j['fname'], [])
    print('%-32s %-30s opening+closing%s' % (
        j['fname'], j['locator'][:28], ' + extras OK' if ok else ' *** CHECK ***'))
print('\nDone. Re-run the generator scripts to rebuild the .js files.')
