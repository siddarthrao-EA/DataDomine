> ![The Autonomous Enterprise](images/image5.jpg){width="0.4166666666666667in" height="0.4166666666666667in"}

# ![The Autonomous Enterprise](images/image1.png){width="6.5in" height="0.4861111111111111in"}

# **An Autonomous Enterprise**

### Understanding autonomy, its boundaries, and its impact on AI systems.

[[Siddharth Rao]{.underline}](https://substack.com/@raosiddharth)

Jul 30, 2026

In 2025, researchers at MIT’s Project NANDA examined more than 300 enterprise generative AI initiatives, interviewed 52 executives, and surveyed 153 senior leaders across industries. Their finding:

*“roughly 95 percent of enterprise generative AI pilots failed to produce measurable business value”.^1^*

That is not a fringe result.

Boston Consulting Group’s 2025 research puts the number of companies reporting “hardly any material value” from their AI investments at around 60 percent, with 74 percent showing no tangible value at all.^2^

RAND Corporation’s 2025 analysis found that roughly 80 percent of enterprise AI projects fail to deliver the business value promised for them.^3^

Gartner, surveying infrastructure and operations leaders in April 2026, found that only 28 percent of AI use cases fully succeed and meet their return-on-investment expectations.^4^

![](images/image7.jpg){width="6.5in" height="3.0833333333333335in"}

*Figure 1 — four independent studies, 2025–2026. Different samples and different definitions of “success”, so the figures are approximate and not directly comparable.*

These numbers do not agree with each other because they come from different definitions of “success,” different samples, different years. That disagreement is itself informative: it means the failure isn’t a single measurable bug, it’s structural. A specific structural cause sits underneath a meaningful share of it and it has almost nothing to do with model quality, and everything to do with a **word** nobody has bothered to define precisely before spending money on it.

The word is ***autonomous***. Three syllables carrying a great deal of unexamined weight.

I’m not claiming that a better philosophy fixes AI ROI. It’s a narrower, checkable claim: that “autonomous” is currently doing marketing work it hasn’t earned architecturally, that the gap between the label and the reality is priceable, and that three specific and citable sources give you a precise enough definition to close that gap before you sign a check.

### **The word doing the heavy lifting**

Every enterprise AI vendor’s pitch deck uses it. “Autonomous agents.” “Autonomous workflows.” “The Autonomous Enterprise.” It shows up in board decks, in RFPs, in the line item a CFO signs off on. And in the vast majority of cases, if you ask what the system can decide *without a human*, the honest answer collapses the claim: it can flag, score, recommend, draft, and rank. A human still approves, still overrides, still signs.

That’s not a failure of engineering, in fact, it might even be good engineering, deliberately built that way. But it means the word “autonomous” is being used to describe something closer to well-instrumented automation, and the gap between the label and the reality is not cosmetic. It’s the gap a budget holder is paying to close, without knowing they’re paying for it.

This gap significantly matters economically rather than just semantically. If you’re the person who approves an AI budget, you are implicitly pricing two different things every time you sign off on an “autonomous” system:

1.  how many labor-hours does this replace,

2.  how much residual risk does this leave with a human.

Get the definition of autonomy wrong, and you get both numbers wrong. You will either overpay for automation dressed up as autonomy (paying for a promise the architecture never intended to keep), or you’ll underprice the liability sitting behind a system that’s making judgment calls nobody actually signed off on catching. Both are architecture failures with dollar amounts attached. Neither shows up on the pitch deck.

In my opening article in this series called the Autonomous Enterprise, **I’m ideating a definition of autonomy that’s precise enough to price.** To this end, my reference takes me to three thinkers who never spoke to each other, and wrote 63 and 73 years apart, and yet, independently arrive at the same boundary.

Let’s walk through why that convergence is my actual finding here.

![](images/image4.png){width="6.5in" height="3.8055555555555554in"}

*Figure 2 — what autonomy requires, per Kant’s two conditions. Most systems marketed as “autonomous” clear the first and stop at the second.*

### **Kant: what autonomy actually requires**

Immanuel Kant’s *Groundwork of the Metaphysics of Morals* (1785) is where the modern philosophical concept of autonomy gets its rigorous definition, and it’s a stricter bar than most product marketing implies.

For Kant, autonomy is not simply “acting without being told what to do.” It has two components, and both have to be present.

1.  **Self-legislation through reason**.\
    > The agent has to generate its own governing principle by reasoning about the situation, not simply execute a rule someone else wrote for it in advance.

2.  **The agent has to actually act on that self-generated principle.\
    > **Judgment alone isn’t autonomy in Kant’s sense. Judgment plus committed action is. This is the part that gets dropped in casual usage.

Map that onto a modern AI system and something useful happens.\
A model that ingests a contract, reasons over ambiguous clauses, and produces a risk score with a confidence interval is doing real reasoning under uncertainty. This is not “automation” in the simple if-this-then-that sense, but it clears the first bar.\
\
However, if a human still has to click approve before that risk score becomes an action, before a contract gets flagged, a payment gets held, or a case gets escalated, then this system has stopped one step short of Kant’s second requirement.\
It has epistemic agency, it can form a judgment but does not have executive agency, it cannot commit to acting on that judgment.

I found this distinction to be more precise and useful than “is this AI or is it a human doing the work”. This is the reason I push back on anyone who labels a well-built recommendation engine “**autonomous**” without qualification.

I’m not criticizing the system, I’m objecting to the label, and the label is what carries the price.

### **Mill: where autonomy has to be bounded**

If Kant tells you what autonomy is, John Stuart Mill tells you where it has to stop. Mill’s account of the limits of intervention, in the *Principles of Political Economy* (1848), Book V, Chapter XI

*“Of the Grounds and Limits of the Laisser-Faire or Non-Interference Principle.”^5^*

This is Mill working through, at length and with real nuance, exactly the question any AI governance framework has to answer: “***when is it legitimate for an actor to intervene in an enterprise’s autonomous decision-making?***”.\
The actor in Mill’s case was the government; in ours, a regulator, or an internal risk function applies just as well.

Mill’s answer isn’t “never” and it isn’t “whenever convenient”, but a genuinely worked-through boundary condition, built around cases where the person or party affected by a decision cannot adequately judge or protect their own interest in the transaction.

Mill recommends that a competent adult, freely choosing, is the best judge of their own interest but there are situations where this presumption breaks down, and in those extra-ordinary situations, intervention becomes the reasonable default rather than the exception.

That’s the ethical and political layer underneath a human-oversight requirement. It explains *why* a checkpoint belongs in the architecture at all, independent of what any specific regulation says. And it happens to map with real precision onto a regulation that exists right now, the EU AI Act, but more on that later.

![](images/image3.png){width="6.5in" height="4.180555555555555in"}

*Figure 3 — the risk/uncertainty boundary as a system context diagram. Where this line sits is the architecture decision this piece is about.*

Mill gives you the “*why here*” but not the “*why this specific boundary is economically correct”*. For that, you need the third writer, and this is who changed how I think about the whole question.

#### **Knight: why the boundary is economically rational**

Frank Knight’s *Risk, Uncertainty, and Profit* (1921) is a founding text of modern economic theory of the firm, and Part III of the book draws a distinction that turns out to matter enormously for how ~~[you should]{.underline}~~ I would architect an “autonomous” system.^6^

Knight separates two things that we casually conflate under the single word “risk”:

1.  **Risk**, in Knight’s precise sense, is a situation with a knowable, or at least estimable, probability distribution over outcomes. Because it’s measurable, it’s insurable.\
    > Because it’s insurable, it’s priceable. And because it’s priceable, it’s automatable. You can hand a risk decision to a statistical model, a confidence threshold, an actuarial table, and the decision gets ***cheaper and more consistent***, not riskier, by doing so.

2.  **Uncertainty** is what economists now call Knightian uncertainty and it describes situations with no reliable probability distribution.\
    > Genuinely novel circumstances where the very act of trying to assign a clean probability misrepresents how little is actually known.\
    > Knight’s central claim is that profit itself exists *because* someone has to bear this second thing called uncertainty.\
    > If uncertainty could be priced like ordinary risk, competition would price the profit away but the fact that profit persists is evidence that some uncertainty resists being reduced to a number.

![](images/image6.jpg){width="6.5in" height="3.5555555555555554in"}

*Figure 4 —* AI system’s confidence score or SHAP-style explainability output.

A well-built AI system’s confidence score or SHAP-style explainability output actually is a system converting a decision into calculable risk, a number, a distribution, a threshold that a model can be confident about.\
And a well-designed human-oversight gate fires precisely at the point where a decision stops being reducible to that kind of score and becomes something no model can responsibly price. A judgment call with no clean precedent, where the downside is large, hard to reverse, and falls on someone who didn’t choose to bear it.

That is not a coincidence of good design. It’s Knight’s distinction, expressed in software.

*“The gate isn’t the system being cautious. It’s the system correctly identifying where risk ends and uncertainty begins.”*

The same line Knight used, a century ago, to explain why profit and legal liability exist as concepts at all.\
A firm that automates the risk side and keeps a human accountable for the uncertainty side isn’t hedging, it’s pricing correctly.

### **The price of getting it wrong**

Several countries are in the process of legislating AI governance frameworks into law but the EU AI Act has been around the longest, though it is yet to be fully enforced.

Article 14 of the EU AI Act requires that high-risk AI systems be designed so that a person can effectively oversee them, understand the system’s capabilities and limitations, be able to intervene, be able to override a decision before it causes harm.^7^

The Act also backs that requirement with real financial exposure. Under Article 99, breaches of high-risk provider and deployer obligations, including the human-oversight requirements Article 14 sets out, carry **fines of up to €15 million or 3 percent of the violating company’s total worldwide annual turnover**, whichever figure is higher.^8^

Separately, violations of the Act’s outright-prohibited practices under Article 5 carry a substantially higher ceiling: **up to €35 million or 7 percent of global turnover**.^9^

For context on scale, a company with roughly €500 million in annual global turnover, the 3 percent Article 14-adjacent tier alone could reach \~€15 million, the fixed cap becomes the binding number below that revenue threshold, and the percentage becomes binding above it.

Of course, these are statutory *maximums*, not typical fines. Actual penalties are set by national authorities within these ceilings, and enforcement history under the Act is still thin, because the relevant high-risk provisions (Annex III) have now been deferred to a December 2027 application date under the EU’s Digital Omnibus process, as of this writing.^10^

### **The Convergence**

I have found no evidence (I looked specifically for it) that the drafters of the EU AI Act read Frank Knight, or that Article 14’s human-oversight requirement was consciously built on his risk/uncertainty distinction. Every primary and secondary source I reviewed on Article 14’s drafting discusses it in terms of risk to health, safety, and fundamental rights, and human agency, none mention Knight, uncertainty economics, or anything resembling his specific vocabulary.^11^

What I found interesting is that three people, working in three different disciplines, separated by 73 and then another 103 years, independently arrived at the same boundary. Mill, working in political economy in 1848, identifies the ethical case for intervention where an actor cannot be trusted to judge or protect their own interest. Knight, working in economic theory in 1921, identifies the *economic* case for the same boundary, the point where a decision stops being priceable. The EU AI Act, in 2024, without citing either of them, requires human oversight at functionally the same point, where a high-risk decision could cause harm that persists despite every other safeguard the Act requires.^11^

Nobody wrote Knight into the Act. And yet look at where Article 14 draws its line. That’s either an enormous coincidence, or it’s evidence that this boundary is a structural feature of decision-making under genuine uncertainty, one that keeps reappearing, independently discovered, whenever someone thinks carefully enough about where judgment has to remain human.

![](images/image2.png){width="6.5in" height="3.25in"}

*Figure 5 — three disciplines, 176 years apart, no shared citation between them, arriving at the same line.*

### **Your most obvious and objective objections**

The objection:

*“This is just risk management with a philosophy argument attached. Enterprises have been distinguishing insurable risk from uninsurable exposure since long before Knight wrote it down, and calling it Kantian doesn’t change the compliance checklist.”*

That’s a fair challenge, and it deserves a real answer.

I’m not attempting to devise a new risk-management framework and I’m not claiming to have discovered a new practice.\
Actuaries, underwriters, and enterprise risk officers have operationalized something like the risk/uncertainty distinction for as long as insurance markets have existed, usually without citing Knight by name and often without needing to.

If your organization already has a mature risk function that correctly separates automatable exposure from judgment-requiring exposure, you’re already doing the right thing, maybe with a different vocabulary.

But, your objection misses something real, specifically in the AI procurement and its resulting deployment context: the vocabulary gap is not cosmetic when you’re buying a *system*, not a *policy*.

A human underwriter who correctly distinguishes risk from uncertainty carries that judgment in their head, applies it case by case, and can explain a specific decision if asked.\
An AI system however, either has that distinction built into its architecture as a structural boundary that a bad actor or a rushed deploy can’t quietly erode, or it doesn’t. No amount of a vendor’s sales team *understanding* Knight’s distinction personally, will help you if the software they’re selling doesn’t encode it anywhere.

This is precisely the difference a well-built “mandatory parameter” pattern makes over a policy document: a written risk policy that says “*escalate uncertain cases to a human*” can be silently bypassed by the next engineer who ships a retry loop, or a batch job that doesn’t know the policy exists.

A boundary enforced in the execution path, a **write** that is structurally unreachable without a recorded human approval, not a checkbox a future developer could accidentally remove, cannot be bypassed by an oversight, it has to be deliberately re-architected, which leaves a paper trail of its own.

That’s not a philosophical distinction, it is economic and it’s a critical architectural decision in your AI strategy.\
\
It’s also the difference between a rule and a fact about what the system can materially do, and it’s the reason “*we have a policy for that*” is not the same claim as “*our architecture enforces that*,” even when the policy and the architecture are supposed to say the same thing.

Kant, Mill, and Knight don’t hand you a technique that risk management didn’t already have. What they hand you is a precise enough vocabulary to ask a vendor, in a procurement conversation, a question most RFPs never ask explicitly. Not “do you have human oversight” (every vendor says yes), but

**“Show me the specific point in your architecture, where a decision stops being priceable, and show me that a human, not a policy document, is structurally required to act past that point.”**

That’s a harder question to dodge, and it’s the actual deliverable of this whole derivation.

#### **A framework for the person signing the check**

When you consider the Kant-Mill-Knight stack seriously, it converts into something usable at the point where you’re actually evaluating a vendor’s “autonomous” claim, or your own team’s proposed architecture. Three questions, in order:

1.  Does the system reason under genuine uncertainty, or execute a fixed rule?\
    > If a vendor’s “AI decision” is really a rules engine with a machine-learning label on it, you’re not buying autonomy at any price, you’re buying automation, and it should be priced and evaluated as automation, which is usually far cheaper than what “AI-powered” pricing implies.

2.  If it reasons, does it also act? Or does a human commit the action?\
    > This is the Kantian test. A system that produces a judgment but requires human sign-off before that judgment becomes an action has real epistemic value, but it has not delivered the labor-cost reduction an “autonomous” line item usually implies, because the human’s time is still fully consumed at the point of commitment. Budget accordingly, the savings are in judgment-formation speed, not headcount.

3.  Is the human-oversight boundary drawn at the risk/uncertainty line, or somewhere else?\
    > This is the Knight test, and it’s the one that actually protects you financially in both directions. A boundary drawn too conservatively is gating decisions that are genuinely just priceable risk, meaning you’re paying for human-review hours you didn’t need to buy, quietly inflating your cost per decision without buying down any real liability.\
    > A boundary drawn too loosely, letting genuinely uncertain, hard-to-reverse decisions execute without a human backstop, doesn’t eliminate that uncertainty. It just makes it unpriced and unowned, sitting on the balance sheet as unrecognized liability until the day it isn’t.

Either mistake costs real money. Neither shows up as a line item until it’s too late to be cost-effective. That third question is the one worth spending the most procurement time on, because it’s the one vendors are least likely to have a crisp answer to.

In practice, it’s worth writing into the RFP itself, in language specific enough that a vague answer becomes conspicuous.\
For each decision category this system makes, state whether the decision is being treated as statistically priceable risk or as uncertainty requiring human judgment, and identify the specific point in the codebase or execution graph, **not the policy document,** where that distinction is enforced.\
Most vendors, asked that plainly, will either give you a real answer, or reveal that the distinction was never made deliberately in the first place. Both outcomes are useful information, and neither one costs you anything to ask for.

### **A caveat**

I want to come back to the failure-rate data from the opening, because I think the framework above is a plausible structural explanation for a real chunk of it. Plausible, not proven.

![](images/image8.jpg){width="6.5in" height="3.7222222222222223in"}

*Figure 6 — figures are approximate and methodologies differ; treat this as a directional pattern across independent sources, not one precise number, and check each cited report’s own methodology section before quoting any of these figures further downstream.\
\
*These studies do not measure “*the cost of misdrawing the autonomy boundary.*” They measure overall AI project failure, and the most commonly cited root causes in the underlying research range from poor data quality, weak organizational change management, unclear ownership, to infrastructure gaps, all showing up as leading factors, often ranked above governance-architecture questions specifically.^12,13^

That boundary-drawing ***does not*** fully explain \~95 percent of pilot failure, or even a majority of it, because I don’t have a study that isolates that variable.\
What I think is defensible, based on the pattern across the case studies I’ve worked through professionally, is narrower: among the AI initiatives that *do* reach production and *do* have working models, a meaningful share of the ones that stall, get rolled back, or generate unplanned liability afterward,

*fail specifically because the human-oversight boundary was placed by convention or compliance theater rather than by a real risk/uncertainty analysis,*

either burning review-hours on decisions that were safe to automate, or quietly shipping uncertainty-bearing decisions without an accountable human behind them. That’s a claim about *quality of failure within the subset that reaches production*, not about the overall failure rate.

I haven’t found the study that proves or contradicts the correlation I’m suggesting. What exists is the pattern across real engagements, the architectural logic laid out above, and the fact that the regulatory penalty structure treats this exact boundary as consequential enough to attach nine-figure exposure to. That’s suggestive, not dispositive.

### **This has happened before. Two real failures.**

#### **Zillow Offers, 2021 — uncertainty priced as risk.**

Zillow’s “Zestimate” algorithm, built on a large historical dataset of comparable sales, had functioned for years as a reasonably reliable valuation tool and a genuinely risk-type problem, with a real historical base rate to draw on.

In 2018 Zillow extended that same model into a much harder decision, using it to generate automatic cash offers to buy homes at scale, forecasting resale value three to six months forward, through extraordinary volatility of the housing market.

That forward-looking forecast, under those conditions, was Knightian uncertainty, not risk. There was no reliable historical base rate for what the market was doing in real time. Zillow kept the purchasing decision on full automation regardless.

By November 2021, the company disclosed a \~\$304 million inventory write-down for Q3 alone, with Bloomberg reporting total expected write-downs of up to \~\$569 million as the unit wound down, alongside a \~25% reduction in company-wide headcount.^14^ CEO Rich Barton’s own public explanation named the failure mode precisely, without using Knight’s vocabulary for it:

*“the unpredictability in forecasting home prices far exceeds what we anticipated.”^15^*

That is a plain description of a system that kept treating uncertainty as if it were risk, at scale, until the gap became a nine-figure write-down.

#### **Knight Capital, 2012 — a signal with no structural gate.**

(Knight Capital and Frank Knight the economist are unrelated)

On August 1, 2012, a software deployment error at Knight Capital Group caused its automated trading system to flood the market with unintended orders for roughly 45 minutes before the position could be fully stopped.\
By the time it was unwound, Knight recorded a pre-tax trading loss of approximately \$440 million, more than its prior quarter’s total revenue, forcing it to secure roughly \$400 million in emergency financing within days to avoid collapse, and leading to its acquisition within months.^16^

In October 2013, the SEC fined Knight Capital \$12 million for violating market-access control requirements and the SEC’s own findings noted that Knight’s systems had generated automated alerts flagging problems *before the market even opened that morning*, but those warnings were never escalated to a point where a human could halt the deployment before it went live.^17^

This is precisely the Kantian failure mode from earlier in this piece: the epistemic signal existed. The executive checkpoint — a structural point where that signal was *required* to stop real capital from moving — did not.

Put side by side, the two cases cover both halves of the framework I’m arguing for:

*Zillow shows what happens when a genuinely uncertain decision gets automated as if it were calculable risk; Knight Capital shows what happens when a real warning signal has no structurally enforced human gate standing between it and an irreversible action.*

Neither company lacked sophistication or good engineers. Both lacked the specific architectural discipline and both paid for the gap in a currency more concrete than reputation.

### **For those signing the check**

Skipping the architecture decision about where autonomy ends doesn’t eliminate the cost of that decision. It just makes the cost unpriced, and unowned, but only until the day someone finds out, the hard way, whose problem it actually was.\
That’s true whether the “someone” is a regulator applying an Article 99 fine, an auditor asking for a decision trail that was never built to answer their specific question, or a board asking why a six-figure AI program produced a working demo and no measurable return.

#### **A note from the author.**

This newsletter exists to work through Architecture as Strategy for those seeking to be Autonomous Enterprises, one real architecture decision at a time. Specific, nameable design choice that determines whether a given system is actually earning the word “autonomous,” or “intelligent” and whether that word is correctly priced into what you’re paying for it.

Future pieces will walk through real regulatory requirements, real design patterns, and where useful, the honest limits of what the underlying research can and can’t tell us. If that’s useful to you as the person who has to make this call, subscribe, and the next one will do the same work again, on a different decision.

**Sources**

*Figures are illustrative diagrams built for this piece, not reproductions of any third-party source.*

**Footnotes**

1.  [[MIT Project NANDA,]{.underline} *[The GenAI Divide: State of AI in Business 2025]{.underline}* [(2025) — based on 52 executive interviews, 153 senior-leader surveys, and analysis of 300+ public AI initiatives.]{.underline}](https://www.gartner.com/peer-community/post/mits-nanda-report-state-ai-business-report-2025-finds-95-enterprise-ai-initiatives-have-delivered-zero-roi-buy-strategies)

2.  [[Boston Consulting Group,]{.underline} *[Build for the Future]{.underline}* [/]{.underline} *[The Widening AI Value Gap]{.underline}* [(2025), survey of 1,250 senior executives.]{.underline}](https://media-publications.bcg.com/The-Widening-AI-Value-Gap-October-2025.pdf)

3.  [[RAND Corporation, enterprise AI project outcomes analysis (2025)]{.underline}](https://www.rand.org/pubs/research_reports/RRA2680-1.html).

4.  [[Gartner, survey of 782 infrastructure and operations leaders (April 2026).]{.underline}](https://www.gartner.com/en/newsroom/press-releases/2026-04-07-gartner-says-artificial-intelligence-projects-in-infrastructure-and-operations-stall-ahead-of-meaningful-roi-returns)

5.  [[John Stuart Mill,]{.underline} *[Principles of Political Economy]{.underline}* [(1848), Book V, Chapter XI, “Of the Grounds and Limits of the Laisser-Faire or Non-Interference Principle.” Full text: Online Library of Liberty / Econlib (public domain).]{.underline}](https://oll.libertyfund.org/titles/mill-principles-of-political-economy-ashley-ed)

6.  [[Frank H. Knight,]{.underline} *[Risk, Uncertainty, and Profit]{.underline}* [(Boston: Houghton Mifflin, 1921), Part III. Full text: Online Library of Liberty / Econlib (public domain).]{.underline}](https://oll.libertyfund.org/titles/knight-risk-uncertainty-and-profit)

7.  [[Regulation (EU) 2024/1689 (the “EU AI Act”), Article 14, “Human Oversight.”]{.underline}](https://artificialintelligenceact.eu/article/14/)

8.  [[Regulation (EU) 2024/1689, Article 99(4) — administrative fines of up to €15,000,000 or 3% of total worldwide annual turnover for the preceding financial year, whichever is higher, for breaches including high-risk provider/deployer obligations.]{.underline}](https://artificialintelligenceact.eu/article/99/)

9.  [[Regulation (EU) 2024/1689, Article 99(3) — administrative fines of up to €35,000,000 or 7% of total worldwide annual turnover, whichever is higher, for violations of the Article 5 prohibited-practices list.]{.underline}](https://artificialintelligenceact.eu/article/99/)

10. [[The application date for Annex III high-risk obligations was deferred from 2 August 2026 to 2 December 2027 by the Digital Omnibus on AI, Regulation (EU) 2026/1744, published in the Official Journal on 24 July 2026 and in force from 27 July 2026.]{.underline}](https://digital-strategy.ec.europa.eu/en/news/ai-omnibus-enters-force)

11. [[Regulation (EU) 2024/1689, Article 14(2).]{.underline}](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng)

12. [[Gartner, predictions on generative and agentic AI project abandonment (2024–2026 forecasts).]{.underline}](https://www.gartner.com/en/articles/genai-project-failure)

13. [[BCG’s “10-20-70” framework attributing AI success primarily to people/process/culture rather than algorithms.]{.underline}](https://www.bcg.com/featured-insights/the-leaders-guide-to-transforming-with-ai)

14. [[Zillow Group Inc., Q3 2021 earnings disclosure (November 2, 2021); Bloomberg, “Zillow Shuts Down Home-Flipping Business After Racking Up Losses” (November 2, 2021) — reporting write-downs of up to \~\$569 million and a \~25% workforce reduction.]{.underline}](https://www.bloomberg.com/news/articles/2021-11-02/zillow-shuts-down-home-flipping-business-after-racking-up-losses)

15. [[Rich Barton (Zillow Group CEO), public statement accompanying the Q3 2021 earnings disclosure, as reported by Bloomberg and CNN Business (November 2021).]{.underline}](https://investors.zillowgroup.com/news-and-events/news/news-details/2021/Zillow-Group-Reports-Third-Quarter-2021-Financial-Results--Shares-Plan-to-Wind-Down-Zillow-Offers-Operations/default.aspx)

16. [[Knight Capital Group, public trading loss disclosure (August 2, 2012); contemporaneous reporting including The New York Times DealBook and CBS News on the \~\$440 million loss and \~\$400 million emergency financing.]{.underline}](https://archive.nytimes.com/dealbook.nytimes.com/2012/08/02/knight-capital-says-trading-mishap-cost-it-440-million/)

17. [[U.S. Securities and Exchange Commission, administrative proceeding against Knight Capital Americas LLC (October 16, 2013) — \$12 million fine for violations of Rule 15c3-5 (market access controls).]{.underline}](https://www.sec.gov/newsroom/press-releases/2013-222)
