"""Generate multiple new .js content files in one pass.

Each doc is a markdown string; we JSON-encode it and wrap it in the
`window.DOCS[slug]="..."` pattern the site expects.
"""
import json
from pathlib import Path

WEBSITE = Path(__file__).resolve().parent.parent
CONTENT = WEBSITE / 'content'

DOCS = {}

# ============================================================================
# WEALTH INEQUALITY - THE 1%
# ============================================================================
DOCS['wealth-inequality-australia'] = r'''# Wealth Inequality in Australia - Who Owns What, Who's Falling Behind, and How the Gap Widens

The concentration of wealth in Australia, how it has changed over the past 40 years, who is affected most, and the specific mechanisms (housing, tax settings, superannuation architecture, wage stagnation) that let the top move further ahead. Sibling to the [home-loans-australian](doc.html?d=home-loans-australian), [interest-rates](doc.html?d=interest-rates), [propaganda](doc.html?d=propaganda), and [capitalism-communism-fascism](doc.html?d=capitalism-communism-fascism) documents.

Australia is not the most unequal country in the OECD. It is not the most equal either. But the direction is clear: over the past four decades, the share of wealth held by the top 1% and top 10% has grown steadily, while the bottom half of the population has stayed close to zero net worth. This document lays out what the primary Australian data actually says, without spin.

<div class="tldr-card">
  <div class="tldr-label">TL;DR - WEALTH INEQUALITY</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">The numbers</div>
      <ul>
        <li>Top 10% of Australian households hold approximately 46% of all household wealth</li>
        <li>Top 1% hold approximately 24% of all household wealth</li>
        <li>Bottom 60% hold approximately 17% of all household wealth combined</li>
        <li>Bottom 20% hold negative or near-zero net wealth on average</li>
        <li>Wealth inequality has grown faster than income inequality in Australia since 2003</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">Where to check yourself</div>
      <ul>
        <li>ABS Survey of Income and Housing (biennial)</li>
        <li>HILDA Survey (annual longitudinal panel)</li>
        <li>Productivity Commission reports on inequality</li>
        <li>Melbourne Institute wealth reports</li>
        <li>World Inequality Database (wid.world) for international comparison</li>
      </ul>
    </div>
  </div>
</div>

## Section 1 - What "wealth" means here

Two words get used interchangeably but mean different things.

**Income** is what you earn in a year. Wages, business profit, investment returns, government benefits. Measured in dollars per year.

**Wealth** is what you own at a point in time, minus what you owe. Your house minus your mortgage, plus your super, plus your savings, plus your car, plus any investments, minus any credit card debt or personal loans. Measured in dollars total.

You can be high income and low wealth (a doctor with student debt and no house). You can be low income and high wealth (a retired pensioner who owns their home outright). This document is about wealth, because wealth is where most of the widening gap has happened over the past 40 years.

## Section 2 - The current picture in Australia

### 2.1 The distribution

From the most recent ABS Survey of Income and Housing (2019-20 reference, released 2022, updated in 2023-24 cycle):

- **Top 20%** of households hold about 62% of all household wealth
- **Middle 60%** hold about 37% of all household wealth
- **Bottom 20%** hold about 1% of all household wealth (many are net-negative because of student debt or car loans)

The top 20% average net wealth: about $3.2 million per household.
The bottom 20% average net wealth: about $36,000 per household.
The ratio: roughly 90 to 1.

### 2.2 The top 1%

Estimating the top 1% is harder because rich households under-report in surveys and don't participate in random household sampling as readily. Combining ABS data with ATO tax data, Melbourne Institute research, and World Inequality Database estimates:

- The top 1% of Australian households hold approximately 24% of national wealth
- The top 0.1% (roughly 12,000 households) hold about 10%
- The wealth threshold to enter the top 1% is approximately $6-8 million net (2024 estimate)
- The threshold to enter the top 0.1% is approximately $30-50 million net

### 2.3 What the wealth is made of

For the top 10%, wealth is disproportionately:
- Investment properties (not just the family home)
- Business ownership (private companies, trusts)
- Shares and managed funds outside super
- Large superannuation balances (often the max concessional contributions, over decades)

For the middle 60%, wealth is disproportionately:
- The family home (owner-occupied)
- Superannuation
- A car
- Modest savings

For the bottom 40%, wealth is disproportionately:
- A car (often the largest single asset)
- Superannuation (if any)
- Household possessions
- Modest savings, if any
- Often offset by debt

The pattern matters. Housing dominates the middle. The top has diversified holdings. The bottom has an asset (a car) that depreciates every year.

## Section 3 - How the gap has widened

### 3.1 The trend since 1980

Australia's Gini coefficient for wealth (a standard inequality measure where 0 is perfect equality and 1 is one person owns everything) has moved from about 0.55 in the early 1980s to about 0.62 today. That change looks small but represents a substantial concentration of wealth at the top.

Income inequality has also risen but more modestly. The reason wealth inequality has grown faster is that returns on capital (property, shares, business ownership) have consistently outpaced wage growth over the same period.

### 3.2 The Piketty framing

French economist Thomas Piketty's *Capital in the Twenty-First Century* (Harvard, 2014) argued that when the return on capital (r) is greater than the growth rate of the overall economy (g), wealth tends to concentrate. Written as r > g. This has been true in Australia and most rich countries for most of the past 40 years.

Concrete example: if property returns 6% per year (rent plus capital gain) and wages grow at 2% per year, the wealth of property owners doubles every 12 years while wages barely keep up with inflation. Over 30 years, the gap becomes enormous.

### 3.3 The Australian-specific accelerators

Certain Australian policy settings have compounded this effect faster than in comparable countries:

- **Negative gearing** allows property investors to deduct rental losses against wage income. Beneficial almost entirely to already-wealthy investors.
- **Capital gains tax discount** (50% since 1999) means gains on assets held over 12 months are taxed at half the marginal income rate. Wage income is not similarly discounted.
- **Superannuation concessional treatment** taxes contributions and earnings at 15%. Higher-income earners save more tax by contributing than lower-income earners do.
- **Absence of an inheritance tax** since 1979 means wealth passes intact between generations. Almost every other rich country has some form of estate or inheritance tax.
- **Housing supply-side constraints** through state and council planning have restricted new housing supply while population has grown. This inflates the value of existing housing (transferring wealth to owners) and shuts out new buyers.

None of these are automatic laws of nature. They are policy choices. They can be changed. Whether they should be is a political question this document does not decide for you.

## Section 4 - Who is left behind

### 4.1 Younger Australians

- Median wealth of households under 35 has grown slowly relative to older cohorts
- Home ownership rates for under-35s have fallen from about 60% (1980s) to about 40% (mid-2020s)
- The average age of first home buyers has risen from around 27 (1980s) to over 34 (mid-2020s)
- Student debt (HELP loans) has grown substantially since 1989 and now attaches to most graduates

### 4.2 First Nations Australians

- Median wealth is significantly lower than the national median
- Home ownership rates for First Nations Australians are approximately half the national rate
- Intergenerational wealth transfer has been interrupted or prevented by historical policies including the Stolen Generations, denial of the vote until 1967, and denial of land ownership rights until Mabo (1992)

### 4.3 Single women over 55

- Fastest-growing group experiencing homelessness in Australia (AIHW data)
- Superannuation balances significantly lower than men of the same age due to time out of the workforce, part-time work, and the gender pay gap
- Median super balance for women aged 60-64: substantially below that of men in the same range

### 4.4 Renters

The rental population is growing. About one-third of Australian households now rent. Renters build no equity, face rent increases that often exceed wage growth, and have less housing security than owner-occupiers. Long-term renters are increasingly common but Australian tenancy law is still oriented around short-term rentals.

## Section 5 - The wealth transfer generation

### 5.1 The scale

Over the next 20-30 years, Baby Boomers (born 1946-1964) will pass approximately $3-4 trillion in wealth to Generation X and Millennials. This is called the "Great Wealth Transfer" in financial industry parlance.

The transfer will not be evenly distributed. About half will go to the top 10% of already-wealthy families. The bottom half of households will inherit little or nothing.

### 5.2 What this means

Two Australians the same age doing the same job can end up in radically different wealth positions purely because of what their parents owned. This has always been true. What is different now is the scale of the effect: the compounding of the past 40 years' asset inflation has made inheritance a bigger determinant of adult wealth than at any time since the early 20th century.

This is the mechanism by which inequality persists across generations. Piketty called this "patrimonial capitalism" - a return to a pre-industrial pattern where family fortunes determine life chances.

## Section 6 - International context

### 6.1 How Australia compares

Wealth inequality in Australia is:
- Higher than in Scandinavia (Denmark, Sweden, Norway, Finland)
- Similar to the United Kingdom, Canada, New Zealand
- Lower than the United States (which has the highest wealth inequality in the OECD)
- Lower than in Russia, Brazil, South Africa, several other emerging economies

Income inequality (a different measure) shows Australia in the middle of the OECD pack, roughly similar to Canada and the UK. Not the most unequal, not the most equal.

### 6.2 Countries with less inequality

Sweden, Denmark, Norway, Finland, and Belgium all have lower wealth inequality. Their approaches vary but share:
- Higher marginal tax rates on top incomes and wealth
- Some form of estate or inheritance tax
- Universal public housing programs or strong tenant protections
- Universal healthcare and education (removing family wealth as the determinant of access)
- Active labour-market policies to support workers in transition

None of these are perfect. Sweden has still seen rising inequality since the 1990s. Norway's equality partly comes from oil wealth held in a sovereign fund. But the international comparison shows Australia's inequality is a policy choice, not an inevitability.

## Section 7 - The mechanisms that concentrate wealth further

### 7.1 Compounding returns

A dollar invested in Australian shares in 1980 with dividends reinvested is worth roughly 30-40 dollars today in inflation-adjusted terms. A dollar of wages in 1980 is worth about 1.6 dollars today after inflation. Compounding on capital outpaces wage growth over any long period. This is not a moral judgment; it is arithmetic.

### 7.2 Access to leverage

Wealthy Australians can borrow at low rates against existing assets to buy more assets. A person with a $2 million house can access a $500,000 line of credit at prime rates. A person without assets pays higher rates for smaller amounts of unsecured borrowing. Access to cheap credit compounds existing wealth.

### 7.3 Advice, planning, and tax-efficient structures

Family trusts, self-managed super funds, holding companies, and other structures reduce effective tax rates for the wealthy. Setting them up requires accountants and lawyers, which requires an initial threshold of wealth. This creates a two-tier tax system where the very wealthy operate under different effective rates than wage earners.

### 7.4 Assortative mating

High-income, high-wealth people increasingly partner with other high-income, high-wealth people. Two lawyers marrying two lawyers concentrates wealth faster than one lawyer marrying one nurse. This is a demographic trend across most rich countries, not specifically an Australian phenomenon.

### 7.5 Location, location, location

Housing wealth is concentrated in inner-city Sydney, Melbourne, and (increasingly) Brisbane and Perth. Being born to parents who bought in Balmain in 1985 vs Broken Hill in 1985 creates radically different inheritance outcomes purely through property inflation. This is not merit or work ethic; it is geography plus timing.

## Section 8 - Common counter-arguments and what the evidence says

### 8.1 "Inequality is fine because the pie is growing"

This is the "rising tide lifts all boats" argument. The evidence in Australia is mixed. Overall GDP has grown steadily since 1980. But median wage growth stalled around 2013 and has been sluggish since. Real wage growth for the bottom 40% has been much slower than headline GDP growth. The pie has grown, but the slices have not grown evenly.

### 8.2 "Wealth mobility means the poor become rich"

Some mobility exists. But Australian wealth mobility has declined since the 1980s. The chance of moving from the bottom 20% to the top 20% in a lifetime is now similar to the US and lower than in Scandinavia. Being born to wealthy parents is a stronger predictor of adult wealth than it was 40 years ago.

### 8.3 "The rich earned it"

Some did. Some inherited it. Some benefited from policy changes (particularly the property boom since 1990). Attributing all wealth to individual effort ignores the structural factors this document has covered. Attributing none of it to effort ignores that some people work harder and take more risk than others. The honest answer is: it varies, and the mix has shifted toward inheritance and asset inflation over the past 40 years.

### 8.4 "Trying to reduce inequality just drives the rich to leave"

Capital mobility exists but is often overstated. Serious wealthy Australians tend to stay in Australia even when tax rates rise, because they benefit from the country's stability, healthcare, education, and safety. When wealthy people leave, they mostly go to Singapore or the US for lifestyle or tax planning reasons that predate the policy debate.

## Section 9 - What people actually do about it

### 9.1 Individual response

For most Australians, the individual options are:
- Buy a home if you can, as early as you can, even a modest one
- Contribute more to super than the minimum, if you can
- Understand the tax system well enough not to overpay
- Consider whether inheriting wealth is likely in your family, and plan accordingly
- Do not measure yourself against people who benefited from timing

None of this solves inequality. It just means you personally are better positioned within the system that exists.

### 9.2 Collective response

The collective options are political:
- Progressive taxation reform (higher marginal rates, closing capital gains discount)
- Housing policy reform (planning changes to allow more supply, taxing land value)
- Inheritance or estate tax reintroduction
- Universal services (childcare, dental, education) so that outcomes depend less on family wealth
- Strengthening industrial relations so wage growth keeps pace with productivity

These are contested. Some are policy consensus outside Australia and would be considered dramatic changes here. Some have never been tried anywhere. Political feasibility varies.

## Section 10 - Where to read more

Primary Australian sources:
- Australian Bureau of Statistics, Survey of Income and Housing (biennial)
- HILDA Survey (Household, Income and Labour Dynamics in Australia)
- Productivity Commission, "Rising Inequality? A Stocktake of the Evidence" (2018) and updates
- ATO Taxation Statistics (annual)
- Grattan Institute inequality reports
- Australia Institute (progressive think tank, publishes accessible analysis)

International context:
- Thomas Piketty, *Capital in the Twenty-First Century* (Harvard, 2014)
- Thomas Piketty, *Capital and Ideology* (Harvard, 2020)
- Anthony Atkinson, *Inequality: What Can Be Done?* (Harvard, 2015)
- Emmanuel Saez and Gabriel Zucman, *The Triumph of Injustice* (Norton, 2019, US-focused)
- World Inequality Database (wid.world, free access, run by Piketty and colleagues)
- OECD "Under Pressure: The Squeezed Middle Class" (2019)

Australian-specific books:
- Andrew Leigh, *Battlers and Billionaires* (Black Inc, 2013)
- Andrew Leigh, *Fair Game* (Black Inc, 2018)
- Richard Denniss, *Big* (Black Inc, 2015)
- Ross Garnaut, *Reset* (Black Inc, 2021)

## See also

- [Capitalism, Communism, Fascism](doc.html?d=capitalism-communism-fascism)
- [Interest Rates](doc.html?d=interest-rates)
- [Home Loans - Australian Owned](doc.html?d=home-loans-australian)
- [Superannuation](doc.html?d=superannuation)
- [Personal Finance and Financial Counselling](doc.html?d=financial-counselling)
- [Propaganda](doc.html?d=propaganda)
- [Manufactured Division](doc.html?d=manufactured-division)
- [Aboriginal Self-Determination](doc.html?d=aboriginal-self-determination)
- [Closing the Gap](doc.html?d=closing-the-gap)
- [ABS Statistics](doc.html?d=abs-statistics)
'''

# ============================================================================
# MAINSTREAM MEDIA
# ============================================================================
DOCS['mainstream-media-literacy'] = r'''# Mainstream Media in Australia - Who Owns It, How to Read It, What to Watch For

The Australian media landscape - the major players, the ownership structure, the funding pressures, the editorial patterns, and the practical skills for reading commercial and public journalism critically without falling into cynicism or conspiracy. Sibling to the [propaganda](doc.html?d=propaganda), [manufactured-division](doc.html?d=manufactured-division), [media-communication-systems](doc.html?d=media-communication-systems), [critical-thinking](doc.html?d=critical-thinking), and [logical-fallacies](doc.html?d=logical-fallacies) documents.

Australians have some of the most concentrated media ownership in the developed world. This is documented, not a conspiracy theory. Understanding what that means practically, and how to read what you're being shown, is a civic skill. This document lays out the ownership structure, the incentives, the common patterns, and the tools for reading past them.

<div class="tldr-card">
  <div class="tldr-label">TL;DR - MAINSTREAM MEDIA</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">The Australian landscape</div>
      <ul>
        <li>Two commercial companies (News Corp Australia, Nine Entertainment) dominate print and TV</li>
        <li>Public broadcasters ABC and SBS provide the alternative</li>
        <li>Independent digital outlets exist but reach far fewer people</li>
        <li>Australia rates among the most concentrated media ownership in the developed world (Reporters Without Borders and academic studies)</li>
        <li>Concentration has increased since 1980, particularly after the 2007 Media Ownership Act changes</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">Five reading skills</div>
      <ul>
        <li>Who wrote this? Named journalist with a verifiable track record?</li>
        <li>Who owns the outlet? What are their commercial interests?</li>
        <li>What is the primary source being reported on?</li>
        <li>What perspective is not represented?</li>
        <li>Read across the spectrum, not within it</li>
      </ul>
    </div>
  </div>
</div>

## Section 1 - Who owns Australian media

### 1.1 News Corp Australia

Subsidiary of Rupert and Lachlan Murdoch's News Corp. Titles include:
- *The Australian* (national broadsheet)
- *The Herald Sun* (Melbourne tabloid)
- *The Daily Telegraph* (Sydney tabloid)
- *The Courier-Mail* (Brisbane tabloid)
- *The Advertiser* (Adelaide)
- *The Mercury* (Hobart)
- *NT News*
- Sky News Australia (cable/YouTube)
- news.com.au
- Approximately 70% of print circulation in Australia

Political orientation: broadly right-leaning, with variation by title. *The Australian* has been described as centre-right; the tabloids and Sky News run further right and are known for combative culture-war content. This is the outlet's editorial direction, documented across decades.

### 1.2 Nine Entertainment

Merged with Fairfax Media in 2018. Titles include:
- *The Sydney Morning Herald*
- *The Age* (Melbourne)
- *The Australian Financial Review*
- 9News, Channel 9, 9Now
- Radio 2GB, 3AW, 4BC, 6PR
- WA Today, Brisbane Times
- Nine Radio, Nine Podcasts

Political orientation: broadly centrist to centre-left in the newspapers, with talk radio (2GB in particular) running well to the right. Merger of a broadcaster with a newspaper publisher created a substantial media conglomerate that owns a large share of Australian eyeballs.

### 1.3 Public broadcasters

- **ABC** (Australian Broadcasting Corporation) - funded by federal parliament, editorially independent by charter, provides TV, radio, online news
- **SBS** (Special Broadcasting Service) - similar structure, focus on multicultural and multilingual content, NITV within SBS

Both are legally required to be balanced and independent. Both are subject to political pressure through funding decisions and appointment of board members. Both are frequently criticised by commercial competitors and by whichever party is in government at the time.

### 1.4 Other players

- **Seven West Media** - Channel 7, *The West Australian*, Perth radio
- **Ten** (Paramount Australia) - Channel 10, Peach, Shake
- **The Guardian Australia** - digital-only, part of UK-based Guardian, subscription and donation model
- **Crikey** - digital subscription, independent, small
- **Independent Australia** - digital, small, left-leaning
- **The Conversation** - academic-authored, free, university-funded
- **Substack newsletters** - individual journalists (Bernard Keane, Michelle Grattan, Osman Faruqi, others)

### 1.5 The concentration

Reporters Without Borders and the ACCC have both documented that Australia has among the most concentrated media ownership in comparable democracies. When two companies control most print and much of TV, and the public broadcaster faces regular political pressure, the range of perspectives available to most Australians is narrower than in similar countries.

## Section 2 - What "editorial line" means practically

Every commercial media outlet has an editorial position. This is not a secret. Editors decide what to cover, how prominently, what framing to use, and what to leave out. These decisions add up to a worldview that readers absorb over time.

Examples of editorial line in Australian media:

- **News Corp tabloids** frequently emphasise crime stories, welfare fraud, and cultural conflict. Coverage of climate policy has historically been sceptical of urgent action.
- **The Australian Financial Review** emphasises business, finance, and market news. Coverage tends to be pro-market and pro-business in framing.
- **The Guardian Australia** emphasises climate, inequality, First Nations issues, and social justice framings.
- **ABC news** aims for neutrality but has been accused by both right and left of bias, which is common for public broadcasters worldwide.

None of this makes any of them "propaganda" (see the [propaganda](doc.html?d=propaganda) doc for the technical meaning). It makes them advocates for particular framings, working within the constraints of journalism ethics. Recognising the line is not the same as dismissing the content.

## Section 3 - Why editorial line exists

Outlets face three constraints that shape what they publish:

### 3.1 Commercial pressure

Most outlets rely on advertisers. Advertisers prefer content that puts audiences in a receptive mood for advertising. Some topics (economic anxiety, systemic critique) sit uneasily with the sponsored content around them.

### 3.2 Audience selection

Outlets that go too far from their audience's expectations lose readers. This is not conspiracy; it is market feedback. *The Australian* would lose readers if it started running left-wing opinion columns. *The Guardian* would lose readers if it started running News Corp editorials. Outlets tend to reinforce their audience's existing worldview.

### 3.3 Political access

Journalists need access to politicians and business leaders to get stories. Access is granted by sources who benefit from the coverage they get. This creates informal exchange: sympathetic coverage in exchange for scoops. Not corruption, but a real dynamic.

## Section 4 - Practical reading skills

### 4.1 The five questions

For any news article, ask:

1. **Who wrote it?** Named journalist with verifiable track record? Byline linked to the reporter's other work? Editor listed?
2. **Who owns the outlet?** What are their commercial interests? Any parent-company relationships to what's being reported?
3. **What is the primary source?** A government report, court document, study, whistleblower, official statement? Or another news outlet's article? Trace back.
4. **What perspective is missing?** Whose voice is not quoted? What framing is not considered? What context would change the interpretation?
5. **Why now?** What event triggered this article? Is it part of a coordinated narrative (multiple outlets running similar angles the same week)?

### 4.2 The three questions for social media posts

For any social media post claiming to be news:

1. **Is the account traceable?** Named person, real photo, verifiable identity?
2. **Is the linked article real, and does the post represent it accurately?** Read the article before sharing.
3. **What emotional response is being engineered?** Anger, fear, moral outrage, tribal identification? Slow down.

### 4.3 Reading across the spectrum

If you only read outlets that share your existing worldview, you will develop a distorted picture of reality. This applies to the left and the right.

A minimum diet for informed Australians:
- One centre-right outlet (*The Australian* offers reporting alongside opinion; *AFR* if you want business-focused)
- One centre-left outlet (*The Guardian Australia*, *The Sydney Morning Herald*, or *The Age*)
- One public broadcaster (ABC or SBS)
- One international outlet (BBC News, *The Financial Times*, *Le Monde* if you read French, *Der Spiegel* if German)
- Independent long-form (*Quarterly Essay*, *The Monthly*, *Meanjin*, *The Saturday Paper*)

You do not have to agree with any of them. You do have to read widely enough that no single outlet's framing goes unchallenged in your mind.

### 4.4 Reading primary sources

The strongest defence against manipulation of any kind is reading primary sources: the actual government report, the actual court judgment, the actual scientific study, not the media summary. This is more work. It is the only reliable inoculation against being played by any outlet, of any political direction.

## Section 5 - Common patterns to notice

### 5.1 The "moral panic" pattern

A single event is amplified and generalised into a broad social crisis. Coverage disproportionate to the actual frequency of the underlying issue. Common examples: youth crime waves, welfare fraud epidemics, sudden appearances of new drugs. Sometimes the underlying issue is real; the disproportion to actual data is the tell.

Defence: check the base-rate statistics. If youth crime has actually fallen for a decade but a spate of coverage suggests it is rising, notice the disconnect.

### 5.2 The "false balance" pattern

An issue with strong scientific consensus is presented as a genuine debate between two equally credible sides. Common in climate reporting historically. The 97% scientific consensus is presented alongside a lone dissenting scientist as if they carry equal weight.

Defence: look at where the weight of expert opinion actually sits. Consensus is not always right, but manufactured false balance is a recognised technique.

### 5.3 The "coordinated framing" pattern

Multiple outlets suddenly use similar language or angles on the same story in the same week. Sometimes this is genuine news consensus. Sometimes it is deliberate coordination (political operatives distributing talking points, PR agencies briefing outlets, sources shopping the same angle to multiple journalists).

Defence: notice when identical framing appears across outlets that normally differ. That is a signal to trace back to the source of the framing.

### 5.4 The "buried lead" pattern

Important information is included but placed low in the article, after several paragraphs of context that shape interpretation. Readers who skim get one impression; readers who read to the end get another.

Defence: read to the end of important articles.

### 5.5 The "expert quote" pattern

An article says "experts say X." Which experts? What are their affiliations, funding sources, and track record? "Experts" as a category is meaningless; specific named experts with checkable credentials is meaningful.

Defence: check the specific experts named. Look up their prior positions and funding.

## Section 6 - The public broadcaster question

The ABC and SBS are unusual in Australian media because they are publicly funded and legally required to be balanced. This makes them frequent targets of political pressure from both sides.

- Right-wing critics argue the ABC leans left in framing and staffing
- Left-wing critics argue the ABC has moved rightward under sustained pressure since the 1990s
- Neither critique is entirely wrong; both reflect real dynamics

The ABC has editorial standards, complaints processes, and independent review. It is not perfect. It is still, by international measures, one of the more robust public broadcasters in the world.

Defunding public broadcasters is a political strategy documented in multiple countries (US, UK, Australia). The stated reason varies; the effect is consistent: fewer alternatives to commercial media.

## Section 7 - The Twitter/X question

Social media has changed what "media" means. Australian politicians and journalists spend substantial time on X (formerly Twitter). Coverage of politics is now shaped by what trends on X. This has several effects:

- Stories break faster
- Nuance dies faster
- Emotional and tribal content wins engagement
- The most vocal 5% of users shape the impression of "public opinion"
- Elon Musk's ownership of X since 2022 has changed content moderation and algorithm behaviour

Reading social media as if it represents public opinion is a category error. The people posting are not representative of the country. Journalists who source stories from X are sampling from a small, atypical, and politically skewed population.

Defence: do not treat X trends as evidence about what most people think. Poll data, election results, and actual conversations with people outside your bubble are better guides.

## Section 8 - Foreign-owned versus Australian-owned

News Corp is technically Australian-domiciled but the Murdoch family split its Australian and US operations. Editorial direction is set globally. Nine Entertainment is Australian-owned. Public broadcasters are Australian-run.

The question of foreign ownership matters for accountability. When foreign owners set editorial direction, Australian political and legal pressure has less traction. This is one reason media policy debates focus on ownership structure, not just editorial output.

## Section 9 - Australian journalism worth reading

This is not exhaustive; it points to work that consistently does the harder version of the job:

**Long-form and analysis:**
- *Quarterly Essay* (Black Inc)
- *The Monthly*
- *The Saturday Paper* (Schwartz Media)
- *Meanjin*, *Griffith Review*, *Overland*

**Investigative:**
- Kate McClymont (Nine, Sydney Morning Herald)
- Chris Masters (former ABC Four Corners, freelance)
- Adele Ferguson (Nine)
- Various Four Corners episodes (ABC)
- *The Klaxon* (Anthony Klan, independent investigative)

**Political analysis:**
- Bernard Keane (Crikey)
- Katharine Murphy (formerly Guardian Australia)
- Michelle Grattan (The Conversation)
- Laura Tingle (ABC 7.30)

**Federal Court and legal reporting:**
- Michael West Media (michaelwest.com.au)
- Anthony Klan (former Australian, now independent)
- Court transcripts direct via [austlii-guide](doc.html?d=austlii-guide)

**Alternative voices:**
- IndigenousX (First Nations perspectives)
- Wangaratta Chronicle and other regional papers (often stronger local reporting than metro)

## Section 10 - The role of the audience

Media is not something done to a passive audience. Journalism responds to what gets read, shared, subscribed to, and complained about. If the audience for careful reporting shrinks, careful reporting becomes economically unviable and disappears.

Practical civic actions:

- Subscribe to at least one outlet whose journalism you value (public broadcasters are already paid via your taxes)
- Push back when family or friends share obviously misleading content, kindly and with sources
- Read primary sources for decisions that matter to you
- Complain about specific errors (public broadcasters have complaints processes; the Press Council for print)
- Support media literacy education in schools

You are not powerless. You are also not the target audience most of the time. Recognising that is the first step to not being played.

## Section 11 - Where to read more

Australian media landscape:
- Reporters Without Borders, "Australia" country profile (annual)
- ACCC Digital Platforms Inquiry (2019) and follow-up reports
- Denis Muller, *Journalism Ethics for the Digital Age* (Scribe, 2014)
- Wendy Bacon research on Australian media, University of Technology Sydney

International context:
- Herman and Chomsky, *Manufacturing Consent* (1988) - still relevant
- Jill Lepore, *These Truths* chapters on American press history
- Nick Davies, *Flat Earth News* (Vintage, 2008)

Media literacy resources:
- ABC Media Watch (weekly TV program)
- Crikey Media section
- Global Investigative Journalism Network (gijn.org)
- First Draft News (FirstDraftNews.org, closed 2022 but archives useful)
- ACMA Australian Media Literacy Alliance

## See also

- [Propaganda](doc.html?d=propaganda)
- [Manufactured Division](doc.html?d=manufactured-division)
- [Media and Communication Systems](doc.html?d=media-communication-systems)
- [Critical Thinking](doc.html?d=critical-thinking)
- [Logical Fallacies](doc.html?d=logical-fallacies)
- [Confirmation Bias](doc.html?d=confirmation-bias)
- [ABC and SBS Public Broadcasting](doc.html?d=abc-sbs-public-broadcasting)
- [ACMA](doc.html?d=acma)
- [How to Use AustLII](doc.html?d=austlii-guide)
- [Editorial Position](doc.html?d=editorial-position)
'''

# Write all the docs. Rest of the batch will follow in a second script.
for slug, markdown in DOCS.items():
    escaped = json.dumps(markdown)
    js = f'window.DOCS=window.DOCS||{{}};window.DOCS["{slug}"]={escaped};\n'
    path = CONTENT / f'{slug}.js'
    path.write_text(js, encoding='utf-8')
    print(f'Wrote {slug}.js ({len(markdown.split()):,} words, {path.stat().st_size:,} bytes)')

print(f'\nTotal: {len(DOCS)} docs generated in this batch')
