# The Architecture of Trust

*Why trust in an autonomous system is priced, whether or not you price it.*

Siddharth Rao · Architecture as Strategy, Part 2

In April 2025, KPMG and the University of Melbourne published the largest study of its kind to date: 48,000 people across 47 countries, asked one question in every possible way — do you trust AI. Sixty-six percent of respondents said they already use it regularly. Only forty-six percent said they’re willing to trust it.^1^

That twenty-point gap is the entire subject of this piece.

![Bar chart: 66 percent of people use AI regularly but only 46 percent are willing to trust it, a 20-point gap.](images/image4.png){width="6.5in" height="2.389705818022747in"}

**Figure 1.** People use AI far more than they trust it: 66% use it regularly, 46% are willing to trust it. Source: Gillespie et al. (2025), KPMG and the University of Melbourne (footnote 1).

Look at what happens to that gap under stress. AAA has run the same autonomous-vehicle survey every year since 2016. In 2022, fifteen percent of American drivers said they’d trust a fully self-driving car. In 2023 — the year a General Motors robotaxi dragged a pedestrian twenty feet down a San Francisco street before regulators pulled its operating license — that number was nine percent.^2^ It has since recovered to thirteen, still below where it started.^3^

Trust in self-driving vehicles fell by 40 percent in twelve months, for an entire industry, because of one company’s failure. Not because the underlying technology changed. Not because a new study came out. Because one autonomous vehicle, in one city, on one night, did something a person watching the footage couldn’t square with what they’d been told the system would do.

That is not a branding problem. It is not solved by a better apology, a new safety officer, or a slicker demo. It is a measurable, tradeable, balance-sheet-relevant economic quantity moving in real time in response to a real event — and almost nobody who is currently budgeting for an “autonomous” system is pricing it as one.

This is the second piece in a series I’m calling *Architecture as Strategy* — the idea that the decisions determining whether an autonomous system succeeds or fails aren’t made in the marketing deck, they’re made in the architecture, long before anyone signs a check. The [[first piece]{.underline}](https://raosiddharth.substack.com/p/what-it-means-to-have-an-autonomous) worked out, from Kant, Mill, and Frank Knight, where the boundary of genuine autonomy has to sit and why. This piece is about what has to be built on both sides of that boundary before anyone — a regulator, a customer, an employee, a shareholder — will let a system operate there at all. That precondition has a name, and economists have spent a century arguing about its price. The name is trust.

I want to walk the same kind of derivation as last time: start with where the concept of trust actually comes from philosophically, follow it into how it behaves once you scale it from a person to a system, then into the economic theory that treats it as a hard input to growth and firm performance — and only then extend it to autonomous systems specifically, where I think the stakes are highest and most commonly mispriced. Two real failures, then the architecture that follows from taking the theory seriously.

## Where trust starts: an accepted vulnerability

Modern philosophy came surprisingly late to trust as a subject in its own right. Annette Baier’s 1986 paper “Trust and Antitrust,” published in *Ethics*, is widely treated as the paper that opened the field — she opens by noting that moral philosophy up to that point had mostly ignored the concept, preferring to study relationships between formally equal, autonomous contracting parties, and had correspondingly little to say about the asymmetric relationships — parent and child, patient and doctor, citizen and institution — where trust actually does its heaviest lifting.^4^

Baier’s definition is precise, and it’s worth sitting with because almost every subsequent debate about “trusting a machine” runs directly through it. Trust, for Baier, is “accepted vulnerability to another’s power to harm one,” a power she treats as inseparable from the power to look after some aspect of one’s good.^5^ Three things fall out of that definition that matter enormously once you start applying it to systems rather than people.

First, trust requires *discretion*. You don’t trust a vending machine — you rely on it. It has no latitude to decide how to treat the coin you put in it; it either dispenses or it doesn’t, and there’s no interpretive judgment in between for you to be vulnerable to. Trust, in Baier’s sense, only enters once you’ve handed something *discretion* over a thing you value — a decision-space the other party could use well or badly, and you can’t fully monitor which.

Second, and this is the sharper point, trust can be *betrayed*, not merely disappointed. If a vending machine eats your coin, you’re annoyed — a probability didn’t go your way. If a doctor you trusted with your health turns out to have been negligent, something worse than an unlucky draw has happened: an expectation of goodwill, not just competence, has been violated. Philosophers after Baier — Richard Holton’s 1994 gloss is the standard citation — formalized this as the defining test: trust is present wherever the failure mode is betrayal rather than mere let-down.^6^

![Table contrasting reliance on a vending machine with trusting a doctor: what you hand over and what failure means.](images/image5.png){width="6.5in" height="3.5558825459317585in"}

**Figure 2.** Reliance versus trust. Failing to dispense is a disappointment; a breached expectation of goodwill is a betrayal. Sources: Baier (1986); Holton (1994) (footnotes 4 to 6).

Third — and this is the part that should make anyone deploying an autonomous system sit up — Baier argues trust is necessary precisely *because* we are not self-sufficient. We hand discretion to doctors, pilots, and institutions not because we’ve fully verified their goodwill, but because verifying it in full would cost more than the relationship is worth, and often more than we’re capable of doing at all. That is, trust is not a nice-to-have layered on top of an otherwise-complete transaction. It is the thing that makes transactions with parties we can’t fully monitor possible in the first place.

Does any of this coherently apply to a piece of software? This is contested, and I don’t think it’s fully resolved. A parallel literature in information systems — McKnight, Carter, Thatcher, and Clay’s 2011 paper in *ACM Transactions on Management Information Systems* is the standard citation — builds out a “trust in a specific technology” construct precisely because Baier’s interpersonal vocabulary (goodwill, discretion, betrayal) doesn’t map cleanly onto an artifact that has no intentions of its own.^7^ My own view, which I’ll build toward across this piece, is that the mapping is *not* direct — a system cannot have goodwill — but the discretion and the vulnerability are real regardless of whether the thing on the other end has intentions. What changes is *where the goodwill question actually lands*: not on the system, but on the organization that built, deployed, and continues to operate it. You don’t trust the model. You trust the architecture and the people accountable for it, mediated through the model. That distinction is going to matter a great deal by the time we get to the two failures later in this piece.

![Diagram: a person or firm extends trust to an organization and architecture, which contains the model; the goodwill question lands on the organization, not the model.](images/image6.png){width="6.5in" height="2.8676465441819774in"}

**Figure 3.** Where the goodwill question lands. The model has discretion but no intentions, so trust is extended to the organization and architecture accountable for it. This is the author’s argument (footnotes 4 and 7).

## From persons to systems: Luhmann’s shift

Baier’s frame is fundamentally interpersonal — two people, a valued thing, a relationship. But an autonomous system isn’t standing in for one person’s judgment; it’s standing in for thousands of individually un-auditable decisions, made at a scale no interpersonal relationship was ever built to handle. For that jump, the more useful thinker is the German sociologist Niklas Luhmann, whose 1968 book *Trust and Power* reframes the entire question in systems-theoretic terms.

Luhmann’s central move is to define trust functionally rather than psychologically: trust is a mechanism for *reducing complexity*.^8^ A modern society, or a modern enterprise, presents each of its participants with vastly more possible futures and points of vulnerability than any individual could rationally evaluate one by one. Luhmann’s argument is that trust is the device that lets you act anyway — not by eliminating the uncertainty, but by letting you *bracket* it, treat it as settled enough to build on, so you can get on with the decision actually in front of you.

Crucially, Luhmann distinguishes *personal* trust — trust in a specific known individual, built through repeated interaction — from *system* trust: trust in a functioning apparatus (a currency, a legal system, an airline) whose specific internal workings you’ve never seen and couldn’t evaluate if you tried. You trust that the money in your bank account will be there tomorrow not because you’ve personally audited the bank’s balance sheet, but because you trust the system of banking regulation, deposit insurance, and institutional accountability standing behind it. System trust is what lets modern economies function at a scale personal trust alone could never reach.^9^

This is the frame an autonomous system actually operates in, and it’s worth being precise about why it’s not the same problem as interpersonal trust. Nobody using a robotaxi has met the engineers who wrote its perception stack. Nobody approving an AI-driven insurance denial has personally reviewed the model’s training data. What they’re extending trust *to* — whether they think of it this way or not — is the system: the sensors, the code, the escalation paths, the regulatory oversight, and the organization standing behind all of it, bundled into a single black box they’re choosing to rely on without being able to inspect its insides. Luhmann’s insight is that this bundling is not a shortcut people take because they’re lazy. It’s the *only* way complex systems get used at all — the alternative to system trust isn’t more careful personal verification, it’s simply non-adoption.

That reframing matters because it tells you exactly what breaks when an autonomous system fails publicly. It isn’t merely that one transaction went badly. It’s that the *complexity-reduction function itself* stops working — people can no longer bracket the uncertainty, so they start re-evaluating from scratch, at exactly the scale the system was built to make unnecessary. That’s a precise description of what happened to the entire robotaxi industry, not just to Cruise, after October 2023 — a point I’ll come back to.

![Diagram contrasting personal trust with system trust, and the chain from a public failure to non-adoption.](images/image7.png){width="6.5in" height="4.0147058180227475in"}

**Figure 4.** Personal trust versus system trust, and what happens when system trust breaks. Source: Luhmann (1968) (footnotes 8 and 9); the failure chain is the author’s reading.

## The economic theory: trust as a priced input, not a mood

Philosophy tells you what trust *is*. Economics tells you why it’s expensive to be without.

The foundational modern statement is Kenneth Arrow’s, and it appears in two places worth citing together. In his 1972 paper “Gifts and Exchanges,” written as a response to Richard Titmuss’s work on blood donation, Arrow makes the claim in its starkest form: virtually every commercial transaction carries an element of trust within it, and much of the world’s economic backwardness can be plausibly explained by a lack of mutual confidence between parties.^10^ Two years later, in *The Limits of Organization* (1974), he restated the mechanism more concretely: trust functions as “an important lubricant of a social system,” saving enormous transaction cost because it lets people rely on each other’s word rather than verify it exhaustively — and, in the same passage, Arrow makes an observation that will matter later: trust is not a commodity you can straightforwardly buy, because the very act of having to purchase assurance is evidence that you don’t yet have the thing you’re purchasing.^11^

Frank Knight, whom I leaned on heavily in the first piece of this series, is adjacent here too, though I’m using a different economist to carry the empirical weight in this one. That’s Oliver Williamson, whose transaction cost economics — laid out across a career of work, most directly in his 1993 *Journal of Law and Economics* paper “Calculativeness, Trust, and Economic Organization” — treats trust as the variable that determines how much an organization has to spend on contracting, monitoring, and enforcement to get a counterparty to do what it says it will do.^12^ Where trust is low, you write longer contracts, build more audit functions, insist on more collateral, and walk away from deals that would otherwise clear. Where trust is high, those costs evaporate — not because the underlying risk changed, but because the cost of *verifying* the risk did.

The cross-country empirical case is Stephen Knack and Philip Keefer’s 1997 paper in the *Quarterly Journal of Economics*, “Does Social Capital Have an Economic Payoff?” Using trust measures from the World Values Survey across 29 market economies, they find that generalized trust is strongly and positively associated with economic growth and investment — while formal group membership, the version of “social capital” Robert Putnam had emphasized, shows no comparable relationship.^13^ It isn’t civic participation in the abstract that correlates with growth. It’s whether strangers in a given society expect each other to behave honestly by default.

Francis Fukuyama’s 1995 book *Trust: The Social Virtues and the Creation of Prosperity* turns this into an organizational argument rather than just a macroeconomic one. Fukuyama’s central claim is that a society’s default “radius of trust” — how far trust extends beyond the immediate family, by default, before you need contracts and enforcement to substitute for it — shapes the kind of firms that society is capable of building. Low-trust societies, in his account, tend to produce smaller, family-controlled firms because trust doesn’t extend reliably past kinship; high-trust societies can sustain the large, professionally managed, widely-owned corporations that built the 20th century’s biggest economies, precisely because strangers are willing to extend each other discretion without needing to be family to do it.^14^

Put the three together and you get a genuinely economic — not sentimental — claim: trust lowers the transaction cost of every exchange it touches, it correlates measurably with growth at the level of nations, and it determines the *scale* at which an economic actor is even capable of operating. A firm that has to verify everything is a firm that cannot scale past what one person can personally check. That is exactly the constraint an autonomous system exists to remove — which is precisely why the trust question around it is not a footnote. It’s the thing the entire economic case for automation depends on.

![Diagram: Baier (1986), Luhmann (1968) and Arrow / Fukuyama each converge on the idea that a system can only be handed executive agency if the party bearing residual risk trusts it enough not to verify every decision.](images/image1.png){width="6.5in" height="4.091176727909011in"}

**Figure 5.** Three disciplines, one conclusion: trust is the mechanism that makes handing a system executive agency affordable. Sources: Baier (1986), Luhmann (1968), Arrow (1972, 1974), Fukuyama (1995).

## Extending the argument to autonomous systems

Here is where the two threads of this series meet.

The first piece argued, via Kant, that genuine autonomy requires two things: an agent forming its own judgment through reasoning (epistemic agency), and then actually acting on that judgment (executive agency) — and that the gap most enterprise “autonomous” systems never close is the second one. A human still has to click approve.

What that piece didn’t dwell on is *why* the human clicks approve, or refuses to. The honest answer is: trust. Every time a person or an organization decides to let a system move from epistemic to executive agency — to let it act, not just recommend — they are doing exactly what Baier describes: accepting vulnerability to a party whose discretion they cannot fully verify, because verifying it exhaustively would defeat the purpose of automating in the first place. And they’re doing exactly what Luhmann describes: bracketing a complexity they can’t personally audit, trusting the system as a system rather than checking its internals transaction by transaction.

This is why trust in an autonomous system is not a compliance requirement or a philosophical nicety sitting on top of the real economics. It *is* the mechanism that makes the Kantian transfer of executive agency affordable. Without it, every “autonomous” decision reverts to requiring human verification at the point of action — which converts the system back into expensive automation wearing an autonomous label, exactly the mispricing the first piece in this series was about. Trust is not the reward for building a good autonomous system. It is the precondition for being allowed to build one at all, at the scale that makes the economics work.

The KPMG data from the opening of this piece takes on a sharper meaning here. Sixty-six percent of people already use AI regularly; forty-six percent are willing to trust it.^1^ That gap is people extending Luhmann’s “system trust” reluctantly, without the underlying confidence Baier’s framework says the relationship needs to be stable — reliance without trust, in other words, which is a fragile substitute. The same study found that 66 percent of respondents rely on AI output without evaluating its accuracy, and 56 percent report having made mistakes at work because of it.^15^ That is not evidence of high trust. It’s evidence of high *dependence* without high trust — the exact configuration that snaps hardest when something goes publicly wrong, because there was never a resilient foundation under the reliance to begin with.

And the AAA data on autonomous vehicles shows you what the snap looks like in real time, at industry scale, driven by a single company’s failure. Fifteen percent trust in 2022, nine percent in 2023 — the year of the Cruise incident — recovering only to thirteen percent by 2025, still below where the industry started.^2,3^ Notice what this data point actually demonstrates: trust in autonomous systems is not merely correlated with individual companies’ performance, it is a shared industry resource that one firm’s failure can deplete for everyone operating in the same category. Arrow, in a different context, described trust as a species of *externality* — a value that gets produced or destroyed collectively, priced by no single transaction.^16^ An autonomous vehicle company’s trust failure imposes a cost on every other autonomous vehicle company operating in the same public perception space, whether or not they made the same mistake. That is not how a normal product recall works. It is exactly how trust — as a public, shared, systemic good — is supposed to behave under Luhmann’s framework, and it means the economic stakes of a trust failure in an autonomous system are categorically larger than the stakes of an ordinary product defect.

![Chart: share of U.S. drivers who would trust riding in a self-driving vehicle, 15 percent in 2022, 9 in 2023, 9 in 2024, 13 in 2025.](images/image2.png){width="6.5in" height="3.0588232720909887in"}

**Figure 6.** Share of U.S. drivers who say they would trust riding in a self-driving vehicle, 2022 to 2025. Source: AAA annual autonomous vehicle surveys (footnotes 2 and 3).

## This has happened before. Two real failures.

### Cruise, 2023 — the sensor failed and so did the disclosure.

On October 2, 2023, a pedestrian in San Francisco was struck by a human-driven vehicle and thrown into the path of a Cruise robotaxi. The autonomous vehicle braked, but its perception system failed to register that a person was pinned beneath it, and as it attempted to pull over it dragged her roughly 20 feet.^17^

That alone is an *ability* failure in the Baier/Mayer-Davis-Schoorman sense I’ll formalize in the next section — the system’s competence didn’t match the situation. What turned it into a full trust collapse, rather than a contained safety incident, was what happened next. California’s DMV found that Cruise had withheld roughly seven seconds of video showing the vehicle dragging the woman, submitting reports that omitted the dragging entirely.^18^ A third-party investigation by the law firm Quinn Emanuel later found that more than 100 Cruise employees — including senior leadership and legal counsel — knew the vehicle had dragged the victim, and none of them disclosed it in meetings the very next day with the mayor’s office, NHTSA, and the DMV.^19^ The investigation’s own language described a culture of weak leadership, errors of judgment, poor coordination, and an adversarial stance toward regulators.^19^ That is not an ability failure anymore. That is an integrity failure — the system, and the organization operating it, did not do what it represented itself as doing.

The consequences moved fast and touched every stakeholder group. California suspended Cruise’s operating permits within three weeks of the incident.^20^ CEO and co-founder Kyle Vogt resigned in November, writing to staff that he took responsibility for the company’s situation; co-founder Dan Kan and nine additional executives across legal, policy, and commercial operations departed within weeks.^20,21^ Cruise laid off 900 employees — 24 percent of its workforce — in December, and paused robotaxi operations nationwide.^22,23^ The company later admitted to making false statements to federal regulators and agreed to pay a \$500,000 fine as part of a criminal resolution; a separate California Public Utilities Commission investigation settled for a further \$112,500.^24^ By late 2024, General Motors ended Cruise’s robotaxi ambitions entirely, after reported losses to the parent company exceeding \$10 billion.^25^

![Timeline of the Cruise incident from October 2, 2023 to December 2024.](images/image8.png){width="6.5in" height="3.8235290901137358in"}

**Figure 7.** Cruise, October 2023 to December 2024: an ability failure on day one, an integrity failure on day two, and consequences that compounded for fourteen months. Sources: footnotes 17 to 25.

Customers and the public bore a cost that outlasted the company itself: the AAA data already cited shows trust in autonomous vehicles cratering industry-wide, not just for Cruise, in the year of the incident.^2^ Shareholders in General Motors absorbed a multi-billion-dollar write-down on a business unit that, eighteen months earlier, had been positioned as GM’s entry into a category worth hundreds of billions of dollars in projected future revenue. And employees — the great majority of whom had nothing to do with the disclosure decisions made in the days after October 2 — lost their jobs at a rate of nearly one in four, in an incident *Forbes*’ robotics coverage summarized succinctly: when we add the cover-up to the underlying accident, it becomes reasonable to stop trusting the company’s own account of events, which is a categorically worse position than having caused an accident alone.^26^

### Boeing, 2018–2019 — a system with real authority and no visible boundary.

Boeing’s 737 MAX incorporated a new automated flight-control system, the Maneuvering Characteristics Augmentation System, designed to compensate for how the plane’s larger, repositioned engines changed its handling characteristics. MCAS could, under certain conditions, repeatedly push the aircraft’s nose down automatically, based on data from a single angle-of-attack sensor — a design that gave a piece of automated software real executive authority over the aircraft with no redundant check on the one sensor it relied on.^27^

On October 29, 2018, Lion Air Flight 610 crashed into the Java Sea after MCAS repeatedly activated based on erroneous sensor data, killing all 189 aboard.^28^ On March 10, 2019, Ethiopian Airlines Flight 302 crashed under near-identical circumstances, killing all 157 aboard.^29^ Combined, the two crashes killed 346 people and triggered a 20-month worldwide grounding of the aircraft — the longest in U.S. aviation history.^30^

This is where the ability/integrity distinction becomes stark. The technical root cause — a single point of sensor failure feeding a system with authority to override pilot input — was an ability failure: the architecture wasn’t built to the standard its authority demanded. But congressional and Department of Justice investigations subsequently found something closer to Cruise’s failure mode layered on top of it. Boeing had not described MCAS in the aircraft’s flight manuals, and most pilots flying the plane didn’t know the system existed.^31^ Internal company documents, surfaced in litigation and congressional review, showed employees discussing removing references to MCAS from pilot training materials after realizing what disclosing it would mean for training requirements and certification timelines.^32^ A December 2020 Senate committee report found that Boeing and FAA officials had, in the committee’s words, established a pre-determined outcome for MCAS’s re-certification testing, and that Boeing officials had inappropriately coached test pilots during simulator sessions.^33^ That is not a sensor problem. That is an organization concealing the boundaries of a system’s authority from the very people who were supposed to be able to check it — precisely the integrity failure Baier’s framework predicts is worse than a competence failure, because it breaks the expectation of goodwill, not just the expectation of skill.

The financial reckoning was larger than almost any corporate safety failure on record. Boeing entered a \$2.5 billion deferred prosecution agreement with the Department of Justice in January 2021, covering a criminal fine, a \$500 million victim compensation fund, and \$1.77 billion owed to airline customers for the grounding.^34^ It separately paid a \$200 million SEC fine for misleading investors about the aircraft’s safety.^35^ Total costs from the crashes and grounding — compensation, production disruption, storage, software fixes, legal settlements — have been estimated at more than \$20 billion.^36^ Boeing’s stock fell as much as 13 percent — its steepest one-day drop since the day markets reopened after September 11, 2001 — in the immediate aftermath of the second crash, erasing roughly \$25–28 billion in market value within days.^37,38^ Analysts at UBS and Credit Suisse subsequently estimated that revelations about what Boeing’s own test pilots had known could cost shareholders as much as \$53 billion in total value.^39^ Employee accountability reached the individual level: Boeing test pilot Mark Forkner was criminally charged in 2021 for allegedly deceiving the FAA about MCAS during certification — the first individual charged in the case.^40^ And the 346 passengers who died were, in the most literal sense possible, the customers who bore the ultimate cost of a system whose executive authority exceeded what its architecture, and its organization’s candor, could support.

![Bar chart: Boeing formal penalties of about 2.7 billion dollars against an estimated total cost above 20 billion, 25 to 28 billion in market value erased, and up to 53 billion in analyst-estimated value at risk.](images/image9.png){width="6.5in" height="3.4411767279090113in"}

**Figure 8.** Boeing’s formal penalties (\$2.5B DOJ agreement plus \$0.2B SEC fine, about \$2.7B) are under 14% of the estimated \$20B+ total cost; market value erased and the analyst-estimated value at risk are larger still. Sources: footnotes 34 to 39.

Set side by side, Cruise and Boeing cover the same two failure modes from two different industries, five years apart, at two very different scales of consequence — and both map cleanly onto the ability/integrity split that the next section is going to formalize. In both cases, a real technical limitation existed. In both cases, the technical limitation alone would have been a serious but survivable engineering problem. In both cases, what turned survivable into catastrophic was that the organization operating the system obscured, minimized, or actively concealed where its authority and its limitations actually sat — from regulators, from the public, and in Boeing’s case, from the very pilots whose lives depended on knowing.

![Grid showing what Cruise and Boeing each cost their organization, customers and public, employees, and shareholders.](images/image10.png){width="6.5in" height="4.225in"}

**Figure 9.** The cost of broken trust fell on every stakeholder group in both cases. Sources: footnotes 2 and 17 to 26 (Cruise); 27 to 40 (Boeing).

## The architecture of trust

If the argument so far holds, trust in an autonomous system isn’t a single quantity you either have or don’t. It’s composed of distinguishable parts, and the parts fail independently — which is exactly what both case studies show. This is where I want to bring in a framework from organizational psychology that, I think, translates unusually cleanly into system architecture.

Roger Mayer, James Davis, and David Schoorman’s 1995 paper in the *Academy of Management Review*, “An Integrative Model of Organizational Trust,” is among the most cited papers in the trust literature for good reason: it breaks trustworthiness down into three independent antecedents — ability, benevolence, and integrity.^41^ *Ability* is whether the trusted party has the skills and competence to do the specific thing being asked of it. *Integrity* is whether the trusted party adheres, consistently and verifiably, to principles the trustor finds acceptable — does it do what it says. *Benevolence* is whether the trusted party is, beyond mere contractual obligation, oriented toward the trustor’s good rather than only its own. Mayer et al. are explicit that these are independent: a party can be highly competent and still be untrustworthy if its integrity or benevolence is in question, which is exactly what Cruise and Boeing demonstrate — the ability failures in both cases were real, but recoverable engineering problems; it was the integrity failures layered on top that made both incidents catastrophic rather than merely serious.

![Matrix mapping the Cruise and Boeing failures onto the ability, integrity, and benevolence dimensions of trust.](images/image11.png){width="6.5in" height="3.5558825459317585in"}

**Figure 10.** The two failures mapped onto the three antecedents of trustworthiness in Mayer, Davis, and Schoorman (1995). The fail-safe column reflects the author’s reading of the cited reporting.

Translate the three dimensions into what an autonomous system’s architecture actually has to make visible, and you get something that looks less like a values statement and more like a specification.

**Ability, architecturally, is a measurement layer.** It’s the confidence scores, the calibration curves, the uptime and accuracy SLAs, the monitoring dashboards that make a system’s competence a checkable, ongoing fact rather than a one-time claim made at launch. This is the layer Knight’s risk/uncertainty distinction — from the first piece in this series — lives inside: ability is demonstrated precisely where a decision has been converted into a priceable, trackable statistic.

**Integrity, architecturally, is an audit layer.** It’s the immutable decision logs, the explainability outputs, the structural guarantee that what the system actually did in production matches what it was represented as doing in the spec — the same distinction I drew in the first piece between a written policy and an architecturally enforced boundary. Boeing’s failure here wasn’t that MCAS made a technical error; it’s that the gap between what the system was documented to do and what it was actually authorized to do was concealed rather than surfaced. An integrity layer, built correctly, makes that gap structurally impossible to hide — because the audit trail exists independent of whoever might prefer it not to.

**Benevolence, architecturally, is a fail-safe layer.** It’s the kill switch, the escalation path, the human-oversight gate the EU AI Act’s Article 14 requires for high-risk systems — the design commitment that the system’s authority is bounded not just by what it’s *capable* of doing, but by what someone other than its own operator can *stop* it from doing.^42^ This is the layer that was structurally absent in Cruise’s case at the moment the sensor failed to register a person underneath the vehicle, and absent in Boeing’s case in the specific sense that MCAS could act repeatedly on a single unredundant sensor with no structural requirement that a second signal, or a human, confirm before it acted again.

![Diagram: three stacked layers mapping ability to a measurement layer, integrity to an audit layer, and benevolence to a fail-safe layer.](images/image3.png){width="6.5in" height="3.8235290901137358in"}

**Figure 11.** The architecture of trust: the three antecedents of trustworthiness in Mayer, Davis, and Schoorman (1995), mapped to three system layers.

Here’s the strategic implication, and it’s the same shape of argument the first piece in this series ended on. A written safety policy that says “this system defers to a human under uncertain conditions” is not the same claim as an architecture that makes deferring the only structurally possible outcome under those conditions — and the difference between the two is not philosophical, it’s the difference between Cruise’s internal safety culture (which existed, on paper) and Cruise’s actual behavior in the 24 hours after October 2, 2023 (which didn’t reflect it). The same is true of Boeing’s manuals: the absence of MCAS from pilot documentation was, functionally, an integrity-layer failure enacted through an information architecture decision, not a rogue individual’s mistake.

So the procurement question this piece leaves you with, in the same spirit as the first: don’t ask a vendor whether their system is trustworthy — every vendor will say yes, and they may even believe it. Ask instead, for each of the three dimensions:

> *Show me the metric that makes your system’s ability checkable in production, not just at launch. Show me the audit trail that makes a gap between your documentation and your system’s actual behavior structurally visible, not something I have to take your word for. Show me the specific point in your architecture where the system’s authority is bounded by something other than its own judgment, and show me that boundary is enforced in code, not in a policy document someone downstream could quietly stop following.*

Those three questions are, respectively, the ability, integrity, and benevolence layers made concrete enough to inspect. None of them require you to trust the vendor’s intentions. All three require the vendor to show you an artifact.

![Three-column checklist: for ability, integrity, and benevolence, what to ask a vendor to show and what artifact to look for.](images/image12.png){width="6.5in" height="4.205882545931758in"}

**Figure 12.** The three procurement questions as an inspection checklist: for each layer, the artifact a vendor should be able to show.

## A caveat, and the actual thesis

I want to be careful not to overclaim here, in the same way I tried to be careful in the first piece. The Cruise and Boeing cases are not clean natural experiments — both involved genuine technical failures alongside the disclosure failures, and it’s not possible to cleanly isolate how much of the total cost in either case is attributable to the trust breach specifically versus the underlying safety failure it sat on top of. Correlation between the AAA trust data and the Cruise incident is strongly suggestive of causation, given the timing and the industry’s own public statements attributing the decline to exactly that event, but I don’t have a study that isolates the counterfactual.^43^

What I think is defensible is narrower and, I’d argue, more useful: in both cases, the *ability* failure alone — a sensor limitation, a design flaw — was the kind of engineering problem serious companies recover from routinely. What converted a recoverable failure into an existential one, in both cases, was that the *integrity* layer either didn’t exist or was actively defeated by the people responsible for it. Baier’s framework predicts exactly this asymmetry: betrayal costs more than disappointment, because betrayal breaks the expectation of goodwill that made the relationship efficient to begin with, and once that expectation breaks, every future transaction reverts to needing the expensive verification trust was supposed to make unnecessary. Arrow’s version of the same point, stated as economics rather than ethics: trust is not a commodity you can buy back easily once its absence has been priced in, because needing to buy it back is itself evidence you don’t yet have it.^11^

That’s the thesis, restated plainly. An autonomous system’s economics depend on trust the same way they depend on capital or compute — not as a value statement layered on afterward, but as a load-bearing input the entire business case assumes and rarely itemizes. Skip the architecture that makes that trust inspectable, and you haven’t avoided the cost. You’ve deferred it, unpriced and unowned, onto a balance sheet that will eventually present the bill — in a write-down, in a grounding order, in a fine, or in an entire industry’s AAA survey number cut nearly in half by one company’s decision not to disclose seven seconds of video.

### A note from the author.

This is the second piece in *Architecture as Strategy* — the idea that the design decisions inside an autonomous system are strategic decisions with dollar amounts attached, whether or not anyone priced them that way at the time. The first piece worked out where the boundary of autonomy has to sit; this one worked out what has to be built, visibly and inspectably, on both sides of it before anyone should be willing to rely on it. Future pieces will keep testing that idea against real regulatory requirements, real incidents, and the honest limits of what the evidence can actually support — the same standard as always, mistakes and revisions included. If that’s useful to you, subscribe.

## Sources

*Figures 3, 5, 10, 11 and 12 are diagrams built for this piece, and Figures 2 and 4 are conceptual diagrams of the cited theory. Figures 1, 6, 7, 8 and 9 plot or summarize figures from the footnotes cited in each caption.*

1.  Gillespie, N., Lockey, S., Ward, T., Macdade, A., & Hassed, G. (2025). *Trust, Attitudes and Use of Artificial Intelligence: A Global Study 2025.* The University of Melbourne and KPMG. Surveyed 48,000+ people across 47 countries, Nov 2024–Jan 2025. [[kpmg.com]{.underline}](https://kpmg.com/xx/en/our-insights/ai-and-technology/trust-attitudes-and-use-of-ai.html)

2.  AAA, “Fear of Self-Driving Cars on the Rise” (March 2, 2023) — 15% trust in 2022 fell to levels reflected in the 2023 survey following the year’s autonomous-vehicle incidents. [[newsroom.aaa.com]{.underline}](https://newsroom.aaa.com/2023/03/aaa-fear-of-self-driving-cars-on-the-rise/); “Most people are still afraid of self-driving vehicles, AAA reports” (Feb 2025), confirming 9% trust in 2023, rising to 13% in 2025. [[landline.media]{.underline}](https://landline.media/most-people-are-still-afraid-of-self-driving-vehicles-aaa-reports/)

3.  AAA, “Fear in Self-Driving Vehicles Persists” (Feb 25, 2025). [[newsroom.aaa.com]{.underline}](https://newsroom.aaa.com/2025/02/aaa-fear-in-self-driving-vehicles-persists/)

4.  Baier, A. (1986). “Trust and Antitrust.” *Ethics*, 96(2), 231–260.

5.  Baier, A. (1991). “Trust.” *The Tanner Lectures on Human Values*, Princeton University, p. 113, as cited in Laitinen, A. & Mäkelä, P., “Recognition, Vulnerability and Trust,” *International Journal of Philosophical Studies* (2021). [[tandfonline.com]{.underline}](https://www.tandfonline.com/doi/full/10.1080/09672559.2021.1885135)

6.  Holton, R. (1994). “Deciding to Trust, Coming to Believe.” *Australasian Journal of Philosophy*, 72(1), 63–76, as discussed in the Stanford Encyclopedia of Philosophy entry on Trust. [[plato.stanford.edu]{.underline}](https://plato.stanford.edu/archives/spr2006/entries/trust/notes.html)

7.  McKnight, D. H., Carter, M., Thatcher, J. B., & Clay, P. F. (2011). “Trust in a Specific Technology: An Investigation of Its Components and Measures.” *ACM Transactions on Management Information Systems*, 2(2), Article 12.

8.  Luhmann, N. (2017 \[1968\]). *Trust and Power.* Wiley, “Trust as a Reduction of Complexity,” Part 1, Ch. 4.

9.  Luhmann, N., *Trust and Power*, Part 1, Ch. 7, “Communications Media and System Trust”; discussed in Frontiers in Psychology, “Personal Trust and System Trust in the Sharing Economy” (2020). [[frontiersin.org]{.underline}](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2020.581299/full)

10. Arrow, K. (1972). “Gifts and Exchanges.” *Philosophy and Public Affairs*, 1(4), 343–362, as cited in CEPR, “To trust or not to trust: The answer lies somewhere in the middle.” [[cepr.org]{.underline}](https://cepr.org/voxeu/columns/trust-or-not-trust-answer-lies-somewhere-middle)

11. Arrow, K. (1974). *The Limits of Organization.* W.W. Norton, Ch. 1, “Rationality: Individual and Social,” p. 23.

12. Williamson, O. E. (1993). “Calculativeness, Trust, and Economic Organization.” *Journal of Law and Economics*, 36(1), 453–486.

13. Knack, S., & Keefer, P. (1997). “Does Social Capital Have an Economic Payoff? A Cross-Country Investigation.” *The Quarterly Journal of Economics*, 112(4), 1251–1288.

14. Fukuyama, F. (1995). *Trust: The Social Virtues and the Creation of Prosperity.* Free Press.

15. Gillespie, N. et al. (2025), *op. cit.* — 66% rely on AI output without evaluating accuracy; 56% report work mistakes attributable to AI use. [[kpmg.com]{.underline}](https://kpmg.com/xx/en/media/press-releases/2025/04/trust-of-ai-remains-a-critical-challenge.html)

16. Arrow, K. (1974), *The Limits of Organization*, Ch. 1, p. 23, describing trust as an economic “externality,” as cited in Springer Nature, “On Some Economic Aspects of a Fragile Input: Trust.” [[link.springer.com]{.underline}](https://link.springer.com/chapter/10.1007/978-1-349-07357-3_22)

17. TechCrunch, “Cruise leaders booted following initial safety probe into robotaxi incident” (Dec 13, 2023). [[techcrunch.com]{.underline}](https://techcrunch.com/2023/12/13/cruise-leaders-booted-following-initial-safety-probe/)

18. Ibid.

19. IoT Tech News, “Cruise is being investigated after robotaxi dragged pedestrian,” citing the Quinn Emanuel Urquhart & Sullivan third-party report. [[iottechnews.com]{.underline}](https://iottechnews.com/news/cruise-investigated-after-robotaxi-dragged-pedestrian/)

20. TechCrunch, “Cruise co-founder and CEO Kyle Vogt resigns” (Nov 19, 2023). [[techcrunch.com]{.underline}](https://techcrunch.com/2023/11/19/cruise-co-founder-and-ceo-kyle-vogt-resigns)

21. TechCrunch (Dec 13, 2023), *op. cit.*

22. The Robot Report, “Cruise lays off 900 employees, 24% of robotaxi workforce” (Dec 14, 2023). [[therobotreport.com]{.underline}](https://www.therobotreport.com/cruise-lays-off-900-employees-24-of-robotaxi-workforce/)

23. Popular Science, “GM is killing Cruise robotaxis” (Dec 2024). [[popsci.com]{.underline}](https://www.popsci.com/technology/cruise-dead/)

24. San Francisco Standard, “Cruise admits lying to feds about dragging woman in SF” (Nov 15, 2024) — \$500,000 federal fine and \$112,500 CPUC settlement. [[sfstandard.com]{.underline}](https://sfstandard.com/2024/11/14/cruise-fine-investigation-dragging-robotaxi/)

25. California Globe, “San Francisco Cruise Robotaxi Folds Following \$10 Billion In Losses.” [[californiaglobe.com]{.underline}](https://californiaglobe.com/fr/san-francisco-cruise-robotaxi-folds-following-10-billion-in-losses/)

26. Forbes, Brad Templeton, “Robocar 2023 In Review: The Fall Of Cruise” (Dec 28, 2023). [[forbes.com]{.underline}](https://www.forbes.com/sites/bradtempleton/2023/12/28/robocar-2023-in-review-the-fall-of-cruise/)

27. Rolling Stone, “Boeing 737 Max Problems: Deadly Crashes, Whistleblowers, Faulty Parts.” [[rollingstone.com]{.underline}](https://www.rollingstone.com/culture/culture-features/boeing-737-max-disasters-timeline-1235007089/)

28. U.S. Department of Justice, “Boeing Charged with 737 Max Fraud Conspiracy and Agrees to Pay over \$2.5 Billion” (Jan 2021). [[justice.gov]{.underline}](https://www.justice.gov/archives/opa/pr/boeing-charged-737-max-fraud-conspiracy-and-agrees-pay-over-25-billion)

29. Ibid.

30. Medium (Ish), “Boeing 737 MAX: MCAS Design Failure and Fatal Crashes (2018–2020),” citing the 20-month grounding, the longest in U.S. aviation history. [[medium.com]{.underline}](https://medium.com/@ish1442006/boeing-737-max-mcas-design-failure-and-fatal-crashes-2018-2020-af86eab7ff42)

31. NPR, “Boeing won’t face criminal charge over 737 Max crashes that killed hundreds of people” (Nov 7, 2025). [[npr.org]{.underline}](https://www.npr.org/2025/11/07/nx-s1-5601593/boeing-737-max-crashes)

32. PBS Frontline, “What Has Happened to Boeing Since the 737 Max Crashes.” [[pbs.org]{.underline}](https://www.pbs.org/wgbh/frontline/article/what-has-happened-to-boeing-since-the-737-max-crashes/)

33. Ibid., citing the December 2020 Senate committee report.

34. U.S. Department of Justice (Jan 2021), *op. cit.*

35. PBS Frontline, *op. cit.*

36. CNN Business, “Passengers in fatal Boeing 737 MAX crashes are ‘crime victims,’ US judge says” (Oct 2022) — total costs exceeding \$20 billion. [[cnn.com]{.underline}](https://www.cnn.com/2022/10/22/business/boeing-737-max-crime-victims/index.html)

37. Time, “Boeing Stock Drops Most Since 9/11 After Second 737 Crash” (March 2019). [[time.com]{.underline}](https://time.com/5549031/boeing-737-stocks-down/)

38. CBS News, “Boeing’s value has sunk \$28 billion since Ethiopian Air crash” (March 2019). [[cbsnews.com]{.underline}](https://www.cbsnews.com/news/boeing-stock-price-value-has-sunk-28-billion-since-ethiopian-air-crash/)

39. CBS News, “Boeing 737 Max crash revelations could cost shareholders \$53 billion” (Oct 2019), citing UBS and Credit Suisse analyst estimates. [[cbsnews.com]{.underline}](https://www.cbsnews.com/news/boeing-stock-price-737-max-crash-revelations-may-cost-the-companys-shareholders-53-billion/)

40. Rolling Stone, *op. cit.* — Mark Forkner criminally charged, October 2021.

41. Mayer, R. C., Davis, J. H., & Schoorman, F. D. (1995). “An Integrative Model of Organizational Trust.” *Academy of Management Review*, 20(3), 709–734.

42. Regulation (EU) 2024/1689 (the “EU AI Act”), Article 14, “Human Oversight.” [[artificialintelligenceact.eu]{.underline}](https://artificialintelligenceact.eu/article/14/)

43. AAA (2023, 2025), *op. cit.*; industry and press commentary attributing the 2023 trust decline to the Cruise incident specifically, e.g. IoT World Today, “AAA Survey Finds Drivers Don’t Trust Self-Driving Vehicles” (March 2024): the year’s findings were unlikely to surprise, given a slew of negative headlines on self-driving transport, particularly those surrounding Cruise. [[iotworldtoday.com]{.underline}](https://www.iotworldtoday.com/transportation-logistics/aaa-survey-finds-drivers-don-t-trust-self-driving-vehicles)
