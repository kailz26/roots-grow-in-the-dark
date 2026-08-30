"""Rewrite public-housing-homelessness.js with FIRST STEPS pattern at top.

Kayla's request: the doc should show ACTIONABLE HELP first (what to do,
in what order, with the specific number to ring) BEFORE the encyclopedic
content. This rewrite adds a proper first-response block, state-by-state
homelessness hotlines, free shower/meal/laundry pointers, and Ask Izzy.
The detailed system-explaining content stays but moves below the action
block.
"""
import json
from pathlib import Path

WEBSITE = Path(__file__).resolve().parent.parent
OUT = WEBSITE / 'content' / 'public-housing-homelessness.js'
SLUG = 'public-housing-homelessness'

MARKDOWN = r'''# Homelessness and Public Housing - What to Do Right Now, and How the System Works

If you are homeless tonight or about to be, the top of this document is what to do RIGHT NOW. The system explanations are below that for when you have time to read them. Sibling to the [housing-affordability-younger](doc.html?d=housing-affordability-younger), [centrelink](doc.html?d=centrelink), [tenants-advice](doc.html?d=tenants-advice), [family-violence](doc.html?d=family-violence), [community-action](doc.html?d=community-action), and [financial-counselling](doc.html?d=financial-counselling) documents.

<div class="tldr-card">
  <div class="tldr-label">FIRST STEPS - IF YOU ARE HOMELESS TONIGHT</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">Call the homelessness line for YOUR state (free, 24 hours)</div>
      <ul>
        <li><strong>NSW - Link2Home</strong>: 1800 152 152</li>
        <li><strong>VIC - Crisis Contact</strong>: 1800 825 955</li>
        <li><strong>QLD - Homeless Hotline</strong>: 1800 474 753</li>
        <li><strong>WA - Crisis Care</strong>: 1800 199 008 (or 9223 1111 metro)</li>
        <li><strong>SA - Homeless Connect</strong>: 1800 003 308</li>
        <li><strong>TAS - Housing Connect</strong>: 1800 800 588</li>
        <li><strong>ACT - OneLink</strong>: 1800 176 468</li>
        <li><strong>NT</strong>: 1800 000 421 (Salvation Army Darwin)</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">Then use Ask Izzy on your phone (free)</div>
      <ul>
        <li><strong>askizzy.org.au</strong> - finds a bed, food, shower, laundry near you now</li>
        <li>Works with your phone location</li>
        <li>Also has family violence, mental health, legal help</li>
        <li>Wi-Fi at any library or Centrelink if you have no data</li>
        <li>1800RESPECT (1800 737 732) if fleeing family violence</li>
      </ul>
    </div>
  </div>
</div>

## Section 1 - Right now, tonight

**1. If you have nowhere to sleep tonight**

Call the number for your state above. They are answered 24 hours, are free, and can:
- Find you a bed in a shelter, crisis accommodation, or motel
- Refer you to specialist services (family violence, youth, older people)
- Connect you with a Specialist Homelessness Service (SHS)

If you cannot get through the phone line, go to a police station and ask them to call the after-hours crisis line. They can and will do this.

**2. If you have a phone with internet**

Go to **askizzy.org.au** - it uses your location to find services near you. Categories include:

- A bed
- Something to eat
- A shower
- Laundry
- Legal help
- Mental health
- Family violence
- Financial help
- Health care
- Everyday things (food, clothes, hygiene items)

**3. If you have no phone or data**

- Any public library has free Wi-Fi and public computers
- Centrelink offices have public phones you can use
- Any community health centre has a phone
- Most McDonald's have free Wi-Fi
- Community centres, town halls

**4. If you're fleeing family violence right now**

- Call 1800RESPECT: 1800 737 732 (free, 24 hours, all states)
- Or 000 if in immediate physical danger
- They will find you emergency accommodation the same night
- WESNET (wesnet.org.au) finds women's refuges
- Do not go home to collect belongings - the service will help with that later

## Section 2 - Free showers, meals, and laundry

Every capital city and most regional centres have these services. Ask Izzy will find the closest to you. The main networks:

**Free meals (most days of the week in most cities)**

- **Salvation Army** community meals
- **St Vincent de Paul** (Vinnies) soup kitchens and drop-in centres
- **Anglicare** community meals
- **Mission Australia** hubs
- **Wayside Chapel** (Sydney - Kings Cross and Bondi) - hot meals, showers, everything
- **Sacred Heart Mission** (Melbourne - St Kilda)
- **Rosies** (Queensland - street outreach)
- **Uniting Communities** meals in most states
- **Local church-run meal programs** - Ask Izzy or ring your council to find these

**Free showers**

Ask Izzy has a specific "Something for personal hygiene" or "Have a shower" category. Common providers:
- Salvation Army drop-in centres
- Vinnies day centres
- Council-run community centres (Sydney, Melbourne have specific ones for homeless people)
- The Big Issue vendor support locations
- Some beach council amenities have free showers - not private but free
- Recovery Cafe Sydney (Woolloomooloo)
- The Salvation Army Streetlevel Mission (Sydney - Surry Hills)
- Sacred Heart Mission (Melbourne)

**Free laundry**

Ask Izzy has "Have a wash" category. Common:
- **Orange Sky Australia** - free mobile laundry and shower service, runs vans across Australia. Locations at orangesky.org.au
- Salvation Army drop-in centres
- Some community centres

**Free clothes**

Ask Izzy "Get clothes" or "Free things." Common providers:
- Salvation Army and Vinnies stores often have vouchers for the homeless
- Every state has clothing swaps and giveaway centres
- Wayside Chapel and equivalent

## Section 3 - Storage for belongings

If you have belongings and nowhere to keep them, several services provide free short-term storage:

- **Storage 4 Homeless Persons** (some cities)
- Ask Izzy "Store my stuff"
- Some Specialist Homelessness Services provide storage as part of case management
- Community-run programs in each capital city

If you have important documents (ID, birth certificate, Medicare card), get them scanned to email as soon as possible in case the physical documents are lost. Any public library can do this.

## Section 4 - If you are about to become homeless

If you have received an eviction notice, cannot pay rent, or are being asked to leave a home:

**1. Contact your state Tenants Advice Service (TAS) immediately**

TAS is FREE legal advice for renters. They know the laws, the tribunals, and the delaying tactics.

- **NSW**: 1800 251 101
- **VIC (Tenants Vic)**: 1300 665 663
- **QLD (Tenants QLD)**: 1300 744 263
- **WA (Tenant Advice Line)**: 1300 40 55 40
- **SA (RentRight SA)**: 1800 060 462
- **TAS (TAS Tenants Union)**: 1300 652 641
- **ACT (Legal Aid ACT)**: 1300 654 314
- **NT (Darwin Community Legal Service)**: 1800 812 953

**2. Do not leave voluntarily until required by law**

Landlords cannot evict you just by asking. There is a legal process. TAS will tell you what timing applies to your specific situation and state.

**3. Apply for priority housing NOW, not later**

Even if the wait is long, waiting starts from your application date. State authority contacts:
- NSW: Housing NSW / Link2Home (1800 152 152)
- VIC: DFFH Housing / Homes Victoria (1800 825 955)
- QLD: Housing Service Centre (13 QGOV / 13 74 68)
- WA: Housing Authority (1300 655 054)
- SA: Housing SA (1800 280 203)
- TAS: Housing Connect (1800 800 588)
- ACT: Housing ACT (13 34 27)
- NT: Territory Housing (1800 750 918)

**4. Contact a financial counsellor (free)**

- **National Debt Helpline**: 1800 007 007 (free, professional financial counsellors)
- They can negotiate with landlords, energy companies, banks
- Not a "credit repair" scam - a real free service run by community sector

## Section 5 - Deadlines that will bite you

Timing you need to know:

- **Family violence**: 1800RESPECT can find you a bed the same day. Do not delay contacting them.
- **Eviction notice**: state timing varies but usually 14-30 days minimum. Contact TAS before the notice period expires.
- **Centrelink Crisis Payment**: apply within 7 days of the crisis event
- **Public housing waitlist**: apply as soon as you know you might need it - even if you don't end up needing it, being on the list costs nothing
- **Bond/deposit disputes**: state tribunals have short filing windows (typically 14-28 days)
- **Rent arrears**: negotiate BEFORE it becomes "termination for non-payment" - hardship arrangements are much easier to negotiate before formal action
- **NDIS support**: if you have disability, apply for NDIS supports early - waiting for a plan can take 3-6 months

## Section 6 - Federal Centrelink supports

Money you may be entitled to right now:

**Crisis Payment** (one-off payment if you're in severe hardship)
- Domestic violence
- Recently released from prison, mental health facility, or immigration detention
- Extreme circumstances
- Contact Centrelink: 132 850 or via your MyGov account
- Apply within 7 days of the crisis event
- Amount: equivalent to one week of your income support payment

**JobSeeker Payment** (basic income support)
- If unemployed or seeking work
- 13 28 50

**Youth Allowance** (16-24 or student)
- 13 24 90

**Special Benefit** (if not eligible for other payments)
- 13 28 50

**Commonwealth Rent Assistance** (CRA)
- Extra payment on top of your Centrelink payment if you pay rent
- Automatically applied when you tell Centrelink you're renting
- Doesn't cover market rent, but every bit helps

**Advance payments** (early access to your regular payment)
- If you have unexpected expenses
- Repaid gradually from future payments
- Only for people already on a Centrelink payment

See [centrelink](doc.html?d=centrelink) for more.

## Section 7 - Homelessness in Australia - the scale

For context so you know you are not alone:

- Around 122,000 Australians are homeless on any given night (ABS 2021 Census)
- Only about 5-7% of these are "rough sleepers" (sleeping outdoors)
- The rest are in overcrowded homes, refuges, caravan parks, temporary accommodation, couch surfing
- Women over 55 are the fastest-growing group experiencing homelessness
- Around 20% of homeless Australians are children under 12
- Aboriginal and Torres Strait Islander people are around 10 times more likely to experience homelessness

If you are homeless, you are not in a small marginal minority. You are one of many. There is no shame in this and there is a large support system built to help.

## Section 8 - The public housing system explained

For when you have time to read the reference material.

### 8.1 Types of social housing

- **Public housing** - owned and managed by state government housing authorities
- **Community housing** - owned or managed by not-for-profit community housing providers
- **Indigenous housing** - specialist providers for Aboriginal and Torres Strait Islander communities
- **Specialist disability housing** - for people with high needs
- **Affordable housing** - below-market rent, often for key workers and people just above social housing thresholds

Total social housing stock in Australia: approximately 400,000 dwellings (roughly 4% of all housing). Compare to 20-30% in some European countries.

### 8.2 Application process

State-specific but generally involves:
- Application form (online or paper)
- Proof of identity
- Proof of income (or lack of)
- Details of household members
- Documentation of any special circumstances (disability, family violence, medical)
- Priority category if applicable

### 8.3 Priority categories

Most states have priority categories that move you to the front of the waitlist:
- Escaping family violence
- Sleeping rough or in insecure accommodation
- Chronic medical condition requiring stable housing
- Serious disability
- Recent release from institution
- Recognised urgent need

Priority is not automatic. You need to apply for it specifically and provide evidence.

### 8.4 Wait times

Vary substantially by state, location, and priority category:
- Priority housing: often 3-6 months
- General waitlist: often 5-10+ years in metropolitan areas
- Regional and outer suburban areas: shorter waits

Being on the waitlist is free. Apply even if you're not sure you'll need it.

### 8.5 Rent in public housing

Charged as a percentage of your income (usually 25-30%), not market rent. This makes housing genuinely affordable for people on Centrelink or low wages.

## Section 9 - Specific situations

### 9.1 You are young (16-24) and homeless

Specialist youth homelessness services exist in every state. Ask Izzy has a youth filter. Key services:

- Youth Off The Streets (NSW)
- Reach Out Youth Services (VIC)
- Brisbane Youth Service (QLD)
- YMCA WA (Perth)
- Trace-A-Place SA
- Anglicare Tasmania Youth Services
- Marymead (ACT)
- Territory Families NT

Kids Helpline: 1800 55 1800 (24 hours, for anyone under 25)

### 9.2 You are Aboriginal or Torres Strait Islander

Aboriginal-controlled housing and homelessness services often have better outcomes than mainstream services:

- Aboriginal Housing Office (NSW)
- Aboriginal Housing Victoria
- Aboriginal and Torres Strait Islander Community Health Service (QLD)
- Aboriginal Community Housing Providers in most states
- 13YARN crisis line: 13 92 76

See [aboriginal-self-determination](doc.html?d=aboriginal-self-determination) for the broader framework.

### 9.3 You are an older person (55+) facing housing crisis

Older women in particular are a growing homelessness demographic:

- Older Persons Housing (specific programs in each state)
- Home at Last (VIC): 1300 765 178
- COTA (Council on the Ageing) advocates
- Wintringham (VIC) - specialist older person homelessness services
- Contact My Aged Care 1800 200 422

### 9.4 You have mental health and housing crisis together

- Neami National (multiple states)
- MI Fellowship (VIC)
- Mind Australia
- Local Community Mental Health Team via your GP or 000
- Beyond Blue: 1300 22 4636

### 9.5 You have disability and need housing

- NDIS Specialist Disability Accommodation
- Housing Choices Australia
- Yooralla (VIC)
- Local Area Coordinators via NDIS

See [ndis](doc.html?d=ndis).

## Section 10 - The Housing First model

Best-practice research shows that giving homeless people stable housing FIRST (without preconditions like being sober, employed, or engaged in treatment) leads to better outcomes than "treatment first" approaches. Australia has adopted this partially:

- Common Ground Adelaide, Sydney, Melbourne (permanent supportive housing)
- Doorways to Housing (various states)
- Housing First for Youth (some states)

If you're a chronic long-term homeless person, ask about Housing First programs. They exist.

## Section 11 - How to advocate for yourself

Even good services fail people sometimes. Practical advocacy tips:

- **Keep a record** of every call, application, refusal, and promise. Dates, names, what was said.
- **Ask for it in writing.** Any refusal or condition should be in writing.
- **Ask for an internal review** if refused priority. Most states have a formal review pathway.
- **Contact your state ombudsman** if the housing authority is not following its own rules.
- **Contact your local MP.** MPs have staff who deal with government agencies. This helps more than people think.
- **Contact community legal centres.** Free legal advice on your rights.

## Section 12 - Federal policy landscape

For interest, not for immediate use:

- **Housing Australia Future Fund** - $10 billion fund, invests, returns fund social housing construction
- **National Housing Accord** - target of 1.2 million new homes by 2029
- **Help to Buy** (shared equity scheme, rolling out from 2024)
- **National Rental Affordability Scheme (NRAS)** - being wound down
- **Housing Australia** - federal agency coordinating housing supply

Australia's federal government has committed to more social housing after 30 years of decline. Actual delivery lags behind announcements. Monitor via Housing Australia website.

## Section 13 - Where to read primary sources

- ABS Census on Homelessness (5-yearly, most recent 2021)
- AIHW Specialist Homelessness Services Annual Report
- Homelessness Australia (peak body, homelessnessaustralia.org.au)
- Council to Homeless Persons (VIC)
- Homelessness NSW
- Micah Projects (QLD research and advocacy)
- Productivity Commission Report on Government Services (annual chapter on housing)

## Section 14 - Books and reading

- Chris Sarra, *Good Morning, Mr Sarra* - not homelessness-specific but foundational Indigenous voice
- Barbara Ehrenreich, *Nickel and Dimed* - American but relevant on working poverty
- Rob Neild, *Understanding Homelessness*
- Louise Crabtree-Hayes, various Australian housing research
- Various Housing Australia Future Fund reports

## Editorial notes

- This is not legal advice
- State-specific numbers and services current as of 2024-2026; check the state authority for updates
- Priority is determined by state authorities using their own rules; contact them directly for your specific situation
- If a service refuses you, ask for the refusal in writing and the review pathway
- The system is imperfect but real help exists; do not give up before trying at least the state homelessness line
- Last verified: June 2026

## See also

- [Housing Affordability for Younger Australians](doc.html?d=housing-affordability-younger)
- [Centrelink](doc.html?d=centrelink)
- [Family Violence](doc.html?d=family-violence)
- [Community Action](doc.html?d=community-action)
- [Financial Counselling](doc.html?d=financial-counselling)
- [Aboriginal Self-Determination](doc.html?d=aboriginal-self-determination)
- [NDIS](doc.html?d=ndis)
- [Mental Health](doc.html?d=mental-health)
- [Legal Aid and Community Legal Centres](doc.html?d=legal-aid-community-legal-centres)
- [Fair Work](doc.html?d=fair-work)
- [Anglicare](doc.html?d=anglicare)
- [Salvation Army](doc.html?d=salvation-army)
- [Wealth Inequality in Australia](doc.html?d=wealth-inequality-australia)
- [Action - Immediate Danger](action.html?s=immediate-danger)
- [Action - Financial Hardship](action.html?s=financial-hardship)
'''

escaped = json.dumps(MARKDOWN)
js = f'window.DOCS=window.DOCS||{{}};window.DOCS["{SLUG}"]={escaped};\n'
OUT.write_text(js, encoding='utf-8')
print(f'Wrote {OUT}')
print(f'  bytes: {len(js):,}')
print(f'  approx words: {len(MARKDOWN.split()):,}')
