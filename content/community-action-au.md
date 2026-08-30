# Community and Collective Action - Doing It Together

A practical guide to organising, pooling resources, and building durable infrastructure for surveillance accountability and privacy advocacy. Sibling to the data centres, surveillance cameras, identity, energy grid telemetry, workplace surveillance, legal framework, net zero, citizen's companion, and political mechanics documents in this folder.

Where the citizen's companion tells you what you can do alone, this one tells you what we can do together. The infrastructure mapped in the other documents was built collectively over decades; resistance and accountability are also collective work.

## Abbreviation key

| Acronym | Meaning |
|---|---|
| FOI | Freedom of Information |
| GIPA | Government Information (Public Access) Act 2009 (NSW) |
| RTI | Right to Information (Qld, Tas) |
| VPS | Virtual Private Server (cloud hosting) |
| MDM | Mobile Device Management |
| ACTU | Australian Council of Trade Unions |
| APF | Australian Privacy Foundation |
| EFA | Electronic Frontiers Australia |
| DRW | Digital Rights Watch |
| HTI | Human Technology Institute (UTS) |
| AGM | Annual General Meeting |
| PJCIS | Parliamentary Joint Committee on Intelligence and Security |

## See also in this folder

- `citizens-companion-au.md` for individual rights and complaint pathways
- `political-mechanics-au.md` for influencing laws and budgets
- `legal-framework-au.md` for the statutory architecture
- `mutual-aid-au.md` for swap groups, tool libraries, information swapping, and the practical "what does collective look like on my street" layer
- `food-growing-au.md` for community gardens, food swaps, and the low-data alternative to supermarket supply chains
- `body-literacy-au.md` for the TGA framework, herbal medicine evidence, soil-to-body nutrient continuum, and the wellness-grift boundary
- `food-system-au.md` for supermarket navigation, labels, microplastics, vegetable oils and hexane, meat ethics, and the Coles/Woolworths duopoly
- All seven topic source maps

---

## 1. Why collective action matters

Surveillance is a collective action problem. Individual opt-outs (using cash, avoiding facial recognition, not using smart meters) are often impractical, expensive, or impossible. Collective work can:

- **Pool resources** for FOI requests, legal advice, technical tools, and venue hire.
- **Share knowledge.** One person's successful FOI of a council's CCTV register becomes everyone's starting template.
- **Amplify complaints.** A single OAIC complaint is a statistic. Five hundred coordinated complaints with similar evidence is a pattern that shifts regulatory attention.
- **Create political pressure.** MPs respond more to organised groups than to individual constituents. Submissions to parliamentary inquiries that come from a known group with members in multiple electorates carry more weight.
- **Build mutual aid.** Help neighbours, friends, family who are less technical, less mobile, more vulnerable, or just busier.
- **Outlast individual burnout.** Surveillance reform is a long game. Distributing the work makes it sustainable.

---

## 2. How to save money by pooling resources

| Activity | Individual cost | Pooled approach |
|---|---|---|
| ASIC company extract | \$19 to \$40 per search | Same per search (no bulk discount). Share knowledge of what to search and how to interpret. |
| Land title search | \$15 to \$40 per title | Same per search. Pool insights into who owns what land. |
| Legal advice (brief consultation) | \$300 to \$600 per hour | Community legal fund. Small recurring contributions (\$5 to \$10 per month per member) build a shared fund. |
| Legal advice (in-depth, specific case) | \$5,000 to \$20,000+ | Crowdfund via GoFundMe, Chuffed, or your own platform. Public campaigns attract donations beyond the immediate community. |
| FOI / GIPA / RTI application fees | Around \$30 per non-personal request | Most fees are waived for personal information. For non-personal requests in the public interest, a small pooled fund covers the fee. |
| Technical tools (VPN, encrypted email, password manager) | \$5 to \$15 per month per user | Family or group plans. ProtonMail and 1Password have family plans for up to 6 users at a lower per-user rate. |
| Workshop or training space | \$100 to \$300 per session | Library meeting rooms are free in most local government areas. Community halls are often cheap. Use someone's living room for small groups. |
| Newsletter / mailing list infrastructure | \$10 to \$50 per month | Free tier of MailerLite, Buttondown, or Substack covers small groups (under 1,000 subscribers). |

### 2.1 Worked example: pooling for an FOI

1. Identify a council CCTV camera register you want.
2. Draft the FOI request (free; templates are in `citizens-companion-au.md` Appendix A).
3. Estimate the application fee. NSW GIPA non-personal requests are typically around \$30.
4. Post in your community group: "Five people donate \$6 each, we get the camera register for our suburb. I will share the results publicly."
5. If the request is refused, the refusal notice is itself useful (it reveals what the council claims is confidential and can be appealed to the state Information Commissioner).
6. Cross-publish results to Right to Know (<https://www.righttoknow.org.au/>) so future researchers benefit.

### 2.2 FOI as a campaign tool (not just one request)

A single FOI is information. A series of FOIs is a campaign.

- **Baseline FOI.** File a narrow, specific request to establish the current state of play. "Number of ANPR cameras in [suburb] and their retention period."
- **Follow-up FOI.** After a policy change, media story, or complaint, file a follow-up to see what changed. "Number of times police accessed private CCTV footage without a warrant in the 12 months following [event]."
- **Comparative FOI.** Multiple groups in different suburbs, councils, or states file the same request. Compare the responses. Discrepancies between agencies reveal differences in policy or practice that can be highlighted publicly.
- **Disclosure log FOI.** Request the agency's own disclosure log (a list of FOI requests they have already processed). This tells you what others have asked for, and you may get those documents without filing a fresh request.
- **Refusal as evidence.** An agency's refusal to release information is itself information. It suggests the information exists and the agency does not want it public. A refusal can be appealed to the state Information Commissioner or Ombudsman. A pattern of refusals across multiple agencies may be newsworthy.

---

## 3. Building a community platform - three phases

You do not need to build a platform from scratch. Use existing tools first, then scale.

### Phase 1: Use existing platforms (free, zero technical overhead)

| Platform | Best for | Privacy considerations |
|---|---|---|
| Signal group | Real-time private discussion, file sharing | End-to-end encrypted. Minimal metadata. Best for small, trusted groups (up to 1,000 participants per group). |
| Public Reddit subreddit | Broad discussion, news sharing, asking questions | Reddit collects data. Use a pseudonym. Do not share identifying material if anonymity matters. |
| Matrix via Element app | Decentralised, encrypted alternative to Discord | Can self-host. Steeper learning curve. End-to-end encrypted by default. |
| Mastodon on an Australian instance | Public or private posts, less centralised | Choose an instance with privacy policies you trust (aus.social is a long-running Australian instance). |
| Discord server | Real-time chat, voice, file sharing | Discord collects data and its privacy policies have shifted over time. Not end-to-end encrypted. Avoid for sensitive coordination. |
| Loomio | Decision-making, voting, consensus tools | Used by co-ops and community groups. Free for small groups. |

### Phase 2: Structured knowledge base (wiki)

A place to store FOI results, complaint outcomes, vendor research, and legal analysis that outlasts any single conversation.

| Tool | Cost | Best for |
|---|---|---|
| GitHub public repository | Free for public repos | Technical users; markdown files; version control. Free hosting for static documentation. |
| HackMD / HedgeDoc | Free | Collaborative markdown editing. HedgeDoc is self-hostable. |
| MediaWiki (self-hosted) | \$5 to \$10 per month hosting | Full wiki, the same platform Wikipedia uses. Steeper learning curve. |
| Notion (shared workspace) | Free for small teams | Easy to use. Not open source. Data sits on Notion's servers. |
| Obsidian with synced vault | Free (app); cheap (Nextcloud or similar sync) | Markdown files, local-first, can be synced across users. Requires modest tech comfort. |

**Recommendation for a small community (under 50 active members):**

- Signal group for private discussion
- A public subreddit for broader engagement
- GitHub repository for FOI results, templates, and research
- Notion (free tier) for collaborative to-do lists and meeting notes

This costs \$0 and takes a weekend to set up.

### Phase 3: Self-hosted community platform (when you outgrow the free options)

| Platform | Approximate hosting cost | Technical skill required |
|---|---|---|
| Lemmy (Reddit alternative, federated) | \$10 to \$20 per month VPS | Medium (Docker Compose) |
| Discourse (forum software) | \$20 to \$50 per month | Medium; one-click installs available |
| Mobilizon (event management, federated) | \$10 to \$20 per month | Medium |
| Nextcloud (file sharing plus chat plus calendar) | \$10 to \$20 per month | Medium |

**Cheapest option for a community of 50 to 100 active users:** A \$5 to \$10 per month VPS (Linode, DigitalOcean, Vultr, BinaryLane for an Australian provider) running Lemmy or Discourse. Many providers offer one-click installs.

### 3.1 Right to Know as a collective resource

Right to Know (<https://www.righttoknow.org.au/>) is a public archive of FOI requests and responses across federal, state, and territory agencies. It is a community resource as much as a personal one.

- **Before drafting your own FOI**, search the site for similar requests. Someone may already have FOI'd your council's CCTV register or your state police's ANPR locations.
- **When your group gets a successful FOI response**, upload it to Right to Know (redact personal information first). This builds the collective archive.
- **For some federal agencies** you can lodge FOI requests directly through Right to Know. The site keeps a copy of the request and response automatically. For state agencies, use the state's portal or email but consider cross-posting to Right to Know.
- **Browse by agency** (Home Affairs, NSW Police, City of Sydney, etc.) to see what has already been released about surveillance systems. This often saves you from filing.

---

## 4. Mutual aid - practical support for community members

Not everyone can afford a VPN, legal advice, or the time to draft an FOI. Mutual aid fills the gap.

| Need | How a community can help |
|---|---|
| Drafting an FOI request | Share templates (see `citizens-companion-au.md` Appendix A). Peer review each other's requests before submission. |
| Paying FOI application fees | Small pooled fund (for example \$5 per month per member). When someone needs to submit a non-personal FOI with a fee, the fund covers it. |
| Legal advice | Pooled fund for a single-hour advice session with a privacy lawyer. Take detailed anonymised notes and share with the community. |
| Technical help (installing Signal, VPN, password manager) | Organise a digital privacy workshop. More tech-savvy members help others. |
| Accompanying someone to a council meeting, FWC hearing, or court | Moral support, note-taking, helping with logistics. Hearings can be intimidating alone. |
| Childcare or transport | Enables parents and people without cars to attend meetings or workshops. |
| Language support (translating FOI templates, privacy policies, OAIC guidance) | If your community includes non-native English speakers, translate the key documents. |
| Tech-poverty support | Some members may not have computers, smart phones, or reliable internet. Provide library access information; share Wi-Fi hotspots; arrange phone-based participation. |

### 4.1 Handling money in a community group

Pooled funds work if the group is transparent about money. Without basic discipline, money is the fastest way to break a group.

**Small amounts (under \$500):** A trusted member can hold the fund in a separate bank account. A personal account is acceptable for very small groups, but open a dedicated account if possible to keep group money separate from personal money.

**Larger amounts (over \$1,000):** Open a dedicated bank account in the group's name. Some banks allow unincorporated associations to open accounts with two signatories (so no single person can move money alone).

**Transparency:** Publish a simple spreadsheet to members every quarter showing opening balance, income (donations, member contributions), expenses (FOI fees, legal advice, hosting, venue hire), and closing balance.

**Rotate the treasurer role annually** to avoid burnout and reduce single-point-of-failure risk. The retiring treasurer hands over the spreadsheet, account access, and a one-page brief to the incoming one.

**Incorporated association status** (optional, for grant eligibility or limited liability). State-by-state rules. Typically requires:

- Annual General Meeting
- Audited or reviewed accounts (depending on size)
- Lodging annual returns with state fair trading (Consumer Affairs Vic, NSW Fair Trading, Office of Fair Trading Qld, etc.)
- Public officer registration

This is extra work; do it only if you need grants, want liability protection for committee members, or want to sign contracts in the group's name.

**Small grants** are available from some councils and state governments. Typically under \$5,000 for community safety, digital inclusion, or community legal education. Check your local council's website and your state's grants portal. Some grants require incorporated association status; others accept auspicing arrangements (a larger organisation receives the grant on your behalf).

---

## 5. Existing Australian groups you can join or learn from

| Group | Focus | How to engage |
|---|---|---|
| Digital Rights Watch | National advocacy, campaigns, submissions on digital rights and surveillance | Website, mailing list, social media. URL: <https://digitalrightswatch.org.au/> |
| Electronic Frontiers Australia | Digital rights, policy, legal | Paid membership. URL: <https://efa.org.au/> |
| Australian Privacy Foundation | Privacy law reform, submissions | Paid membership. URL: <https://privacy.org.au/> |
| Human Technology Institute (UTS) | Academic research and policy work on facial recognition, AI governance | Public reports and submissions. URL: <https://www.uts.edu.au/human-technology-institute> |
| Justice and Equity Centre (formerly PIAC) | Public interest legal work | Submissions and case work. URL: <https://jec.org.au/> |
| Cyber Civil Rights Initiative Australia | Image-based abuse advocacy and support | Works with eSafety Commissioner. |
| Salinger Privacy | Professional privacy commentary and training | Free blog. URL: <https://www.salingerprivacy.com.au/> |
| Tenants Union (state-based) | Residential surveillance (landlord cameras, smart meters in rentals) | State-based; for example Tenants' Union of NSW at <https://www.tenants.org.au/> |
| Your industry union | Workplace surveillance | Join your union. Surveillance is a collective bargaining issue. See `workplace-surveillance-au.md` section 10. |
| Liberty Victoria | Civil liberties advocacy | URL: <https://libertyvictoria.org.au/> |
| NSW Council for Civil Liberties | Civil liberties | URL: <https://www.nswccl.org.au/> |
| Queensland Council for Civil Liberties | Civil liberties | URL: <https://www.qccl.org.au/> |
| SA Council for Civil Liberties | Civil liberties | URL: <https://www.sacouncilforcivilliberties.org.au/> |

If none of these fit your local focus, starting your own group is a reasonable option.

---

## 6. Starting a local group - step by step

1. **Find 2 to 3 other interested people.** Friends, neighbours, colleagues, or online contacts. The minimum viable group is small.
2. **Choose a focus area.** A specific issue you can act on (council CCTV in your suburb, smart meter opt-outs, workplace monitoring in your industry, school surveillance at your child's school). Specific beats general.
3. **Set up a Signal group.** Private, encrypted, free.
4. **Meet in person.** Café, library, someone's living room. Discuss what you want to achieve, who does what, and how decisions get made.
5. **Pick a first project.** Something concrete and achievable. Example: FOI the council's CCTV camera register; create a map of cameras in your suburb; publish the results.
6. **Share results publicly.** Reddit, GitHub, a public blog, local media, Right to Know. Public results recruit more members and give your group credibility.
7. **Recruit more members.** Post on local Facebook groups, neighbourhood platforms, Reddit. Put flyers on community noticeboards. Word-of-mouth via existing members.
8. **Formalise if needed.** Optional. Become an incorporated association if you want to apply for grants, open a bank account, or sign contracts. State-based associations registry.
9. **Scale gradually.** Once you have 20 to 30 active members, consider a public subreddit, a Discourse forum, or a public mailing list.
10. **Build relationships with adjacent groups.** Talk to civil society organisations (DRW, EFA, APF), local journalists, sympathetic MPs, and unions covering your industry.

**Cost to start:** \$0. Signal is free. Meeting in a library is free. FOI templates are free.

### 6.1 Running a meeting

Basic mechanics that make the difference between a productive group and one that fizzles.

- **Agenda.** Keep it short. Welcome, review of previous actions (if any), current project, division of tasks, next meeting date. 60 minutes maximum.
- **Chair.** One person keeps time and moves through the agenda. Rotate each meeting.
- **Minutes.** One person writes down decisions, action items, who is doing what, and deadlines. Share with the group within 48 hours. Minutes do not need to be verbatim; they just need to be actionable.
- **Decision making.** For small groups, informal consensus works (no one strongly objects). For larger groups, simple majority vote on major decisions (how to spend pooled funds, whether to make a public submission). Document how decisions are made so new members know.
- **Action items.** Every discussion should end with a named person and a deadline. "Someone should FOI the council" is not an action item. "Jane will draft the FOI by Friday; Tom will review by Monday; Jane will submit by Wednesday" is an action item.

### 6.2 Onboarding new members

Groups that do not actively onboard new members stagnate.

- **Buddy system.** Assign a current member as the point of contact for a new member's first month. Answer questions, invite to meetings, brief on group norms.
- **Introductory meeting.** First meeting for new members covers what the group does, what it does not do, the decision-making process, the code of conduct, and who to talk to if something goes wrong.
- **Code of conduct.** A short one-page document stating expected behaviour: respectful disagreement, confidentiality of sensitive information (for example, names of survivors), no harassment, no outing of pseudonymous members. Post it in your Signal group and read it at the start of every in-person meeting.
- **Division of labour.** Not everyone needs to be a researcher. Some members can do outreach, some can proofread FOI requests, some can provide childcare at meetings, some can manage the mailing list, some can handle social media. Ask new members what they are willing and able to do.
- **Exit path.** Members should be able to leave without follow-up. Do not pressure inactive members. Keep a private list of who has opted out of further contact.

---

## 7. Tools for collective influence

Beyond FOI and direct advocacy, several civic channels respond to organised groups more than to individuals.

### 7.1 Making a submission to a parliamentary inquiry

- **Find open inquiries.** Go to <https://www.aph.gov.au/Parliamentary_Business/Committees>. Filter by "Open for submissions". Relevant committees include PJCIS (intelligence and security), Senate Legal and Constitutional Affairs (privacy and surveillance), and Senate Environment and Communications (metadata, online safety).
- **Read past submissions.** Before writing yours, read 5 to 10 past submissions to the same committee. Look at formatting, length, tone, and the types of evidence cited (case law, FOI results, academic research).
- **Write a short submission.** 2 to 5 pages. Identify yourself or your group and your interest. State your position clearly ("the Bill should be amended to require judicial warrant for metadata access"). Provide evidence (FOI results, case law from AustLII, your own experience). Be specific. Avoid general political statements.
- **Submit via the committee's online portal.** You do not need to be a lawyer. You do not need to be an expert. You just need to be a citizen with a view and some evidence.
- **Coordinate with other groups.** If multiple groups make the same recommendation with different evidence, the committee takes it more seriously. Share your draft with other groups before submitting.
- **Follow up.** Committees publish submissions online. They may invite you to give evidence in person or by video link. If they do, prepare a 5-minute oral statement and be ready for questions.

### 7.2 Using local government (councils)

Councils are often more accessible than state or federal agencies and operate many surveillance systems directly.

- **Councils operate** CCTV in public spaces, ANPR at council car parks, body-worn cameras for rangers, smart meters for council buildings, EV charging stations with cameras.
- **Councillors are accessible.** Your local councillor will usually meet with a small group of constituents. They have limited staff but are elected by the same people you are organising.
- **What to ask for.** Public CCTV camera register, retention policy, data-sharing agreements with police, privacy impact assessments for any new surveillance system.
- **Use council meetings.** Most councils have a public question time at the start of meetings. Submit a question in writing (deadline varies; check your council's website). Ask a specific, answerable question. The response is recorded in the minutes.
- **FOI for councils.** Same FOI / GIPA / RTI process as state agencies. Your council has a designated FOI officer. Templates in `citizens-companion-au.md` Appendix A.1 work for councils.
- **Councillor motions.** If you can persuade one councillor to put a motion on notice ("That Council develop a public CCTV register and publish it online by [date]"), it becomes public debate. Even if the motion fails, the debate reveals opposition and support.

### 7.3 Working with journalists safely

Groups will eventually want to go public with their findings. Media engagement is leverage but it carries risks.

- **When to approach a journalist.** When you have a verified finding that is not already public (a council running an undisclosed ANPR program; a data centre being built without proper environmental approval; an employer using facial recognition without notice).
- **Which journalists to approach.** For surveillance and privacy stories, start with trade press (iTnews, InnovationAus, DataCenterDynamics, RenewEconomy). They understand technical detail and will not sensationalise. For broader impact stories, consider The Saturday Paper, ABC Background Briefing, or Crikey.
- **What to give them.** A one-page summary (what you found, why it matters, who it affects), copies of primary source documents (FOI releases, council minutes, OAIC determinations), and high-quality images if relevant.
- **Protect your members.** Decide as a group whether anyone will speak on the record (named) or on background (not named but confirming details). Some members may face retaliation from employers or landlords if named. Use a pseudonym for the group where needed.
- **Right of reply.** If the journalist asks the target organisation for comment, they will. The organisation may try to discredit the group or individual members. Anticipate this. Do not say anything to a journalist that you would not say in court.
- **After publication.** Share the story through your channels. A single media story can recruit new members and shift public opinion more than months of private advocacy.

---

## 8. Avoiding burnout (a real risk in this work)

| Problem | Mitigation |
|---|---|
| Doom scrolling (reading every breach, every new law) | Set a daily time limit (30 minutes). Subscribe to a curated newsletter (Salinger Privacy, iTnews) rather than raw feeds. |
| Working alone | Join or start a group. Shared work reduces individual load. |
| No clear wins | Celebrate small wins: a successful FOI, a complaint that led to a policy change, a council that added signage to a CCTV camera, a new member who learned how to use Signal. |
| Unpredictable workloads (surveillance news comes in waves) | Maintain a low-effort default activity (sharing a news article, one email to a local MP). Keep the group alive during quiet periods. |
| Legal risk | Stick to lawful pathways. If someone asks about grey areas, refer them to a community legal centre or a privacy lawyer. Never advise anyone to break the law. |
| Emotional weight of survivor and abuse cases | Have a clear referral pathway to professional services (WESNET, 1800RESPECT, eSafety) rather than trying to be the primary support. See `citizens-companion-au.md` section 9. |
| Hostile pushback (online or in person) | Have a group safety plan. Pseudonyms where relevant. Block-and-report policy for harassment. Don't engage with bad-faith critics. |

### 8.1 Exit and succession planning

Groups end or pause for many reasons. Plan for it.

- **Document everything.** Keep a shared folder (GitHub, Nextcloud, Google Drive) with meeting minutes, contact lists (with consent), FOI templates, research findings, and administrative records. If the group pauses or ends, someone else can pick it up later.
- **Cross-train roles.** At least two people should know how to access the password manager, the bank account (if any), the mailing list, and any social media accounts. Rotate the treasurer role annually.
- **Plan for pausing.** If the group cannot meet for a period (school holidays, end-of-year, members' life changes), agree on a low-effort default activity (one person checks the Signal group once a week, shares one news article, asks "anyone need help?"). This keeps the group alive without pressure.
- **Plan for closing.** If the group decides to end formally, agree on what happens to any remaining funds (donate to a related group, for example DRW, EFA, or APF) and any intellectual property (place it in the public domain or under a Creative Commons licence). Notify members. Close the bank account. Delete personal data from shared storage.

---

## 9. The long game

Surveillance expansion has been incremental over decades. Resistance and accountability work also has to be incremental. The goal is not to win overnight; it is to build durable infrastructure for accountability:

- **Legal infrastructure.** Precedents through OAIC determinations, FWC decisions, and court cases. Each precedent makes the next case easier.
- **Political infrastructure.** MPs who understand surveillance issues because their constituents have educated them. Once an MP has been briefed on a specific surveillance system, they retain that knowledge across portfolio changes.
- **Community infrastructure.** Groups that can mobilise quickly when a new bill appears. The capability comes from regular practice, not from being summoned only in emergencies.
- **Informational infrastructure.** Public FOI results, camera maps, vendor research, and opt-out guides that outlast any single person's effort. The source maps in this folder are part of that infrastructure. So is Right to Know's archive. So is They Vote For You.
- **Cultural infrastructure.** The shared understanding that surveillance is a public interest issue, not a niche concern. This builds slowly through journalism, public education, and visible accountability work.

Each layer reinforces the others. A precedent without political reform is brittle. A reform without community infrastructure to defend it is precarious.

---

## 10. Dos and Don'ts for community action

### DO

- Start with 2 to 3 people. That is enough.
- Use existing free tools first (Signal, Reddit, GitHub). Only self-host when you outgrow them.
- Share results publicly (Right to Know, GitHub, Reddit). Build the commons.
- Rotate roles (chair, treasurer, note-taker). Prevent single-point burnout.
- Have a code of conduct. Read it at the start of every in-person meeting.
- Celebrate small wins (a successful FOI, a council that added signage, a new member who learned Signal).
- Work with existing groups where you can (unions, tenants unions, civil liberties councils, DRW, EFA, APF).
- Document everything so the work outlasts any single person.
- Be transparent about money. Publish a quarterly spreadsheet to members.

### DON'T

- Do not advise anyone to break the law. If someone asks about grey areas, refer them to a community legal centre.
- Do not store sensitive personal information (names, addresses, phone numbers) in unencrypted shared storage. Use Signal for sensitive discussion; minimise data collection.
- Do not pressure members to speak to journalists or be named publicly. Some people face real retaliation risks.
- Do not try to do everything at once. Pick one project. Finish it. Share it. Then pick the next.
- Do not ignore the emotional load of abuse and survivor cases. Have a referral pathway to WESNET, 1800RESPECT, eSafety.
- Do not let the group depend on one person's skills. Cross-train. Document.
- Do not let pooled money sit in one person's account without transparency. Open a dedicated account, rotate the treasurer, publish accounts.

---

## 11. Cross-walk to the other documents

| What this enables | Cross-reference |
|---|---|
| Pooled FOI for council CCTV registers | `surveillance-cameras-au.md` section 4 (council CCTV networks) and `citizens-companion-au.md` Appendix A.1 (FOI template) |
| Shared APP 12 templates for retailer FRT requests | `surveillance-cameras-au.md` section 5.2 and `citizens-companion-au.md` Appendix A.2 |
| Coordinated submissions to PJCIS, Senate committees | `political-mechanics-au.md` section 1 and `legal-framework-au.md` section 8 |
| Joint complaints to OAIC about systemic issues | `legal-framework-au.md` section 1.6 (NDB scheme); `citizens-companion-au.md` section 3 |
| Shared knowledge of Lee v Superior Wood and other workplace cases | `workplace-surveillance-au.md` section 6 |
| Tracking smart meter rollouts across postcodes | `energy-grid-telemetry-au.md` section 2 |
| Mapping Australian data centre locations | `data-centres-au.md` sections 2 to 6 |
| Identifying ACCU projects on or near Indigenous land | `netzero-surveillance-au.md` section 1.1 |
| Looking up case law and statutes for advocacy | `austlii-guide-au.md` |

The whole research series in this folder is, in effect, an informational commons that a community can use as a starting point and contribute back to.

---

## Where to read the primary sources

| Source | Where | What it provides |
|---|---|---|
| Australian Charities and Not-for-profits Commission | acnc.gov.au | Charity register, governance, financial transparency |
| Department of Social Services | dss.gov.au | Federal community services policy |
| Volunteering Australia | volunteeringaustralia.org | National volunteering peak body |
| Justice Connect | justiceconnect.org.au | Pro bono legal help for community organisations |
| Productivity Commission community sector reports | pc.gov.au | Independent sector analysis |
| Community Council for Australia | communitycouncil.com.au | Peak body for non-profits |
| Philanthropy Australia | philanthropy.org.au | Philanthropic sector |
| Australian Council of Social Service (ACOSS) | acoss.org.au | Anti-poverty peak body |
| Community Legal Centres Australia | clcs.org.au | Community legal centres network |
| AustLII (associations Acts) | austlii.edu.au | State incorporated associations statutes |
| Office of the Registrar of Indigenous Corporations | oric.gov.au | Indigenous community corporations |

## Known gaps and workarounds

| Gap | Why | Workaround |
|---|---|---|
| Pseudonymous participation creates trust issues | Hard to verify motives | Combine pseudonymous online discussion with occasional in-person meetings |
| Volunteer-led groups burn out without funding | Sustainable advocacy needs paid staff at some scale | Small recurring donations; grant applications via incorporated association status |
| Self-hosted platforms require sysadmin skills | Lemmy, Discourse need maintenance | Start with free hosted options; only self-host when you have someone willing to do the work |
| Mutual aid funds need transparent governance | Money in a shared pool needs accountability | Document decisions; rotate treasurer role; publish accounts to members |
| Outreach to marginalised communities | One-size-fits-all advocacy misses people | Work with existing community organisations rather than recreating their work |
| Surveillance changes faster than community knowledge | New tools appear constantly | Build a routine: monthly newsletter, quarterly all-hands, annual review of what the group is tracking |
| Some members face real retaliation risks | Employers, landlords, abusers may target organisers | Pseudonyms; never pressure anyone to be named publicly; have a safety plan |

## Editorial notes

This document is intentionally non-prescriptive about which platform or tool to use. The right answer depends on your community's size, technical comfort, geographic spread, and threat model. Start small and scale.

Surveillance reform groups have come and gone over decades. The ones that last share three features: a clear focus, a sustainable cadence, and a culture of welcoming new members at any skill level.

The document maps lawful collective action. It does not endorse or describe any tactic that risks legal liability for participants. If you are uncertain whether a planned action is lawful, consult a community legal centre before proceeding.

Last verified: 12 May 2026.
