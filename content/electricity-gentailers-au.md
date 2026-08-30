# Electricity, the Big Three Gentailers, and the East Coast Market

A primary-source guide to how Australian electricity retail works, who the big three gentailers are, what vertical integration means in practice, and how the bill you receive each quarter is structured. Sibling to the energy grid telemetry, mining, banking, RBA and government spending, and citizens companion documents in this folder.

This document holds two truths.

The Australian electricity market is documented and concentrated. The Big Three gentailers - AGL Energy, Origin Energy, and EnergyAustralia - account for the substantial majority of east-coast retail customers. Their vertical integration (owning both generation and retail) gives them structural advantages competitors do not have. The Australian Energy Regulator, the Australian Competition and Consumer Commission, and consumer advocacy groups have repeatedly documented this concentration and its effects on consumers.

The electricity system is also genuinely complex. It was designed to deliver a 24-hour reliable supply across a continental grid, not to provide consumer-friendly transparency. The structure that emerged through the 1990s privatisation and 2000s National Electricity Market reforms reflects design choices that traded different objectives off against each other. Some of what looks like gouging is genuine cost passthrough. Some of what looks like cost passthrough is gouging. Both are real and the documented data lets you tell them apart.

Both can be true.

This is not financial advice. For specific bill disputes, the relevant state Energy and Water Ombudsman is free and binding on retailers.

## Abbreviation key

| Acronym | Meaning |
|---|---|
| AEMO | Australian Energy Market Operator |
| AER | Australian Energy Regulator |
| AEMC | Australian Energy Market Commission |
| NEM | National Electricity Market (east coast) |
| WEM | Wholesale Electricity Market (Western Australia) |
| Gentailer | A company that owns both generation and retail |
| NMI | National Metering Identifier (your connection point) |
| DMO | Default Market Offer (price cap in NSW, SA, SE QLD) |
| VDO | Victorian Default Offer |
| ToU | Time of Use (tariff structure) |
| EWON | Energy and Water Ombudsman NSW |
| EWOV | Energy and Water Ombudsman Victoria |
| EWOQ | Energy and Water Ombudsman Queensland |
| EWOSA | Energy and Water Ombudsman South Australia |
| CDR | Consumer Data Right |

## See also in this folder

- `energy-grid-telemetry-au.md` for the meter and data flow side of the same system
- `mining-au.md` for the gas market intersection
- `netzero-surveillance-au.md` for the climate disclosure data layer
- `banking-au.md` for the parallel banking concentration story
- `rba-government-spending-au.md` for the inflation context
- `citizens-companion-au.md` for the broader complaints framework
- `dispute-processes-au.md` for the energy ombudsman pathway in detail
- `consumer-rights-au.md` for the ACL overlay on energy contracts

---

## 1. What a gentailer is

A gentailer owns electricity generation (power stations, wind farms, solar plants, gas peakers) and retail (the company that sends you a bill). The technical English-language term is "vertically integrated electricity company."

The advantage to the gentailer is structural. When wholesale electricity prices spike, a pure retailer (without generation) must pay the spike to source the energy and either absorb the cost or pass it on. A gentailer can supply itself from its own generation at internal cost, effectively self-hedging. In a volatile wholesale market this is a substantial advantage.

The disadvantage to consumers is information. The gentailer's internal cost is not the wholesale spot price. Consumer bills track wholesale price movements but not the actual cost the gentailer paid to supply.

The Australian Energy Regulator and the ACCC have repeatedly studied this dynamic. The ACCC's Retail Electricity Pricing Inquiry (2018) and the AER's annual State of the Energy Market reports are the standard public references.

---

## 2. The Big Three

Three gentailers dominate the east-coast National Electricity Market.

| Company | ASX code | Generation focus | Retail customer base (approx.) |
|---|---|---|---|
| Origin Energy | ORG | Eraring (coal, retiring 2027); large gas portfolio; renewables investment | Around 4.5 million customer accounts |
| AGL Energy | AGL | Loy Yang A (Vic, coal); Bayswater (NSW, coal); growing renewables | Around 4 million customer accounts |
| EnergyAustralia | (private; CLP-owned) | Yallourn (Vic, coal, retiring 2028); Mt Piper (NSW, coal); gas | Around 1.6 million customer accounts |

Source: AER State of the Energy Market 2024 and 2025; company annual reports.

Together, the Big Three account for the substantial majority of east-coast residential retail customers. The remaining share is spread across smaller retailers including Red Energy, Lumo, Powershop, Tango, Alinta, Energy Locals, Glow Power, Mojo, and others. Many smaller retailers are themselves owned by larger entities (Red and Lumo are owned by Snowy Hydro, which is owned by the federal government).

The Big Three are also significant generators. The AER tracks generation market share separately from retail; concentration is similar in both.

---

## 3. The other Australian markets

The east-coast NEM is one of several Australian electricity markets, each with different structures.

| Market | Where | Structure |
|---|---|---|
| NEM | NSW, VIC, QLD, SA, TAS, ACT | Privatised generation and retail; Big Three plus smaller retailers |
| WEM | WA (Perth and south-west) | Synergy is the state-owned retailer for most customers; some private competition |
| NT | Northern Territory | Jacana Energy is the state-owned retailer for most customers |
| Regional WA, NT, remote | Off-grid and isolated systems | Various; many state-subsidised |

Tasmania within the NEM has Aurora Energy (state-owned retailer) plus the Big Three. Aurora dominates Tasmanian residential supply.

The contrast between privatised (NSW, VIC, SA, QLD retail) and state-owned (WA, NT, Tasmania significantly) is one of the structural debates in Australian energy policy. The privatised states have more retail competition; the state-owned markets have less choice but often lower retail prices.

Source: AER State of the Energy Market 2025.

---

## 4. How a bill is built

Your electricity bill has roughly the following components, though the exact breakdown varies by retailer and state.

| Component | What it is | Approximate share of a typical bill (2025) |
|---|---|---|
| Wholesale energy | What the retailer paid for the energy in the wholesale market (or its internal cost) | 30-40% |
| Network charges | What the distributor (poles and wires owner) charges for transmission and distribution | 30-40% |
| Environmental and other government charges | Renewable energy scheme costs, state-feed-in tariff legacy, federal solar credits | 5-15% |
| Retail margin and operating costs | What the retailer keeps to run the business and as profit | 10-20% |
| GST | 10% on top | 10% (separately calculated) |

Source: AER Default Market Offer (DMO) determinations; Essential Services Commission Victorian Default Offer determinations.

The structure means three different parties profit from your bill: the wholesale generator (often the same company as your retailer for the Big Three), the distributor (a separate, mostly state-owned or quasi-state company in your state), and the retailer.

### 4.1 The distributor

The distributor owns the poles and wires from the transmission grid to your property. Distributors are mostly natural monopolies with state-set revenue caps regulated by the AER.

| State | Major distributors |
|---|---|
| NSW | Ausgrid (Sydney), Endeavour Energy (Western Sydney), Essential Energy (regional NSW) |
| VIC | AusNet Services, CitiPower, Powercor, Jemena, United Energy |
| QLD | Energex (south-east), Ergon (rest of state) |
| SA | SA Power Networks (private) |
| TAS | TasNetworks (state-owned) |
| ACT | Evoenergy |
| WA | Western Power (state-owned for SWIS) |

You cannot choose your distributor. They are geographically fixed. Their charges flow through your retailer's bill.

### 4.2 The wholesale market

AEMO runs a 5-minute dispatch market across the NEM. Generators offer to supply at prices they nominate; AEMO accepts the cheapest first until demand is met. The marginal accepted price sets the wholesale price for that 5-minute interval.

Wholesale prices vary dramatically through the day. In normal conditions they range from $50/MWh to $200/MWh. During heatwaves or generator outages they can spike to the market cap (currently $17,500/MWh) for short periods.

A gentailer with internal generation is largely insulated from these spikes. A pure retailer must hedge using futures contracts on the ASX Energy market (formerly d-cypha trade) or absorb them.

---

## 5. The 2022-23 price crisis

The east-coast electricity market experienced its most severe price crisis since the establishment of the NEM in 2022.

| Driver | Detail |
|---|---|
| International gas prices | The Ukraine war pushed LNG export prices to multi-year highs; east-coast gas prices followed because Australian east-coast gas is exported as LNG (see `mining-au.md` section 5) |
| Coal generation outages | Yallourn, Mt Piper, and Eraring had concurrent unplanned outages |
| Heatwave demand | Summer 2022-23 peak demand stressed supply |
| Wholesale price spikes | AEMO suspended the wholesale market in June 2022 for the first time ever |
| Retail price increases | The Default Market Offer rose 21-23% in 2023 across NSW, SA, and SE QLD; the Victorian Default Offer rose around 25% |

The federal government's response included:

| Response | What |
|---|---|
| Energy Bill Relief Fund | Up to $500 in rebates applied automatically to bills for eligible households |
| Coal price cap | Temporary cap on the export price of thermal coal supplied to domestic generators |
| Gas price cap | Temporary cap on east-coast wholesale gas |
| Capacity Investment Scheme | Federal scheme to underwrite new dispatchable generation |
| Continued Energy Bill Relief | Extended into 2024 and 2025 |

Source: AER State of the Energy Market 2023 and 2024; AEMO Quarterly Energy Dynamics; Treasury Energy Bill Relief Fund factsheets.

The Big Three's profits in this period were a politically charged topic. AGL reported a $1.26 billion underlying profit for FY2024. Origin reported similarly large numbers. Critics including the Australia Institute argued that the gentailer structure allowed the Big Three to profit from the same spikes that hurt consumers. The Big Three argued that their long-term hedges, asset write-downs (especially on retiring coal), and reinvestment in renewables meant the headline profits did not flow straight to dividends.

Both perspectives are documented and contested. The documented numbers are in the company annual reports and the AER market reports.

---

## 6. Hardship and the practical pathway

Every Australian electricity retailer must offer a hardship program under the National Energy Retail Law (or equivalent state legislation).

### 6.1 Your rights under hardship

| Right | Detail |
|---|---|
| Payment plan you can actually afford | The retailer must offer an affordable repayment plan |
| No disconnection while engaging | The retailer cannot disconnect you while you are engaged with the hardship team |
| Access to government assistance | The retailer must inform you of any concession or rebate you may be eligible for |
| Free energy efficiency information | The retailer must provide it on request |
| Free interpreter | If English is not your first language |

Source: National Energy Retail Law (in force across NSW, QLD, SA, ACT, TAS); equivalent provisions in VIC under the Energy Retail Code of Practice.

### 6.2 The state ombudsmen

If your retailer refuses fair hardship arrangements, lodge with your state Energy and Water Ombudsman.

| State | Ombudsman | Phone |
|---|---|---|
| NSW | EWON | 1800 246 545 |
| VIC | EWOV | 1800 500 509 |
| QLD | EWOQ | 1800 662 837 |
| SA | EWOSA | 1800 665 565 |
| WA | EWOWA | 1800 754 004 |
| TAS | Ombudsman Tasmania | 1800 001 170 |
| ACT | ACAT | (02) 6207 1740 |

All are free, independent, and their decisions bind retailers up to defined caps.

### 6.3 Concessions and rebates

Each state has a low-income concession applied to bills, typically requiring a Centrelink card. Rough annual amounts (verify current state rates):

| State | Concession (approx. per year) |
|---|---|
| NSW | Low Income Household Rebate around $285; Family Energy Rebate around $180 |
| VIC | Annual Electricity Concession around 17.5% of usage |
| QLD | Electricity Rebate around $370 |
| SA | Energy Concession around $260 |
| WA | Energy Assistance Payment around $360 |

Source: each state Department of Communities or Department of Treasury energy concession pages.

---

## 7. Switching retailers

Switching is free. The new retailer handles the switch with your distributor. There is no service interruption.

The comparison tools:

| Tool | Where |
|---|---|
| Energy Made Easy (federal) | energymadeeasy.gov.au |
| Victorian Energy Compare | compare.energy.vic.gov.au |

The savings from switching can be $200-500 per year for average households, particularly if you have been with the same retailer for years on a legacy plan. The default offer (DMO/VDO) is a price cap, not a "good deal" - retailers often offer better than the default to attract or retain customers.

The barrier to switching is usually inertia, not cost. The two comparison tools above remove the inertia barrier.

---

## 8. Smart meters and the 2030 rollout

The AER's accelerated smart meter rollout target is 30 November 2030 for all NEM households. Meters are being progressively replaced where the existing accumulation meter has failed or where the customer requests one.

| Item | Detail |
|---|---|
| Cost | No installation fee where the retailer initiates |
| Notice | Five-day installation window notice required |
| Tariff freeze | The retailer cannot change your tariff structure to time-of-use without consent for the first 2 years after installation |
| Opt-out | Limited; opt-out provisions exist in some states for genuine technical or health concerns |

The detailed data flows are in `energy-grid-telemetry-au.md`.

---

## 9. The honest framing - in one table

| Truth 1 (documented) | Truth 2 (context) |
|---|---|
| The Big Three gentailers dominate east-coast retail and generation | The market structure that allows this is a deliberate policy choice from the 1990s-2000s and is regularly debated in Parliament |
| The 2022-23 price crisis was severe and the Big Three made record profits | Some of the profit reflects long-term hedging that did not directly flow to dividends; some did |
| Concessions and hardship programs are mandated and underused | The communication is mostly the retailer's responsibility, and many eligible customers are not informed |
| The Default Market Offer is a price cap, not a competitive offer | Customers who do not switch typically pay more than they need to |
| Vertical integration creates structural advantages | Some of the gentailer profit reflects genuine cost of running generation assets, not just market power |
| The 2030 smart meter rollout will change pricing structures | The data side is genuinely complex; see `energy-grid-telemetry-au.md` |

---

## 10. What you can actually do

| Action | How |
|---|---|
| Check if you are eligible for a state concession | Each state Department of Communities or Department of Treasury energy page |
| Apply for the Energy Bill Relief Fund | Applied automatically; check your bill |
| Switch retailer if on a legacy plan | Energy Made Easy or Victorian Energy Compare |
| Apply for hardship if struggling | Call your retailer; ask for the hardship team specifically |
| Escalate to the state ombudsman if refused | Free, binding, independent |
| Reduce consumption | Bigger lever than switching: insulation, appliance choices, behaviour |
| Install solar if owning | Substantial bill reduction; talk to multiple installers |
| Consider battery if installing solar | Currently expensive but improving; the Australian Battery Subsidy from the federal government commenced 2025 |

---

## 11. Where to read the primary sources

| Source | Where | What it provides |
|---|---|---|
| Australian Energy Regulator | aer.gov.au | State of the Energy Market reports; DMO determinations |
| Australian Energy Market Operator | aemo.com.au | Wholesale market data; system reliability |
| Australian Energy Market Commission | aemc.gov.au | National Electricity Rules |
| Australian Competition and Consumer Commission | accc.gov.au | Retail Electricity Pricing Inquiry; ongoing reports |
| Department of Climate Change, Energy, the Environment and Water | dcceew.gov.au | Federal policy; Energy Bill Relief Fund |
| Essential Services Commission of Victoria | esc.vic.gov.au | Victorian Default Offer; consumer protection |
| Independent Pricing and Regulatory Tribunal (NSW) | ipart.nsw.gov.au | NSW pricing reviews |
| Queensland Competition Authority | qca.org.au | QLD pricing reviews |
| Energy Consumers Australia | energyconsumersaustralia.com.au | Independent consumer research |
| Energy Networks Australia | energynetworks.com.au | Distributor industry body |
| Energy Made Easy | energymadeeasy.gov.au | Federal retail offer comparison |
| Victorian Energy Compare | compare.energy.vic.gov.au | VIC retail offer comparison |
| Synergy (WA) | synergy.net.au | WA's state-owned retailer |
| Each state Energy and Water Ombudsman | ewon.com.au, ewov.com.au, ewoq.com.au, ewosa.com.au | Free dispute resolution |

---

## 12. Known gaps and workarounds

| Gap | Why | Workaround |
|---|---|---|
| Comparing offers requires reading bills | Pricing is complex by design | Energy Made Easy auto-uploads if you have a recent bill |
| Long-term gentailer profits are hard to track | Multiple subsidiaries and accounting choices | Company annual reports and AER market reports |
| The wholesale market price is not what your retailer paid | Internal hedging is opaque | AER market reports provide aggregate context |
| State concessions are under-claimed | Communication gap | Check your state's energy concession page; centrelink-au.md for entitlement check |
| Smart meter rollout is uneven across distributors | State-level variation | The 2030 deadline is fixed; you can request earlier if your meter has failed |
| Solar feed-in tariffs have dropped sharply | Market saturation | Newer installs make sense for self-consumption, not export |

---

## 13. Editorial notes

The Big Three gentailer structure is a political-economy story as much as an engineering story. The numbers in this document are from public regulator reports and company annual reports; the framing is informed by both consumer advocacy (Energy Consumers Australia, the Australia Institute) and industry analysis (Energy Networks Australia, the gentailers' own filings). The two-truths frame at the top is the protective frame: real structural concentration AND real complexity.

Two-truths summary:

The east-coast electricity market is structurally concentrated and the 2022-23 crisis hurt consumers significantly. Hardship and concession programs are real but under-claimed. Switching retailers saves real money for households on legacy plans. The state Energy and Water Ombudsmen are free, binding, and underused.

The market structure is also a product of deliberate policy choices that traded different objectives off against each other. Some of what looks like profiteering is genuine cost passthrough. Some of what looks like cost passthrough is structural profit. The documented data lets you tell them apart, and the regulatory architecture is being actively reformed.

Both are true.

Last verified: 2026
