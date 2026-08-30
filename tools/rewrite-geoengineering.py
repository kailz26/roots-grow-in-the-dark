"""Rewrite geoengineering-contrails.js with a three-tier honest structure:
   documented -> proposed -> contested. Adds HAARP, DARPA, Operation Popeye,
   weather modification patents, historical programs. Preserves and expands
   what was there."""
import json
from pathlib import Path

WEBSITE = Path(__file__).resolve().parent.parent
OUT = WEBSITE / 'content' / 'geoengineering-contrails.js'
SLUG = 'geoengineering-contrails'

MARKDOWN = r'''# Geoengineering, Weather Modification, and Contrails - What Is Documented, What Is Proposed, What Is Contested

The atmospheric and climate programs that have actually been documented and acknowledged, the ones proposed but not yet operating at scale, and the specific claims made in "chemtrails" discourse that are not supported by primary-source evidence. This doc separates these three tiers clearly so a reader can see what governments and militaries have openly admitted to doing, what scientists are proposing, and where specific claims lack documentation. Sibling to the [pfas-forever-chemicals](doc.html?d=pfas-forever-chemicals), [climate-policy](doc.html?d=climate-policy), [bureau-of-meteorology](doc.html?d=bureau-of-meteorology), [csiro-research](doc.html?d=csiro-research), [adf-defence-force](doc.html?d=adf-defence-force), and [propaganda](doc.html?d=propaganda) documents.

Public conversation about "chemtrails" often collapses three different things into one. Cloud seeding is a real, documented, ongoing weather modification technology. HAARP was a real, documented US military research program that ran for 21 years before being transferred to a university. Climate geoengineering is a real, proposed, contested set of interventions currently in academic and policy debate. These are all separate from the specific claim that commercial aircraft are secretly spraying chemicals into the atmosphere for population control, which is not documented in the primary sources that document the other three.

Separating them lets you engage with what has actually been admitted and studied, rather than dismissing the whole subject or embracing every claim.

<div class="tldr-card">
  <div class="tldr-label">TL;DR - THE THREE TIERS</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">Tier 1 - DOCUMENTED</div>
      <ul>
        <li>Cloud seeding programs (Australia's Snowy Hydro since 1950s, US, China, UAE, others)</li>
        <li>HAARP - US military ionospheric research 1993-2014, now UAF</li>
        <li>Operation Popeye - US military cloud seeding over Vietnam, declassified 1974</li>
        <li>US Patent 3,613,992 and other weather modification patents</li>
        <li>Project Cirrus (1946) and Project Cumulus (1950s British)</li>
        <li>DARPA atmospheric and climate research funding</li>
        <li>Chinese weather modification programs at industrial scale since 2000s</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">Tier 2 - PROPOSED / RESEARCHED</div>
      <ul>
        <li>Solar Radiation Management (SRM) via stratospheric aerosol injection</li>
        <li>Marine cloud brightening</li>
        <li>Cirrus cloud thinning</li>
        <li>Carbon Dioxide Removal (CDR) technologies</li>
        <li>Space-based sunshields</li>
        <li>Ocean iron fertilisation</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">Tier 3 - CONTESTED CLAIMS</div>
      <ul>
        <li>The specific "chemtrail" claim that commercial aircraft are spraying at scale globally, without documentation in primary sources</li>
        <li>Specific chemical identities alleged in "chemtrail" discourse</li>
        <li>Alleged purposes (population control, mind control) not supported by evidence</li>
        <li>Note: contestedness of specific claims does not disprove Tier 1 or Tier 2</li>
      </ul>
    </div>
  </div>
</div>

## Section 1 - Contrails: the actual science

Contrails (short for "condensation trails") are line-shaped clouds that form behind aircraft under specific atmospheric conditions.

### 1.1 How they form

Jet engines burn kerosene, producing water vapour, carbon dioxide, small amounts of nitrogen oxides, sulphur compounds, and soot particles. When the exhaust plume mixes with cold air at cruising altitude (typically 30,000-40,000 feet, minus 40 to minus 60 degrees Celsius), the water vapour condenses onto the soot particles and freezes into ice crystals. The result: a visible white trail.

Whether a contrail is short-lived or persistent depends on:
- Air temperature (colder means more likely to persist)
- Humidity in the ambient air (more moisture means longer persistence)
- Wind shear (spreads the trail into wider patterns)

Long, persistent, spreading contrails require the atmosphere to already be near ice saturation. Same aircraft produces different-looking contrails depending on conditions.

### 1.2 Contrail effects on climate

Contrails have a real climate effect that has been studied for decades:
- They reflect some incoming solar radiation (cooling)
- They trap some outgoing thermal radiation (warming)
- Net effect is warming, especially at night when there is no incoming solar to reflect

Contrail-induced cirrus cloud is now estimated to contribute similar radiative forcing to aviation CO2 emissions themselves. The IPCC AR6 report and the ICAO Aviation and Environment reports both discuss this. This is the actual documented climate concern about contrails.

### 1.3 Why contrails sometimes look different

Public confusion is often about why aircraft on some days leave short trails and on other days leave long persistent trails that spread across the sky. The answer is atmospheric conditions varying by day and altitude, not different aircraft or different fuel. This is documented in atmospheric science literature going back to the 1950s.

## Section 2 - Documented cloud seeding programs

Cloud seeding involves releasing substances (typically silver iodide, potassium iodide, or dry ice) into clouds to trigger precipitation. Documented, ongoing, publicly acknowledged.

### 2.1 Australia's Snowy Hydro program

Snowy Hydro has run a winter cloud seeding program in the Snowy Mountains since the late 1950s. The program:
- Uses ground-based silver iodide generators and aircraft
- Aims to increase snowfall for hydroelectric water supply
- Is publicly documented, reported to the Bureau of Meteorology
- Has been subject to scientific evaluation
- Continues today

This is not secret. Search "Snowy Hydro cloud seeding" for the publicly available program documentation.

### 2.2 Other Australian programs

- Tasmania's Hydro Electric Commission ran cloud seeding programs from the 1960s
- Queensland has trialled cloud seeding for drought
- Various state agriculture departments have funded research on precipitation enhancement

### 2.3 Historical: Project Cirrus (1946)

The first documented cloud seeding attempts were conducted by General Electric and the US Army in 1946, called Project Cirrus. Vincent Schaefer and Bernard Vonnegut (brother of Kurt) demonstrated that dry ice and silver iodide could trigger precipitation in supercooled clouds. Documented in scientific publications and US National Archives.

### 2.4 Historical: British Project Cumulus (1949-1955)

The UK Meteorological Office ran cloud seeding experiments in the 1950s including trials near Lynmouth in North Devon. In August 1952 a catastrophic flood killed 34 people at Lynmouth. Whether Project Cumulus experiments contributed is disputed. The UK government has released archival documents on the program. The BBC covered the connection in a 2001 investigation. This is publicly documented history.

### 2.5 Operation Popeye (1967-1972)

The United States military conducted cloud seeding operations over Vietnam, Laos, and Cambodia during the Vietnam War, code-named Operation Popeye (also known as Operation Motorpool and Operation Intermediary-Compatriot). The intent was to extend the monsoon season and disrupt North Vietnamese supply lines on the Ho Chi Minh Trail.

- Ran for approximately 5 years
- Cost around $3.6 million per year
- Used silver iodide and lead iodide flares
- Was classified until Jack Anderson's 1974 exposure and subsequent Senate hearings
- Led directly to the 1978 UN ENMOD Convention (Environmental Modification) prohibiting hostile use of environmental modification techniques
- Documented in US Senate hearings (1974), declassified Pentagon documents, and academic historical work

This is not conspiracy. It is declassified US military history.

### 2.6 Modern Chinese programs

China operates the world's largest weather modification program:
- Announced in 2020 an expansion to cover 5.5 million square kilometres by 2025
- Uses aircraft, ground-based generators, and artillery to disperse silver iodide
- Publicly announced purposes: increase rainfall in arid regions, reduce hail damage, clear skies for major events
- Reported to WMO and covered in international scientific literature

### 2.7 UAE and other national programs

- United Arab Emirates has an active cloud seeding program using electrical discharge and other methods
- Russia, India, Iran, Thailand, and many other countries have operated cloud seeding programs
- The World Meteorological Organization (WMO) maintains international guidelines

The technology is real, active, and documented in dozens of countries. Whether it works well is scientifically debated. Whether it exists is not.

## Section 3 - HAARP and atmospheric research

The High-Frequency Active Auroral Research Program (HAARP) is the specific documented program most commonly conflated with broader claims. Getting the actual documented facts right matters.

### 3.1 What HAARP was and is

- Located near Gakona, Alaska
- Operated 1993 to 2014 by the US Air Force, US Navy, and DARPA
- Transferred to the University of Alaska Fairbanks in 2015
- Continues to operate as a civilian research facility

### 3.2 What HAARP actually does

HAARP uses a high-power radio frequency transmitter to heat small regions of the ionosphere (60 to 350 kilometres altitude) to study the ionospheric response. The scientific purposes documented in peer-reviewed publications include:

- Understanding how the ionosphere affects long-distance radio communication
- Studying interactions between the ionosphere and satellites
- Investigating natural phenomena like auroras
- Testing over-the-horizon radar concepts
- Ionospheric physics research

### 3.3 What HAARP does not do (based on published documentation)

Claims made about HAARP that are not supported by the published documentation:
- It is not a weather control weapon
- It does not cause earthquakes
- It cannot control minds
- Its power (approximately 3.6 megawatts) is far below what would be required for the claims sometimes attributed to it
- Its heating effects on the ionosphere are localised and transient

The University of Alaska Fairbanks hosts open days where the public can visit the facility.

### 3.4 Why HAARP became a lightning rod

- It was classified military research for its first 21 years
- The specific ionospheric heating capability sounds exotic
- Original patents (US Patent 4,686,605 "Method and apparatus for altering a region in the earth's atmosphere, ionosphere, and/or magnetosphere," Bernard Eastlund, 1985) described broader potential applications than what HAARP actually did
- The gap between what the patents proposed and what HAARP built has fuelled ongoing debate
- Nick Begich's book *Angels Don't Play This HAARP* (1995) was influential in popularising broader claims

The 1985 Eastlund patent is a real US patent. Its claims about potential applications include weather modification. Whether these applications were ever pursued, and what the actual military capability was at various points, is a documented question with an incomplete public record.

### 3.5 Other ionospheric research facilities

HAARP is not unique. Similar ionospheric heaters exist at:
- EISCAT in Norway (Sweden and Norway operate)
- Sura in Russia
- Arecibo in Puerto Rico (mostly decommissioned)

All of these do broadly similar physics research, documented in scientific literature.

## Section 4 - Weather modification patents

The US Patent Office has granted many patents related to weather modification. These are public documents anyone can read.

Examples:
- US Patent 3,613,992 (1971) - "Method for producing rain by seeding with silver iodide"
- US Patent 3,879,522 (1975) - "Method for making artificial snow"
- US Patent 4,686,605 (1987, Eastlund) - "Method and apparatus for altering a region in the earth's atmosphere, ionosphere, and/or magnetosphere"
- US Patent 5,003,186 (1991) - "Stratospheric welsbach seeding for reduction of global warming" - describes releasing metallic particles from aircraft to reflect sunlight
- US Patent 6,315,213 (2001) - "Method of modifying weather"
- Numerous other patents on specific cloud seeding methods, hail suppression, hurricane modification proposals

A patent does not mean the technology is operational. Many patents describe theoretical methods. But the existence of patents demonstrates that governments and companies have considered these technologies seriously enough to seek intellectual property protection.

The Welsbach patent (5,003,186) is particularly notable because it describes exactly the kind of atmospheric particle spraying that appears in "chemtrail" discussion. It is a real US patent. It does not prove any spraying is actually occurring. It does prove that this specific method has been formally proposed and patented.

## Section 5 - DARPA and military atmospheric research

The US Defense Advanced Research Projects Agency (DARPA) funds research including atmospheric and climate topics. Documented programs include:

- DARPA sponsored HAARP for its first decades
- Various programs on atmospheric radar and remote sensing
- Climate-related research programs on carbon capture and other topics
- Historical funding for weather modification research

DARPA's public program summaries are available on its website. Some programs are classified. The public record is incomplete but substantial.

The US Air Force 2025 Weather Modification Study (1996, "Weather as a Force Multiplier: Owning the Weather in 2025") is a real US Air Force publication proposing weather modification as a future military capability. It is speculative research, not an operational plan. But it exists and is publicly available. Search for "Owning the Weather in 2025" for the original.

## Section 6 - Climate geoengineering: proposed interventions

Distinct from weather modification (which affects local weather in the short term) is climate geoengineering (which would affect global climate at scale). These are proposed responses to climate change. Some are in research; none are operating at climate-relevant scale.

### 6.1 Solar Radiation Management (SRM)

Reducing incoming solar radiation reaching Earth. Proposed methods:

- **Stratospheric aerosol injection** - releasing sulphate particles into the stratosphere from aircraft, mimicking the cooling effect of large volcanic eruptions
- **Marine cloud brightening** - spraying seawater to increase the reflectivity of low marine clouds
- **Cirrus cloud thinning** - reducing high-altitude cirrus cloud that traps heat
- **Space-based sunshields** - placing reflective structures at the L1 Lagrange point (proposed but far from feasible)

Research on SRM includes:
- Harvard's SCoPEx (Stratospheric Controlled Perturbation Experiment) - Frank Keutsch and David Keith, proposed since 2015. As of the most recent updates, small-scale outdoor experiments have not proceeded due to opposition and ethical review delays.
- Various computer modelling studies by Cornell, Yale, NCAR, and other institutions
- The National Academies of Sciences, Engineering, and Medicine published *Reflecting Sunlight* (2021), a report recommending a controlled US research program on SRM

### 6.2 Carbon Dioxide Removal (CDR)

Removing CO2 from the atmosphere:

- Direct air capture (DAC) - machines that pull CO2 from ambient air. Operating at small scale by companies like Climeworks in Switzerland.
- Bioenergy with carbon capture and storage (BECCS)
- Enhanced weathering (spreading crushed silicate rocks that absorb CO2)
- Ocean alkalinity enhancement
- Reforestation and soil carbon sequestration (already happening at scale, but slowly)

CDR is generally considered more acceptable than SRM because it addresses the cause (atmospheric CO2) rather than a symptom (temperature). Both face scale, cost, and side effect concerns.

### 6.3 Australian and international research

- CSIRO has published on marine cloud brightening research relevant to the Great Barrier Reef
- The Reef Restoration and Adaptation Program (RRAP) includes cloud brightening among its studied interventions
- The UK Royal Society's 2009 report *Geoengineering the Climate* remains a foundational text
- The IPCC AR6 report (2021-2022) includes chapters on carbon dioxide removal
- The Convention on Biological Diversity has issued a moratorium on large-scale geoengineering (non-binding)

### 6.4 The ethics and politics

Legitimate concerns about geoengineering that are widely discussed in academic and policy circles:
- Termination shock - if SRM stops suddenly, warming would resume rapidly
- Moral hazard - the availability of geoengineering may reduce pressure to cut emissions
- Governance - who gets to decide to change the global climate?
- Distributional effects - modifications benefit some regions and harm others
- Precedent - once done, hard to stop
- Unintended consequences - complex atmospheric systems

None of these ethical concerns require conspiracy claims to be serious. They are the actual reasons responsible scientists urge caution.

## Section 7 - The "chemtrails" claim - honest analysis

Given all the above, what is left of the "chemtrails" claim, and what does the evidence say?

### 7.1 What the specific claim usually is

The "chemtrails" claim, as typically presented on social media and in specific documentaries, holds that:
- Commercial aircraft are secretly spraying chemicals into the atmosphere
- The purpose is either climate manipulation, population control, mind control, or other malign intent
- The persistent trails visible behind aircraft are these chemicals rather than water vapour condensation
- Governments are actively concealing this

### 7.2 What the primary source evidence actually shows

- **Cloud seeding is real** (Section 2 above)
- **HAARP was real** (Section 3)
- **DARPA-funded atmospheric research is real** (Section 5)
- **Weather modification patents are real** (Section 4)
- **Climate geoengineering has been researched and proposed** (Section 6)
- **The specific claim that commercial aircraft are spraying chemicals as a covert global program does not appear in the primary sources that document all the above**

The gap matters. The documented cases involve either specific military aircraft, purpose-built cloud seeding aircraft, ground-based facilities, or research equipment. They do not involve commercial passenger jets acting covertly.

### 7.3 Why the confusion is understandable

- Governments have secretly modified weather (Operation Popeye)
- Governments have run classified atmospheric research (HAARP for 21 years)
- Companies have patented atmospheric particle spraying (Welsbach patent)
- Commercial aircraft do leave persistent visible trails on some days
- These facts, put together, make the specific "chemtrails" claim feel more plausible than it might if any single one were the only fact

Recognising the pattern is legitimate; extending it to the specific claim without evidence is not.

### 7.4 What testing would actually look like

Actual scientific testing of atmospheric particle claims would involve:
- Sampling atmospheric particulate composition at altitude, comparing to expected aviation soot and normal aerosols
- Comparing measured composition with what "chemtrail" claims assert would be present (specific metals like barium and strontium claimed to be found, though the sampling methodology of such claims varies)
- Analysing whether persistent contrails are consistent with humidity conditions

Some independent atmospheric measurements have been made. Peer-reviewed atmospheric science does not find the specific composition alleged in the "chemtrail" claim, but does find (as always) traces of natural aerosols and aviation exhaust.

### 7.5 The honest position

The "chemtrails" claim as specifically formulated does not have primary-source evidence. That does not mean:
- Governments do not secretly modify weather (Operation Popeye showed they can and have)
- Governments do not run classified atmospheric research (HAARP)
- Corporations do not patent atmospheric interventions (Welsbach)
- Climate geoengineering is not seriously proposed (SRM research)

Dismissing the whole topic as conspiracy misses the documented cases. Embracing the specific "chemtrails" formulation goes beyond what the primary sources support.

The middle position - engaging honestly with the documented history and current research while being clear about what specific claims are and are not supported - is the most defensible.

## Section 8 - Aviation, air quality, and health

A separate but related issue: aviation exhaust does contain real pollutants that affect air quality.

- Aircraft engines emit particulate matter, nitrogen oxides, sulphur compounds, unburned hydrocarbons
- Airport communities have elevated exposure documented in health studies
- Aviation contributes approximately 2 to 3 percent of global CO2 emissions
- Contrail-induced cirrus adds significant radiative forcing on top

Australian aviation health research includes CSIRO studies on ultra-fine particulate matter near airports. This is real environmental concern documented separately from the weather modification questions.

## Section 9 - Where to read primary sources

Documented programs:
- Bureau of Meteorology publications on cloud seeding
- Snowy Hydro cloud seeding program documentation
- US Air Force declassified documents on Operation Popeye
- Senate hearings on weather modification (1974)
- UK Meteorological Office archival documents on Project Cumulus
- US Patent Office (freely searchable at patents.google.com)
- HAARP official history at University of Alaska Fairbanks
- DARPA public program summaries
- WMO Weather Modification statement of guidance

Research and proposals:
- IPCC AR6 chapters on carbon dioxide removal
- UK Royal Society, *Geoengineering the Climate* (2009)
- National Academies, *Reflecting Sunlight* (2021)
- CSIRO reports on marine cloud brightening
- Harvard SCoPEx documentation

Independent journalism and history:
- Jack Anderson's 1974 Washington Post reporting on Operation Popeye
- Fleming, James Rodger, *Fixing the Sky* (Columbia University Press, 2010) - definitive history of weather modification
- David Keith, *A Case for Climate Engineering* (MIT Press, 2013) - argument in favour of research
- Clive Hamilton, *Earthmasters* (Yale University Press, 2013) - critical perspective

Books that engage with the "chemtrail" claim critically or supportively:
- Nick Begich and Jeane Manning, *Angels Don't Play This HAARP* (Earthpulse, 1995)
- Various self-published works of varying rigour

## Section 10 - What Australians can do

If you want to engage seriously with this topic:
- Read the primary sources yourself. Do not take any single side's summary as complete.
- Look up specific US patents at patents.google.com to see what has been formally proposed
- Read declassified Vietnam-era Operation Popeye documents
- Look at CSIRO and Bureau of Meteorology publications on Australian cloud seeding
- Follow current Reef Restoration and Adaptation Program work
- Attend a public tour of HAARP if you visit Alaska

Trust neither uncritical dismissal nor uncritical acceptance. Both have been used to shut down honest engagement with this real, complicated, historically documented topic.

## See also

- [PFAS / Forever Chemicals](doc.html?d=pfas-forever-chemicals)
- [Climate Policy](doc.html?d=climate-policy)
- [Bureau of Meteorology](doc.html?d=bureau-of-meteorology)
- [CSIRO Research](doc.html?d=csiro-research)
- [ADF / Defence Force](doc.html?d=adf-defence-force)
- [Defence and AUKUS](doc.html?d=defence-aukus)
- [ARPANSA](doc.html?d=arpansa)
- [Propaganda](doc.html?d=propaganda)
- [Critical Thinking](doc.html?d=critical-thinking)
- [Environment Umbrella](doc.html?d=environment-umbrella)
- [AI Data Centres Environmental Impact](doc.html?d=ai-data-centres-environment)
- [Australian History Navigator](doc.html?d=australian-history-navigator)
'''

escaped = json.dumps(MARKDOWN)
js = f'window.DOCS=window.DOCS||{{}};window.DOCS["{SLUG}"]={escaped};\n'
OUT.write_text(js, encoding='utf-8')
print(f'Wrote {OUT}')
print(f'  bytes: {len(js):,}')
print(f'  approx words: {len(MARKDOWN.split()):,}')
