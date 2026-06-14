# -*- coding: utf-8 -*-
"""
Knowledge base for the NoboWear Business Law Chatbot.

Each entry is a "topic" with:
  - id        : unique slug
  - act       : the legal area it belongs to
  - title     : human readable title
  - keywords  : extra search terms (boost matching)
  - answer    : the markdown answer shown to the user
  - docs      : (optional) related documents / checklist

Content is grounded in the UIU Business Law course chapters
(Contract Act 1872, Sale of Goods Act 1930, Negotiable Instruments
Act 1881, Companies Act 1994, Partnership Act 1932) and adapted to
the real Bangladesh context (RJSC, City Corporation, NBR, etc.).

NOTE: This is educational information, not formal legal advice.
"""

KB = [
    # ============================================================
    # GENERAL / INTRODUCTION
    # ============================================================
    {
        "id": "intro-business-law",
        "act": "Introduction to Business Law",
        "title": "What is Business Law and which laws apply in Bangladesh?",
        "keywords": ["business law", "what is law", "scope", "sources", "branches",
                     "introduction", "overview", "meaning of law", "areas of law"],
        "answer": """**Business law** is the body of laws, rules and regulations that govern how businesses operate, interact and conduct transactions. It guarantees orderly conduct of business affairs and fair settlement of disputes.

**Main legal areas relevant to a business like NoboWear Ltd. in Bangladesh:**

| Area | Governing Act |
|------|---------------|
| Contracts | **Contract Act, 1872** |
| Sale of goods | **Sale of Goods Act, 1930** |
| Partnership | **Partnership Act, 1932** |
| Companies | **Companies Act, 1994** |
| Cheques & credit | **Negotiable Instruments Act, 1881** |
| Consumer protection | Consumer Rights Protection Act, 2009 |
| Labour | Bangladesh Labour Act, 2006 (amended 2018) |
| Intellectual property | Trademarks Act 2009, Copyright Act 2000, Patents & Designs Act 1911 |

**Sources of business law in Bangladesh:**
1. **English law** – many acts (Contract Act 1872, NI Act 1881) are inherited from British legal principles.
2. **Legislation (statutory law)** – laws passed by Parliament; the primary and most authoritative source (e.g. Companies Act 1994).
3. **Judicial decisions (case law)** – decisions of higher courts that act as binding precedent.
4. **Customary law** – established trade and banking customs that fill gaps where no statute exists.

> *"Ignorantia Juris Non Excusat"* — ignorance of the law is not an excuse. A sound businessperson should get expert legal advice on important matters.""",
    },

    # ============================================================
    # ACT-LEVEL OVERVIEWS (faceted: summary = "what is", why = "why use")
    # These power short, intent-specific answers.
    # ============================================================
    {
        "id": "contract-act-overview",
        "act": "Contract Act 1872",
        "title": "What is the Contract Act 1872?",
        "keywords": ["what is the contract act", "contract act 1872", "about contract act",
                     "why contract act", "why use the contract act", "use of the contract act",
                     "importance of contract act", "purpose of the contract act", "contract law"],
        "summary": "The **Contract Act, 1872** is the law that governs agreements and makes them legally enforceable in Bangladesh. It defines what a valid contract is and the rights and obligations of the parties to it.",
        "why": [
            "Tells you when an agreement becomes a **legally binding contract** (offer, acceptance, consideration, free consent, lawful object, capacity).",
            "Protects your business when a **supplier, vendor or employee breaks a deal** — you can rescind and claim damages.",
            "Governs everyday paperwork: **supply agreements, service contracts, employment contracts, NDAs and vendor agreements**.",
            "Lets you cancel a contract obtained by **fraud, coercion, misrepresentation or undue influence**.",
        ],
    },
    {
        "id": "sog-act-overview",
        "act": "Sale of Goods Act 1930",
        "title": "What is the Sale of Goods Act 1930?",
        "keywords": ["what is the sale of goods act", "sale of goods act 1930",
                     "about the sale of goods act", "why sale of goods act",
                     "why use the sale of goods act", "use the sale of goods act",
                     "importance of the sale of goods act", "purpose of the sale of goods act",
                     "use of the sale of goods act", "should use the sale of goods act"],
        "summary": "The **Sale of Goods Act, 1930** governs contracts for buying and selling **movable goods** in Bangladesh — it sets out the rights and duties of buyers and sellers and when ownership and risk pass.",
        "why": [
            "Defines when **ownership and risk pass** from seller to buyer — so you know who bears the loss if goods are damaged.",
            "Distinguishes a **sale** from an **agreement to sell**, protecting both parties.",
            "Implies **conditions and warranties** (title, description, merchantable quality, fitness for purpose) so buyers get what they paid for.",
            "Gives an **unpaid seller** clear remedies — lien, stoppage in transit and resale.",
            "Brings certainty to NoboWear's **purchases of materials and sales of products** (orders, delivery, quality, payment).",
        ],
    },
    {
        "id": "ni-act-overview",
        "act": "Negotiable Instruments Act 1881",
        "title": "What is the Negotiable Instruments Act 1881?",
        "keywords": ["what is the negotiable instruments act", "negotiable instruments act 1881",
                     "about the negotiable instruments act", "why negotiable instruments act",
                     "why use the negotiable instruments act", "importance of the negotiable instruments act",
                     "purpose of the negotiable instruments act", "use of the negotiable instruments act"],
        "summary": "The **Negotiable Instruments Act, 1881** is the law governing **cheques, bills of exchange and promissory notes** in Bangladesh — written documents that promise or order the payment of money.",
        "why": [
            "Makes **cheques, promissory notes and bills of exchange** legally valid and freely transferable.",
            "Lets businesses **buy and sell on credit** safely using post-dated cheques and promissory notes.",
            "Protects a **holder in due course** who takes an instrument in good faith for value.",
            "Provides a remedy for **bounced (dishonoured) cheques** under Section 138 — up to 1 year jail or 3× the cheque amount.",
        ],
    },
    {
        "id": "company-act-overview",
        "act": "Companies Act 1994",
        "title": "What is the Companies Act 1994?",
        "keywords": ["what is the companies act", "companies act 1994", "company act",
                     "about the companies act", "why companies act", "why use the companies act",
                     "importance of the companies act", "purpose of the companies act",
                     "what is company act", "company law"],
        "summary": "The **Companies Act, 1994** is the law that governs the **formation, management and regulation of companies** in Bangladesh. It is administered by the **RJSC** (Registrar of Joint Stock Companies and Firms) and lets a business become a separate legal entity with limited liability.",
        "why": [
            "Lets you **incorporate a company** — private limited, public limited or one-person company.",
            "Gives the company a **separate legal identity** and gives owners **limited liability**.",
            "Sets the rules for **directors, shareholders, shares and meetings**.",
            "Requires **compliance and governance** — annual returns, AGMs, statutory registers and audited accounts.",
        ],
    },
    {
        "id": "partnership-act-overview",
        "act": "Partnership Act 1932",
        "title": "What is the Partnership Act 1932?",
        "keywords": ["what is the partnership act", "partnership act 1932",
                     "about the partnership act", "why partnership act", "why use the partnership act",
                     "importance of the partnership act", "purpose of the partnership act",
                     "use of the partnership act"],
        "summary": "The **Partnership Act, 1932** governs the relationship between **partners** who carry on a business together and share its profits in Bangladesh.",
        "why": [
            "Defines what a **partnership** is and the **rights, duties and liability** of partners.",
            "Governs the **partnership deed**, profit-sharing and management.",
            "Explains **registration of firms** and the disabilities of an unregistered firm.",
            "Useful as an **alternative structure or joint venture** — but note partners carry **unlimited personal liability**.",
        ],
    },

    # ============================================================
    # CONTRACT ACT 1872
    # ============================================================
    {
        "id": "contract-essentials",
        "act": "Contract Act 1872",
        "title": "What is a contract and what makes it valid?",
        "keywords": ["valid contract", "essentials of contract", "what is a contract",
                     "agreement", "section 10", "enforceable", "legally binding",
                     "elements of contract"],
        "answer": """A **contract** is an agreement enforceable by law. **Agreement + enforceability = contract.**

**Section 10** of the Contract Act 1872 lists the essentials of a valid contract:

1. **Offer and acceptance** – a lawful offer by one party and lawful acceptance by the other.
2. **Intention to create legal relations** – social/domestic promises usually don't count.
3. **Lawful consideration** – something of value passes between the parties ("no consideration, no contract").
4. **Capacity of parties** – parties must be of the age of majority (18), of sound mind, and not disqualified by law.
5. **Free consent** – consent not caused by coercion, undue influence, fraud, misrepresentation or mistake.
6. **Lawful object** – the purpose must not be illegal, immoral or against public policy.
7. **Certainty and possibility of performance** – terms must be clear and capable of being performed.
8. **Not expressly declared void** (e.g. agreements in restraint of trade or marriage).

**For NoboWear:** supplier agreements, service agreements, employment contracts, vendor agreements and NDAs are all governed by the Contract Act. Make sure every contract satisfies these 8 elements so it is enforceable in court.""",
        "docs": ["Written agreement", "Signatures of both parties", "Clear terms (price, quantity, delivery)", "Witness/notary (recommended)"],
    },
    {
        "id": "contract-offer",
        "act": "Contract Act 1872",
        "title": "Rules about offer (proposal)",
        "keywords": ["offer", "proposal", "section 2a", "invitation to offer",
                     "valid offer", "offeror", "offeree", "lapse of offer", "revocation"],
        "answer": """An **offer (proposal)** is when a person *"signifies to another his willingness to do or abstain from doing anything with a view to obtaining the assent of that other"* — **Sec. 2(a)**.

**Essentials of a valid offer:**
- It must be made by **one person to another** (you cannot make an offer to yourself).
- It must express **willingness to do or not do** something (a positive or negative act).
- It must be made **to obtain the consent** of the other party (not a joke).

**Rules regarding offer:**
1. May be **express** (words) or **implied** (conduct).
2. May be made to a **definite person, a class of persons, or the world at large**.
3. **Terms must be certain** — "I'll give you some money if you marry C" is too vague.
4. A **mere statement of intention is not an offer.** Price lists, catalogues and advertisements are usually **invitations to offer**, not offers.
5. An offer must be **communicated** to the offeree.
6. An offer may be **conditional**, but conditions must be clearly communicated.

**An offer ends when:**
- It is **revoked** before acceptance is complete,
- It **lapses by time** (no acceptance within the prescribed/reasonable time),
- A **condition precedent** is not fulfilled,
- The offeror **dies or becomes insane** (and offeree knows),
- A **counter-offer** is made, or
- It is **not accepted in the prescribed manner**.""",
    },
    {
        "id": "contract-acceptance",
        "act": "Contract Act 1872",
        "title": "Rules about acceptance",
        "keywords": ["acceptance", "section 2b", "counter offer", "absolute acceptance",
                     "communication of acceptance", "mode of acceptance", "promise"],
        "answer": """**Acceptance** means giving consent to an offer. *"A proposal when accepted becomes a promise"* — **Sec. 2(b)**.

**Rules regarding acceptance:**
1. It must be **absolute and unconditional** (Sec. 7(1)). Any variation — even minor — is a **counter-offer**, not acceptance. *Example: offered to sell house for Tk. 12,000; "accepted for Tk. 10,000" is a counter-offer, not acceptance.*
2. It must be expressed in a **usual or reasonable manner** (Sec. 7(2)).
3. **Mental acceptance / silence is not acceptance** — it must be communicated to the offeror or shown by conduct.
4. If a **particular mode** of acceptance is prescribed, the offeree should follow it.
5. **Communication of acceptance is complete:**
   - **against the proposer** — when it is put in course of transmission (e.g. when the letter is posted), and
   - **against the acceptor** — when it comes to the knowledge of the proposer.
6. Acceptance must be made **while the offer is still in force** (before it lapses or is revoked).

**Revocation:** A proposal may be revoked any time before the communication of acceptance is complete against the proposer. Acceptance may be revoked any time before it reaches the proposer.""",
    },
    {
        "id": "contract-consideration",
        "act": "Contract Act 1872",
        "title": "Consideration and 'No consideration, no contract'",
        "keywords": ["consideration", "section 2d", "no consideration no contract",
                     "past consideration", "present consideration", "future consideration",
                     "section 25", "exceptions", "stranger to contract", "privity"],
        "answer": """**Consideration** is "something in return" — a right, interest, profit or benefit to one party, or a forbearance, detriment or loss undertaken by the other. *"A promise without consideration is a gift; one made for consideration is a bargain."*

**Sec. 2(d):** When, at the desire of the promisor, the promisee (or anyone) **has done / does / promises to do** something, that act or promise is the **consideration**.

**Types:**
- **Past** – given before the promise (valid under our law because Sec. 2(d) includes "has done").
- **Present (executed)** – moves simultaneously with the promise (pay on the spot).
- **Future (executory)** – to move at a future date.

**Essential rules:** must move at the **desire of the promisor**; must be **real**; **need not be adequate**; must **not be illegal/immoral/against public policy**; may move from the promisee *or any other person*.

**"No consideration, no contract" — but there are exceptions (Sec. 25):**
1. Written + registered agreement made out of **natural love and affection** between **near relatives**.
2. **Voluntary compensation** for something already done for the promisor.
3. Written, signed promise to pay a **time-barred debt**.
4. **No consideration is needed to create an agency.**
5. **Completed gifts** are valid (rule doesn't apply).

**Privity:** A **stranger to a contract cannot sue** on it. Exceptions: beneficiary of a **trust**, an **assignee**, and members of a **family settlement**.""",
    },
    {
        "id": "contract-capacity",
        "act": "Contract Act 1872",
        "title": "Capacity to contract (who can enter a contract)",
        "keywords": ["capacity", "competent", "minor", "age of majority", "sound mind",
                     "unsound mind", "disqualified", "section 11", "section 12"],
        "answer": """**Sec. 11** — Every person is competent to contract who:
1. is of the **age of majority** (18 years in Bangladesh; 21 if under a guardian),
2. is of **sound mind**, and
3. is **not disqualified** from contracting by any law.

**Minor (under 18):**
- An agreement with a minor is **void *ab initio*** (void from the beginning).
- A minor cannot ratify it on reaching majority.
- A minor can still be a **beneficiary** and can be supplied **necessaries** (the supplier can claim from the minor's property).

**Sound mind (Sec. 12):** A person is of sound mind if, at the time of contracting, they can understand the contract and form a rational judgment about its effect. A person usually of unsound mind but occasionally sane can contract during the sane interval.

**Disqualified persons:** alien enemies, foreign sovereigns, convicts and insolvents may have limited capacity.

**For NoboWear:** ensure that anyone signing supplier, vendor or employment contracts on behalf of a business is an authorised, competent adult — otherwise the contract may be unenforceable.""",
    },
    {
        "id": "contract-free-consent",
        "act": "Contract Act 1872",
        "title": "Free consent — coercion, undue influence, fraud, misrepresentation, mistake",
        "keywords": ["free consent", "coercion", "undue influence", "fraud",
                     "misrepresentation", "mistake", "voidable", "section 14",
                     "consent", "duress"],
        "answer": """**Free consent (Sec. 14):** Consent is free when it is **not** caused by any of these five factors:

1. **Coercion (Sec. 15)** – committing or threatening an act forbidden by the Penal Code, or unlawfully detaining property, to force agreement.
2. **Undue influence (Sec. 16)** – where one party dominates the will of another (e.g. doctor–patient, lawyer–client) and uses that position unfairly.
3. **Fraud (Sec. 17)** – intentional deception: false statement of fact, active concealment, a promise made without intending to perform, etc.
4. **Misrepresentation (Sec. 18)** – an **innocent** false statement believed to be true.
5. **Mistake (Sec. 20–22)** – an erroneous belief about a fact.

**Effect on the contract:**
- Caused by **coercion, undue influence, fraud or misrepresentation** → the contract is **voidable** at the option of the aggrieved party.
- **Bilateral mistake of essential fact** → the agreement is **void**.
- **Unilateral mistake** → generally **does not** affect validity.

**For NoboWear:** keep negotiations honest and well-documented. If a supplier obtained your signature by fraud or coercion, the contract is voidable and you may rescind it.""",
    },
    {
        "id": "contract-void-voidable",
        "act": "Contract Act 1872",
        "title": "Void, voidable and illegal agreements",
        "keywords": ["void", "voidable", "illegal", "void agreement", "voidable contract",
                     "unenforceable", "restraint of trade", "wagering", "difference"],
        "answer": """**Valid contract** – enforceable by law (satisfies all Sec. 10 essentials).

**Voidable contract (Sec. 2(i))** – a valid contract that the aggrieved party may **affirm or reject**. Caused by coercion, undue influence, fraud or misrepresentation. It stays valid until set aside.

**Void agreement (Sec. 2(g))** – **not enforceable** by law from the start (*void ab initio*). Examples:
- agreement with a **minor**,
- agreement made under a **bilateral mistake of fact**,
- agreement **without consideration** (subject to Sec. 25 exceptions),
- **restraint of marriage / trade / legal proceedings** (Sec. 26–28),
- **wagering** agreements (Sec. 30),
- **uncertain** agreements (Sec. 29),
- agreements to do an **impossible** act (Sec. 56).

**Illegal agreement** – its object or consideration is forbidden by law, fraudulent, immoral, or against public policy. It is void **and** punishable; collateral agreements also become void.

**Difference:** every illegal agreement is void, but not every void agreement is illegal.""",
    },
    {
        "id": "contract-breach-remedies",
        "act": "Contract Act 1872",
        "title": "Breach of contract and remedies",
        "keywords": ["breach", "remedies", "damages", "specific performance", "rescission",
                     "injunction", "compensation", "section 73", "section 74", "quantum meruit",
                     "discharge", "performance"],
        "answer": """A **breach of contract** happens when a party fails to perform its obligations, or makes performance impossible.

**Remedies available to the injured party:**

1. **Rescission** – treat the contract as cancelled and refuse further performance.
2. **Damages (Sec. 73)** – monetary compensation for loss naturally arising from the breach. Remote or indirect loss is **not** recoverable. The injured party must take reasonable steps to **mitigate** the loss.
3. **Liquidated damages / penalty (Sec. 74)** – where the contract fixes a sum payable on breach, the court awards **reasonable compensation** not exceeding that sum.
4. **Specific performance** – a court order compelling the party to actually perform (used where damages are inadequate, e.g. sale of a unique item).
5. **Injunction** – a court order restraining a party from doing something that breaches the contract.
6. **Quantum meruit** – "as much as earned"; payment for the part already performed when a contract ends prematurely.

**For NoboWear:** if a supplier fails to deliver fabric on time, you may rescind, claim damages for the loss, and (if you paid in advance) recover the amount. Always include clear **delivery, quality and penalty clauses** in supply agreements.""",
    },

    # ============================================================
    # SALE OF GOODS ACT 1930
    # ============================================================
    {
        "id": "sog-overview",
        "act": "Sale of Goods Act 1930",
        "title": "Sale of goods, and 'sale' vs 'agreement to sell'",
        "keywords": ["sale of goods", "agreement to sell", "goods", "section 4",
                     "movable property", "existing goods", "future goods", "contingent goods",
                     "contract of sale", "what is sale"],
        "answer": """A **contract of sale of goods** is a contract where the seller transfers (or agrees to transfer) the **property (ownership) in goods** to the buyer **for a price**.

**Goods** = every kind of **movable property** *except* actionable claims and money.

**Classification of goods:**
- **Existing goods** – already owned/possessed by the seller; either *specific & ascertained* or *generic & unascertained*.
- **Future goods** – to be manufactured/produced/acquired after the contract.
- **Contingent goods** – acquisition depends on a contingency that may or may not happen.

**Sale vs Agreement to Sell (Sec. 4):**
| | **Sale** | **Agreement to Sell** |
|--|----------|------------------------|
| Ownership | Passes to buyer **immediately** | Passes at a **future time / on a condition** |
| Type | Executed contract | Executory contract |
| Risk of loss | On the **buyer** | On the **seller** |
| If seller resells | Buyer can sue for **conversion** | Buyer's remedy is **damages** |
| Seller's remedy on breach | Suit for **price** + lien/stoppage/resale | Suit for **damages** |

An agreement to sell **becomes a sale** when the time elapses or the conditions are fulfilled.

**Essential elements of a contract of sale:** two different parties (buyer & seller), movable goods, a money price, transfer of ownership, offer & acceptance, and all the elements of a valid contract.""",
    },
    {
        "id": "sog-conditions-warranties",
        "act": "Sale of Goods Act 1930",
        "title": "Conditions and warranties",
        "keywords": ["condition", "warranty", "implied condition", "implied warranty",
                     "caveat emptor", "merchantable quality", "fitness for purpose",
                     "sale by description", "difference between condition and warranty"],
        "answer": """In a sale, the terms are of two kinds:

- **Condition** – a term *essential* to the main purpose of the contract. Breach lets the buyer **reject the goods and treat the contract as repudiated**.
- **Warranty** – a term *collateral* (secondary) to the main purpose. Breach gives only a **claim for damages**, not the right to reject.

**Implied conditions** (unless agreed otherwise):
- Condition as to **title** (the seller has the right to sell).
- Sale **by description** – goods must match the description.
- Sale **by sample** – bulk must match the sample.
- **Fitness for buyer's purpose** – where the buyer makes the purpose known and relies on the seller's skill.
- **Merchantable quality** – goods must be saleable/usable.

**Implied warranties:**
- Warranty of **quiet possession**.
- Warranty that goods are **free from encumbrances**.

**Caveat Emptor ("let the buyer beware"):** the buyer is generally responsible for checking goods before buying — *but* this is relaxed where the seller commits fraud, conceals defects, or the goods don't match description/sample/purpose.

**For NoboWear:** when buying fabric, specify quality (e.g. GSM, color-fastness) as a **condition** so you can reject defective stock. When selling to customers, ensure your products are of merchantable quality and match their description to avoid breach claims.""",
    },
    {
        "id": "sog-transfer-ownership",
        "act": "Sale of Goods Act 1930",
        "title": "Transfer of ownership — when does property pass?",
        "keywords": ["transfer of ownership", "passing of property", "property passes",
                     "section 18", "section 20", "section 23", "specific goods",
                     "unascertained goods", "appropriation", "deliverable state", "intention"],
        "answer": """Ownership ("property") passing matters because **risk passes with ownership**, it decides who can sue third parties, and it matters on insolvency. **Sections 18–25** give the rules:

1. **Unascertained goods (Sec. 18)** – property does **not** pass until the goods are **ascertained** (separated/identified). *Selling "50 maunds out of a godown" passes nothing until those 50 maunds are set apart.*
2. **Intention of the parties (Sec. 19)** – for specific/ascertained goods, property passes **when the parties intend** it to (from the terms, conduct and circumstances).
3. **Specific goods in a deliverable state (Sec. 20)** – property passes **at the time the contract is made**, even if payment or delivery is postponed.
4. **Seller has something to do (Sec. 21)** – if the seller must put the goods into a deliverable state, property passes only when that is done **and the buyer has notice**.
5. **Goods to be measured/tested (Sec. 22)** – if the seller must weigh/measure/test to fix the price, property passes only after that is done and the buyer is notified.
6. **Unconditional appropriation (Sec. 23)** – for unascertained/future goods by description, property passes when goods of that description, in a deliverable state, are **unconditionally appropriated** to the contract with the other party's assent. **Delivery to a carrier** (without reserving the right of disposal) counts as appropriation.
7. **Goods on approval / "sale or return" (Sec. 24)** – property passes when the buyer signifies approval, adopts the transaction, or keeps the goods beyond the fixed/reasonable time.

**For NoboWear (online sales):** when you hand a parcel to a courier for the customer without reserving disposal rights, ownership (and risk) typically passes to the buyer — so define delivery terms clearly in your Sales Contract.""",
    },
    {
        "id": "sog-risk",
        "act": "Sale of Goods Act 1930",
        "title": "Passing of risk (who bears loss if goods are damaged)",
        "keywords": ["risk", "passing of risk", "section 26", "res perit domino",
                     "loss", "damage", "who bears the loss", "risk passes with ownership"],
        "answer": """**General rule (Sec. 26): risk passes with ownership** — *"res perit domino"* (the loss falls on the owner). Goods remain at the **seller's risk** until ownership is transferred; afterwards they are at the **buyer's risk**, *whether or not delivery has been made*.

**Two exceptions:**
1. **Delay caused by a party's fault** – if delivery is delayed by the fault of buyer or seller, the goods are at the risk of the **party in fault** for any loss that wouldn't have happened but for the delay.
2. **Contrary agreement** – the parties may agree that risk passes at a different time than ownership.

**Example:** A haystack was sold on 4 January (specific goods in deliverable state). Price was due 4 Feb and the hay was to stay on the seller's land. It burned down. Held: ownership had already passed on the date of contract, so the **buyer** bore the loss.

**For NoboWear:** to protect your customers and reputation, you can **agree by contract to keep risk with NoboWear until the parcel is delivered** to the customer's door — even though ownership may pass earlier. State this clearly in your delivery policy.""",
    },
    {
        "id": "sog-nemo-dat",
        "act": "Sale of Goods Act 1930",
        "title": "Transfer of title by a non-owner (Nemo Dat rule)",
        "keywords": ["nemo dat", "transfer of title", "non owner", "section 27",
                     "estoppel", "mercantile agent", "stolen goods", "voidable title",
                     "good title", "seller in possession", "buyer in possession"],
        "answer": """**General rule:** *"Nemo dat quod non habet"* — **no one can give a better title than they have.** If a person sells goods they don't own, the buyer gets **no title**.

**Exceptions** (where a non-owner *can* pass a good title to a good-faith buyer):
1. **Estoppel (Sec. 27)** – the true owner's conduct led the buyer to believe the seller had authority to sell.
2. **Sale by a mercantile agent** – an agent in possession with the owner's consent who sells in the ordinary course of business.
3. **Sale by one of several joint owners** – who has sole possession with the others' permission.
4. **Sale under a voidable title (Sec. 29)** – if the seller's title was voidable but **not yet rescinded** at the time of sale, a good-faith buyer gets a good title.
5. **Seller in possession after sale (Sec. 30(1))** – a second good-faith buyer gets good title; the first buyer can only claim damages.
6. **Buyer in possession before full title (Sec. 30(2))** – e.g. goods on instalment; a resale to a bona fide buyer passes good title.

**Cases NOT covered (general rule applies):** sale of **found** goods, **stolen** goods, or goods under a **mere hire-purchase option** — the true owner can recover them.

**For NoboWear:** when buying inventory or machinery second-hand, verify the seller's ownership/title to avoid losing the goods to a true owner later.""",
    },
    {
        "id": "sog-unpaid-seller",
        "act": "Sale of Goods Act 1930",
        "title": "Rights of an unpaid seller",
        "keywords": ["unpaid seller", "lien", "stoppage in transit", "right of resale",
                     "section 45", "earnest money", "remedies of seller"],
        "answer": """An **unpaid seller** is one who has not been paid the whole price, or whose cheque/negotiable instrument has been dishonoured.

**Rights against the goods:**
1. **Right of lien** – to retain possession of the goods until paid (when goods are still with the seller).
2. **Right of stoppage in transit** – if the buyer becomes **insolvent**, the seller can stop the goods while they are with a carrier and regain possession.
3. **Right of resale** – the seller may resell the goods in certain cases (perishable goods, or after giving notice) and claim damages.

**Rights against the buyer personally:**
- **Suit for the price** (where ownership has passed),
- **Suit for damages** for non-acceptance,
- **Suit for interest**.

**Earnest money:** money paid by the buyer to mark the formation of the agreement and as security. If the **buyer breaks** the contract, the seller may **keep** the earnest money as compensation; if the contract is fulfilled, it is **adjusted** against the price.

**For NoboWear:** if you sell on credit and the buyer doesn't pay, you can withhold delivery (lien), stop goods in transit if the buyer becomes insolvent, and sue for the price/damages.""",
    },

    # ============================================================
    # NEGOTIABLE INSTRUMENTS ACT 1881
    # ============================================================
    {
        "id": "ni-overview",
        "act": "Negotiable Instruments Act 1881",
        "title": "What is a negotiable instrument?",
        "keywords": ["negotiable instrument", "what is negotiable", "section 13",
                     "promissory note", "bill of exchange", "cheque", "transferable",
                     "instrument", "types of negotiable instruments"],
        "answer": """A **negotiable instrument** is a written document, used in commercial transactions, that creates a right to money and is **transferable by delivery (or endorsement + delivery)**. *"Negotiable" = transferable; "instrument" = a written document creating a right.*

**Sec. 13(1):** A negotiable instrument means a **promissory note, bill of exchange or cheque**, payable either **to order** or **to bearer**. In our law only these **three** are recognised. (Bills of lading, dividend warrants, hundis etc. are *not* negotiable instruments under the Act.)

**Key features:**
- **Freely transferable** by delivery (bearer) or by endorsement + delivery (order).
- The transferee who takes it in good faith and for value (a **holder in due course**) gets a **good title**, free from prior defects.
- Presumed to have been made/drawn **for consideration**.

**The three instruments at a glance:**
| | Parties | Nature |
|--|---------|--------|
| **Promissory note** | Maker, Payee (2) | **Promise** to pay |
| **Bill of exchange** | Drawer, Drawee/Acceptor, Payee (3) | **Order** to pay |
| **Cheque** | Drawer, Banker (Drawee), Payee | Bill of exchange drawn on a **bank**, payable **on demand** |

**For NoboWear:** these instruments are used for cheques, credit sales, supplier payments and promissory notes.""",
    },
    {
        "id": "ni-promissory-note",
        "act": "Negotiable Instruments Act 1881",
        "title": "Promissory note",
        "keywords": ["promissory note", "maker", "payee", "section 4", "unconditional promise",
                     "iou", "promise to pay", "essentials of promissory note"],
        "answer": """**Sec. 4:** A **promissory note** is an instrument in writing (not a bank/currency note) containing an **unconditional undertaking, signed by the maker, to pay a certain sum of money only to (or to the order of) a certain person or the bearer**.

- The person who **promises to pay** is the **Maker** (the debtor — must sign).
- The person who **gets the money** is the **Payee** (the creditor).

**Essential elements:**
1. Must be **in writing**.
2. Must contain an **express promise to pay** — a mere acknowledgment ("I.O.U. Tk. 1000") is **not** a promissory note.
3. The promise must be **unconditional** ("I promise to pay B Tk. 500 on demand"). A conditional promise ("…seven days after D's marriage") is invalid. *Note: a fixed time, place, or an event certain to occur is not a "condition".*
4. The **maker must be certain**.
5. Must be **signed** by the maker.
6. The **sum must be certain**.
7. Payable to a **definite person or to order** (a note cannot be payable to bearer on demand).
8. Payable in **legal tender money**.

**For NoboWear:** if you buy supplies on credit, you may sign a promissory note promising to pay the supplier a fixed amount by a fixed date.""",
    },
    {
        "id": "ni-bill-of-exchange",
        "act": "Negotiable Instruments Act 1881",
        "title": "Bill of exchange",
        "keywords": ["bill of exchange", "drawer", "drawee", "acceptor", "payee",
                     "section 5", "order to pay", "acceptance", "holder",
                     "difference promissory note bill of exchange"],
        "answer": """**Sec. 5:** A **bill of exchange** is an instrument in writing containing an **unconditional order, signed by the maker, directing a certain person to pay a certain sum of money** only to (or to the order of) a certain person or the bearer.

**Parties:**
- **Drawer** – the maker who gives the order.
- **Drawee** – the person directed to pay; once they sign to accept, they become the **Acceptor**.
- **Payee** – the person who receives the money. When the payee holds the bill, they are the **Holder**.

**Essentials:** in writing; an **unconditional order** to pay; drawer, drawee and payee **certain**; signed by the **drawer**; a **certain sum**; payable in legal tender; payable to a definite person/order.
*A request ("please let the bearer have Tk. 700") is not a bill — it must be an **order**.*

**Promissory Note vs Bill of Exchange:**
1. Note has **2 parties**; bill has **3**.
2. Note contains a **promise**; bill contains an **order**.
3. A note needs **no acceptance**; a bill usually needs the drawee's **acceptance**.
4. The **maker** of a note is primarily liable; the **drawer** of a bill is liable only if the drawee doesn't accept/pay.
5. On dishonour, a bill needs **notice of dishonour**; a note does not (to the maker).""",
    },
    {
        "id": "ni-cheque",
        "act": "Negotiable Instruments Act 1881",
        "title": "Cheque — crossing, post-dated and stale cheques",
        "keywords": ["cheque", "check", "section 6", "crossing", "crossed cheque",
                     "post dated cheque", "stale cheque", "bearer cheque", "order cheque",
                     "countermand", "stop payment", "bank", "demand"],
        "answer": """**Sec. 6:** A **cheque** is a **bill of exchange drawn on a specified banker and payable on demand.** *Every cheque is a bill of exchange, but not every bill is a cheque.*

- Can be payable **to bearer** or **to order**, but always **on demand**.
- The banker must pay when it is presented (in office hours) if it is validly drawn and there are sufficient funds.

**Key points:**
- A cheque must be **dated**; a bank may refuse an undated cheque.
- **Post-dated cheque** – bears a future date; valid but payable only **on or after** that date. *(Useful in NoboWear's "Payment & Credit Deals" stage.)*
- **Stale cheque** – too old to be honoured; usually **6 months** in Bangladesh.
- **Crossing** – two parallel lines on the face mean the cheque must be paid into a **bank account**, not over the counter (safer). *General crossing* vs *special crossing* (names a specific bank).
- The drawer can **countermand (stop payment)** of a cheque; a bill cannot be countermanded.
- A cheque needs **no stamp** and **no acceptance**.

**Bill of Exchange vs Cheque:** a bill can be drawn on **anyone**; a cheque only on a **bank**. A bill (usually) needs acceptance and may get 3 days' grace; a cheque is always payable on demand and needs no acceptance. A cheque may be **crossed**; a bill cannot.""",
    },
    {
        "id": "ni-dishonour",
        "act": "Negotiable Instruments Act 1881",
        "title": "Dishonour of a cheque (bounced cheque) — Section 138",
        "keywords": ["dishonour", "dishonor", "bounced cheque", "cheque bounce",
                     "cheque bounced", "cheque dishonour", "section 138",
                     "insufficient funds", "legal notice", "30 days",
                     "criminal case", "penalty", "cheque dishonour case"],
        "answer": """A cheque is **dishonoured** when the bank refuses to pay it — most commonly for **insufficient funds**. In Bangladesh this is a **criminal offence under Section 138 of the Negotiable Instruments Act 1881**.

**Steps the payee must follow (Sec. 138):**
1. The cheque must be presented to the bank **within 6 months** (its validity period) or within its validity, whichever is earlier.
2. On dishonour, the payee sends a **legal demand notice** to the drawer **within 30 days** of receiving the bank's dishonour memo, demanding payment.
3. The drawer gets **30 days** from receiving the notice to pay.
4. If the drawer **fails to pay** within those 30 days, the payee may file a **criminal complaint within 30 days** thereafter in the competent court.

**Punishment (Sec. 138):** imprisonment up to **one year**, or a fine up to **three times** the cheque amount, or both.

**For NoboWear:** when accepting cheques from customers/retail partners, keep the dishonour memo and act fast — note the **30-day** deadlines for the legal notice and the complaint. Also keep a civil option (suit for the money) open.

> *Educational information only — consult a lawyer for an actual cheque-dishonour case.*""",
    },
    {
        "id": "ni-holder-in-due-course",
        "act": "Negotiable Instruments Act 1881",
        "title": "Holder and holder in due course",
        "keywords": ["holder", "holder in due course", "section 8", "section 9",
                     "good faith", "value", "endorsement", "negotiation", "privileges"],
        "answer": """**Holder (Sec. 8):** a person entitled, in their own name, to **possess** the instrument and **receive** the amount due on it.

**Holder in due course (Sec. 9):** a person who became the holder of an instrument:
- **for consideration (value)**,
- **before it was overdue**, and
- **in good faith**, without notice of any defect in the transferor's title.

**Privileges of a holder in due course:**
- Gets a **title free from defects** of previous parties — even if a prior holder had a defective title.
- Every prior party is liable to the holder in due course until the instrument is duly paid.
- Can recover even on an instrument that was originally obtained by fraud against an earlier party.

**Negotiation:** an instrument is transferred ("negotiated") by **delivery** (bearer instruments) or by **endorsement + delivery** (order instruments). An **endorsement** is the signature of the holder on the back, transferring it to another.

**For NoboWear:** if you accept a cheque or bill in good faith, for value, before maturity, you are a holder in due course and enjoy strong protection in recovering the amount.""",
    },

    # ============================================================
    # COMPANIES ACT 1994  (heavily Bangladesh-specific / RJSC)
    # ============================================================
    {
        "id": "company-types",
        "act": "Companies Act 1994",
        "title": "Types of companies in Bangladesh",
        "keywords": ["types of company", "private limited", "public limited", "company limited",
                     "one person company", "opc", "limited by shares", "limited by guarantee",
                     "kinds of company", "which company"],
        "answer": """Under the **Companies Act, 1994** (administered by **RJSC** – the Registrar of Joint Stock Companies and Firms), the main types are:

**By liability:**
- **Company limited by shares** – members' liability is limited to the unpaid amount on their shares (most common).
- **Company limited by guarantee** – members guarantee a fixed amount (used by clubs/NGOs).
- **Unlimited company** – members have unlimited liability (rare).

**By number of members / public access:**
- **Private Limited Company (Ltd.)** – 2 to 50 members (excluding employees), at least **2 directors**, restricts share transfer, **cannot** invite the public to buy shares. *This is the right structure for a startup like NoboWear Ltd.*
- **Public Limited Company (PLC)** – minimum **7 members** and **3 directors**, no maximum, can offer shares to the public.
- **One Person Company (OPC)** – introduced by the **2020 amendment**; a single member with limited liability (subject to paid-up capital and turnover limits).

**Key advantages of incorporating:**
- **Separate legal entity** – the company is distinct from its owners.
- **Limited liability** – owners' personal assets are protected.
- **Perpetual succession** – the company continues despite changes in membership.
- **Easier to raise capital** and transfer ownership.

**For NoboWear:** a **Private Limited Company** gives the founders limited liability, a credible legal identity, and room to add shareholders.""",
    },
    {
        "id": "company-registration",
        "act": "Companies Act 1994",
        "title": "How to register a private limited company in Bangladesh (RJSC)",
        "keywords": ["register company", "company registration", "how to register",
                     "rjsc", "incorporation", "form a company", "start a company",
                     "open a company", "private limited registration", "name clearance",
                     "certificate of incorporation", "register my company", "create a company"],
        "answer": """Registering a **Private Limited Company** in Bangladesh is done through **RJSC (Registrar of Joint Stock Companies and Firms)** under the **Companies Act, 1994**. Here is the full step-by-step journey (this is exactly NoboWear's "Idea → Registration" path):

**Step 1 — Name Clearance**
- Apply for a unique company name on the **RJSC online portal** (roc.gov.bd).
- Pay the small name-clearance fee; once approved the name is reserved (usually for ~30 days, renewable).

**Step 2 — Draft the constitutional documents**
- **Memorandum of Association (MoA)** – states the company's name, registered office, objects (business activities), authorized capital and liability clause.
- **Articles of Association (AoA)** – the internal rules: directors, shares, meetings, etc.

**Step 3 — Prepare director & shareholder details**
- Minimum **2 directors** and **2 shareholders** (can be the same people).
- Collect each person's NID/passport, photos, Tax Identification Number (**TIN**), addresses.
- Decide **authorized capital** and **paid-up capital** and the **shareholding** split.

**Step 4 — Open a temporary bank account & remit capital (for foreign shareholding)**
- Local-only companies can do this after incorporation; companies with foreign shareholders must remit the paid-up capital and obtain an **Encashment Certificate** first.

**Step 5 — Submit to RJSC & pay fees**
- File the incorporation documents (MoA, AoA, Forms I, VI, IX, X, XII) online and pay the **registration fees and stamp duty** (based on authorized capital).

**Step 6 — Certificate of Incorporation**
- RJSC issues the **Certificate of Incorporation** — your company now legally exists as a **separate legal entity** with limited liability. Share certificates are issued to founders.

**Then complete post-incorporation licensing (see "company compliance"):** Trade License, TIN, BIN/VAT registration, and bank account.

**Timeframe:** typically **1–3 weeks** for a straightforward local private limited company.""",
        "docs": [
            "Name Clearance Certificate (RJSC)",
            "Memorandum of Association (MoA)",
            "Articles of Association (AoA)",
            "Form I – Declaration on Registration",
            "Form VI – Notice of situation of registered office",
            "Form IX – Consent of director to act",
            "Form X – List of persons consenting to be directors",
            "Form XII – Particulars of directors/managers",
            "NID/Passport, photos & TIN of each director/shareholder",
            "Certificate of Incorporation (issued by RJSC)",
            "Share Certificates (founders)",
        ],
    },
    {
        "id": "company-moa-aoa",
        "act": "Companies Act 1994",
        "title": "Memorandum of Association (MoA) and Articles of Association (AoA)",
        "keywords": ["memorandum of association", "articles of association", "moa", "aoa",
                     "object clause", "authorized capital", "constitution", "charter",
                     "what is moa", "what is aoa"],
        "answer": """These are the two **constitutional documents** every company must file with RJSC.

**Memorandum of Association (MoA)** — the company's "charter"; it defines the company's relationship with the **outside world**. It contains:
1. **Name clause** – the company name (ending in "Limited").
2. **Registered office clause** – the country/place of the registered office.
3. **Object clause** – the business activities the company can carry on (e.g. for NoboWear: manufacturing and selling apparel, tote bags and accessories).
4. **Liability clause** – states that members' liability is **limited**.
5. **Capital clause** – the **authorized (share) capital** and its division into shares.
6. **Subscription clause** – the first subscribers who agree to take shares.

**Articles of Association (AoA)** — the **internal rulebook** governing the company's management and the relationship **among members**. It covers:
- rights of shareholders and classes of shares,
- appointment, powers and removal of **directors**,
- conduct of **board and general meetings**, voting,
- transfer/transmission of shares, dividends, and
- procedures for accounts and winding up.

**Rule:** acts beyond the **object clause** of the MoA are *ultra vires* (beyond power) and void. The AoA must not conflict with the MoA or the Companies Act.

**For NoboWear:** draft the object clause broadly enough to cover apparel, tote bags, accessories, online sales and retail, so future activities stay within powers.""",
    },
    {
        "id": "company-compliance",
        "act": "Companies Act 1994",
        "title": "Post-incorporation compliance — licenses, TIN, VAT and returns",
        "keywords": ["trade license", "tin", "bin", "vat registration", "compliance",
                     "post incorporation", "annual return", "statutory", "nbr",
                     "city corporation", "licenses needed", "after registration",
                     "tax", "agm", "board meeting", "returns"],
        "answer": """After getting the **Certificate of Incorporation**, NoboWear must complete several licensing and compliance steps:

**Immediate licensing:**
1. **Trade License** – from the **City Corporation / Municipality / Union Parishad** of the business location (e.g. Dhaka City Corporation). Renewed **annually**.
2. **TIN (Tax Identification Number)** – register the company with the **National Board of Revenue (NBR)** for income tax.
3. **BIN / VAT Registration** – register for **VAT** with the NBR (mandatory once turnover crosses the threshold; needed for many B2B dealings).
4. **Bank account** – open a current account in the company's name.
5. (If trading/importing) **IRC/ERC** – Import/Export Registration Certificate from the CCI&E.

**Ongoing statutory compliance under the Companies Act 1994:**
- Hold the **first board meeting**, appoint auditors, issue **share certificates**.
- Maintain **statutory registers** (members, directors, charges) and **minute books**.
- Hold an **Annual General Meeting (AGM)** each year.
- File the **Annual Return (Schedule X)** and audited **financial statements / balance sheet** with **RJSC** every year.
- File **annual income tax returns** and periodic **VAT returns** with the NBR.
- Record any change of directors, address or capital with RJSC (via the prescribed forms).

**Why it matters for NoboWear:** staying compliant maintains the company's **good standing**, avoids penalties, builds trust with suppliers/partners, and keeps the **limited liability** protection intact.""",
        "docs": ["Trade License (City Corporation)", "Company TIN Certificate (NBR)",
                 "VAT/BIN Registration Certificate (NBR)", "Bank account",
                 "Annual Return (Schedule X) to RJSC", "Audited financial statements",
                 "Statutory registers & minute books", "AGM resolutions"],
    },

    # ============================================================
    # PARTNERSHIP ACT 1932
    # ============================================================
    {
        "id": "partnership-essentials",
        "act": "Partnership Act 1932",
        "title": "What is a partnership and its essential elements?",
        "keywords": ["partnership", "what is partnership", "section 4", "essentials",
                     "partners", "firm", "sharing profits", "agency", "joint venture",
                     "true partnership"],
        "answer": """**Sec. 4, Partnership Act 1932:** *"Partnership is the relation between persons who have agreed to **share the profits of a business** carried on by all or any of them acting for all."*

**Three essential elements:**
1. **An agreement** between two or more persons (express or implied). Partnership arises from **contract, not status** — so a joint Hindu family business is not a partnership.
2. **Sharing the profits of a business** ("business" includes any trade, occupation or profession). A music *club* is not a partnership; people giving paid musical *performances for profit* are.
3. **Mutual agency** — the business is carried on by **all, or any one acting for all**. Every partner is both a **principal and an agent**; each can bind the firm. *(Partnership law is a branch of the law of agency.)*

**Tests of a true partnership (Sec. 6):** the court looks at the **real relation** between the parties from all the facts. **Sharing of profits is important but not conclusive** — a creditor, employee, or worker (bonus) sharing profits is **not** automatically a partner.

**Limits on size (Sec. 11, Companies Act 1994):** a partnership cannot exceed **10 persons for banking** or **20 persons for other business** — beyond that, a company must be formed.

**For NoboWear:** a partnership is an **alternative structure** — e.g. for joint ventures with suppliers or distributors — but it lacks the limited liability and separate legal personality of a company.""",
    },
    {
        "id": "partnership-deed",
        "act": "Partnership Act 1932",
        "title": "Partnership deed (Articles of Partnership)",
        "keywords": ["partnership deed", "articles of partnership", "deed", "agreement",
                     "what is in a partnership deed", "terms of partnership"],
        "answer": """A partnership agreement may be **oral or written**. When written, the document is called the **Partnership Deed** (or Articles of Partnership).

**A well-drafted partnership deed usually includes:**
- **Name and address** of each partner and the **firm name**.
- **Nature of business** and the **principal place of business**.
- **Duration** of the partnership and the **mode of dissolution**.
- **Capital** to be contributed by each partner.
- The **profit/loss sharing ratio** of each partner.
- The **mode of management** and the **powers** of the partners.
- Terms for a partner to **retire**, for **expulsion**, and for **admitting new partners**.
- Provisions for **accounts**, audit, drawings, interest on capital, salaries to partners, and dispute resolution.

**Why have a written deed?** It prevents disputes by recording each partner's rights, duties and shares in advance. A clear deed is strong evidence of the agreed terms.

**For NoboWear:** if the founders ever choose a partnership (or enter a joint venture with a distributor), a detailed deed protects everyone by fixing capital, profit shares, roles and exit terms up front.""",
        "docs": ["Partnership Deed (signed by all partners)", "Capital contribution details",
                 "Profit/loss sharing ratio", "PAN/TIN of partners", "Firm name & address"],
    },
    {
        "id": "partnership-registration",
        "act": "Partnership Act 1932",
        "title": "Registration of a partnership firm and consequences of non-registration",
        "keywords": ["registration of firm", "register partnership", "registrar of firms",
                     "section 58", "section 69", "non registration", "consequences",
                     "unregistered firm", "how to register partnership"],
        "answer": """**Registration of a partnership firm is NOT compulsory**, but an **unregistered firm suffers serious disabilities**, so registration is strongly recommended.

**How to register (Sec. 58, Sections 56–71):** send/deliver to the **Registrar of Firms** of the locality a **statement in the prescribed form** with the prescribed fee, stating:
- (a) the **firm name**,
- (b) the **principal place of business**,
- (c) **other places** where the firm does business,
- (d) the **date each partner joined**,
- (e) the **full names and permanent addresses** of the partners, and
- (f) the **duration** of the firm.

The statement must be **signed and verified by all partners**. The Registrar records it in the **Register of Firms**, and the firm is then registered. In Bangladesh registration is done through **RJSC (Registrar of Joint Stock Companies and Firms)**.

**Consequences of NON-registration (Sec. 69):**
1. A partner of an unregistered firm **cannot sue** the firm or other partners to enforce a contractual right.
2. The firm **cannot sue a third party** to enforce a contractual right.
3. An unregistered firm **cannot claim a set-off** in a suit.

**Exceptions (you can still):** sue for **dissolution** and accounts; realize the property of a **dissolved** firm; the Official Assignee can realize an insolvent partner's property; and small **Small Causes Court** claims up to Tk. 100.

**For NoboWear:** if a partnership is ever used, register it with RJSC so the firm can enforce its supplier/distributor contracts in court.""",
        "docs": ["Statement in prescribed form (signed by all partners)",
                 "Firm name & principal place of business", "Names & addresses of partners",
                 "Date each partner joined", "Duration of firm", "Prescribed registration fee"],
    },
    {
        "id": "partnership-rights-duties",
        "act": "Partnership Act 1932",
        "title": "Rights and duties of partners; dissolution",
        "keywords": ["rights of partners", "duties of partners", "dissolution",
                     "dissolve partnership", "liability of partners", "section 39",
                     "retirement", "profit sharing", "mutual rights"],
        "answer": """**Rights of partners** (subject to the deed):
- Right to **take part in the business**.
- Right to be **consulted** and to express opinions.
- Right to **share profits equally** (unless agreed otherwise).
- Right to **interest on capital/advances**, access to **books**, and to be **indemnified** for acts done in the firm's interest.

**Duties of partners:**
- To act in **good faith** for the common benefit.
- To be **just and faithful** to one another and render true accounts.
- **Not to make secret profits** or carry on a competing business.
- To **share losses** and indemnify the firm for loss caused by fraud or wilful neglect.

**Liability:** every partner is **jointly and severally liable** for all acts of the firm done while a partner — this is the key risk versus a company's limited liability.

**Dissolution of a firm (Sec. 39 onward):** the **dissolution of partnership between all partners** of a firm. It may occur:
- **By agreement** of all partners,
- **Compulsorily** (insolvency of all/all but one partner, or business becoming unlawful),
- On the happening of **certain contingencies** (expiry of term, completion of venture, death/insolvency of a partner),
- By **notice** (partnership at will), or
- **By the Court** (e.g. partner of unsound mind, misconduct, persistent breach, business at a loss).

**For NoboWear:** because partners carry **unlimited personal liability**, a Private Limited Company is usually safer than a partnership for the core business.""",
    },

    # ============================================================
    # CONSUMER & OTHER BANGLADESH CONTEXT
    # ============================================================
    {
        "id": "consumer-protection",
        "act": "Consumer Rights Protection Act 2009",
        "title": "Consumer rights protection in Bangladesh",
        "keywords": ["consumer", "consumer rights", "consumer protection", "2009",
                     "dcrp", "complaint", "anti consumer", "refund", "warranty to customer"],
        "answer": """The **Consumer Rights Protection Act, 2009** protects buyers from unfair trade practices in Bangladesh. It is enforced by the **Directorate of National Consumer Rights Protection (DNCRP)**.

**"Anti-consumer practices" include:**
- Selling goods at a price **higher than the fixed/MRP** price.
- Selling **adulterated, fake or expired** goods.
- **False advertising** or deceptive claims.
- Selling goods with **less weight/measure** than stated.
- Failing to deliver goods/services as promised.

**Consumer remedies:**
- File a **written complaint** with the DNCRP within **30 days** of the cause of action.
- The DNCRP can impose **fines** and award the complainant up to **25%** of the fine.
- Consumers may also sue for **compensation** in civil court.

**For NoboWear (a consumer-facing apparel brand):**
- Display **correct prices** and honest product descriptions (fabric, size, care).
- Honour **return/refund** and warranty promises.
- Avoid misleading marketing.

Good consumer-law compliance builds **trust and brand reputation** — one of NoboWear's core goals of *sustainable growth with legal integrity and trust*.""",
    },
    {
        "id": "trade-license",
        "act": "Bangladesh Licensing",
        "title": "Trade License, TIN and VAT (BIN) — basic business licenses",
        "keywords": ["trade license", "tin certificate", "vat", "bin", "nbr",
                     "city corporation", "licenses to start business", "tax registration",
                     "business license bangladesh"],
        "answer": """Beyond company registration, every business in Bangladesh needs basic **operating licenses**:

**1. Trade License**
- Issued by the **City Corporation / Pourashava / Union Parishad** where the business is located (e.g. **Dhaka City Corporation** for a Dhaka-based brand like NoboWear).
- Required to legally operate; specify the correct business category.
- **Renewed every year**.

**2. TIN (Tax Identification Number)**
- Issued by the **National Board of Revenue (NBR)**.
- Required for the company **and** for directors; needed to open bank accounts, file income tax, and for the trade license.

**3. VAT Registration (BIN — Business Identification Number)**
- Registered with the **NBR (VAT wing)**.
- Mandatory once turnover crosses the VAT threshold; many B2B partners require a BIN.
- File **monthly VAT returns**.

**4. Other (as applicable):** Import/Export Registration Certificate (**IRC/ERC**) for trading goods across borders, **factory/fire/environment** clearances for manufacturing, and **trademark registration** to protect the "NoboWear" brand.

**Real-life Bangladesh context for NoboWear:**
- RJSC registration in Dhaka,
- Trade License from the City Corporation,
- Works with local suppliers,
- Pays **VAT & income tax to the NBR**.""",
        "docs": ["Trade License", "Company & Director TIN", "VAT/BIN Certificate",
                 "Trademark registration (brand protection)", "IRC/ERC (if importing/exporting)"],
    },

    # ============================================================
    # DOCUMENT LIBRARY & STARTUP JOURNEY (from the new KB outline)
    # ============================================================
    {
        "id": "doc-library",
        "act": "Document Library & Compliance",
        "title": "Document library and compliance checklist for a Bangladeshi business",
        "keywords": ["document library", "compliance checklist", "what documents",
                     "documents needed", "paperwork", "records to keep", "list of documents",
                     "legal documents", "checklist"],
        "answer": """Here is the **core document set** a company like NoboWear should keep, grouped by legal area:

**Incorporation (Companies Act 1994 / RJSC)**
- Name Clearance Certificate, **Memorandum (MoA)** & **Articles (AoA)**
- Forms I, VI, IX, X, XII; **Certificate of Incorporation**; Share Certificates

**Licensing & tax**
- **Trade License** (City Corporation, renewed yearly)
- **TIN** certificate (company + directors) and **VAT / BIN** certificate (NBR)
- IRC/ERC (if importing/exporting)

**Contracts (Contract Act 1872)**
- Supplier / Supply Agreements, Service Agreements, Employment Contracts
- **NDAs**, Vendor Agreements, Distribution & Agency Agreements

**Sales & procurement (Sale of Goods Act 1930)**
- Purchase Orders, **Delivery Challans**, Invoices
- Quality Inspection Reports, Goods Receipts, Sales Contracts

**Payments & credit (Negotiable Instruments Act 1881)**
- Cheques, **Promissory Notes**, Bills of Exchange, Bank Payment Slips

**Ongoing governance**
- Statutory registers (members, directors, charges), minute books
- Board resolutions, **AGM** minutes, **Annual Return (Schedule X)**, audited accounts
- Annual income-tax returns and periodic VAT returns

> Keep originals safe and maintain digital copies; good record-keeping protects your **limited liability** and makes audits, disputes and financing far easier.""",
        "docs": ["Certificate of Incorporation, MoA & AoA", "Trade License, TIN, VAT/BIN",
                 "Signed contracts, NDAs & agreements", "Invoices, challans & purchase orders",
                 "Cheques / promissory notes records", "Statutory registers, AGM & annual returns"],
    },
    {
        "id": "startup-journey",
        "act": "Startup Legal Journey",
        "title": "NoboWear startup legal journey — from idea to growth",
        "keywords": ["startup journey", "roadmap", "steps to start", "legal journey",
                     "idea to company", "stages", "from startup to success", "lifecycle",
                     "how to build a business legally", "order of steps", "nobowear journey",
                     "nobowear legal journey", "nobowear roadmap", "nobowear stages",
                     "nobowear timeline", "when did nobowear", "timeline"],
        "answer": """NoboWear Ltd.'s legal journey, stage by stage — with **timing, laws and documents**:

**1. Idea → Company decision** · *Day 1* — decide to register a **Private Limited Company**. *Law:* Companies Act 1994. *Documents:* Memorandum of Association (MoA), Articles of Association (AoA), founders' details.

**2. Company registration** · *Month 1* — file incorporation documents with **RJSC**; obtain Trade License & BIN. *Law:* Companies Act 1994. *Documents:* Certificate of Incorporation, Trade License, TIN Certificate, Share Certificates.

**3. Supplier & service contracts** · *Months 1–2* — negotiate terms and sign agreements with suppliers and partners. *Laws:* Contract Act 1872; Partnership Act 1932. *Documents:* Supply Agreement, Service Agreement, Partnership / Joint-Venture Agreement, NDA.

**4. Product procurement & production** · *Months 2–3* — purchase materials based on agreements; ensure quality, quantity and delivery terms. *Laws:* Sale of Goods Act 1930; Contract Act 1872. *Documents:* Purchase Order, Delivery Challan, Quality Inspection Report, Invoice.

**5. Payment & credit deals** · *Months 3–4* — issue post-dated cheques and use promissory notes for credit deals. *Law:* Negotiable Instruments Act 1881. *Documents:* Cheque, Promissory Note, Bank Payment Slip, Bill of Exchange.

**6. Expansion, partnerships & compliance** · *Months 3–4* — sign distribution agreements, onboard retail partners, maintain statutory compliance. *Laws:* Companies Act 1994; Contract Act 1872; Partnership Act 1932. *Documents:* Distribution Agreement, Partnership Agreement, Statutory Registers, Board Resolutions.

**7. Sales & deliveries** · *Year 1* — deliver per contract terms (time, place, mode); ensure quality and packaging. *Laws:* Sale of Goods Act 1930; Contract Act 1872. *Documents:* Delivery Challan, Invoice, Sales Contract, Goods Receipt.

**8. Growth & legal success** · *Ongoing* — legal audits, governance & reporting, safe and transparent operations. *Law:* all applicable laws. *Documents:* Annual Reports, Tax Returns, Compliance Records, Board Minutes.

> *Good Business · Strong Laws · Better Bangladesh* — NoboWear is built on law, driven by purpose.""",
    },

    # ============================================================
    # NOBOWEAR LTD. — COMPANY-SPECIFIC KNOWLEDGE
    # (from the NoboWear poster + AI training knowledge base)
    # ============================================================
    {
        "id": "nobowear-about",
        "act": "NoboWear Ltd.",
        "title": "About NoboWear Ltd. — who they are and what they do",
        "keywords": ["nobowear", "about nobowear", "what is nobowear", "who is nobowear",
                     "tell me about nobowear", "nobowear ltd", "nobowear company",
                     "what does nobowear do", "nobowear business", "company profile",
                     "what business", "sustainable clothing", "nobowear products",
                     "nobowear industry", "nobowear founded", "nobowear mission",
                     "nobowear vision", "nobowear target market", "nobowear sales channels"],
        "summary": "**NoboWear Ltd.** is a **Dhaka-based sustainable fashion and lifestyle company** (founded 2025), registered as a **private limited company**. It sells sustainable clothing, tote bags and accessories through its website, Facebook/Instagram shops, pop-up stores and retail partners, operating on both **B2C and B2B** models.",
        "answer": """**NoboWear Ltd.** is a **Dhaka-based sustainable fashion and lifestyle company** in Bangladesh, registered as a **private limited company** (founded **2025**).

**Profile**
- **Industry:** Sustainable Fashion and Lifestyle Products.
- **Business model:** **B2C and B2B**.
- **Products:** sustainable clothing — **T-shirts, panjabis, hoodies**, **tote bags, scarves**, fashion accessories and **eco-friendly packaging products**.
- **Sales channels:** official **website**, **Facebook Shop**, **Instagram Shop**, **pop-up stores** and **retail partners**.
- **Target market:** young professionals, university students, environmentally conscious consumers and online fashion shoppers.

**Mission:** to provide affordable and sustainable fashion products while supporting ethical manufacturing and environmentally responsible business practices in Bangladesh.

**Vision:** to become one of Bangladesh's leading sustainable fashion brands while maintaining full legal compliance and responsible operations.

**Legal backbone:** NoboWear's whole journey — from forming the company to buying materials, signing supplier deals, taking payments and selling to customers — is built on five legal areas: the **Companies Act 1994, Contract Act 1872, Sale of Goods Act 1930, Negotiable Instruments Act 1881** (four used directly) and the **Partnership Act 1932** (discussed as an alternative).

_Ask about "NoboWear's founding story", "how NoboWear registered", "what laws NoboWear uses", or "NoboWear's legal journey" for the details._""",
    },
    {
        "id": "nobowear-founding",
        "act": "NoboWear Ltd.",
        "title": "NoboWear's founding story & why they chose a company over a partnership",
        "keywords": ["nobowear founding story", "how did nobowear start", "history of nobowear",
                     "why did nobowear become a company", "company or partnership",
                     "why company instead of partnership", "why not a partnership",
                     "nobowear founders", "how nobowear began", "nobowear origin",
                     "why nobowear chose a company"],
        "summary": "NoboWear was started by **three university graduates** who first sold handmade tote bags on social media. As demand grew they formalised it as a **private limited company** — choosing a company over a partnership for **limited liability, credibility, brand ownership, easier expansion and investment**.",
        "answer": """**Founding story.** **Three university graduates** noticed rising demand for sustainable fashion in Bangladesh. They started by selling **handmade tote bags through social media**. As demand grew, they decided to build a **formal business** rather than operate informally — wanting **limited liability, business credibility, brand ownership, easier expansion and better supplier relationships**. So they established **NoboWear Ltd.** as a private limited company.

**Why a company instead of a partnership?** The founders compared both structures:

| | **Partnership** | **Private Limited Company** *(chosen)* |
|--|----------------|----------------------------------------|
| Pros | Easy to start, lower setup cost, simple management | **Separate legal identity, limited liability, better reputation, easier growth & investment** |
| Cons | **Unlimited liability**, less credibility, hard to attract investors, personal assets exposed | More setup and compliance |

They chose the **company structure** because they planned **long-term growth** — limited liability and a separate legal identity protect the founders' personal assets and make it easier to raise investment.""",
    },
    {
        "id": "nobowear-laws",
        "act": "NoboWear Ltd.",
        "title": "What laws NoboWear uses, and how",
        "keywords": ["what laws does nobowear use", "laws used by nobowear", "which laws nobowear",
                     "legal areas nobowear", "how does nobowear use law", "nobowear laws",
                     "acts used by nobowear", "what acts does nobowear use", "nobowear legal areas",
                     "laws nobowear used"],
        "summary": "NoboWear covers **5 legal areas — 4 used directly in operations**: the **Companies Act 1994** (formation & governance), **Contract Act 1872** (business agreements), **Sale of Goods Act 1930** (product sales), **Negotiable Instruments Act 1881** (payments & credit); the **Partnership Act 1932** is **discussed only**, as an alternative structure.",
        "answer": """NoboWear Ltd. covers **5 legal areas — 4 used directly** in operations, and the Partnership Act discussed as an alternative:

| Law | Used? | Purpose at NoboWear |
|-----|-------|---------------------|
| **Companies Act 1994** | ✅ Yes | Company **formation and governance** — incorporation, share ownership, director appointments, annual compliance. |
| **Contract Act 1872** | ✅ Yes | **Business agreements** — supplier, employee, courier/delivery and influencer/marketing contracts. |
| **Sale of Goods Act 1930** | ✅ Yes | **Product sales** — online & retail sales, ownership/risk transfer, quality, delivery, returns. |
| **Negotiable Instruments Act 1881** | ✅ Yes | **Payments and credit** — cheques, promissory notes and bills of exchange. |
| **Partnership Act 1932** | 💬 Discussed only | **Alternative structure** — considered but not adopted (NoboWear chose a company). |

**Totals:** 5 legal areas covered; **4 primary laws used directly** in operations.

> Together these laws cover every stage — forming the company, contracting with suppliers, buying and selling goods, handling payments, and staying compliant.""",
    },
    {
        "id": "nobowear-registration",
        "act": "NoboWear Ltd. · Companies Act 1994",
        "title": "How NoboWear registered its company",
        "keywords": ["how did nobowear register", "how was nobowear registered",
                     "nobowear registration", "nobowear company registration",
                     "register nobowear", "nobowear incorporation", "how nobowear registered",
                     "why was the companies act used", "nobowear rjsc", "nobowear private limited"],
        "summary": "NoboWear registered as a **private limited company** through **RJSC** — name clearance, drafting the MoA & AoA, submitting Forms I, VI, IX, X and XII, and obtaining the Certificate of Incorporation — then set up its Trade License, TIN/e-TIN, VAT/BIN and bank account.",
        "answer": """NoboWear Ltd. was registered as a **private limited company** under the **Companies Act 1994**, through the **RJSC (Registrar of Joint Stock Companies and Firms)**. Its registration journey:

1. **Step 1 — Name clearance:** the founders applied to **RJSC** for approval of the company name (approved name: **NoboWear Ltd.**).
2. **Step 2 — Prepare legal documents:** the **Memorandum of Association (MoA)** and **Articles of Association (AoA)**.
3. **Step 3 — Company registration:** application submitted to **RJSC** (with Forms I, VI, IX, X and XII).
4. **Step 4 — Certificate of Incorporation:** RJSC issued the **Certificate of Incorporation** and a **Company Number** — NoboWear officially became a legal entity.
5. **Post-incorporation setup:** **Trade License, TIN/e-TIN, VAT/BIN** and a company **bank account** established.

**Why the Companies Act was used:** to provide the legal framework for **company incorporation, share ownership, director appointments, corporate governance and annual compliance**.

**Benefits NoboWear received:** a **separate legal identity**, **limited liability protection**, the ability to **open bank accounts** and **sign contracts**, and **business credibility**.""",
        "docs": ["RJSC Name Clearance Certificate", "Memorandum of Association (MoA)",
                 "Articles of Association (AoA)", "Forms I, VI, IX, X, XII",
                 "Certificate of Incorporation + Company Number", "Shareholder Register",
                 "Board Resolutions", "Trade License", "TIN / e-TIN Certificate",
                 "VAT / BIN Registration", "Company bank account"],
    },
    {
        "id": "nobowear-contract-use",
        "act": "NoboWear Ltd. · Contract Act 1872",
        "title": "How NoboWear uses the Contract Act 1872",
        "keywords": ["how does nobowear use the contract act", "nobowear contracts",
                     "nobowear supplier agreement", "nobowear courier", "nobowear marketing contract",
                     "contract act at nobowear", "nobowear agreements", "which law governs supplier agreements",
                     "nobowear contract act", "nobowear nda"],
        "summary": "NoboWear uses the **Contract Act 1872** for legally enforceable agreements — **supplier contracts, employee contracts, delivery/courier contracts and influencer/marketing agreements** — each built on the essentials of a valid contract.",
        "answer": """NoboWear needs **legally enforceable agreements** (without them, suppliers could refuse delivery, vendors could raise prices, employees could dispute terms, and service providers could break promises). It applies the **Contract Act 1872** to four kinds of contracts:

- **Supplier contracts** — with fabric suppliers, packaging suppliers and printing vendors — to **lock pricing, ensure delivery deadlines and maintain quality**.
- **Employee contracts** — with designers, marketing executives and sales staff — defining **duties, salary structure and confidentiality**.
- **Delivery partner contracts** — with courier companies — covering **delivery responsibilities, compensation and service standards**.
- **Influencer agreements** — with social-media influencers — setting **marketing obligations, campaign timelines and payment conditions**.

**Contract elements used:** every contract contains **offer, acceptance, consideration, free consent, capacity and lawful object**.

**Example:** a fabric supplier promised delivery **before Eid** but delayed it. Because a **valid contract** existed, NoboWear could claim **remedies** under the Contract Act 1872.""",
    },
    {
        "id": "nobowear-sog-use",
        "act": "NoboWear Ltd. · Sale of Goods Act 1930",
        "title": "How NoboWear uses the Sale of Goods Act 1930",
        "keywords": ["how does nobowear use the sale of goods act", "nobowear sales",
                     "nobowear retail sales", "nobowear returns", "nobowear exchanges",
                     "nobowear product quality", "nobowear delivery", "which law governs clothing sales",
                     "nobowear sale of goods", "clothing sales", "selling clothes"],
        "summary": "NoboWear sells physical products, so the **Sale of Goods Act 1930** governs its **online and retail sales** — product ownership, risk and delivery, quality expectations, buyer rights and seller obligations (including returns, refunds and replacements).",
        "answer": """NoboWear sells physical products, so the **Sale of Goods Act 1930** governs ownership, delivery, quality, buyer rights and seller obligations:

- **Online sales** (website, Facebook, Instagram) — the law determines **when ownership transfers, when risk transfers, and the delivery obligations**.
- **Retail partner sales** — retail stores buy products in bulk; the Act governs the **sale agreements, delivery obligations and price agreements**.
- **Product quality** — customers expect the **correct size, correct colour and acceptable quality**. If products are defective, NoboWear may provide a **replacement, refund or other remedy**.

**Example:** a customer ordered a **tote bag** whose stitching was defective. NoboWear **replaced the product** in line with its commercial obligations under the Sale of Goods framework.""",
    },
    {
        "id": "nobowear-ni-use",
        "act": "NoboWear Ltd. · Negotiable Instruments Act 1881",
        "title": "How NoboWear uses the Negotiable Instruments Act 1881",
        "keywords": ["how does nobowear use the negotiable instruments act", "nobowear cheque",
                     "nobowear cheques", "nobowear promissory note", "nobowear credit",
                     "nobowear payments", "how are cheque disputes handled", "nobowear cheque dishonour",
                     "nobowear negotiable instruments", "nobowear credit purchase"],
        "summary": "NoboWear frequently makes and receives payments, so it uses the **Negotiable Instruments Act 1881** — **cheques** (supplier payments, rent, large expenses), **promissory notes** (credit purchases of raw materials) and **bills of exchange** (larger formal credit arrangements).",
        "answer": """NoboWear frequently makes and receives payments, and large supplier transactions often use formal instruments under the **Negotiable Instruments Act 1881**:

- **Cheques** — for **supplier payments, rent payments and large business expenses**.
- **Promissory notes** — when **purchasing raw materials on credit** (the company promises future payment).
- **Bills of exchange** — for **larger transactions requiring formal credit arrangements**.

**Benefits:** legal proof of payment, commercial trust, easier credit transactions and better financial records. A **bounced (dishonoured) cheque** is also a criminal offence under **Section 138** (legal notice within 30 days, then a case if unpaid).

**Example:** NoboWear purchased fabric worth **Tk. 500,000**. Instead of paying immediately, the **supplier accepted a promissory note** and NoboWear paid later according to the agreed terms.""",
    },
    {
        "id": "nobowear-partnership-use",
        "act": "NoboWear Ltd. · Partnership Act 1932",
        "title": "NoboWear and the Partnership Act 1932",
        "keywords": ["how does nobowear use the partnership act", "nobowear partnership",
                     "did nobowear use partnership", "nobowear partnership act",
                     "is nobowear a partnership", "nobowear structure", "alternative structure"],
        "summary": "The **Partnership Act 1932** was **considered as an alternative structure** for NoboWear (e.g. for supplier or distributor joint ventures) but was **not used** in its final legal structure — NoboWear chose a **private limited company** instead.",
        "answer": """For NoboWear, the **Partnership Act 1932** was **discussed only** — evaluated as an alternative but **not adopted**.

The founders compared a partnership against a company:
- **Partnership** — easy to start and cheap, but brings **unlimited liability**, less credibility, difficulty attracting investors, and exposure of personal assets.
- **Private limited company** *(chosen)* — gives a **separate legal identity, limited liability, better reputation and easier growth & investment**.

Because they planned **long-term growth**, the founders incorporated as a **private limited company** (Companies Act 1994) instead of forming a partnership. The Partnership Act remains relevant only as background knowledge / a possible structure for future supplier or distributor joint ventures.""",
    },
    {
        "id": "nobowear-context",
        "act": "NoboWear Ltd. · Bangladesh context",
        "title": "NoboWear's real-life Bangladesh legal context",
        "keywords": ["nobowear bangladesh context", "where is nobowear registered",
                     "nobowear trade license", "nobowear vat", "nobowear tax", "nobowear nbr",
                     "nobowear dhaka", "nobowear local suppliers", "real life context",
                     "nobowear compliance"],
        "summary": "NoboWear maintains real-life Bangladesh compliance: **RJSC compliance**, **Trade License renewal**, **TIN registration**, a **business bank account**, **VAT registration**, **annual filings** and **financial record keeping**.",
        "answer": """To stay legally compliant in Bangladesh, NoboWear maintains:

- **RJSC compliance** — incorporated in Dhaka with the Registrar of Joint Stock Companies and Firms, with ongoing filings.
- **Trade License renewal** — the local operating licence from the City Corporation (renewed yearly).
- **TIN registration** — with the National Board of Revenue (NBR).
- **Business bank account** — in the company's name.
- **VAT registration** — where applicable (VAT/BIN with the NBR).
- **Annual filings** — annual returns and audited accounts.
- **Financial record keeping** — invoices, payment records and books of account.

This keeps NoboWear **fully compliant**, builds trust with partners and customers, and protects its limited-liability status.""",
    },
    {
        "id": "nobowear-documents",
        "act": "NoboWear Ltd. · Documents",
        "title": "Documents used by NoboWear",
        "keywords": ["nobowear documents", "documents used by nobowear", "what documents does nobowear use",
                     "nobowear paperwork", "nobowear company documents", "nobowear contract documents",
                     "nobowear sales documents", "nobowear payment documents", "list of nobowear documents"],
        "summary": "NoboWear maintains four groups of documents: **company documents** (Name Clearance, MoA, AoA, Certificate of Incorporation, Shareholder Register, Board Resolutions), **contract documents**, **sales documents** and **payment documents**.",
        "answer": """NoboWear keeps four groups of legal/business documents:

**Company documents**
- Name Clearance Certificate, **Memorandum of Association**, **Articles of Association**, **Certificate of Incorporation**, Shareholder Register, Board Resolutions.

**Contract documents**
- Supplier Agreement, Employment Agreement, Delivery Service Agreement, Marketing Agreement, **Non-Disclosure Agreement (NDA)**.

**Sales documents**
- Sales Invoice, **Delivery Challan**, Purchase Order, Product Return Form.

**Payment documents**
- Cheques, **Promissory Notes**, Bills of Exchange, Bank Deposit Slips, Payment Receipts.""",
        "docs": ["Company: Name Clearance, MoA, AoA, Certificate of Incorporation, Shareholder Register, Board Resolutions",
                 "Contracts: Supplier, Employment, Delivery, Marketing, NDA",
                 "Sales: Invoice, Delivery Challan, Purchase Order, Product Return Form",
                 "Payments: Cheques, Promissory Notes, Bills of Exchange, Deposit Slips, Receipts"],
    },
    {
        "id": "nobowear-growth-phases",
        "act": "NoboWear Ltd. · Growth journey",
        "title": "NoboWear's business growth journey (6 phases)",
        "keywords": ["nobowear growth journey", "nobowear growth phases", "nobowear phases",
                     "nobowear business growth", "how did nobowear grow", "nobowear expansion",
                     "growth journey", "nobowear phase"],
        "summary": "NoboWear grew through **6 phases**: Startup, Registration, Supplier Network, Product Launch, Payments & Credit, and Expansion — each driven by a specific law.",
        "answer": """NoboWear's business growth journey ran through **6 phases**, each tied to a law:

1. **Startup** — market research, idea validation, brand-name selection. *Law:* Companies Act 1994.
2. **Registration** — name clearance, MoA & AoA preparation, incorporation. *Law:* Companies Act 1994.
3. **Supplier network** — supplier selection and manufacturing agreements. *Law:* Contract Act 1872.
4. **Product launch** — website launch and first product release. *Law:* Sale of Goods Act 1930.
5. **Payments & credit** — supplier payments and credit purchases. *Law:* Negotiable Instruments Act 1881.
6. **Expansion** — retail partnerships, pop-up stores, additional staff. *Laws:* Contract Act 1872 & Companies Act 1994.

> From a social-media tote-bag seller to a registered, compliant fashion company — each phase added the right law and documents.""",
    },
    {
        "id": "nobowear-project",
        "act": "NoboWear Ltd. · Project",
        "title": "The NoboWear project — team and AI tools used",
        "keywords": ["who made nobowear", "nobowear team", "group members", "who created nobowear",
                     "nobowear project", "nobowear assignment", "ai tools nobowear",
                     "what ai did nobowear use", "nobowear ai integration", "ai integration used"],
        "answer": """**The project.** NoboWear Ltd. is a **Business Law course project** (UIU School of Business & Economics) presenting a Bangladeshi startup's legal journey — *"Business Law Roadmap: From Startup to Success."* It was submitted to **Mr. Jakowan** (Assistant Professor, BBA).

**Group members:** Mahid Mia, Mst. Rukaiya Islam Keya, Ahsan Hasin Siam, S.M. Refat Arefin, and Riadul Islam Rifat.

**AI tools used** to build the project and this chatbot: **ChatGPT, Codex, Google Flow, Cloud Code** and **Canva AI**.

> Tagline: *Good Business · Strong Laws · Better Bangladesh — NoboWear Ltd., built on law, driven by purpose.*""",
    },
]


# ------------------------------------------------------------------
# Guided "flows" — multi-step procedural answers for common intents.
# These are matched first by the engine for procedural questions.
# ------------------------------------------------------------------
FLOWS = [
    {
        "id": "flow-register-company",
        "title": "I want to create / register a company in Bangladesh",
        "keywords": ["want to create a company", "how to create a company",
                     "register a company", "start a business", "open a company",
                     "set up a company", "form a company", "register my company",
                     "make a company", "create my company", "incorporate a company",
                     "private limited company", "register a private limited company",
                     "registering a company", "how can i use company act",
                     "use company act to register"],
        "primary_topic": "company-registration",
        "also_see": ["company-types", "company-moa-aoa", "company-compliance"],
    },
    {
        "id": "flow-supplier-contract",
        "title": "I want to make a contract with a supplier",
        "keywords": ["supplier contract", "supply agreement", "contract with supplier",
                     "vendor agreement", "make a contract", "service agreement",
                     "sign a contract", "draft a contract", "nda"],
        "primary_topic": "contract-essentials",
        "also_see": ["contract-offer", "contract-acceptance", "contract-breach-remedies"],
    },
    {
        "id": "flow-accept-cheque",
        "title": "I want to accept payment by cheque or sell on credit",
        "keywords": ["accept cheque", "payment by cheque", "sell on credit",
                     "credit sale", "post dated cheque",
                     "promissory note for credit", "credit deal"],
        "primary_topic": "ni-cheque",
        "also_see": ["ni-dishonour", "ni-promissory-note", "sog-unpaid-seller"],
    },
    {
        "id": "flow-form-partnership",
        "title": "I want to form a partnership / joint venture",
        "keywords": ["form a partnership", "create a partnership", "start a partnership",
                     "joint venture", "partner with", "partnership firm",
                     "business partner", "register a firm"],
        "primary_topic": "partnership-registration",
        "also_see": ["partnership-essentials", "partnership-deed", "partnership-rights-duties"],
    },
    {
        "id": "flow-sell-online",
        "title": "I want to sell products online / handle delivery and risk",
        "keywords": ["sell online", "sell products", "online sales", "delivery",
                     "who bears the loss", "goods damaged in transit", "courier",
                     "ship products", "sell clothing", "ecommerce"],
        "primary_topic": "sog-transfer-ownership",
        "also_see": ["sog-risk", "sog-conditions-warranties", "consumer-protection"],
    },
]
