# Roots Grow in the Dark — Library Doc Writing Standard

Set by Kayla, 6 July 2026. **Reframed 14 July 2026** from the "Two Truths" device to the single-spine whistleblower arc (below). Every library doc follows this. The health cluster (Long COVID, Endometriosis/PCOS, Menopause, Breast Implant Illness, Rare Genetics, Dental, Men's Health, Women's Gynaecological Health) is the current exemplar set in this voice.

## Why this exists
The readers distrust both corporate/institutional PR and mainstream media. A doc that reads as institutional defence gets dismissed; a doc that endorses conspiracy is worthless. The job is to record **what people and scientists actually found, what happened to them when they said it, and what turned out to be true anyway.** The information must be CORRECT and grounded in verifiable public records.

## Core angle — the single spine (replaces "Two Truths")
Document the arc, not a balance sheet:

> **what people reported → how it was dismissed or silenced → what is now on the record as established fact → and what is still contested or under study.**

- **Centre the lived / patient / whistleblower experience.** The reports are often how the truth first surfaces (graded exercise harm, pelvic mesh, breast implant illness were all raised by patients before institutions moved).
- **Never both-sides the harm.** Do NOT pair every hard fact with an institutional reassurance as an equal "truth." Progress appears only as hard-won, usually late and partial vindication, not as a counterweight that softens the harm.
- **Keep one honest line throughout:** what is **established** stays clearly separate from what is **still only reported**. That line is the protection against becoming the mirror-image of the thing readers distrust.
- Retired: the "This document holds two truths / Two-truths summary" opening and close. Replaced by a single-arc opening and a **"Where the record stands"** close.

## Verification discipline (added 14 July 2026 — non-negotiable)
A verification process that is *recited* but not *executed* is confidence theatre. Actually verify, or hedge.

- **Primary sources, checked live where the specific can drift.** .gov.au, mbsonline.gov.au, pbs.gov.au, Hansard/aph.gov.au, AIHW / ABS / RBA / ASIC / Treasury / ANAO, Senate and House inquiry reports, court judgments (fedcourt / austlii), TGA, Services Australia, peer-reviewed studies.
- **Confidence tiers.** Tag every specific as one of: *established* (state it), *estimate* (label "around / estimated"), or *needs-live-check* (verify against the source, or hedge to it — never assert).
- **Named traps that MUST be verified, never recalled:**
  - **Medicare / MBS item numbers and PBS listings** (they change; e.g. GP care-plan items 721/723 were *ceased* 1 July 2025 and replaced by GPCCMP 965/967).
  - **"Apology / passed / announced" status claims** (e.g. there was NO 2021 national pelvic-mesh apology; the real one is South Australia, 2025).
  - **Dollar caps, dates of recent policy, prevalence and risk figures, clinic/service counts.**
- **Ship a short "verify before publish" note** for any live-data claims that could not be confirmed.
- Social-media or forum claims are never facts — they go in "Word on the Street".

## Retained principles
- **Multi-Perspective Triangulation.** Contested topics carry the Official/Regulatory, the Academic/Scientific, and the practical Citizen perspective.
- **The "Word on the Street" clause.** Note significant public / lived-experience patterns neutrally ("Many people report…"), clearly SEPARATED from confirmed facts. Do not dismiss legitimate concern; do not elevate unverified claims to the level of documented evidence. This respects people raising issues that may later prove correct while keeping the reported/proven line visible.
- **Document failures FIRST**, then responses and reforms. Name specific cases, inquiries, and court findings. Validate real grievances. Contrast unfalsifiable claims with documented evidence, gently. No rug-pull disclaimers.
- **Never dismiss real suffering.** Neutral, humanist, truth-seeking. Plain language. No partisan slant, no corporate/defensive/gaslighting tone.
- **No em dashes** in anything drafted for Kayla, including these docs.

## Mandatory structure (11-section backbone + State-by-State)
1. **Opening** — single-arc framing (what was reported → dismissed → on the record → still contested), then the honest-line statement. Section-1 heading is a human entry (e.g. "What people reported, and what came of it"). Follow with the **Abbreviation key** table.
2. **What the Condition(s) / Issue Actually Are** — with real-life symptom/experience quotes in a table.
3. **Scale and Impact** — numbers, economic/personal cost, mortality/serious outcomes where relevant (state it honestly, including where the data is not collected).
4. **Diagnosis / Access Pathways** — barriers, misdiagnosis, red flags, gendered/structural dismissal named.
5. **Treatment and Management** — what helps, what harmed, what is overhyped, gaps.
6. **Government Supports** — Medicare/MBS items (verified), PBS, NDIS, DSP/Centrelink, workplace rights, legislation, and the documented reckoning (inquiries, court cases, apologies) where relevant.
7. **Red Flags & Known Gaps** (table) — include a crisis/suicide-risk row with Lifeline 13 11 14 where the audience is people in distress.
8. **Practical Actions Checklist** — "this week / this month", written for an exhausted reader; use `- [ ]` task-list items.
9. **Where the Science and the System Stand** — the corrected mistakes, the inquiries/court cases, the open uncertainties. "We do not yet know" beats a confident single-cause story from any direction.
10. **Word on the Street** — reported patterns, kept clearly separate and labelled as lived experience, not settled fact.
11. **Where to Get Help — State by State** (where relevant) — national resources first, then a state/territory table.
12. **See Also + Last Verified** — sibling `slug.md` cross-links, primary-sources list, and **"Last verified: [Month Year]"**. Cross-reference `dispute-processes` where relevant.

End the doc with a **"Where the record stands"** paragraph before "Last verified".

## Voice check (not a "balance" check)
Before publishing, confirm the doc:
- Leads with what was reported and dismissed, not with institutional framing.
- Centres lived experience without dismissing real suffering.
- Documents the silencing where it happened.
- Keeps "Word on the Street" clearly separated from established fact.
- Is practical and actionable for exhausted readers.
- Has every specific verified or hedged (see Verification discipline).

## Site mechanics
- **Real, verified hyperlinks (required).** Every resource, service, and primary source must be a clickable markdown link `[Name](https://...)` to a **verified** URL, never a bare domain and never a guessed URL (verify it the same way you verify a fact). Prefer linking the org/service NAME over a raw URL. In State-by-State tables, every row links to that state's health department. Helpers: `tools/linkify-health-docs.py` (verified domain/name allow-list) and `tools/fix-state-links.py`.
- **Collapsible headings**: handled by `doc.html`. Each `##` section is a tap-to-toggle accordion, first section open and the rest collapsed, with a Collapse/Expand-all control. Do not hand-build accordions in the markdown.
- **Content format**: `content/<slug>.js` single-line JS string (newlines as `\n`). Generate via a Python writer script with proper escaping; never hand-edit the `.js`.
- **Build**: `tools/build-all.py` then `tools/build-sitemap.py <YYYY-MM-DD>`. Cluster/life-event via `tools/assign-clusters.py` OVERRIDES.
- **Length**: comprehensive but scannable. Plain English, short paragraphs, bold key actions, tables for symptoms/red-flags/actions/supports.

## The one adaptation
The full single-arc frame is for **contested / dismissed / systemic** topics. For pure **how-to / navigation** docs (First Aid, Find a Bulk-Billing GP, Big Words in Plain English) a forced arc is artificial — keep primary sources, plain English, action-first, verification, and "Last verified", but the reported→dismissed→record arc is optional there. When unsure, ask Kayla per-doc.
