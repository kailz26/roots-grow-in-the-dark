# Roots Grow in the Dark - Cluster Mapping

Maps the 30 documents to 7 primary clusters, with secondary cluster tags for cross-cluster connections (the "interoperability" lines for the future D3 map).

Each doc has:
- **Primary cluster** - the main topic bucket; this is where the doc appears in the cluster-browse on the homepage
- **Secondary clusters** - other relevant clusters; this is where the D3 map will draw connecting lines between cluster groups
- **One-line description** - displayed in tooltips on the map and in the doc browse

## Clusters (7)

1. **Law & Rights** - statutes, complaint pathways, tenancy, consumer, travel, legal research
2. **Government** - how laws are made, Centrelink, Medicare, system navigation
3. **Finance** - banking, cash, consumer payments, estate
4. **Infrastructure** - physical systems, data centres, cameras, energy, emissions
5. **Health** - body literacy, mental health, hormonal, foundations, food, nutrition
6. **Technology** - identity, surveillance, cyber security, information environment
7. **Society** - community, mutual aid, emergency preparedness, civic action

---

## The 30 documents

### Law & Rights (7 primary)

| Doc | Secondary | One-line |
|---|---|---|
| `citizens-companion-au.md` | Society | Your rights, complaints pathways, FOI templates, DV safety, NDB response |
| `legal-framework-au.md` | Government, Technology | Privacy Act, surveillance Acts, TIA Act, SOCI Act, AML/CTF |
| `housing-and-rental-au.md` | Society | Tenancy rights, bonds, evictions, landlord surveillance, neighbour disputes |
| `consumer-rights-au.md` | Finance | Australian Consumer Law, right to repair, telematics, mobile unlocking |
| `travel-rights-au.md` | Finance | Flights, cruises, accommodation, travel insurance, passports |
| `austlii-guide-au.md` | Technology | How to research Australian law using free AustLII database |
| `manipulation-and-gaslighting-au.md` | Health, Society | Recognising manipulation in work, news, relationships, family |

### Government (3 primary)

| Doc | Secondary | One-line |
|---|---|---|
| `political-mechanics-au.md` | Law & Rights | How laws are made, voting, budgets, oversight, public submissions |
| `centrelink-au.md` | Health, Society | Centrelink navigation, payments, mutual obligations, appeals |
| `system-navigation-au.md` | Health, Finance | Medicare, PBS, banking, insurance, telco - the things that bank on you not knowing |

### Finance (2 primary)

| Doc | Secondary | One-line |
|---|---|---|
| `cash-and-payment-privacy-au.md` | Technology | Cash, payment surveillance, banking metadata, AUSTRAC reporting |
| `before-you-die-au.md` | Law & Rights | Digital legacy, wills, super, executor duties, immediate aftermath |

### Infrastructure (4 primary)

| Doc | Secondary | One-line |
|---|---|---|
| `data-centres-au.md` | Technology | Australian data centres, cloud sovereignty, IRAP, SOCI Act |
| `energy-grid-telemetry-au.md` | Technology, Law & Rights | Smart meters, NMI, CDR Energy, DER register, AEMO |
| `surveillance-cameras-au.md` | Technology, Law & Rights | CCTV, ANPR, body-worn cameras, facial recognition in public spaces |
| `netzero-surveillance-au.md` | Government | Clean Energy Regulator, NGER, ACCU, AASB S2 climate disclosure |

### Health (7 primary)

| Doc | Secondary | One-line |
|---|---|---|
| `mental-health-au.md` | Society | Crisis lines, Mental Health Treatment Plan, therapies, peer support |
| `body-literacy-au.md` | Health | TGA framework, herbal medicines, soil-food-body, mineral testing, wellness influencers |
| `reproductive-hormonal-au.md` | Health | Endometriosis, menopause, PCOS, men's hormonal health, the under-served layer |
| `foundations-au.md` | Health | Sleep, movement, sun, breath, connection - the compounding foundations |
| `food-growing-au.md` | Society | Climate zones, native bush foods, soil safety, seed saving, backyard chickens |
| `food-system-au.md` | Society | Supermarket navigation, labels, microplastics, hexane, meat ethics, duopoly |
| `grocery-cheat-sheet-au.md` | Society | Printable in-aisle reference for label reading and additive numbers |

### Technology (4 primary)

| Doc | Secondary | One-line |
|---|---|---|
| `identity-au.md` | Government, Law & Rights | Digital ID Act, NDLFRS, FVS, TEx, state digital licence apps |
| `workplace-surveillance-au.md` | Law & Rights | NSW WSA, ACT WPA, M365/Workspace telemetry, biometric attendance |
| `cyber-security-au.md` | Society | ACSC priority three, MFA, password managers, recovery contacts, breach response |
| `information-hygiene-au.md` | Society | Manipulation, propaganda, algorithmic amplification, media literacy |

### Society (3 primary)

| Doc | Secondary | One-line |
|---|---|---|
| `community-action-au.md` | Society | Pooling resources, organising, mutual aid, advocacy groups, burnout prevention |
| `mutual-aid-au.md` | Society | Skill swaps, tool libraries, time banking, information swapping, Buy Nothing |
| `emergency-preparedness-au.md` | Society | Bushfire, flood, cyclone, heatwave, blackout - Australian disaster reality |

---

## Counts

- Law & Rights: 7
- Government: 3
- Finance: 2
- Infrastructure: 4
- Health: 7
- Technology: 4
- Society: 3

Total: **30 documents**

## Cross-cluster connection summary

These docs touch multiple clusters and will get cross-cluster connection lines in the D3 map:

- `manipulation-and-gaslighting` connects Law & Rights, Health, Society
- `legal-framework` connects Law & Rights, Government, Technology
- `system-navigation` connects Government, Health, Finance
- `centrelink` connects Government, Health, Society
- `before-you-die` connects Finance, Law & Rights
- `energy-grid-telemetry` connects Infrastructure, Technology, Law & Rights
- `surveillance-cameras` connects Infrastructure, Technology, Law & Rights
- `identity` connects Technology, Government, Law & Rights
- `workplace-surveillance` connects Technology, Law & Rights
- `food-growing`, `food-system`, `grocery-cheat-sheet` all connect Health and Society
- `cyber-security`, `information-hygiene` both connect Technology and Society
- `austlii-guide` connects Law & Rights and Technology

This is the visualisation of "how systems link together" that the homepage promises. The cross-cluster lines are the project's core thesis made visible.

---

Last verified: 11 May 2026.
