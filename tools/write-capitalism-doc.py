"""Generate content/capitalism-communism-fascism.js from raw markdown.

Keeping the writer separate from the content file makes the markdown
easier to read in the source repo and avoids hand-escaping JS strings.
"""
import json
from pathlib import Path

WEBSITE = Path(__file__).resolve().parent.parent
OUT = WEBSITE / 'content' / 'capitalism-communism-fascism.js'
SLUG = 'capitalism-communism-fascism'

MARKDOWN = r'''# Capitalism, Communism, Fascism - Plain English

Three words used constantly in Australian politics. Often as slurs, often without anyone defining what they mean. This doc lays out what each system actually is, where the real-world examples sit, and why almost every modern country is some kind of blend.

The aim is to leave you able to read a political claim and ask whether the word being thrown around actually fits the situation, or is just doing rhetorical work.

<div class="tldr-card">
  <div class="tldr-label">TL;DR</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">The three systems, one line each</div>
      <ul>
        <li><strong>Capitalism</strong>: private people and firms own most productive assets. Prices and profit signals decide what gets made.</li>
        <li><strong>Communism</strong>: productive assets are owned collectively. A central body decides what gets made, intended on behalf of the whole community.</li>
        <li><strong>Fascism</strong>: a one-party authoritarian state. Private firms exist but operate under direct state control. Loyalty to nation and leader is enforced.</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">What to remember</div>
      <ul>
        <li>Capitalism vs communism is about <em>who owns the means of production</em>.</li>
        <li>Fascism is not the opposite of communism. It is about <em>who holds political power</em>, not who owns the factories.</li>
        <li>Most countries are mixed economies. Australia is mostly capitalist with substantial public services.</li>
        <li>The labels are often used as insults, not as descriptions. Notice when that happens.</li>
      </ul>
    </div>
  </div>
</div>

## Section 1 - Why these three words keep getting confused

People use these terms in three different ways and conflate them:

1. **As economic systems** - who owns the factories, the land, the labour
2. **As political systems** - who holds state power, how it is checked
3. **As insults** - "you're a communist", "that's fascist", "capitalist pigs"

When the words are used as insults, they lose their specific meaning. Almost no Australian wants pure communism. Almost no Australian wants pure capitalism. The disagreements are about the <em>blend</em>, the rules, and the safety nets.

This document focuses on meaning #1 and #2. Once you know what each system actually is, you can spot when the labels are being used in sense #3.

## Section 2 - Capitalism

### 2.1 The core idea

Capitalism is an economic system where most productive assets (factories, farms, businesses, land, intellectual property) are owned by private individuals and firms. Decisions about what to produce, how much to make, what to charge, and who to hire are made by those owners. The signals they respond to are prices and profit.

Adam Smith's *The Wealth of Nations* (1776) is the founding text. Smith argued that individuals pursuing their own interests can produce socially useful outcomes when markets are competitive and well regulated.

### 2.2 Core mechanisms

- **Private property**: people and firms own things they can sell, lease, or pass to their children
- **Markets**: buyers and sellers meet, prices adjust to match supply and demand
- **Wage labour**: most people work for others in exchange for money rather than working their own land or trade
- **Profit motive**: firms exist to make a return for owners. Loss-making firms close.
- **Competition**: multiple firms try to do the same thing better or cheaper

### 2.3 Real-world variants

- **Laissez-faire capitalism**: minimal state, few regulations. No major country runs this way. The 19th-century US and UK came closest.
- **Welfare-state capitalism**: capitalism with strong public services and redistribution. Most of Western Europe.
- **Nordic-model capitalism**: heavily regulated capitalism with large public sector, strong unions, and active labour-market policies. Denmark, Sweden, Norway, Finland.
- **State capitalism**: capitalism where the state owns major firms but operates them with profit motive. Singapore, modern China in some sectors.
- **Anglo-American capitalism**: lighter regulation than Europe, weaker welfare state. United States, Australia (with caveats), New Zealand.

### 2.4 Strengths it is credited with

- Generates economic growth and rising living standards over long time horizons
- Responds quickly to changing demand without central planning
- Creates incentives for innovation and risk-taking
- Allocates many goods efficiently without anyone needing to plan it

### 2.5 Weaknesses it is criticised for

- Produces inequality, often large
- Can fail to provide goods that don't make a profit (rural healthcare, remote internet, low-margin medication)
- Underprices environmental and social costs that don't show up in market prices
- Concentrates wealth and political influence over time
- Crisis-prone (bank runs, asset bubbles, recessions, depressions)

These weaknesses are part of why modern capitalist countries all have some kind of regulation, welfare state, and central bank.

### 2.6 Founding and serious modern texts

- Adam Smith, *The Wealth of Nations* (1776)
- Joseph Schumpeter, *Capitalism, Socialism and Democracy* (1942) - includes the concept of creative destruction
- Milton Friedman, *Capitalism and Freedom* (1962) - the free-market case
- Thomas Piketty, *Capital in the Twenty-First Century* (Harvard, 2014) - the modern critique of inequality
- Mariana Mazzucato, *The Entrepreneurial State* (2013) - the role of public investment

## Section 3 - Communism

### 3.1 The core idea

Communism is an economic and political system where productive assets are collectively owned, intended to be operated for the whole community rather than for private profit. In its full form, money, social classes, and the state itself are predicted to wither away.

Karl Marx and Friedrich Engels's *The Communist Manifesto* (1848) and Marx's *Das Kapital* (1867) are the founding texts. They described communism as the predicted endpoint of a sequence: feudalism, then capitalism, then a transitional socialist stage, then full communism.

### 3.2 Key distinction: communism vs socialism

These are often conflated.

- **Socialism**: a broad label for systems where the means of production are owned or significantly controlled by workers or the state, with the aim of reducing inequality. It does not necessarily mean abolishing markets or private property entirely. The Nordic countries are sometimes called "democratic socialist" though they have private property and markets.
- **Communism (Marxist sense)**: the predicted post-socialist endpoint with no classes, no state, no money. No country has reached this.
- **Communism (political-system sense)**: how the label is usually used in practice, meaning one-party states run by parties calling themselves Communist, with state ownership of major industries. Soviet Union, Mao-era China, Cuba, North Korea.

When Australians say "communism" they usually mean the political-system sense, not the theoretical endpoint.

### 3.3 Core mechanisms (in actually-existing communist states)

- **State ownership** of major industries (factories, banks, land, sometimes housing)
- **Central planning** by a state planning body decides what is produced
- **One-party rule** with no organised political opposition tolerated
- **Restricted civil liberties** (varies by country and era)
- **Universal employment and basic services** as a state guarantee

### 3.4 Real-world examples

- **Soviet Union (1922-1991)**: full central planning, mass industrialisation, mass repression including the Gulag system. Collapsed in 1991.
- **Mao-era China (1949-1976)**: similar to Soviet model. The Great Leap Forward and Cultural Revolution caused tens of millions of deaths from famine and persecution.
- **Cuba (1959-present)**: state-owned major industries, universal healthcare and education, restricted civil liberties, significant economic difficulty
- **North Korea (1948-present)**: extreme state control, dynastic leadership, severe restrictions
- **Modern China (1978-present)**: increasingly hybrid. State retains political control and ownership of key sectors, but allows private enterprise and markets in many areas. Often described as "state capitalism with Chinese characteristics" rather than communism in the original sense.

### 3.5 Strengths it is credited with

- Major reductions in extreme poverty and illiteracy in some implementations (early Soviet Union, post-1949 China, Cuba)
- Universal access to healthcare and education
- Reduced wealth concentration in the formal economy
- Potential for coordinated industrialisation

### 3.6 Weaknesses observed in real implementations

- Central planning struggled with the complexity of advanced consumer economies
- Loss of price signals led to chronic shortages of some goods and surpluses of others
- One-party rule tends to suppress dissent, sometimes violently
- Historical death tolls in Soviet Union, Mao-era China, and Cambodia under the Khmer Rouge are subject to academic dispute but run into many millions
- Innovation often lagged behind market economies, particularly in consumer technology

### 3.7 Founding and serious modern texts

- Karl Marx and Friedrich Engels, *The Communist Manifesto* (1848)
- Karl Marx, *Das Kapital* (1867, 1885, 1894)
- Vladimir Lenin, *State and Revolution* (1917)
- Friedrich Hayek, *The Road to Serfdom* (1944) - the classic critique
- Richard Wolff, *Understanding Marxism* (2018) - modern academic perspective
- Yanis Varoufakis, *Talking to My Daughter About the Economy* (2017) - accessible left critique of capitalism without endorsing Soviet-style communism

## Section 4 - Fascism

### 4.1 The core idea

Fascism is a political system, not primarily an economic one. It combines:

- One-party authoritarian rule
- Ultra-nationalism (the nation and its dominant ethnic group are exalted above all)
- Glorification of state power, military strength, and unity
- Suppression of dissent, opposition, and independent media
- Cult of personality around a leader
- Acceptance and use of violence against perceived enemies

Economically, fascist states usually keep private ownership of business but subordinate firms to state direction. Trade unions are banned or replaced with state-controlled bodies. This is sometimes called "corporatism" in the technical economic sense (not to be confused with the modern English meaning of corporate power).

The word comes from the Italian *fascio* (a bundle) used by Mussolini's movement from 1919.

### 4.2 Defining features (Robert Paxton, *The Anatomy of Fascism*, 2004)

Paxton's list, widely used in academic study:

1. A sense of overwhelming crisis beyond the reach of any traditional solutions
2. Primacy of the group, before which the individual has no rights
3. Belief that one's group is a victim, justifying any action without legal or moral limits
4. Dread of the group's decline under the corrosive effects of liberal individualism, class conflict, or alien influences
5. The need for closer integration of a purer community by consent or by exclusionary violence
6. The need for authority by natural leaders, culminating in a national leader
7. The superiority of the leader's instincts over abstract and universal reason
8. The beauty of violence and the efficacy of the will when they are devoted to the group's success
9. The right of the chosen people to dominate others without restraint

These are markers, not requirements all at once. Paxton emphasised that fascism is identifiable by behaviour and rhetoric, not by self-description.

### 4.3 Real-world examples

- **Italy under Mussolini (1922-1943)**: the original fascist state. Cult of leader, suppression of unions and opposition parties, colonial wars, eventual alliance with Nazi Germany.
- **Germany under the Nazis (1933-1945)**: combined fascism with explicit racial ideology and genocide. Roughly six million Jews murdered in the Holocaust, plus Roma, disabled people, gay men, political dissidents, and millions of Slavs in occupied territories.
- **Spain under Franco (1939-1975)**: fascist-allied authoritarianism that lasted decades. Generally considered fascist or quasi-fascist depending on the period.
- **Various interwar movements**: Hungary, Romania, Croatia, Belgium, Britain and Australia all had fascist movements between the wars. Most never took power. Australia's Australia First Movement was small and ineffective.

### 4.4 Why fascism is not the opposite of communism

This is a common modern confusion. The Cold War framing of "communism vs the free world" implied the opposite of communism was Western liberal democracy. Fascism is something else again.

- Communism: socialist economics, one-party rule, internationalist in theory
- Fascism: largely-private economics under state control, one-party rule, ultranationalist
- Western liberal democracy: capitalist economics, multi-party elections, civil liberties

Communism and fascism both feature one-party authoritarian rule. They differ on economics (state-owned vs private under state control) and on identity (universalist class struggle vs ultranationalism and ethnic hierarchy).

A useful framing: democracy and authoritarianism are one axis. Capitalism and socialism are another. The four corners are different things.

### 4.5 Strengths it is sometimes credited with

In the 1930s, fascist Italy and Nazi Germany were credited with reducing unemployment and reviving national pride after the Great Depression. Modern scholarship treats these claims with caution. The economic recoveries were partly real (massive state spending on rearmament and public works) and partly accounting tricks (excluding women, Jews, and political prisoners from labour statistics).

The cost was the destruction of civil society, mass murder, and a world war.

### 4.6 Why people apply the label loosely today

Since fascism's defeat in 1945, almost no political movement calls itself fascist. The word survives mainly as an accusation. When the label gets thrown at any authoritarian-sounding politician, it loses precision.

The serious academic question is whether specific features of fascism (suppression of opposition media, demonisation of out-groups, glorification of the leader, normalisation of political violence) are appearing in modern democracies. Some scholars (Madeleine Albright, Timothy Snyder, Jason Stanley) argue yes. Others argue the label "fascism" is too loaded to be useful and prefer "authoritarianism" or "illiberal democracy".

Australians should be able to look at specific behaviour and judge for themselves, rather than being told what to think.

### 4.7 Founding and serious modern texts

- Robert Paxton, *The Anatomy of Fascism* (Knopf, 2004)
- Timothy Snyder, *On Tyranny* (Tim Duggan, 2017) - 20 short lessons drawn from 20th-century history
- Hannah Arendt, *The Origins of Totalitarianism* (1951)
- Jason Stanley, *How Fascism Works* (Random House, 2018)
- Madeleine Albright, *Fascism: A Warning* (Harper, 2018)
- Umberto Eco, *Ur-Fascism* (essay, *New York Review of Books*, 1995) - 14 features of "eternal fascism"

## Section 5 - The mixed middle

Almost every modern country is a mixed economy. Look at Australia:

- **Mostly capitalist**: private ownership, market prices, profit-driven firms produce most goods
- **Substantial public sector**: Medicare, public schools, public hospitals, ABC, defence, courts
- **Significant regulation**: Fair Work, ASIC, ACCC, APRA, environmental laws, planning rules
- **Welfare state**: Centrelink, NDIS, aged care, child care subsidy
- **Strong unions historically**: now much weaker, but enterprise bargaining and award systems remain

You could describe Australia as a "regulated market economy with welfare state" or "mixed economy" or "social-democratic capitalism". None of these is communism. None is fascism. Most rich democracies look like this with variations.

The actual political fights in Australia are about which way the dial moves on each part of the mix:

- More market or less in healthcare? (private health insurance, public funding, mixed)
- More market or less in housing? (negative gearing, first-home grants, social housing)
- More market or less in education? (private schools, public funding, university fees)
- More market or less in childcare? (subsidies, public, private)

These are real debates with real consequences. They are usually framed as values fights rather than as the technical "more or less state vs market" trade-off they actually are.

## Section 6 - Where Australia sits today

By the standard academic measures:

- **Economic freedom**: Australia ranks consistently in the top 10-15 in the world (Heritage Foundation, Fraser Institute). Capitalist economy with relatively low regulation.
- **Welfare state generosity**: middle of the pack among rich countries (OECD). Not as generous as Nordic, more generous than US.
- **Public health system**: universal Medicare-based, with parallel private system
- **Civil liberties**: high (Freedom House rates Australia 95/100 on political rights and civil liberties as of recent ratings, though some areas like press freedom have weakened)
- **Government size**: about 38-40% of GDP, around OECD average

This is best described as a mostly-capitalist mixed economy with substantial public services and reasonable civil liberties.

## Section 7 - When the labels are used as insults

Recognising rhetorical use of these words is part of [propaganda](doc.html?d=propaganda) literacy.

### "That's communism"

Sometimes used to attack:
- Public healthcare (Australia has had Medicare since 1984)
- Public education
- Progressive taxation
- Minimum wage and unions
- Universal services

None of these are communism in the meaningful sense. They are features of most mixed market economies. The accusation is doing rhetorical work to delegitimise public provision.

When to take the word seriously: when applied to actual one-party rule, state ownership of the means of production, and central planning. Modern Australia has none of these.

### "That's fascism"

Sometimes used to attack:
- Any law-and-order policy
- Any immigration restriction
- Any social conservatism
- Any leader the speaker dislikes
- Any police action

None of these are fascism on their own. The fascism question is about the political system: is opposition tolerated, is media free, are minorities protected by law, are elections genuine?

When to take the word seriously: when there is suppression of opposition, attacks on independent media, glorification of a leader as above the law, demonisation of an out-group as enemies, normalisation of political violence, and erosion of legal protections. Check the actual behaviour, not the rhetoric.

### "That's capitalism"

Sometimes used to attack:
- Companies behaving badly
- Inequality
- Poverty
- Environmental damage

These can all happen in capitalist systems but also occurred under communism. The honest question is whether the rules and regulations of the specific capitalist country in question are doing their job. Are markets competitive? Are external costs being priced? Is the welfare state catching people?

When to take the word seriously: when describing the economic system rather than as a generic insult for "thing I don't like".

## Section 8 - For your own thinking

If you want to evaluate a specific policy:

1. **Is this about who owns the productive assets?** That is the capitalist / socialist axis.
2. **Is this about who holds political power and how it is checked?** That is the democratic / authoritarian axis.
3. **Is the speaker using the label as a description or as an attack?** Notice both.
4. **What would the actual policy do in practice?** Concrete consequences matter more than which "ism" it gets called.
5. **Who benefits from this framing being widely accepted?** Sometimes the loudest "ism" labels are doing rhetorical work for an interest group, not describing reality.

## Section 9 - Where to read more

Founding texts (primary sources, all out of copyright and free online):

- Adam Smith, *The Wealth of Nations* (1776) - capitalism
- Karl Marx and Friedrich Engels, *The Communist Manifesto* (1848) - communism
- Karl Marx, *Das Kapital* (1867) - communism
- Benito Mussolini and Giovanni Gentile, *The Doctrine of Fascism* (1932) - fascism in its own words

Serious modern analysis:

- Robert Paxton, *The Anatomy of Fascism* (Knopf, 2004)
- Thomas Piketty, *Capital in the Twenty-First Century* (Harvard, 2014)
- Timothy Snyder, *On Tyranny* (Tim Duggan, 2017)
- Yanis Varoufakis, *Talking to My Daughter About the Economy* (2017)
- Joseph Stiglitz, *People, Power, and Profits* (Norton, 2019)
- Mariana Mazzucato, *The Value of Everything* (PublicAffairs, 2018)
- Tony Judt, *Postwar* (Penguin, 2005) - the history of European mixed economies
- Hannah Arendt, *The Origins of Totalitarianism* (1951)

Australian-focused:

- Frank Bongiorno, *Dreamers and Schemers: A Political History of Australia* (Black Inc, 2022)
- Stuart Macintyre, *A Concise History of Australia* (Cambridge, 2020)

## See also

- [Propaganda](doc.html?d=propaganda)
- [Manufactured Division](doc.html?d=manufactured-division)
- [Critical Thinking](doc.html?d=critical-thinking)
- [Logical Fallacies](doc.html?d=logical-fallacies)
- [Constitution](doc.html?d=constitution)
- [Political Mechanics](doc.html?d=political-mechanics)
- [Australian History Navigator](doc.html?d=australian-history-navigator)
- [Federal Cabinet](doc.html?d=federal-cabinet)
- [Aboriginal Self-Determination](doc.html?d=aboriginal-self-determination)
- [AEC Voting](doc.html?d=aec-voting)
'''

# JSON.dumps gives us a properly escaped JS string literal.
escaped = json.dumps(MARKDOWN)
js = f'window.DOCS=window.DOCS||{{}};window.DOCS["{SLUG}"]={escaped};\n'
OUT.write_text(js, encoding='utf-8')
print(f'Wrote {OUT}')
print(f'  bytes: {len(js):,}')
print(f'  approx words: {len(MARKDOWN.split()):,}')
