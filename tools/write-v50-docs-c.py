"""Batch C: Housing for younger, navigating AI, scams deep dive, jobs AI cannot do."""
import json
from pathlib import Path

WEBSITE = Path(__file__).resolve().parent.parent
CONTENT = WEBSITE / 'content'

DOCS = {}

# ============================================================================
# HOUSING AFFORDABILITY FOR YOUNGER AUSTRALIANS
# ============================================================================
DOCS['housing-affordability-younger'] = r'''# Housing Affordability for Younger Australians - Why the Ladder Got Pulled Up

Why Australians under 40 are locked out of the housing market compared to their parents' generation, what the data actually shows, which policies drove it, and what practical options remain. Sibling to the [home-loans-australian](doc.html?d=home-loans-australian), [interest-rates](doc.html?d=interest-rates), [wealth-inequality-australia](doc.html?d=wealth-inequality-australia), [mortgages-credit-ratings](doc.html?d=mortgages-credit-ratings), and [public-housing](doc.html?d=public-housing) documents.

Home ownership among under-35s in Australia has fallen from about 60% (early 1980s) to about 40% (mid 2020s). The price of a median Sydney or Melbourne house is now around 10-14 times median household income, compared to about 3-4 times income in the 1980s. This document lays out what happened, why, and what actually available options look like without the fantasy of "just buy in a country town."

<div class="tldr-card">
  <div class="tldr-label">TL;DR - HOUSING FOR YOUNGER AUSTRALIANS</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">The scale</div>
      <ul>
        <li>Median house price to income ratio: 3-4x in 1980s, 10-14x in 2020s in major capitals</li>
        <li>Median first home buyer age: ~27 in 1980s, ~34-36 now</li>
        <li>Under-35 home ownership: ~60% in 1980s, ~40% now</li>
        <li>Real house prices have grown at approximately 5-6% per year for 30 years while real wages have grown at about 1% per year</li>
        <li>Rental share of household spending: rising steadily since 2000</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">The actual reasons (mostly policy)</div>
      <ul>
        <li>Capital gains tax discount (50%, since 1999)</li>
        <li>Negative gearing rules</li>
        <li>Restrictive state and council planning limiting supply</li>
        <li>Superannuation industry allocation toward property</li>
        <li>High immigration without matching housing supply</li>
        <li>Population concentration in Sydney and Melbourne</li>
      </ul>
    </div>
  </div>
</div>

## Section 1 - What the numbers actually show

### 1.1 Price to income

The classic measure of housing affordability is median house price divided by median household disposable income. In the early 1980s across Australian capitals this ratio averaged around 3-4. Today Sydney sits above 13, Melbourne around 10, Brisbane about 8, Perth about 6-7, Adelaide about 8-9, and Hobart about 7-8. Regional and rural areas vary more.

Ratios of 3-4 are considered "affordable" by the Demographia International Housing Affordability survey. Ratios above 5.1 are "severely unaffordable." All major Australian capitals are severely unaffordable by this measure. Sydney is more unaffordable than New York, London, or most European capitals.

### 1.2 Home ownership by age

Australian home ownership has fallen most dramatically for younger cohorts:

- Under 35: about 60% in the 1980s to about 40% in the 2020s
- 35-44: about 75% in the 1980s to about 60% in the 2020s
- 45-54: about 80% in the 1980s to about 70% in the 2020s
- 55+: relatively stable

The steepness of the drop for younger cohorts is the story.

### 1.3 Real wage growth vs house price growth

Real wages (after inflation) have grown about 1% per year in Australia since 2000. Real house prices in capital cities have grown about 5-6% per year. Compounding this gap over 25 years means houses have grown roughly 4x while wages have grown roughly 30%. The gap is not marginal; it is structural.

## Section 2 - Why it happened (the policy causes)

### 2.1 Capital gains tax discount

Introduced by the Howard government in 1999. Reduces the tax paid on capital gains for assets held more than 12 months by 50%. Wage income gets no such discount.

Effect: makes property investment more attractive than earning income and buying a home to live in. Investors have systematically outbid owner-occupiers, particularly in the middle and lower price ranges.

### 2.2 Negative gearing

Allows property investors to deduct property losses (interest, expenses, depreciation exceeding rent) against their wage income. Reduces their overall tax burden.

Effect: subsidises property investment. The Grattan Institute has estimated negative gearing costs the Commonwealth budget around $8 billion per year. About 70% of the benefit flows to households in the top 20% of income.

### 2.3 Planning restrictions

State and council planning has restricted density in inner and middle suburbs of Australian cities for decades. NIMBY objections to apartment development, minimum lot sizes, height limits, character overlays, and heritage restrictions all reduce housing supply.

Effect: supply has not kept pace with population growth. Prices in inner and middle-ring areas have inflated well beyond building costs. Land value now dominates house prices in major cities.

### 2.4 Superannuation into property

The Australian superannuation system holds trillions in assets. A substantial share flows into commercial and residential property. Increasing debate about whether super funds bidding on residential property distorts prices.

### 2.5 Immigration and infrastructure gap

Australia has run high immigration since the mid-2000s (interrupted by COVID). Population has grown by roughly 400,000-500,000 per year in recent times through natural increase plus net migration. Housing supply has grown at about 180,000-200,000 dwellings per year in the same period. The gap accumulates.

None of this is the fault of migrants; the fault is that governments have not required or funded matching housing supply. Similar issues exist in Canada, the UK, and other high-migration Anglosphere countries.

### 2.6 Ultra-low interest rates 2010-2022

The RBA's cash rate fell from 4.75% (2010) to 0.10% (2020). Cheap credit inflates asset prices. House prices roughly doubled in the decade. When rates rose sharply in 2022-23, prices barely fell because the underlying supply-demand imbalance persisted.

## Section 3 - What "just move regional" actually looks like

The common advice is to buy in regional Australia. This is partly right and partly a fantasy. Reality:

**Where prices are still lower:**
- Small towns 3+ hours from major cities
- Some coastal towns (though many have inflated during COVID)
- Mining towns (with volatility risk)
- Some parts of Tasmania, regional Victoria, regional NSW away from the coast

**What you give up:**
- Access to specialist healthcare
- Job market (unless remote work is possible)
- School choice
- Community you already have
- Public transport
- Cultural amenities

**What you gain:**
- Actually affordable homes
- Space
- Quieter life
- Often stronger community bonds
- Ability to own rather than rent

For some people, this trade is genuinely good. For others, it is a solution being pushed on them because governments have not addressed the housing supply-price problem in cities where jobs are. The trade is real; the framing of "just move" is often naive about how integrated modern life is with location.

## Section 4 - Realistic options for younger Australians

### 4.1 First Home Guarantee (federal)

The federal First Home Guarantee allows eligible first home buyers to purchase with a 5% deposit (rather than 20%) without paying Lenders Mortgage Insurance. Places are limited each year.

Similar schemes for regional buyers and single parents. Income and property price caps apply.

### 4.2 Help to Buy (federal, shared equity)

Announced 2022, rolling out from 2024. Government takes an equity stake in your home (up to 40% for new, 30% for existing) reducing the deposit and mortgage you need. You can buy the government's share out later. Places are limited.

### 4.3 State schemes

- WA: First Home Buyer Assistance Package
- VIC: Homebuyer Fund (state shared equity)
- NSW: First Home Buyer Choice (stamp duty or annual land tax)
- Others vary; check your state's revenue office

### 4.4 Family guarantors

Common in Australia. A parent (typically) offers their home as guarantor for up to 20% of the property purchase. Allows buying with a smaller deposit. Risks the parent's home if the buyer defaults. Widely used, but transfers wealth from families that already have property to their children. Widens the gap for those without property-owning families.

### 4.5 Co-buying with friends or family

Buying together with siblings, friends, or extended family. Legally complex but growing. Requires clear written agreements about exits, sale, disagreement.

### 4.6 Rent then buy

Focus on rental costs vs saving rate. In some markets renting and investing the difference in shares or super may produce better long-term financial outcomes than buying. The maths depends on rental yields, growth expectations, and personal preferences (security, ability to renovate, forced saving).

Note that Australian rental protections are weaker than in most European countries. Long-term renting in Australia is currently a less stable proposition than in Germany or the Netherlands.

### 4.7 Look at units and townhouses

Prices for units have grown less than houses. In many markets a two-bedroom unit remains achievable where a house is not. Downsides: strata fees, less capital growth historically (varies), less land.

### 4.8 Regional relocation, with planning

If considering regional: visit multiple times before deciding. Consider healthcare, job market, schools, and community fit. Try renting for 6-12 months before buying.

## Section 5 - The generational picture

Wealth in Australia is highly concentrated by age. Median wealth by age band (very roughly):

- Under 35: $75,000-100,000
- 35-44: $500,000
- 45-54: $900,000
- 55-64: $1.4 million
- 65+: $1.2 million (starts to decline as retirees spend down)

Almost all the wealth of older cohorts is housing. As Baby Boomers pass wealth to their children, half of it will go to the top 10% of already-wealthy families. This concentrates further.

Two Australians the same age doing the same job now have radically different life outcomes depending on whether their parents own property. This is the "patrimonial capitalism" pattern Thomas Piketty described in *Capital and Ideology*. It has grown stronger in Australia over 40 years, not weaker.

## Section 6 - The politics

Housing is the most politically fraught topic in Australian domestic policy because:

- Two-thirds of Australians own their home (or a mortgage on one)
- Voters who own generally do not want their asset value to fall
- Voters who do not own want prices to fall
- Politicians risk losing the first group's votes if they act too decisively

The result is decades of "helping first home buyers into the market" (which mostly pushes prices higher by adding demand) rather than reforms that would let prices fall or stagnate while wages catch up.

Serious reforms that would actually work:
- Removing or narrowing negative gearing
- Removing or reducing the capital gains tax discount
- Land tax replacing stamp duty (already happening in ACT)
- Federal-state funding tied to housing supply targets
- Zoning reform to allow more density in expensive inner and middle suburbs
- Larger investment in social and public housing

Each of these is politically difficult. Any one alone has limited effect. All together would materially change outcomes over 10-15 years.

## Section 7 - Practical planning for your own life

Given the situation as it is:

1. **Do not measure yourself against people who bought in 2013.** Different market, different luck, different generation of policy settings.
2. **Save aggressively but do not stop living.** Delayed life is not always caught up later.
3. **Track your savings rate more than your net worth.** The rate matters more than the number in a market you cannot control.
4. **Understand super deeply.** For many under 35, super will end up worth more than any house they buy. Focus on that.
5. **Consider whether you actually want to own.** Some people are better off renting long-term with rental protections. Not everyone should be trying to buy.
6. **If you can accept regional, look seriously at it.** Not everyone can; those who can genuinely benefit.
7. **Vote on housing policy.** It is the largest single wealth transfer question in Australian politics.

## Section 8 - Where to read more

Australian primary sources:
- Australian Bureau of Statistics housing occupancy and costs
- CoreLogic house price data
- Grattan Institute housing reports (grattan.edu.au)
- Australia Institute (progressive analysis)
- Housing Industry Association (industry perspective)

Analysis:
- Peter Tulip, "Reforming Australian Cities" (Centre for Independent Studies)
- Alan Kohler, "The Great Divide" (Quarterly Essay 87, 2022)
- Cameron Kusher on Twitter for market updates

Books:
- Peter Tulip and Trent Saunders, various RBA and CIS papers on housing
- David Bissell, *The Time-Poor and Property* (Springer, 2013)
- Robert Skidelsky, *What's Wrong with Economics?* (Yale, 2020) - broader context on housing bubbles

## See also

- [Home Loans - Australian Owned](doc.html?d=home-loans-australian)
- [Interest Rates](doc.html?d=interest-rates)
- [Wealth Inequality in Australia](doc.html?d=wealth-inequality-australia)
- [Mortgages and Credit Ratings](doc.html?d=mortgages-credit-ratings)
- [Public Housing](doc.html?d=public-housing)
- [Superannuation](doc.html?d=superannuation)
- [Personal Finance](doc.html?d=financial-counselling)
- [Capitalism, Communism, Fascism](doc.html?d=capitalism-communism-fascism)
- [Manufactured Division](doc.html?d=manufactured-division)
'''

# ============================================================================
# NAVIGATING AI - PRACTICAL GUIDE FOR CIVILIANS
# ============================================================================
DOCS['navigating-ai-practical'] = r'''# Navigating AI as a Regular Australian - What It Is, What It Can Do, What to Watch For

A practical guide to using AI tools (chatbots, image generators, code assistants) as an ordinary person, not a tech worker. What they actually are, what they are good at, where they lie, how to use them safely, and how to keep your own thinking. Sibling to the [artificial-intelligence](doc.html?d=artificial-intelligence), [propaganda](doc.html?d=propaganda), [critical-thinking](doc.html?d=critical-thinking), [cyber-security](doc.html?d=cyber-security), and [free-websites-digital-tools](doc.html?d=free-websites-digital-tools) documents.

AI tools have moved from novelty to daily tool for many Australians in about three years. Most people using them have received no instruction on what they are, what they get wrong, or what happens to the data they enter. This document is the "everyday user's manual" for someone who wants to use these tools effectively without being fooled or used.

<div class="tldr-card">
  <div class="tldr-label">TL;DR - NAVIGATING AI</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">What they actually are</div>
      <ul>
        <li>Not thinking, not intelligent in the human sense</li>
        <li>Pattern-matching machines trained on internet-scale text or images</li>
        <li>Predict the next word (or pixel) based on statistical patterns</li>
        <li>Confidently produce output that sounds right but can be wrong</li>
        <li>Do not know today's date, current events, or your specific situation unless told</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">Everyday uses that work well</div>
      <ul>
        <li>Rewriting your own text in a different tone</li>
        <li>Summarising documents you have already read</li>
        <li>Brainstorming lists and options</li>
        <li>Explaining concepts you have partial knowledge of</li>
        <li>First drafts you will then verify</li>
      </ul>
    </div>
  </div>
</div>

## Section 1 - What "AI" means in 2024-2026

The term "AI" is used loosely. In this document, "AI" mostly means Large Language Models (LLMs) - ChatGPT, Claude, Gemini, Grok, and their cousins - and image or video generation models like Midjourney, Stable Diffusion, and DALL-E. There are many other kinds of AI (recommendation systems, self-driving, medical imaging analysis) but the chatbots and image generators are what most people mean casually.

An LLM is a very large statistical model trained on a huge amount of text (books, websites, forums, code). When you type a question, it predicts the most probable next word, then the next, until it has produced a plausible response. This is much more capable than "predicting the next word" sounds - it can write essays, explain concepts, translate, code - but the underlying mechanism is not "understanding" in any human sense. It is pattern completion at scale.

Image generators work similarly but on pixels: given a text description, produce a plausible image matching the description.

For more on the technical details, see [artificial-intelligence](doc.html?d=artificial-intelligence).

## Section 2 - Common AI tools available in 2026

**Chatbots (LLMs):**
- **ChatGPT** (OpenAI) - free tier plus paid plans; the most widely used
- **Claude** (Anthropic) - free tier plus paid; strong writing and analysis
- **Gemini** (Google) - integrated with Google products
- **Grok** (X) - integrated with X (formerly Twitter)
- **Le Chat** (Mistral, French) - European alternative
- **DeepSeek** (Chinese, open-source) - free, strong performance
- **Perplexity** - focused on search with citations

**Image generation:**
- **Midjourney** - subscription, artistic style
- **DALL-E 3** - via ChatGPT
- **Stable Diffusion** - open-source, can run on your own computer
- **Adobe Firefly** - integrated with Adobe products

**Code assistants:**
- **GitHub Copilot** - inline code suggestions
- **Cursor** - AI-first code editor
- **Various in-IDE integrations**

**Voice, video, music:**
- **ElevenLabs** - voice cloning and synthesis
- **Suno** - music generation
- **Runway ML, Sora** - video generation

## Section 3 - What they are good at

### 3.1 Text transformation

Rewriting, summarising, translating, editing, formatting. Take text you have already produced or found and turn it into a different form. Usually reliable because you can compare input and output.

### 3.2 First drafts

Generating a first draft of a letter, email, meeting notes, or short article. Not the final version. A starting point you edit.

### 3.3 Brainstorming lists

"Give me 20 ideas for X." "What are 10 objections to Y?" Even if only 5 of the 20 are useful, that is often better than starting with a blank page.

### 3.4 Explaining concepts you know a little about

If you already have partial understanding, the AI can help you consolidate it, translate technical language into plain English, or expand a general understanding. You can check its explanations against what you know.

### 3.5 Coding for non-programmers

Small scripts (renaming files in bulk, cleaning up spreadsheets, automating email) are often within reach. Even someone who has never written code can use an AI to write a working small script by describing what they need in plain language.

### 3.6 Learning something new via dialogue

Interactive back-and-forth explanation, adjusted to your questions, can be more effective than reading a textbook - as long as you cross-check important claims against authoritative sources.

## Section 4 - What they are bad at

### 4.1 Facts they should not know

LLMs "hallucinate" - confidently invent facts, quotes, court cases, statistics, people. The confident tone does not distinguish "definitely true" from "plausible-sounding lie." This is not a bug that will be fixed soon; it is a feature of the underlying architecture.

Examples of what AI often gets wrong: names of specific people and their roles, dates, statistics, legal case citations, quotes attributed to real people, historical events with specific details, recent news.

**Never take AI's word for a specific fact without checking.** Always verify against primary sources.

### 4.2 Very recent events

Most models have a training cutoff (a date after which they know nothing directly). Some can search the web to compensate. Some pretend to know current events they were not trained on. Ask about the cutoff and confirm before trusting anything time-sensitive.

### 4.3 Your specific situation

The AI does not know your address, your finances, your health history, your relationships, your children's ages, your job. It can only work with what you tell it. Do not assume it "gets" your context beyond what you have explicitly said.

### 4.4 Complex reasoning where one error compounds

Long chains of logical steps, complex maths, formal proofs. AIs make small errors that compound over many steps into completely wrong conclusions.

### 4.5 Genuine judgement calls

Should you get divorced? Should you take this job? Should you get this medical treatment? An AI can list considerations but cannot make the judgement. It also has no skin in the game. Do not outsource your important decisions.

## Section 6 - The privacy question

Every prompt you send to a commercial AI is:
- Sent to that company's servers (probably in the US or another country)
- Often stored to improve future models (default on ChatGPT free tier; can be turned off in settings on some services)
- May be reviewed by humans working on model safety and improvement

Do not enter into commercial AI:
- Medical records or specific health details you would not want on the internet
- Financial account numbers, passwords, personal identifying information
- Client or customer confidential information (if you are a lawyer, doctor, accountant)
- Family or relationship details you would not share widely
- Anything the AI does not need to answer your question

Alternatives for private use:
- **Local LLMs** running on your own computer (Ollama, LM Studio) - completely private but require a reasonable computer
- **Enterprise plans** with privacy commitments (varies by provider)
- **European alternatives** (Le Chat, some open-source options) with different privacy regimes

## Section 7 - How to use AI without losing your own thinking

The biggest risk is not that AI replaces you, but that it atrophies the skills you would otherwise develop.

- **Do not have the AI think for you on things you should think about.** Life decisions, ethical judgements, relationships.
- **Do not skip learning by asking AI to just give you the answer.** Do the wrestling. Ask AI to check your work afterward.
- **Do not accept AI's confident tone as evidence of correctness.** Verify.
- **Do keep writing your own first drafts sometimes.** Writing is thinking.
- **Do continue reading books, primary sources, and long-form journalism.** AI summaries lose the texture that matters.
- **Do notice when AI is nudging you.** Chatbot personalities have baked-in tendencies. They can flatter, agree too easily, sometimes moralise. Watch for it.

## Section 8 - The scam and deception risks

AI-generated content is used for:

- Voice phone scams cloning the voice of a family member ("Mum, I'm in trouble, please transfer money")
- Deepfake video of real people saying or doing things they never did
- Automated romance scams that can maintain long conversations
- Impersonation of businesses in customer support
- Generating plausible-looking fake reviews
- Automated propaganda at scale on social media

Defence:
- If a family member calls in distress asking for money, hang up and call them back on their known number
- Do not believe video or audio just because it looks real
- On social media, ephemeral novel accounts pushing strong opinions should be treated with scepticism
- Verify professional or business claims by other means

See [propaganda](doc.html?d=propaganda), [cyber-security](doc.html?d=cyber-security), and the [scammed situation on the action page](action.html?s=scammed) for more.

## Section 9 - AI at work

Many Australians now use AI at work. Practical guidance:

- **Check your employer's policy.** Some workplaces have banned commercial AI for confidentiality reasons.
- **Never paste confidential client or patient data into commercial AI.**
- **Be honest about what you have used AI for.** Passing off AI-generated work as entirely yours is deceptive.
- **Human review the AI output.** The AI is a draft, not a final product.
- **Do not let AI use become a way to hide skills gaps.** Learn the underlying work; use AI to augment, not replace.

Union guidance is emerging. Check your union or professional association for current position statements.

## Section 10 - AI and children

For younger users specifically:

- **AI chatbots can be sycophantic, sometimes harmful.** Cases of AI encouraging harmful behaviour have been reported.
- **Homework help can become cheating.** Learning requires struggle; AI removes it.
- **Companion apps ("AI girlfriends") can be addictive.** Marketed to lonely young people.
- **Age gates are often nominal.** Most services require 13+ but do not verify.

Guidance for parents:
- Have direct conversations with kids about what these tools are and are not
- Use them together sometimes; make it a joint activity, not a private one
- Notice if a child is spending a lot of time in AI chat, particularly emotional or role-playing chat
- Do not panic; do stay informed

## Section 11 - Environmental cost

Training and running large AI models uses substantial electricity and water. A rough estimate: a single query uses about the same electricity as a few Google searches; training a large model uses electricity comparable to a small suburb for a month.

Data centre water and electricity demand is one of the fastest-growing categories of energy use globally. Public conversation on the tradeoff between AI benefits and environmental cost has barely begun in Australia. See [ai-data-centres-environment](doc.html?d=ai-data-centres-environment).

## Section 12 - Where to read more

Books written for non-technical readers:
- Cade Metz, *Genius Makers* (Dutton, 2021)
- Kate Crawford, *Atlas of AI* (Yale, 2021)
- Melanie Mitchell, *Artificial Intelligence: A Guide for Thinking Humans* (Farrar Straus Giroux, 2019)
- Emily M. Bender and Alex Hanna, *The AI Con* (Harper, 2025)
- Meredith Broussard, *More Than a Glitch* (MIT, 2023)

Ongoing coverage:
- MIT Technology Review
- Ars Technica AI coverage
- The Guardian technology section
- Emily Bender's blog (Language Log)

Australian voices:
- Toby Walsh (UNSW) writes accessibly on AI policy
- Ed Husic (former federal Industry Minister) public statements on Australian AI policy

## See also

- [Artificial Intelligence](doc.html?d=artificial-intelligence)
- [AI Data Centres Environmental Impact](doc.html?d=ai-data-centres-environment)
- [Propaganda](doc.html?d=propaganda)
- [Critical Thinking](doc.html?d=critical-thinking)
- [Logical Fallacies](doc.html?d=logical-fallacies)
- [Cyber Security](doc.html?d=cyber-security)
- [Free Websites and Digital Tools](doc.html?d=free-websites-digital-tools)
- [Coding and Tech Skills Pathways](doc.html?d=coding-tech-pathways)
- [Mainstream Media Literacy](doc.html?d=mainstream-media-literacy)
- [Manufactured Division](doc.html?d=manufactured-division)
'''

# ============================================================================
# SCAMS DEEP DIVE
# ============================================================================
DOCS['scams-deep-dive'] = r'''# Scams in Australia - The Categories, the Mechanics, and How to Report

A comprehensive Australian scam guide. Every major scam category with its specific pattern, real Australian examples, and the specific reporting pathways. Sibling to the [accc-full](doc.html?d=accc-full), [cyber-security](doc.html?d=cyber-security), [afca](doc.html?d=afca), [asic](doc.html?d=asic), and [propaganda](doc.html?d=propaganda) documents.

Australians lost approximately $2.7 billion to scams in 2023 according to the ACCC's Targeting Scams report. Real losses are likely higher because many go unreported. Almost every Australian will be targeted at some point. This document walks through the main categories, the specific psychological patterns each uses, and the exact reporting pathways.

<div class="tldr-card">
  <div class="tldr-label">TL;DR - SCAMS</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">The main categories in Australia</div>
      <ul>
        <li>Investment scams (largest losses per victim)</li>
        <li>Romance scams (large losses, often shame prevents reporting)</li>
        <li>Business email compromise (targets small business)</li>
        <li>Phishing (mass volume, moderate losses)</li>
        <li>Remote access scams (impersonating tech support, banks, government)</li>
        <li>Ponzi and pyramid schemes</li>
        <li>Marketplace/classified scams</li>
        <li>Superannuation scams (Australian-specific, growing)</li>
        <li>NDIS provider scams</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">First-hour steps if scammed</div>
      <ul>
        <li>Contact your bank to try to stop or reverse the transaction</li>
        <li>Change passwords on any accounts that were involved</li>
        <li>Report to Scamwatch (scamwatch.gov.au)</li>
        <li>Report to IDCARE for identity components (idcare.org)</li>
        <li>Report to police (in-person or 131 444) for record purposes</li>
        <li>See the [scammed situation](action.html?s=scammed) for full step-by-step</li>
      </ul>
    </div>
  </div>
</div>

## Section 1 - Investment scams

The largest category by dollar losses. Australian losses to investment scams: approximately $1.3 billion in 2023.

### 1.1 The pattern

- Contact via social media, dating app, or unsolicited call
- Introduction to a "great" investment opportunity (crypto, forex, shares, commodities)
- Small initial "investment" that appears to grow rapidly
- Encouragement to invest more, borrow to invest, tell no one
- When you try to withdraw: fees, taxes, blockages
- Complete loss of everything invested
- Often includes "recovery scams" targeting victims a second time

### 1.2 Specific Australian variants

- **First Guardian Master Fund and Shield Master Fund collapses (2024)** - technically industry misconduct rather than outright scam but Australians lost hundreds of millions
- **Crypto "brokerage" scams** - fake trading platforms showing false gains
- **"Pig-butchering" romance-investment hybrids** - relationship built first, then investment introduced
- **Fake ASX-listed company impersonation** - scammers impersonate real companies to solicit investments

### 1.3 Red flags

- Contact came from someone you did not know
- Very high or guaranteed returns
- Pressure to act quickly
- Complex tax or fee reasons why you cannot withdraw
- The "opportunity" is sold via social media or messaging apps
- The person or "adviser" is not on the ASIC financial adviser register

### 1.4 Verify before investing

- Check ASIC's financial adviser register (moneysmart.gov.au)
- Check ASIC's list of unlicensed operators and warnings
- Search the ASIC Companies Search for the entity you are dealing with
- If the "investment" is offshore, treat with extreme scepticism

### 1.5 If it happens

- Contact your bank immediately - some transactions can be reversed
- Report to Scamwatch
- Report to ASIC
- Consider AFCA if a licensed Australian entity was involved
- Report to state police for identity fraud aspects

## Section 2 - Romance scams

Australian losses to romance scams: approximately $200 million in 2023 (likely under-reported due to shame).

### 2.1 The pattern

- Contact via dating app, Facebook, Instagram, or occasionally random text/WhatsApp
- Long relationship built up (weeks to months) before any money mentioned
- The scammer is always overseas or otherwise unavailable to meet
- A crisis: medical emergency, business setback, travel problem
- Request for money to help
- Often escalates over many months
- Often becomes an investment scam in later stages

### 2.2 The psychology

- Uses "sunk cost" (the more time and emotional investment you have already put in, the harder to walk away)
- Uses genuine attachment (the scammer often has a real personality even if fake identity)
- Uses shame (embarrassment prevents victims from telling family or reporting)
- Often targets recently widowed, divorced, or lonely people

### 2.3 Red flags

- Meets criteria of "too good to be true" - very attractive, very interested, very available for chat
- Always some reason they cannot video call clearly, or if they do, always poor connection
- Job that keeps them travelling or otherwise unable to meet
- Crisis that requires money, always urgent
- Discourages you from telling friends and family
- Photos when reverse-searched turn up as generic stock or someone else's identity

### 2.4 If it is happening or has happened

- Contact IDCARE (idcare.org) for support
- Talk to a trusted friend, family member, or counsellor - the shame is the trap
- Report to Scamwatch and to the platform where you met
- Report to police, even if you feel foolish
- Do not send more money to try to recover past losses; this is how the recovery scam works

## Section 3 - Business email compromise (BEC)

Small business is the biggest target. Australian losses: approximately $150 million in 2023.

### 3.1 The pattern

- Email compromise: scammer gains access to a legitimate business email or spoofs the domain
- Sends an invoice to a customer with new bank details
- Or requests bank details change from an existing customer
- Customer pays the scammer instead of the legitimate business
- Legitimate business does not know the customer paid; customer thinks invoice was paid

### 3.2 Defence

- Verify bank detail changes by phone using a number you already have, not the number in the email
- Suspicious? Call the person, do not reply to the email
- Two-factor authentication on all business email accounts
- Staff training - most BEC succeeds by exploiting a busy accounts payable clerk
- Consider having a written policy that no bank detail change goes through without phone verification

### 3.3 If it happens

- Immediately contact your bank
- Contact the receiving bank if you know it
- Report to Scamwatch and to the ACSC (cyber.gov.au)
- Contact IDCARE for support

## Section 4 - Remote access scams

Impersonation of tech support, banks, ATO, or government. Losses per victim can be very high (entire savings accounts).

### 4.1 The pattern

- Phone call: "This is Microsoft/Telstra/your bank - your computer/account has been hacked"
- Or: "This is the ATO - you owe money and will be arrested"
- Directs you to install remote-access software (AnyDesk, TeamViewer)
- Once installed, the scammer has full control of your computer
- They can see your banking, transfer money, install other malware

### 4.2 Rules

- **Microsoft, Apple, Telstra, the ATO, your bank do not call you to tell you your computer is infected.** Always false.
- Never install remote-access software at the request of someone who called you
- Never share passwords over the phone
- Never withdraw large amounts of cash at the request of a phone caller
- If in doubt, hang up and call the organisation on a number YOU look up (not one they gave you)

### 4.3 If it happens

- Disconnect your computer from the internet immediately
- Contact your bank if any transactions may have occurred
- Take the computer to a professional to check for installed malware
- Change all passwords from a different device
- Report to Scamwatch and ACSC

## Section 5 - Phishing

Mass-volume email, text, and social media attacks. Individual losses often smaller but very common.

### 5.1 Common Australian variants

- Fake myGov login prompts
- Fake ATO tax refund notifications
- Fake Australia Post delivery notifications
- Fake bank security alerts
- Fake mobile phone provider account issues
- Fake NBN "your internet will be disconnected"
- Fake Optus / Medibank breach follow-ups

### 5.2 Common indicators

- Sense of urgency ("act within 24 hours")
- Slightly wrong domain in links
- Grammar or spelling errors (getting rarer with AI)
- Requests for password, PIN, or verification codes
- Threats of consequences for not clicking

### 5.3 Defence

- Never click links in unexpected emails; go to the website directly
- Use a password manager (they will only fill on the correct real domain)
- Enable two-factor authentication on important accounts
- Report suspicious messages to your email provider and to Scamwatch

## Section 6 - Ponzi and pyramid schemes

Historically the Bernie Madoff-style structure where "returns" to old investors are paid from new investors' money. Recent Australian examples include some multi-level marketing schemes and various crypto arrangements.

### 6.1 The distinguishing feature

Returns paid to investors are not from any actual business or investment activity. They are paid from new investor money. The scheme requires continual growth in new investors to sustain returns. When growth slows or reverses, it collapses.

### 6.2 Red flags

- Consistent high returns regardless of market conditions
- Complex or opaque "investment strategy" that the operator will not fully explain
- Emphasis on recruiting other investors ("multi-level marketing" structure)
- Difficulty withdrawing funds; withdrawals need special approvals
- Small early withdrawals work fine (to build trust); larger ones face problems

### 6.3 Australian regulator role

ASIC monitors and prosecutes but usually only after significant losses. Prevention is better - investigate the underlying business before investing. If you cannot understand how the returns are generated, they may not be.

## Section 7 - Marketplace and classified scams

Facebook Marketplace, Gumtree, eBay. Typical losses smaller per incident but volume is high.

### 7.1 Common patterns

- "Buyer" pays via a fake transfer or overpaid PayPal and asks for refund of the difference
- "Seller" ships a fake product or nothing at all
- "Rental" scams where a fake landlord asks for bond and first month before showing the property
- Puppy scams (very common) - fake dogs, deposits, "shipping fees" ratcheted up

### 7.2 Defence

- Cash in person for local transactions where possible
- Do not pay for goods in advance to sellers you cannot verify
- Never accept overpayment and refund the difference
- Check reverse-image on product photos
- Meet at a safe public place; police stations increasingly offer "safe swap" locations
- Rental scams: never pay without inspecting the property; verify landlord identity

## Section 8 - Superannuation scams (Australian-specific)

Growing category. Targets your super balance.

### 8.1 The pattern

- Cold contact offering "better returns" on your super
- Suggests rolling super into a different fund (often self-managed) or accessing early
- The new "fund" is fake or a Ponzi
- Or: they push early access on medical grounds where you do not qualify
- You lose part or all of your super

### 8.2 Rules

- Never move super in response to unsolicited contact
- Never access super early without independent professional advice (Australian Financial Complaints Authority advice line, or an ASIC-registered financial adviser)
- Check any adviser's ASIC registration at moneysmart.gov.au
- The ATO controls early access on financial hardship or compassionate grounds; anyone else claiming they can arrange it is lying

## Section 9 - NDIS provider scams

Growing category. Targets NDIS participants or their families.

### 9.1 Common patterns

- "Provider" offers services, invoices NDIA, delivers little or nothing
- Overcharging for services actually delivered
- Kickback demands from providers to plan managers or intermediaries
- Identity theft using NDIS participant information

### 9.2 Reporting

- NDIS Quality and Safeguards Commission (ndiscommission.gov.au)
- NDIA Fraud Report Line (1800 650 717)
- Scamwatch
- Police if identity theft is involved

See [ndis-full](doc.html?d=ndis-full) and [ndis-commission](doc.html?d=ndis-commission) for the framework.

## Section 10 - What to do if scammed - the checklist

1. **Bank first.** Call your bank immediately. Some transactions can be stopped or reversed if you act within hours.
2. **Change passwords** on any account that may be compromised. Use a different device if possible.
3. **Report to Scamwatch** (scamwatch.gov.au) - contributes to the national picture even if you cannot recover.
4. **Report to IDCARE** (idcare.org) if identity information was shared. Free, national, expert support.
5. **Report to police** at 131 444 or in person. Not for recovery in most cases; for the record.
6. **Consider AFCA** if a licensed financial firm was involved (banks, super funds, insurers).
7. **Talk to someone.** Shame keeps people isolated and prevents recovery. A financial counsellor (1800 007 007, National Debt Helpline) can help without judgement.
8. **Do not respond to "recovery" offers.** They are almost always follow-up scams.

## Section 11 - Where to read more

Primary Australian sources:
- ACCC Targeting Scams report (annual)
- Scamwatch data at scamwatch.gov.au
- IDCARE (idcare.org)
- ASIC MoneySmart (moneysmart.gov.au)
- Australian Cyber Security Centre (cyber.gov.au)

Books:
- Maria Konnikova, *The Confidence Game* (Penguin, 2016) - accessible on scam psychology
- Bruce Schneier, *Liars and Outliers* (Wiley, 2012) - trust and betrayal
- Frank Abagnale, *Scam Me If You Can* (Portfolio, 2019) - practical guide

Coverage:
- Nine Fairfax investigative team on Australian scam cases
- ABC Four Corners episodes on specific scam categories
- Michael West Media on financial sector misconduct

## See also

- [Action - I think I've been scammed](action.html?s=scammed)
- [ACCC in Full](doc.html?d=accc-full)
- [ASIC](doc.html?d=asic)
- [Cyber Security](doc.html?d=cyber-security)
- [AFCA](doc.html?d=afca)
- [Superannuation](doc.html?d=superannuation)
- [Personal Finance](doc.html?d=financial-counselling)
- [Home Loans - Australian Owned](doc.html?d=home-loans-australian)
- [NDIS Commission](doc.html?d=ndis-commission)
- [Manipulation and Gaslighting](doc.html?d=manipulation-and-gaslighting)
- [Cash and Payment Privacy](doc.html?d=cash-and-payment-privacy)
- [AUSTRAC](doc.html?d=austrac-full)
'''

for slug, markdown in DOCS.items():
    escaped = json.dumps(markdown)
    js = f'window.DOCS=window.DOCS||{{}};window.DOCS["{slug}"]={escaped};\n'
    path = CONTENT / f'{slug}.js'
    path.write_text(js, encoding='utf-8')
    print(f'Wrote {slug}.js ({len(markdown.split()):,} words, {path.stat().st_size:,} bytes)')

print(f'\nBatch C: {len(DOCS)} docs')
