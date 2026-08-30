"""Rewrite visa-basics.js with FIRST STEPS pattern - focused on the
timing gotchas that trip up applicants (police check validity, medical
validity, English test validity, skills assessment validity, etc.).
"""
import json
from pathlib import Path

WEBSITE = Path(__file__).resolve().parent.parent
OUT = WEBSITE / 'content' / 'visa-basics.js'
SLUG = 'visa-basics'

MARKDOWN = r'''# Visas and Immigration - What Order To Do Things In, and What Trips People Up

The practical order of operations for applying for an Australian visa. Which documents to get first because they have validity clocks, which have to be done AFTER lodgement, and the specific timing gotchas that force people to redo expensive tests. Sibling to the [migration-system](doc.html?d=migration-system), [department-of-home-affairs](doc.html?d=department-of-home-affairs), [border-force](doc.html?d=border-force), [passport-dfat](doc.html?d=passport-dfat), and [afp-federal-policing](doc.html?d=afp-federal-policing) documents.

Australian visa applications routinely go wrong because documents expire, are gathered in the wrong order, or are missing when the case officer requests them. The cost of getting the order wrong can be thousands of dollars and months of delay. This document lays out what to do FIRST, what to do NEXT, and what timing rules will trip you up if you don't know them.

<div class="tldr-card">
  <div class="tldr-label">FIRST STEPS - BEFORE YOU LODGE A VISA APPLICATION</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">Do these things IN THIS ORDER</div>
      <ul>
        <li><strong>1.</strong> Confirm you meet the visa criteria (Department of Home Affairs website)</li>
        <li><strong>2.</strong> Get quotes from at least 2 registered migration agents (or decide to lodge yourself)</li>
        <li><strong>3.</strong> Book any English test (IELTS/PTE/OET) FIRST - waitlists can be weeks</li>
        <li><strong>4.</strong> Order your skills assessment if required (can take 8-16 weeks)</li>
        <li><strong>5.</strong> Order police checks LAST because they have short validity windows</li>
        <li><strong>6.</strong> Get medical exam AFTER lodgement, not before (they only give you the referral once you lodge)</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">Deadlines that will bite you</div>
      <ul>
        <li>Australian AFP National Police Check: 12 months validity, but Home Affairs prefers within 6 months at time of decision</li>
        <li>Overseas police checks (any country you've lived in for 12+ months): usually 12 months validity</li>
        <li>Medical exams: 12 months validity from date issued</li>
        <li>English test: 3 years validity for most visas</li>
        <li>Skills assessment: usually 3 years from issue</li>
        <li>Bridging visa work rights: strict conditions, breach = visa cancellation</li>
      </ul>
    </div>
  </div>
</div>

## Section 1 - The order of operations (in detail)

Getting the sequence wrong is the single biggest waste of money in visa applications. Here is the recommended sequence.

### 1.1 Confirm your visa criteria first

Before you spend anything:
- Read the specific visa's criteria on the Department of Home Affairs website (immi.homeaffairs.gov.au)
- Use the Visa Finder tool to identify the visa you should be applying for
- Check the skills list (if a skilled visa)
- Check age limits (most skilled visas have an age cap of 45)
- Check occupation lists (they change - what was on the list last year may not be this year)
- Read the "Points test" calculator if skilled

Costs at this stage: zero. This is where you decide if it's worth going further.

### 1.2 Decide: agent or lodge yourself

A registered migration agent (MARA-registered) charges $2,000-$8,000+ depending on the visa complexity and their firm. For straightforward cases, self-lodgement saves money. For complex cases (character issues, medical concerns, appeal history, employer sponsorship complications), an agent significantly reduces the risk of refusal.

Check registration at mara.gov.au - anyone charging you for immigration advice in Australia must be MARA-registered or a lawyer. Unregistered "consultants" are illegal.

### 1.3 Book English test first (if required)

For most skilled and family visas:
- IELTS, PTE Academic, OET, TOEFL iBT, or Cambridge C1/C2 tests are accepted
- Waitlists at test centres can be 2-8 weeks in busy periods
- Book your date as soon as you decide to apply
- Results are valid 3 years for immigration purposes
- If your first attempt doesn't meet the required band, book a resit before your other documents start expiring

Costs: $340-$460 per test in Australia (varies by provider and location).

### 1.4 Order skills assessment (if required)

For most skilled visas you need a skills assessment from the relevant assessing authority for your occupation:
- Trades: Trades Recognition Australia (TRA)
- Engineers: Engineers Australia
- IT: Australian Computer Society (ACS)
- Medical: various (AHPRA, ACRRM, AMSA)
- Teachers: AITSL
- Nurses: ANMAC
- Accountants: CA ANZ, CPA Australia, IPA
- Full list on the Home Affairs website

Processing time: 8-16 weeks typically. Cost: $500-$3,000+.

Assessment validity: usually 3 years from issue. If your assessment is close to expiring during your application, you may need to redo it. Plan the timing.

### 1.5 Get an Expression of Interest (EOI) into SkillSelect if invited-visa

For skilled visas that require an invitation (189, 190, 491):
- Submit EOI in SkillSelect (free)
- No guarantee of invitation
- Regular invitation rounds
- Once invited, you have 60 days to lodge the actual application

### 1.6 Police clearances - the big gotcha

Police clearances typically have 12 months validity for Australian AFP checks, but Home Affairs case officers prefer checks issued within 6 months of their decision. If your application takes 12+ months to process (many do), you may need to redo them.

**When to order:** approximately 2-4 weeks BEFORE you lodge the application, so the check is issued and ready to attach to lodgement.

**AFP National Police Check** for anyone over 16 in your application:
- Order at afp.gov.au (national police check for visa purposes)
- Processing time: 15 business days (can be faster)
- Cost: $47 (2024)
- Validity: no formal expiry but immigration prefers recent (under 6-12 months)

**Overseas police checks** for any country you've lived in for 12+ months (cumulative) after age 16:
- Order from that country's police service directly, or via a specialised service
- Processing times vary enormously (weeks to months)
- Cost varies (some countries free, some hundreds of dollars)
- Some countries require you to physically attend a consulate or an authorised centre in Australia
- Translation and apostille may be required

**The gotcha:** if your visa is refused and you re-apply, or if processing takes longer than expected, your police checks may expire and cost you another $47 per person plus overseas checks.

### 1.7 Lodge the visa application

Now, with all your documents ready. Fees are non-refundable and can be $310 (visitor) to $5,000+ (partner) to $12,000+ (skilled).

### 1.8 Health examinations - after lodgement

Home Affairs will issue you a HAP ID (health identifier) after lodgement. You use this to book a medical exam with a Bupa panel doctor.
- Cost: $300-$500 per adult
- Includes chest X-ray for TB and blood tests for HIV, syphilis, hepatitis
- Panel doctors only - not any GP
- Result sent directly to Home Affairs
- Validity: 12 months

Do NOT get medicals before lodgement. Home Affairs will not accept results without a HAP ID.

## Section 2 - Common visa categories in brief

For deep-dive information on any category, see [migration-system](doc.html?d=migration-system).

### 2.1 Visitor and Tourist (subclass 600, 601, 651)

- Visitor visa (600) - up to 3, 6, or 12 months
- eVisitor (651) for EU passports
- Electronic Travel Authority (601) for other eligible passports
- Cost: $190-$310
- Processing time: often 1-4 weeks

### 2.2 Student visa (500)

- Requires enrolment in a CRICOS-registered course
- Costs $710
- Includes Overseas Student Health Cover (OSHC) requirement
- Work rights: up to 48 hours per fortnight during study

### 2.3 Skilled visas (189, 190, 491)

- 189 Independent (no state sponsorship required)
- 190 Nominated (state sponsorship)
- 491 Regional (regional area sponsorship, provisional)
- Skills assessment required
- English test required
- Age limit typically 45
- Points-tested
- Cost: $4,640-$4,890 primary applicant

### 2.4 Employer-sponsored (482, 186, 494)

- 482 Temporary Skill Shortage - short-term or medium-term
- 186 Employer Nomination Scheme - permanent
- 494 Skilled Employer Sponsored Regional
- Employer must be approved sponsor
- Occupation must be on relevant skills list

### 2.5 Partner (309/100, 820/801)

- Onshore (820/801) or offshore (309/100)
- Two-stage: temporary then permanent
- Cost: $9,095 (main)
- Requires evidence of genuine relationship

### 2.6 Parent visas (103, 143, 173, 864)

- Long queue (30+ years for non-contributory)
- Contributory parent visa costs $50,000+ per parent
- Aged parent visas separate category

### 2.7 Refugee and Humanitarian

- Onshore Protection Visa (866)
- Offshore Humanitarian Programme (200-208)
- Free to apply
- Complex process; get RACS or ASRC legal help

## Section 3 - Bridging visas

If you apply for a substantive visa while onshore in Australia, you get a bridging visa to stay legally while it's processed.

**Bridging Visa A** (most common):
- Attached to your lodged application
- Retains work rights from your previous visa (or grants them separately)
- Cannot travel outside Australia (need Bridging Visa B for that)

**Bridging Visa B**:
- Allows you to travel and return while your main application is being processed
- Must be granted before you leave Australia
- Must return before the "no later than" date

**Bridging Visa C, D, E**:
- Various circumstances (e.g. applied late, in immigration detention)
- Often restrictive conditions

**Critical**: work conditions on bridging visas vary. Read your specific bridging visa's conditions in your VEVO record. Working outside conditions can lead to visa cancellation.

## Section 4 - Common reasons applications fail

- Missing documents at lodgement (usually you can add later but it slows processing)
- Incorrect form filled in
- Wrong visa category
- Character concerns (any conviction anywhere in the world)
- Health concerns (some conditions require waiver applications)
- Insufficient English test results
- Skills assessment issues
- Inadequate evidence for the visa type
- Missing translations
- Expired documents at time of decision
- Payment failures

## Section 5 - When you need help

**Registered migration agents** (MARA-registered): mara.gov.au
- Charge fees but bound by code of conduct
- Can lodge on your behalf and communicate with Home Affairs
- Refunds available if you complain to MARA about misconduct

**Immigration lawyers** (legal profession):
- Same registration requirements as agents plus law degree
- Better for character issues, complex cases, appeals to AAT
- More expensive

**Free help**:
- **Refugee Advice and Casework Service (RACS)**: 02 9114 1600 (NSW)
- **Asylum Seeker Resource Centre (ASRC)**: 03 9274 9800 (VIC)
- **RACS Melbourne**: 03 9639 8355
- **Immigration Advice and Rights Centre (IARC)**: 02 8235 0777 (NSW)
- **Circle Green Community Legal (WA)**: 08 9328 7529
- **Refugee Advocacy Network**: refugeeadvocacy.org.au
- **Community Legal Centres** in every state offer some immigration help

**Home Affairs contact**:
- General enquiries: 131 881
- Applicant Enquiries (with reference): via ImmiAccount online form
- **Do not attempt to call the case officer directly** - it slows your file

## Section 6 - If your visa is refused

You have appeal rights in most cases:

- **Administrative Appeals Tribunal (AAT) / Administrative Review Tribunal (ART)** - independent review
- Time limit: usually 28 days from refusal
- Cost: $3,374 (2024) with 50% refund if successful
- Complex hearings - legal help strongly recommended

If the AAT confirms the refusal, further review is to the Federal Court on legal grounds only, not merits.

Some visa refusals have no review rights (offshore refusals in particular). Get legal advice quickly if refused.

## Section 7 - After you get your visa

**When granted:**
- Read the grant letter and note visa conditions carefully
- Some visas have "no further stay" conditions - you cannot apply for another visa onshore
- Note the "must first enter Australia by" date (offshore grants)
- Update your details in ImmiAccount

**On arrival:**
- Passport check
- Customs and quarantine
- Update your address with Home Affairs within 14 days of arrival if permanent
- Enrol children in school
- Get Medicare (if eligible)
- Get a TFN
- Open a bank account

**Path to citizenship (permanent residents):**
- Usually 4 years of residence including 12 months as PR
- Character requirement
- Citizenship test
- Application fee $540 (adult)
- See [citizenship](doc.html?d=citizenship)

## Section 8 - Where to read primary sources

- Department of Home Affairs (immi.homeaffairs.gov.au)
- Migration Act 1958 (Commonwealth)
- Migration Regulations 1994
- Fact sheets for each visa category
- SkillSelect at skillselect.homeaffairs.gov.au
- AAT/ART for review decisions
- MARA at mara.gov.au

## Section 9 - Books and resources

- MIA Migration Law Handbook (professional reference)
- Various RACS and ASRC free guides for refugees
- LexisNexis Migration Law series

## Editorial notes

- This is not legal advice for a specific case
- Immigration law changes frequently - verify current requirements before applying
- Fees quoted are 2024 approximations
- Get quotes from at least two agents if using one
- Never pay an unregistered person for immigration advice - report them to Border Force
- Last verified: June 2026

## See also

- [Migration System](doc.html?d=migration-system)
- [Department of Home Affairs](doc.html?d=department-of-home-affairs)
- [Border Force](doc.html?d=border-force)
- [Passport (DFAT)](doc.html?d=passport-dfat)
- [Australian Federal Police](doc.html?d=afp-federal-policing)
- [Legal Aid and Community Legal Centres](doc.html?d=legal-aid-community-legal-centres)
- [How to Get a Police Check](doc.html?d=how-to-get-a-police-check)
- [Administrative Review Tribunal](doc.html?d=art-navigator)
- [ATO](doc.html?d=ato)
- [Medicare](doc.html?d=medicare)
- [Homelessness and Public Housing](doc.html?d=public-housing-homelessness)
'''

escaped = json.dumps(MARKDOWN)
js = f'window.DOCS=window.DOCS||{{}};window.DOCS["{SLUG}"]={escaped};\n'
OUT.write_text(js, encoding='utf-8')
print(f'Wrote {OUT}')
print(f'  bytes: {len(js):,}')
print(f'  approx words: {len(MARKDOWN.split()):,}')
