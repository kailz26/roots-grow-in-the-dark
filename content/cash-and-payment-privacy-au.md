# Cash and Payment Privacy in Australia

A practical guide to using cash, understanding what your bank knows, and navigating the financial surveillance built into every digital transaction. Sibling to the citizens companion, identity, legal framework, mutual aid, food system, and grocery cheat sheet documents in this folder.

Cash is the only payment method that does not create a digital record linking your identity to a transaction. It is not invisible (the merchant sees your face, and CCTV may capture you), but it is unlinkable to your identity in a searchable database.

## Abbreviation key

| Acronym | Meaning |
|---|---|
| RBA | Reserve Bank of Australia |
| AUSTRAC | Australian Transaction Reports and Analysis Centre |
| TTR | Threshold Transaction Report (AUSTRAC) |
| SMR | Suspicious Matter Report (AUSTRAC) |
| MCC | Merchant Category Code |
| BNPL | Buy Now, Pay Later |
| TIA Act | Telecommunications (Interception and Access) Act 1979 |
| CDR | Consumer Data Right |
| KYC | Know Your Customer |
| AML/CTF | Anti-Money Laundering and Counter-Terrorism Financing Act 2006 |

## See also in this folder

- `citizens-companion-au.md` for the broader rights and complaints framework
- `food-system-au.md` for the supermarket loyalty card surveillance angle
- `grocery-cheat-sheet-au.md` for the in-aisle reference
- `mutual-aid-au.md` for the no-money community exchange alternative
- `identity-au.md` for the KYC and Digital ID layer
- `legal-framework-au.md` for AML/CTF Act and TIA Act warrant pathways
- `surveillance-cameras-au.md` for the CCTV layer that runs alongside payment surveillance

---

## 1. What each payment method actually tracks

| Method | What is captured | Who can access it |
|---|---|---|
| Cash | Amount only, and only if the merchant records it. No name. No exact time stamp linked to you. No location (beyond "the merchant exists"). | The merchant knows they took cash. They do not know who you are unless you tell them or other systems identify you. |
| EFTPOS / debit card | Merchant name, amount, date and time, your card number, your bank account | Your bank (permanent record). Law enforcement under warrant or TIA Act notice. Data aggregators (in de-identified form). |
| Credit card | Same as EFTPOS plus card-issuer (Visa, Mastercard, AmEx) keeps their own record | Same as EFTPOS plus the card scheme. |
| Mobile wallet (Apple Pay, Google Pay, Samsung Pay) | Same as EFTPOS plus device identifier and (if location services are on) phone GPS at the moment of payment | Same as EFTPOS plus Apple, Google, or Samsung. |
| Buy Now Pay Later (Afterpay, Zip, Klarna, Latitude) | Same as credit card plus the BNPL provider keeps a record of every purchase to set your credit limit. The business model is profiling your spending | The provider. From 2025-2026 reforms BNPL is reported to credit bureaus (Equifax, illion, Experian). |
| Loyalty card (Flybuys, Everyday Rewards, MyChemist) | Every itemised line of your purchase, linked to your name, address, email, and often phone number. Health-related purchases (prescriptions, supplements, baby formula) link to your identity | The retailer and its data partners. Aggregate data is sold; the "de-identified" framing is weak when matched with other datasets. |
| BPAY | Biller name and customer reference number tying the transaction to your account at that biller | Your bank, the biller, and BPAY. |
| PayID / NPP / Osko | Recipient's name and bank account, amount, date and time | Your bank, recipient's bank, NPP infrastructure. PayID lookups link names to account numbers in real time. |
| Cryptocurrency (typical, e.g., Bitcoin) | Wallet addresses, amounts, and times are public on the blockchain forever. Exchange-bought crypto links to your KYC identity | The blockchain (forever), the exchange (subject to AUSTRAC reporting), law enforcement. |
| Privacy-focused cryptocurrency (Monero, Zcash) | More private at the protocol level; on-ramp and off-ramp still requires KYC at exchanges | Reduced visibility but not invisible. Most Australian exchanges have de-listed Monero under AUSTRAC pressure. |

**The key insight:** every method except cash creates a permanent, searchable record that ties your identity to a specific transaction at a specific merchant at a specific time. That record can be subpoenaed, breached, leaked, sold (aggregated), or used for marketing. Cash breaks that link.

---

## 2. What your bank knows (even without a loyalty card)

| Data point | How they know |
|---|---|
| Where you shopped | Merchant name on your statement |
| When | Transaction timestamp |
| How much | Amount |
| Roughly what kind of place | Merchant Category Code (MCC). The bank knows if you were at a supermarket, petrol station, restaurant, pharmacy, sex shop, casino, etc. |
| Item-level detail | The bank does NOT see your itemised receipt. But if you used a loyalty card AND a payment card, the supermarket has both halves and can match them. |
| Patterns | Frequency, geography, time-of-day. Algorithms infer health conditions, relationships, employment status, financial stress, and life events. |

**What banks do with this data:**

- Fraud detection (legitimate)
- Cross-sell their own products
- Share with credit bureaus (Equifax, illion, Experian) for credit assessment
- Sell or license de-identified aggregate data to data analytics firms
- Hand over to law enforcement under warrant, telecommunications data authorisation under the TIA Act, or AUSTRAC notice

---

## 3. Cash and Australian law

| Question | Answer |
|---|---|
| Is cash legal tender? | Yes. RBA position: Australian banknotes are legal tender for any amount; coins are legal tender for limited amounts (e.g., \$1 coins up to \$10). See <https://banknotes.rba.gov.au/>. |
| Can a business refuse cash? | Yes, IF the refusal is communicated before the contract is formed (i.e., before you commit to the sale). A clear "card only" sign at the entrance or register is legally sufficient. |
| What about a debt I already owe? | If a debt exists (you have received the goods or service), cash payment must be accepted as legal tender. Different from refusing a sale before it happens. |
| Is there a limit to how much cash I can pay? | No general statutory limit for personal transactions. The proposed Currency (Restrictions on the Use of Cash) Bill 2019 (which would have capped cash payments at \$10,000) was withdrawn in 2020. |
| What triggers AUSTRAC reporting? | "Designated services" (banks, casinos, some bullion and remittance dealers, etc.) must file a Threshold Transaction Report for any cash transaction of \$10,000 or more, and a Suspicious Matter Report for anything suspicious regardless of amount. AML/CTF tranche 2 reforms expanding this to lawyers, accountants, and real estate agents commenced in 2025-2026. |
| Will the ATO audit me for paying cash? | Paying cash is not illegal. Earning undeclared income is. If your income is properly declared, you can spend it however you like. The ATO uses data matching across multiple sources; cash use alone does not trigger audit. |
| Can I pay my tax bill in cash? | Yes, through Australia Post in person. Limits apply. |

---

## 4. Withdrawing cash - the privacy ladder

From most private to least:

1. **Bank branch over the counter** - the teller sees you and the bank logs the withdrawal, but no merchant or location data is captured. Your bank knows you withdrew cash; no one else does.
2. **Your own bank's ATM** - same as above, plus an ATM location is logged.
3. **Another bank's ATM (foreign ATM)** - same plus a small fee may apply.
4. **Cash-out at supermarket checkout** - your bank sees a supermarket transaction (the cash-out is bundled into the total). The supermarket knows you bought a small item, took cash, and your loyalty card (if you scanned it) links the visit to your identity.
5. **Australia Post Bank@Post** - for many banks, you can withdraw cash at Post Offices. Captured at the Post Office and your bank.

**Practical tip:** withdraw a sensible amount once a week or fortnight at your bank branch or your own ATM. Frequent small withdrawals create more data than infrequent larger ones.

---

## 5. When cash genuinely helps

| Scenario | Why cash matters here |
|---|---|
| Pharmacy purchases | Medications are sensitive health data. Your bank does not need to know you take antidepressants, sleep medication, or anything else. Some people prefer to use a pharmacy other than their regular one for purchases they consider private. |
| Supermarket without a loyalty card | Breaks the link between your identity and your food choices. Useless if you scan a loyalty card at the same time. |
| Farmers markets | Many vendors prefer cash (saves merchant fees). No digital trail at all. |
| Second-hand purchases (Marketplace, Gumtree) | The seller does not need your bank details or PayID for a private sale. Cash on collection is the standard. |
| Tradespeople, cleaners, tutors (small jobs) | Many small businesses prefer cash. As long as they're invoicing properly for their tax purposes, you do not need to provide identifying payment information. |
| Donations | Cash in a tin or basket avoids being added to mailing lists and the inevitable follow-up marketing. |
| Anything you wouldn't want appearing on a bank statement during a divorce, a hack, an insurance dispute, or a job background check | The bank statement is a permanent searchable record. Cash is not. |

---

## 6. When cash does not help

| Scenario | Why cash does not solve it |
|---|---|
| Store CCTV captures your face | Cash does not hide your body |
| ANPR captures your number plate in the car park | Cash does not hide your vehicle |
| Phone location services track you to the store | Cash does not hide your phone |
| You posted a photo of your purchase on social media | Cash does not undo the post |
| You scanned a loyalty card at the same time | The loyalty card already linked you to the items |
| You bought online | You cannot pay cash online (with rare exceptions like POLi-style direct deposits) |
| Large cash transactions through designated services | AUSTRAC TTR triggers at \$10,000 |

---

## 7. The disappearing cash infrastructure

Australia is rapidly moving toward a cashless economy. This is partly consumer-driven (convenience) and partly policy-driven (banks closing branches and ATMs, retailers going card-only).

Key trends to watch:

- Major banks have closed many regional branches; the RBA and ABA have intervened to slow this
- Coles and Woolworths have trialled card-only express lanes and self-checkouts
- Some hospitality businesses are card-only
- Armaguard, the dominant cash transport company, faced significant financial stress in 2024-2025, raising concerns about cash distribution infrastructure
- The proposed federal Mandate to Accept Cash legislation has been debated but not enacted as of mid-2026; check current parliamentary status before relying on it
- AUSTRAC tranche 2 reforms (2025-2026) bring more transactions under reporting

**Practical implications:**

- Cash availability is not guaranteed long-term; treating cash as a normal payment method while it remains practical helps preserve the infrastructure
- Carry cash for transactions where it matters (see section 5)
- Use cash visibly at small businesses to support their case for accepting it
- If you are concerned, write to your MP about cash mandate legislation; campaigns like Cash Welcome (<https://cashwelcome.org/>) track the issue

---

## 8. Alternatives if cash is not practical

| Alternative | What it does | Limits |
|---|---|---|
| Prepaid gift cards (loaded with cash at point of sale) | Acts as an anonymous payment method for online or in-store use within their network | Network limits (Coles Gift Card works at Coles, not elsewhere); some now require ID; balance not refundable in cash |
| Australia Post prepaid Mastercard / Visa | Anonymous up to load limits; can be used online and in store | Lower limits than identified cards; some require ID at higher load levels |
| Multiple bank accounts | Separate sensitive purchases from everyday spending; reduces profiling at the account level | Does not stop the bank from holding all the data |
| Privacy-focused cryptocurrency | Genuine privacy at the protocol level (Monero) | Most Australian exchanges have delisted Monero under AUSTRAC pressure; learning curve; volatility |
| Joint accounts and family pooling | Reduces direct linkage of individual purchases to one person | Other party still sees the data |

---

## 9. Cross-walk to other documents in this folder

| Theme | Where to read next |
|---|---|
| Loyalty card data and FlyBuys / Everyday Rewards | `citizens-companion-au.md` section 11 and `food-system-au.md` section 1 |
| Identity verification and KYC requirements | `identity-au.md` |
| AML/CTF Act and AUSTRAC reporting framework | `legal-framework-au.md` (AUSTRAC section) |
| Banking data and the TIA Act metadata regime | `legal-framework-au.md` section 4 |
| CCTV layer that runs alongside payment surveillance | `surveillance-cameras-au.md` |
| Mutual aid and the no-money community alternative | `mutual-aid-au.md` |
| Grocery shopping in practice | `grocery-cheat-sheet-au.md` |

---

## Where to read the primary sources

| Source | Where | What it provides |
|---|---|---|
| Reserve Bank of Australia | rba.gov.au | Currency, payments system, legal tender |
| AUSTRAC | austrac.gov.au | Anti-money-laundering, threshold reporting |
| Australian Securities and Investments Commission | asic.gov.au | ePayments Code, financial services conduct |
| Australian Competition and Consumer Commission | accc.gov.au | Payment systems competition, merchant fees |
| Reserve Bank Act 1959 | legislation.gov.au | RBA statutory mandate |
| Banking Act 1959 | legislation.gov.au | Banking regulatory base |
| AFCA | afca.org.au | Banking and payment disputes |
| Banking Code of Practice | bankingcode.org.au | Industry self-regulatory code |
| Australian Banking Association | ausbanking.org.au | Industry peak body |
| Customer Owned Banking Association | coba.asn.au | Mutual sector peak body |
| Office of the Australian Information Commissioner | oaic.gov.au | Banking metadata and privacy |
| ePayments Code (ASIC) | asic.gov.au | Statutory protections for electronic payments |

## Known gaps and workarounds

| Gap | Reason | Workaround |
|---|---|---|
| Some businesses are going card-only | Convenience and merchant fee structure | Use cash visibly at businesses that still accept it; write to your MP about cash-mandate legislation |
| Bank branches closing | Cost-cutting | Bank@Post at Australia Post for many banks; community advocacy |
| ATM fees can punish low-value withdrawals | Fee structures | Larger less-frequent withdrawals; in-branch withdrawals |
| AUSTRAC TTR threshold creates friction at \$10,000 | AML/CTF policy | Plan around the threshold for legitimate large cash needs; the TTR is not an accusation, just a report |
| Cryptocurrency is not truly private at the on/off-ramp | KYC at exchanges | Limited workarounds; peer-to-peer exists but carries its own risks |
| Privacy coins are being delisted | Regulatory pressure | Limited workarounds in Australia |
| Loyalty card data is linked to identity even when paying cash | Retailer data system | Do not scan loyalty cards for purchases you want kept private; consider a separate "junk" loyalty account |
| Mobile wallets capture additional data | Convenience of contactless | Use a non-mobile card for higher-privacy purchases |

---

## Editorial notes

- This is not financial, legal, or tax advice
- The AUSTRAC TTR threshold and the AML/CTF tranche 2 reforms are current as of mid-2026; verify before relying on specifics
- Currency (Restrictions on the Use of Cash) Bill 2019 was withdrawn in 2020; if a similar bill is reintroduced, the cash-cap landscape would change
- Cash Welcome and similar campaigns are referenced as starting points; their positions may not align with all readers
- The "what your bank knows" framing is descriptive, not accusatory; banks generally use the data for legitimate purposes including fraud detection and credit assessment
- The folder convention applies: primary sources first (RBA, AUSTRAC, RBA banknotes page), regulators preferred over press summaries, conservative on contested specifics
- This document deliberately does not endorse any specific cryptocurrency or evasion strategy; cash is a lawful payment method, not a tool for evading legitimate obligations

Last verified: 11 May 2026.
