# Blind quality rating

Rate every answer from 1 (useless) to 5 (excellent): would you trust and use it as a research brief?
Type the number after `Rating A:` and `Rating B:`. A and B are shuffled for each question.
Do not open key.json. Do the manual timing (manual_timing.md) BEFORE reading q03, q08 and q12 here.
Citation numbers, links and source lists are removed; citations are measured separately.

# Question q01

**How are mid-size banks using AI agents in fraud operations, and what are the main risks and limitations?**

## Answer A

### Research Report: AI Agents in Bank Fraud Operations

#### Summary

Banks are adopting AI agents in fraud operations mainly to investigate alerts, not to make final decisions. The agents gather transaction histories, device signals, and cross-system activity, then prepare case narratives for human analysts. The motivation is that banks already have plenty of alerts, but reviews are slow and lack context. The same sources also warn that AI agents create new fraud vectors and that current controls and governance may not handle them. The search results are mostly vendor and industry blog posts. They say little about mid-size banks specifically, and they include no independent deployment data or outcome metrics.

#### Key Findings

**Current use cases**
- AI agents sit between alert generation and final decision-making. They investigate alerts, connect risk signals, and prepare cases for escalation (Dextra Labs).
- Agents are meant to assist, not replace, fraud analysts. They do not override compliance workflows or make final decisions without human oversight (Dextra Labs).
- The core problem they target is the gap between detecting fraud and stopping it. Flagged transactions are often reviewed too late, and decisions are made without the full picture (Azilen via Medium).

**Operational problem being addressed**
- Alert volume is the main burden. Fraud teams spend hours on manual evidence gathering and documentation before each decision (Dextra Labs).
- Dextra Labs cites McKinsey for the claim that more than 90% of transaction monitoring alerts in most banks are false positives. This is a secondary citation, and I could not verify it against the original McKinsey source.

**Risks from adversarial AI agents**
- Agentic fraud can generate hyper-realistic deepfakes, run contextualized phishing, adapt to failed attempts, and impersonate customers in ways that bypass static rules (ACI Worldwide).
- Agentic fraud exposes weaknesses in existing machine learning operating models, not just in rules. Many fraud teams already run advanced models but struggle to operationalize them (ACI Worldwide).

**Risks from AI agents as actors**
- A verified AI agent can still commit fraudulent actions. Banks need to know who authorized the agent, what it is permitted to do, and whether its actions are legitimate (Incognia).
- Agent detection is incomplete. Some agents actively avoid detection, so transaction-level controls must work even when the bank cannot identify an AI agent (Incognia).

**Limitations and gaps in the evidence**
- Sources are predominantly vendor marketing content. Claims about ROI and effectiveness are unverified.
- No sources address mid-size banks specifically. Findings may not transfer to institutions with smaller budgets, legacy systems, or thinner fraud teams.
- No sources report measured outcomes such as false-positive reduction, loss prevention, or analyst productivity from live deployments.
- Regulatory, model-risk, and explainability requirements are not covered in these results.

Rating A: 3

## Answer B

### AI Agents in Bank Fraud Operations: Mid-Size Bank Uses, Risks and Limits

#### Summary

The evidence describes AI agents mainly as investigation and triage tools that keep humans in charge of final decisions. Most performance figures come from vendors, a single analyst estimate, or unattributed web claims. Adoption figures conflict, with one survey reporting widespread use and a regulator reporting mostly pilots. Regulatory treatment of agentic AI is unsettled in the US. Little of the evidence is specific to mid-size banks.

#### How agents are being used

**Alert triage and case preparation.** Agents triage alert volume automatically, discarding low-risk noise and escalating genuine threats. They also compile documented case narratives, so analysts can focus on judgment calls.

**Faster investigations.** One source says investigations that once took an analyst two hours of data gathering now finish in under five minutes, with a full audit trail of the agent's reasoning. A vendor-linked description of the FIS Financial Crimes AI Agent, built on Anthropic's Claude, says it compresses hours of AML investigative work into minutes. Its first deployments were at BMO and Amalgamated Bank. These are promotional-style claims, not independent measurements.

**Integration into bank systems.** At one regional bank, Intellectyx integrated real-time fraud agents with core banking, treasury and SWIFT systems, enabling cash visibility and fraud monitoring simultaneously. In another example, Abrigo's AI helped Texas National Bank prevent $377,000 in check fraud within two months. Both are vendor-reported single cases.

**Human-in-the-loop design.** One source says virtually every serious US bank deployment keeps a human in the loop. Agents investigate, connect signals and prepare recommendations. They do not independently make final account-freezing or law-enforcement-referral decisions.

#### Adoption: conflicting signals

One source puts full AI integration at roughly 75–80% for Tier 1 banks, 50–60% for mid-tier banks and about 30–40% for regional banks. That figure covers AI integration generally, not agentic fraud agents specifically, and the snippet gives no methodology.

A Capgemini survey of 1,100 financial institution executives reported that 84 percent of financial institutions are using agentic AI for fraud detection. By contrast, another source said agentic AI "remains largely at the pilot or planning stage". That source also said banks are taking a "measured approach" to generative and agentic AI, limited to specific use cases with guardrails and human-in-the-loop accountability. The two sets of findings differ in geography, respondents and definitions, so they should not be treated as directly comparable. The snippets do not explain the gap.

#### Reported performance

Gartner estimates that banks deploying agentic AI for fraud detection reduce false positive rates by 60% while catching 35% more genuine fraud than rule-based systems. This is an estimate, not a measured result from a named deployment. Mastercard's deployment data shows AI scoring cut unnecessary declines by approximately 30% for issuing bank partners using Decision Intelligence, while increasing true fraud catch rates. That is vendor data about a scoring product, not necessarily about agents.

#### Main risks and limitations

**Explainability and drift.** Euro area banks cite autonomy, model drift and limited explainability among their key concerns. The OCC said lack of explainability makes governance essential before use expands to material financial decisions. An AI governance analysis lists insufficient explainability as a failure cause, where an investigator receives an alert but cannot understand the principal factors behind it.

**Automation bias.** The same analysis warns that weak human oversight can let automation bias develop, with investigators accepting AI recommendations without sufficient challenge. This sits in tension with human-in-the-loop designs, which only help if the human review is real.

**Regulatory gap.** The Federal Reserve, OCC and FDIC issued SR 26-2 on April 17, 2026. It replaces SR 11-7 and SR 21-8 and calls generative and agentic AI models "novel and rapidly evolving," placing them outside its scope. OCC Bulletin 2026-13 likewise excludes them. One commentary says this does not mean they are ungoverned. It argues banks need an AI governance framework outside traditional model risk management, covering use-case intake, inventory, data controls, privacy, cybersecurity, third-party risk management, human oversight, monitoring and incident escalation. Other commentators argue the supervision gap is largest in the reasoning layer. In the SR 11-7 sense, they say, an agent is software making operational decisions without deterministic control flow, not a "model".

**Operating-model weaknesses.** ACI Worldwide says agentic fraud does not just outpace rules but also exposes weaknesses in existing machine learning operating models. This is a vendor observation.

**Project failure risk.** Gartner expects over 40% of agentic AI projects to be canceled by the end of 2027. Inadequate risk controls are one of the three reasons it gives.

**Attacker-side pressure.** Incode, a vendor, says generative AI-driven fraud accounts for more than 60% of the fraud attempts it detects, up from roughly 8% before 2022. This suggests banks face rising pressure from the threat side.

#### What we don't know

- **Mid-size specifics.** The evidence offers no data on how mid-size banks specifically deploy fraud agents. The only tier figure is for AI integration in general.
- **Adoption reality.** Nothing here reconciles the 84% survey figure with the ECB's pilot-stage finding.
- **Independent validation.** The speed, false-positive and catch-rate claims come from Gartner estimates, vendors or unattributed sources. None is an independent audit.
- **Cost and failure data.** The evidence gives no deployment costs, error rates or incident data from live agent systems.
- **Supervisory expectations.** It is unclear how US examiners will treat agentic fraud systems now that they fall outside SR 26-2.
- **Oversight quality.** The evidence does not show how often human review of agent recommendations is substantive rather than rubber-stamping.

Rating B: 4

# Question q02

**How accurate and fair are AI credit-scoring models compared with traditional scoring?**

## Answer A

### AI Credit Scoring vs. Traditional Scoring: Accuracy and Fairness

**Summary:** The evidence reviewed suggests that machine learning models, especially boosting algorithms, rank borrowers better than logistic regression, but the gap is modest against strong baseline scorecards. More accurate models can show more bias, though fairness interventions can reduce it at a small cost in accuracy. Opacity and regulatory requirements add further constraints. The evidence is thin and comes from a handful of sources, so it supports cautious conclusions only.

#### Accuracy

Across reported studies, boosting algorithms have better AUC-ROC and Gini coefficients than logistic regression. This indicates better ranking of defaulting and non-defaulting borrowers. The literature consistently describes the difference between logistic regression and advanced machine learning models as modest, particularly when strong baseline scorecards are used.

In one study on a public credit dataset, XGBoost had the highest predictive accuracy of the models tested. Another finding is that alternative data can substantially increase predictive accuracy. The sources give no figures for either gain, so the size of the improvement cannot be stated here.

#### Fairness

Higher accuracy did not come with better fairness in the study that tested XGBoost. That model exhibited greater bias than the others. Fairness interventions significantly reduced the bias with minimal performance degradation.

A separate experimental study reports similar patterns:

- "Fairness through unawareness," meaning simple removal of sensitive attributes from training data, significantly reduces bias compared with models explicitly trained with those attributes.
- Dedicated fairness mitigation techniques can improve outcomes further.
- Most fairness interventions slightly reduce balanced accuracy while significantly improving fairness metrics, which the authors describe as a fundamental trade-off between fairness and predictive performance.

The alternative-data finding carries a similar caveat. The accuracy gains come at realistically quantifiable fairness trade-offs that need mitigation measures.

The sources differ somewhat in how they describe the cost of fairness. One reports "minimal" degradation, and the other a "slight" reduction in balanced accuracy. Both point to a small but real cost.

#### Transparency and contestability

Complex AI models can obscure decision logic and lack interpretability, and consumers may be unable to understand or contest decisions. This is a concern about fairness in process as well as in outcomes.

#### Regulatory context

Several legal regimes bear on how these models can be used:

- **EU AI Act:** Annex III, point 5(b), lists AI systems intended to evaluate the creditworthiness of natural persons or establish their credit score. It makes an exception for systems used to detect financial fraud.
- **GDPR:** It restricts automated decision-making that may arise in credit-scoring scenarios where a credit institution draws strongly on the score. It also requires meaningful information to be provided to individuals, in parallel to the EU AI Act transparency obligations.
- **United States:** ECOA and Regulation B require specific and accurate reasons for every adverse action, and the CFPB has stated that complex algorithms are not exempt.

These requirements bear most directly on opaque models. An accuracy gain has to be weighed against the ability to give applicants specific reasons for a decision.

#### Implications

- The accuracy advantage of machine learning is real in the reported studies but modest against strong scorecards, so the case for switching depends on how good the existing scorecard is.
- Accuracy and fairness can pull in opposite directions. The most accurate model tested was also the most biased.
- Mitigation appears feasible at low cost to performance, according to two studies.
- Explanation and adverse-action requirements can limit the use of complex models regardless of accuracy.

#### What we don't know

- How large the accuracy gain is in practice. The sources describe it as modest but give no figures.
- Whether the fairness findings generalize beyond the public dataset and experiments described.
- How traditional scorecards compare with machine learning models on fairness. The evidence here compares machine learning models with one another and with attribute-removal baselines, not directly with traditional scoring.
- Which fairness metrics and demographic groups were used, and whether results hold across them. The snippets do not say.
- How much alternative data improves accuracy, and how large its fairness costs are.
- Whether the performance and fairness results hold in real lending, over time and across different markets.

Rating A: 4

## Answer B

### Research Report: Accuracy and Fairness of AI Credit Scoring vs. Traditional Scoring

#### Summary

AI-based credit scoring generally shows higher predictive power than traditional scorecards, particularly when it uses alternative data such as utility, telecom, and rent payments. The fairness picture is more mixed. Research suggests machine learning (ML) gains are unevenly distributed across borrower groups, and some benefits may not reach the populations that most need them. Most of the sources here are vendor or marketing content with unverified figures, so the quantitative claims should be treated as indicative rather than established. Only the Federal Reserve Bank of Philadelphia working paper and the Fuster et al. (2022) *Journal of Finance* study point to independent academic evidence, and the excerpts available are truncated.

#### Key Findings

**Accuracy**
- Vendor sources claim large accuracy gains: one reports "up to 85%" improvement in predictive accuracy and "up to 25%" better default prediction. These figures are not defined (which metric, which baseline, which portfolio), so they cannot be checked from the material provided.
- A table attributed to Oliver Wyman research (2025) gives typical Gini coefficients of 0.55–0.65 for traditional FICO scorecards and 0.60–0.68 for Enhanced FICO XD, which adds utility, telecom, and rent data. That is a modest +5–10% lift, far smaller than the headline claims. The gradient-boosting row is cut off, so the ML comparison is incomplete. Note that the source itself is a secondary summary.
- Traditional models are criticized for relying on bureau data alone, updating only periodically, and adapting slowly to new behavior. Vendor sources frame these as limitations, though they do not provide independent measurements of the effect.

**Data and Reach**
- A Federal Reserve Bank of Philadelphia working paper (revised January 2019) found that the correlation between LendingClub's grades and FICO scores fell from about 80% for 2007 loans to about 35% for 2014–2015 loans. Grades built on alternative data still predicted loan performance well over two years. This suggests alternative-data models capture different information from FICO while remaining predictive, which supports their potential to serve thin-file borrowers.

**Fairness**
- The Fuster et al. (2022) *Journal of Finance* study, using US mortgage data, is cited as finding that ML gains are uneven across groups. The available excerpt is truncated, so the specific group-level results are unconfirmed here. The study is widely known for showing that ML can improve aggregate prediction while producing different outcomes across borrower groups, so ML accuracy gains should not be assumed to translate into equal benefit.
- Vendor sources argue that AI can be fairer by reaching thin-file applicants. This is plausible but is asserted rather than demonstrated in the material provided.

**Speed and Transparency**
- Vendors claim real-time decisioning can roughly halve approval times and that explainability techniques can meet regulatory expectations. These are operational claims without independent evidence in the sources.

**Evidence Quality**
- Most sources are commercial (vendor blogs, marketing research pages) and offer no methodology.
- No source provides a direct, rigorous head-to-head audit of fairness outcomes between AI and traditional models on the same portfolio.
- Accuracy and fairness should be evaluated together. A model can improve on average while worsening outcomes for specific groups.

Rating B: 3

# Question q03

**What is the evidence that robo-advisors improve outcomes for retail investors?**

## Answer A

### Research Report: Do Robo-Advisors Improve Outcomes for Retail Investors?

#### Summary

The search results offer suggestive but limited evidence that robo-advisors can improve retail investor outcomes. The strongest result comes from a large account-level study of Belgian investors, which finds that algorithm-managed versions of investors' own holdings earned higher gross returns. A study using data from Ant Group suggests robo-advising may also build investor financial sophistication, and it uses a randomized design. Other sources are abstracts, summaries, or behavioral surveys that describe benefits without reporting measurable effect sizes. None of the results directly measures net-of-fee returns for commercial robo-advisory products, and the evidence base is thin for claims about the broader retail market. The findings should be treated as promising rather than conclusive.

#### Key Findings

- **Largest quantitative result (CXO Advisory):** Machine-learning-augmented mean-variance robo-advisors outperformed matched retail investors by 3.0%–3.4% annually in median gross returns. The sample covers 20,622 Belgian accounts from January 2003 to March 2012, with quarterly rebalancing of investor-selected stocks and ETFs.
  - *Caveat:* The robo-advisor managed holdings the investors had already chosen, so this measures a rebalancing and allocation overlay, not a full replacement for investor decision-making.
  - *Caveat:* Returns are gross of fees, and the sample period includes a severe market crash, which may affect the results.
  - *Caveat:* The study compares matched investors rather than randomly assigned ones, so unobserved differences could account for part of the gap.
- **Financial sophistication (Hao et al., Ant Group data):** Robo-advising has a positive spillover effect on investors' financial sophistication. The study uses a randomized advertising program as its identification strategy, which is a methodological strength. The full abstract is cut off, so the specific sophistication measures and effect sizes are not available here.
- **Risk tolerance and portfolio performance (ecohumanism.co.uk; Scribd summary of a 2025 study):** Retail investors with different risk tolerances can significantly improve portfolio outcomes with robo-advisors, provided they combine automated and manual strategies. The study identifies cost efficiency, reduced behavioral biases, and better diversification as benefits, and algorithmic rigidity as a limitation. The "significant" claim is not supported by reported statistics in the excerpts.
- **Behavioral mechanisms (Taylor & Francis, 2025):** AI-powered robo-advisors, through perceived interactivity, personalization, autonomy, and structural assurance, are associated with reduced loss aversion and overconfidence, which may increase robo-advisor usage. This evidence concerns perceptions and biases as reported by respondents, not realized investment returns.

#### Gaps and Limitations

1. **Net-of-fee outcomes are missing.** The main return result is gross of fees. Whether robo-advisors beat comparable low-cost alternatives after fees remains unclear from these sources.
2. **Few randomized outcome studies.** Only the Ant Group paper uses randomization, and its outcome is sophistication rather than returns.
3. **Mostly dated or non-representative samples.** The Belgian data end in 2012, and the Ant Group data come from one platform in one country.
4. **Mechanism over outcome.** Several sources describe why robo-advisors might help (cost, bias reduction, personalization) without measuring whether these mechanisms improve investor results.
5. **Source quality varies.** Some items are abstracts or secondary summaries (e.g., a Scribd document), and the excerpts do not show full methods or statistics.

Rating A: 4

## Answer B

### Do Robo-Advisors Improve Outcomes for Retail Investors? A Brief Evidence Review

#### Summary

The evidence is generally favorable on portfolio behavior. Studies report more diversification, more index-fund holding and less home bias after investors adopt robo-advice. One study using Ant Group data also reports a benefit in investors' own accounts. The evidence is thinner on long-run returns and on behavior in market stress. Regulatory findings from the UK flag problems with disclosure and suitability. Most of the evidence concerns how portfolios change, not whether investors end up wealthier.

#### Evidence of improved portfolio behavior

One study finds that after joining a robo-advising service, clients take more financial risk and hold more diversified portfolios with a larger share of index funds. They also show lower home bias and less trend chasing, and they increase their buy turnover. Higher turnover is not clearly a benefit, so the findings are mixed.

A second analysis reports a large shift in the average investor's holdings after signing up for advice. The share of wealth in index funds rose from 47% to 83%, and international exposure rose from 10% to 32%. The snippet does not say whether this advice was fully automated, so the finding applies to robo-advice only if that is the setting.

#### Evidence of skill spillovers

Proprietary account-level data from Ant Group show that robo-advising had a positive spillover effect on investors' financial sophistication. A randomized advertising program was used to identify the effect. After adoption, investors showed lower portfolio management bias and a higher style-adjusted Sharpe ratio in their self-directed accounts. This is one study from one platform, though the randomized design strengthens its causal claim.

#### Cost and comparison with human advice

One source states that multiple studies show robo-advisors often match or outperform typical retail human-managed accounts after fees. It attributes this mainly to low robo fees and to the higher AUM fees many human advisors charge. The snippet cites no specific studies, so this claim is secondary and unverified here.

#### The market-timing debate

Critics argue that robo-advisors cannot stop investors from timing the market. They say the damage from poor timing swamps any benefit the platforms provide. A Yale senior essay argues these claims are overblown and that the value of a human advisor who "holds one's hand" in market stress may be overstated. That is a student essay, not a large empirical test, so it should not be treated as settling the question.

A separate concern is that some robo-advisor algorithms have historically cut equity exposure aggressively in volatile periods to keep risk within limits. In doing so they missed the subsequent rebound. The snippet gives no figures or named products, so the scale of this problem is unclear.

#### Regulatory concerns

The UK's Financial Conduct Authority (FCA) reviewed seven firms offering online discretionary investment management and three giving automated advice. It found that service and fee disclosures at most of the online discretionary firms in its sample were unclear. Coverage of the same review describes serious flaws in the "disclosures and suitability processes" of the 10 targeted firms. The sample is small, and the review covered the UK online advice sector, so it cannot be generalized to all robo-advisors. It does show that quality varied across firms and that retail investors may struggle to understand what they are buying and what it costs.

#### Fit and limits of use

Robo-advisors can help investors judge whether they are on track to meet a retirement goal by a target date. If they are at risk of missing it, the tools can recommend ways to get back on track. A FINRA official, Steve Polansky, said robo-advisors suit investors who are accumulating wealth better than those in the "decumulation" stage, when they are withdrawing money from retirement accounts. This is one expert's view, not a tested finding. It suggests the benefits may not apply equally across life stages.

#### Assessment

Three points stand out:

- **Behavioral evidence is the strongest.** More index-fund holdings, more diversification, less home bias and a reported improvement in self-directed accounts all point the same way.
- **Cost advantages are asserted more than demonstrated here.** The claim that robos match or beat human-managed accounts after fees rests on an unspecified body of studies.
- **Risks remain.** These include algorithmic de-risking that misses rebounds, weak disclosure and suitability practices at some UK firms, and a limited fit for retirees drawing down assets.

#### What we don't know

- Whether robo-advice raises net investment returns over a full market cycle, since the evidence cited here mostly describes portfolio characteristics.
- Whether the higher buy turnover seen after joining helps or hurts outcomes.
- Whether the findings from Ant Group's platform and the other studies hold across countries, providers and investor types.
- Which specific studies underlie the claim that robos match or beat human advisors after fees.
- How common and how costly the market-timing damage and the missed-rebound problem are.
- Whether the FCA's disclosure and suitability findings reflect the whole sector or only the small sample reviewed.
- How robo-advice performs for investors in the withdrawal phase.

Rating B: 4

# Question q04

**How have real-time payment systems affected fraud, and how are institutions responding?**

## Answer A

### Real-Time Payments and Fraud: Effects and Institutional Responses

#### Summary

Several sources say instant payment rails raise fraud exposure, mainly because funds move before anyone can intervene. The evidence is mostly industry commentary, with a few figures: an EBA warning, UK APP fraud data, and a PYMNTS survey. Institutions are responding with real-time controls, payee verification and proposed liability rules. One source reports that adoption of adapted controls is limited. One vendor, Volt Active Data, claims a 50% or greater reduction in fraud losses on real-time rails versus first-generation implementations.

#### How real-time rails have changed the fraud picture

The EBA warns that fraud risk can run up to 10 times higher on instant rails than on standard transfers. The snippet gives no basis for that comparison, so it should be read as a regulator's warning rather than a measured outcome.

Banks report increases in authorised push payment (APP) fraud, social engineering scams, and account takeovers that exploit real-time settlement. Another source says APP fraud, account takeover, and synthetic identity fraud are all amplified by instant rails. Funds can move through multiple accounts and jurisdictions before the victim or their institution can react.

The UK figures show how large APP fraud has become. It rose by 40% between 2020 and 2021, with losses of GBP 583 million, almost half of the GBP 1.3 billion lost to fraud overall. It also exceeded card fraud in both 2021 and 2022. The snippet does not attribute this growth specifically to real-time rails.

#### Why speed is the core problem

Two mechanisms recur in the sources:

- **Irrevocability.** Traditional post-transaction monitoring becomes ineffective when funds move instantly and cannot be recalled. Batch or delayed scoring caught fraud later but let money leave the account before controls triggered.
- **Rapid dispersal.** Once funds are transferred, they are quickly spread through mule accounts. These are often newly opened or lightly vetted accounts that receive and forward scam proceeds. The funds are often routed across borders and jurisdictions within minutes.

Account takeover follows a recognisable pattern. Attackers use stolen or phished credentials, SIM swaps, or malware to gain control. They then typically add new payees, adjust limits, and push out high-value RTP or FedNow payments to external accounts they control.

#### How institutions and regulators are responding

**Payee verification.** Several jurisdictions are moving payee checks into everyday bank operations. These include Australia's $100 million Confirmation of Payee rollout, Singapore's expanded scam-account restriction powers, and the European Payments Council's Verification of Payee rulebook 1.1, effective 20 September 2026. One source describes this as moving payee checks out of a policy overlay and into day-to-day operations.

**Liability and monitoring requirements.** A proposed payment-services regulation would make payment service providers liable for customer losses if they fail to put adequate fraud prevention in place. It also addresses refunds for bank-impersonation fraud and calls for stronger transaction monitoring. Other measures include broader fraud-data sharing and the use of AI where it helps detect risk. This is a proposal, not an enacted rule, according to the snippet's wording.

**Real-time decisioning.** Volt Active Data claims a 50% or greater reduction in fraud losses on real-time rails versus first-generation implementations. It attributes this to richer real-time state at the point of the fraud decision and to deploying new rule logic within hours of identifying an attack pattern. This is a single vendor's claim, and the snippet does not describe how it was measured.

#### Gaps between risk and readiness

Adoption of adapted controls appears limited. A PYMNTS Intelligence report found that just 24% of firms have adapted their fraud controls for real-time payments, although 57% say fraud attempts have risen over the past year. The snippet does not describe the survey's sample.

One author argues that institutions are deploying fraud controls designed for ACH timelines on FedNow transactions. In this view, calling that "integration" is misleading: it is the same control running at the wrong speed, producing the illusion of coverage. This is an opinion piece, not measured evidence. It is, however, consistent with a survey finding that just 24% of firms have adapted their fraud controls for real-time payments and with the point that batch or delayed scoring let money leave the account before controls triggered.

#### What the evidence supports

- Real-time rails compress the time available to stop fraud, and the sources consistently link this to APP fraud, social engineering, and account takeover.
- Regulators are moving toward payee verification and possibly toward shifting liability to providers.
- Controls built for slower payment timelines are described as inadequate on instant rails.

#### What we don't know

- How much of the rise in fraud is caused by real-time rails, as opposed to broader fraud trends. The UK APP figures do not isolate that effect.
- What the EBA's "up to 10 times higher" comparison is based on, and whether it holds across markets.
- Whether the vendor-reported 50% reduction in fraud losses is reproducible or independently verified.
- How the PYMNTS survey was designed, and whether its 24% and 57% figures generalise.
- Whether payee verification schemes, liability proposals, and data-sharing measures will reduce losses. The sources describe their rollout or proposal, not their results.
- Whether the proposed liability regime will be adopted in its current form.

Rating A: 4

## Answer B

### Real-Time Payments, Fraud, and Institutional Response

#### Summary

Real-time payments (RTP) have compressed the window for fraud detection from days to seconds. Because settlement is final and fast, fraudsters can move stolen funds before traditional review processes act, and recovery is harder. Institutions are responding by shifting from after-the-fact, rules-based monitoring toward in-flight, risk-scoring systems that can intervene before a payment clears. Some banks are also limiting exposure by launching receive-only functionality first. The sources are mostly industry analysis and vendor content, and the excerpts are partial, so the quantitative claims below should be checked against the full originals.

#### Key Findings

**How RTP has changed the fraud problem**
- **Shrinking detection window:** Fiserv notes that ACH once allowed up to three days for transaction review. With next-day and real-time P2P services such as Zelle, detection and mitigation must happen in seconds.
- **Faster laundering:** Finextra reports that fraudsters exploit instant payments because they reduce recovery time, increase pressure on victims, and let stolen funds be layered quickly across accounts, institutions, and jurisdictions.
- **Operational mismatch:** Banks can move money in milliseconds, but fraud investigations, customer claims, mule-account reviews, and cross-bank information requests still take hours, days, or weeks. Finextra describes this gap as a central challenge for financial crime operations.
- **Authorized push payment (APP) risk:** Fears around authorized sender fraud, particularly on Zelle, have drawn regulatory attention and are shaping how institutions roll out services.

**How institutions are responding**
- **Shift to real-time, proactive defense:** Payrillium reports that banks are moving away from rigid rules that flag issues after the fact toward dynamic systems that assess risk at the moment of payment. It also says patterns that once needed manual review can now be handled automatically.
- **In-flight intervention:** Medium (Flagright) describes capabilities to decline an authorization, hold a transfer, or freeze a withdrawal before funds leave the ecosystem. Its example is a suspicious $10,000 wire that trips a rule and is held for review. This is a vendor-authored illustration rather than an empirical finding.
- **Receive-only launches to limit exposure:** According to the 2025 Faster Payments Barometer (as cited by PYMNTS), 78% of surveyed organizations planned to start implementation with receive-only capabilities. Such launches reduce outbound fraud exposure while institutions build controls.
- **Investment in fraud infrastructure:** Several sources frame the pressure as a catalyst for investment in advanced, proactive defenses rather than only a cost burden.
- **Counterpoint on opting out:** PYMNTS argues that opting out of instant payments serves no one and that many fears have been disproven. The implication is that institutions should build controls rather than avoid RTP.

#### Gaps and Caveats
- Excerpts are truncated, so the PYMNTS and Finextra statistics and claims may lack context.
- Payrillium, Fiserv, and Flagright are commercial vendors with an interest in promoting fraud solutions.
- The sources do not provide measured fraud loss figures before and after RTP adoption, so the overall impact on fraud rates remains unquantified here.
- Regional regulatory details (e.g., specific APP reimbursement rules) are not covered in these excerpts.

Rating B: 4

# Question q05

**Are stablecoins being used for cross-border business payments, and what holds adoption back?**

## Answer A

### Stablecoins in Cross-Border Business Payments: Early Use, Real Barriers

#### Summary

Stablecoins are being used for cross-border and treasury payments, and measured volumes are growing. They still make up a small share of global payments, and the estimates of that share differ widely between sources. The barriers the sources identify include fragmented regulation, on- and off-ramp friction and conversion fees, custody counterparty risk, de-pegging events, and accounting uncertainty. Much of the evidence comes from single reports or commentary, so the findings are best treated as indicative.

#### Are businesses using them?

Yes, there is evidence of stablecoin use in cross-border and treasury payments, though it is a mix of volume estimates and corporate examples.

- **Payments volume.** McKinsey and Artemis Analytics estimated actual stablecoin payments at about $390 billion a year, on a December 2025 run-rate. They put that at roughly 0.02% of global payments volume.
- **Growth in 2026.** Allium's September 2026 report put stablecoin payments at between $401 billion and $527 billion from January to August 2026, up 42% to 63% year over year. The two figures cover different periods and come from different analysts, so they should not be read as one consistent series.
- **Corporate and provider activity.** Convera, a global B2B payments provider, announced a partnership with Ripple in March 2026. It is meant to let organizations make cross-border and treasury payments using stablecoins. Siemens uses JPMorgan's JPM Coin to automate liquidity sweeps between international accounts.

These examples show intent and some live treasury use. They do not show how widespread adoption is among businesses generally.

#### How large is the share?

The sources disagree on share. One analysis puts actual stablecoin payments at roughly 0.02% of global payments volume. Another says stablecoins account for just 1% of global payment flows. That second source says the figure has not changed since 2023, despite explosive growth in absolute volume. The snippets do not explain the gap, which may reflect different definitions or methods. Both sources agree the share is small.

#### What holds adoption back

##### Regulatory fragmentation

One source calls regulatory fragmentation the most significant obstacle. It notes that although the GENIUS Act addressed U.S. stablecoin oversight, the EU (under MiCA), Singapore, and Hong Kong each maintain distinct compliance requirements.

A separate analysis spells out the cost. An issuer serving cross-border demand in the EU, US, Singapore, and Japan must effectively run four compliance programs. Each has its own capital, custody, and reporting requirements. That cost structure favors large, well-capitalized issuers and raises barriers for new entrants.

Some countries go further. China, for example, prohibits crypto-based payments. Nigeria enforces capital controls that could affect stablecoin off-ramps.

##### On-ramp and off-ramp costs and liquidity

Conversion fees for on-ramping and off-ramping run from 0.5% to more than 2% per leg. On a full round trip that is 1% to 4%, depending on provider, corridor, and volume.

Cost is not the only issue. One source says converting to local currency at a predictable spread, in the volume needed, is harder than sending the stablecoin itself. Another names liquidity fragmentation, on/off-ramp friction, and custody counterparty risk as the primary failure modes.

##### Stability and risk

One source points to six hundred de-pegging events in two years. It says these suggest real vulnerabilities that will shape adoption speed. The snippet gives no further detail on how these events were counted or how severe they were. Custody counterparty risk is listed separately as a primary failure mode.

##### Accounting

Accounting treatment can raise questions about whether stablecoins are cash equivalents or other assets. The snippet frames this as a source of questions, not as a settled problem.

#### Pragmatic path

One source argues that dual-rail orchestration is the pragmatic adoption path. It does not define the term in the snippet. The snippet does not say which rails are combined or whether stablecoins are meant to replace existing ones. The Convera–Ripple partnership and Siemens's use of JPM Coin show provider-led and bank-linked routes in practice. They do not by themselves show that dual-rail orchestration is the dominant model.

#### What we don't know

- **True cross-border business share.** The volume figures cover "stablecoin payments" broadly. The snippets do not say how much of that is cross-border business-to-business activity.
- **Why the share estimates differ.** The gap between roughly 0.02% and 1% is unexplained in the evidence.
- **Scale of corporate adoption.** The evidence gives a partnership announcement and one corporate example. It gives no count of businesses using stablecoins or the value they move.
- **Which barrier matters most in practice.** One source ranks regulatory fragmentation first, and others emphasize ramps and liquidity. None of the evidence tests these claims against each other.
- **Whether costs will fall.** The evidence gives current fee ranges but no trend.
- **Impact of de-pegging.** The evidence does not say how severe the six hundred events were, or whether they affected business payments.
- **Whether regulation will converge.** The evidence describes divergent regimes but gives no outlook for harmonization.

Rating A: 4

## Answer B

### Research Report: Stablecoins in Cross-Border Business Payments

#### Summary

Stablecoins are being used for cross-border business payments, but mainly as a transit layer rather than a store of value. Early adopters include freelance marketplaces, exporters, and companies with distributed international teams. They typically convert local currency into a stablecoin, move it across borders, and convert it back on arrival. The main use cases are supplier payments, intercompany treasury settlement, and contractor payroll.

Adoption is held back less by the technology than by the operational layer around it. The main obstacles are converting stablecoins back into local currency, fragmented liquidity, on- and off-ramp friction, custody and counterparty risk, and compliance requirements. Corporate finance teams also need predictable cost, settlement time, and audit-ready reporting, which many providers have not yet delivered. The sources are mostly vendor or industry blogs, so the adoption claims are directional rather than independently measured.

#### Key Findings

**Where adoption is happening**
- Early adopters are freelance marketplaces, export businesses, and companies with distributed international teams (findtechome.com).
- Stablecoins are used as an intermediate step: local currency in, stablecoin across the border, local currency out. They are not held as long-term reserves (findtechome.com).
- Emerging markets in Africa, the Philippines, and Indonesia are cited as places where merchants already use stablecoins (Triple-A).
- Three B2B use cases are identified as the clearest fit against traditional methods: cross-border supplier payments, intercompany treasury settlement, and contractor payroll (DashDevs).

**Why businesses are interested**
- Stablecoins offer on-demand liquidity, letting treasury teams move dollar-denominated value across subsidiaries quickly (Yellowcard).
- Businesses cite avoiding currency devaluation shocks and working around capital controls as motivations (Yellowcard).
- Concern about fraud, money laundering, and crypto market risk, which previously deterred businesses, has largely faded. Interest now focuses more on the opportunity than the risks (Triple-A).
- Some practitioners argue stablecoins are becoming infrastructure rather than pilots (DashDevs).

**What holds adoption back**
- **Off-ramp reliability:** Converting stablecoins back into local currency still depends on access to reliable liquidity, which is the most cited unresolved problem (findtechome.com).
- **Liquidity fragmentation and on/off-ramp friction:** Named as primary failure modes for B2B use (DashDevs).
- **Custody and counterparty risk:** Businesses must rely on third parties to hold and move assets (DashDevs).
- **Technology-first sales pitches:** Providers often sell chains, throughput, and programmability, while treasurers buy outcomes: known cost, known arrival time, and fit with existing systems and audits. This gap is described as a main reason adoption lags the technology (The Paypers).
- **Regulatory clarity:** One vendor survey claims 95% of CFOs cite regulatory clarity and compliance as the top adoption driver. This figure is unverified and comes from a company that sells compliant infrastructure.
- **Bank participation varies by market:** In the US and Japan, banks reportedly start with custody and issuance rather than payments (The Paypers).

**Recommended adoption path**
- Dual-rail orchestration, which keeps traditional and stablecoin rails side by side, is presented as the pragmatic route to adoption (DashDevs).
- Prioritize partners with licensed infrastructure, audit-ready reporting, and proven security (Yellowcard).

#### Limitations

- No transaction volume, market share, or independent survey data appears in the sources, so the extent of adoption cannot be quantified from these results.
- Most sources are vendor or industry marketing content with commercial interests in the outcome.
- Several snippets are truncated, so some arguments (such as the full discussion of off-ramp availability) are incomplete.

Rating B: 3

# Question q06

**What does current evidence show about AI scribes reducing clinician documentation time, and what concerns have been raised?**

## Answer A

### AI Scribes and Clinician Documentation Time: Evidence and Concerns

#### Summary

The evidence points to modest documentation time savings from AI scribes, and the results vary widely. One review cites a figure as low as 34 seconds per note, while other studies report reductions of 10–28%. Reports of errors, privacy and consent gaps, and legal liability have accompanied adoption. Several sources here are secondary or vendor-linked, so the findings below carry different levels of confidence.

#### What the evidence shows on time savings

A summary of the research says AI scribes modestly cut documentation time. It puts the reduction at about 10% in the largest study and 10–28% across four major studies. The same source says scribes do not reliably reduce after-hours work or burnout.

A 2026 multisite study of 8,581 clinicians across five academic health systems found that adoption was associated with 13.4 fewer minutes of total EHR time per eight scheduled patient hours. The same study found 16 fewer minutes of documentation time per eight scheduled patient hours. The study is described as an association, not a controlled trial result.

Another report found that one study saved only 34 seconds per note, with significant individual variability. That is a much smaller effect than the multisite figures, though the sources use different units and the studies are not directly comparable.

#### Frequency of use matters

Savings seem to depend on how often clinicians use the tool. Clinicians who used scribes in half or more of visits saved 21.3 minutes of total record time and 27.3 minutes of documentation time. Only about 32% of adopters reached that level of use. This suggests that average benefits may understate what heavy users get, and overstate what a typical adopter gets.

#### Productivity and revenue signals

A 2026 JAMA Network Open study found a 5.8% increase in weekly relative value units among physicians with access to an ambient scribe. It also found a 2.8% increase in weekly encounters, without an increase in claim denials. A separate analysis put marginal revenue from additional visits at an average of USD 167.37 per clinician per month. These findings suggest some of the time saved may be converted into more patient volume, not less workload. The sources do not say whether clinicians preferred this outcome.

#### Concerns raised

##### Accuracy and patient safety

In a 2026 UC Davis pilot, physicians evaluated 356 AI-generated notes, and 94.7% were free from significant errors. Among the errors that did occur, accidental omissions were most common (18%), followed by hallucinations (11.5%) and accidental inclusions (9.3%). About 5.3% of notes (19 of 356) contained errors rated as posing serious or imminent risk if left uncorrected.

Forbes' review of AI scribe research reports that across platforms, 71% to 83% of all errors involve missing information. It also reports that 45% of those omissions carry moderate clinical significance. Because this comes from a journalistic review and not a primary study, its figures should be treated cautiously.

A vendor-authored source (Affine) lists four main problem categories. These are technical inaccuracies including transcription errors and hallucinations, privacy and security vulnerabilities, an inability to capture non-verbal cues and clinical context, and medicolegal liability. Because this is a single vendor's view, it is weaker evidence than the studies above.

##### Privacy, consent and regulation

Australian health officials warned in 2026 that doctors' rapidly growing use of AI scribes may be outpacing privacy, consent and medical-device safeguards. The warning followed Guardian Australia's acquisition of federal briefing documents. The documents raised concerns about opaque vendors, offshore data handling and inconsistent patient consent.

In the United States, two pending California lawsuits allege that ambient AI scribes recorded patient exam-room conversations without adequate consent. The cases are against Sutter Health and MemorialCare in federal court, and against Sharp HealthCare in San Diego Superior Court. They invoke California's Confidentiality of Medical Information Act, its two-party consent wiretapping law, and the federal Wiretap Act. These are allegations, and the sources do not report any outcomes.

##### Liability

Physicians remain ultimately responsible for the accuracy of all medical records, which creates medicolegal liability. The UC Davis pilot found that some AI-generated notes contained errors rated as posing serious or imminent risk if left uncorrected. Correcting such errors may offset some of the time savings, though the sources do not quantify this.

#### What we don't know

- How much clinician review and correction time offsets the reported savings is not quantified in these sources.
- The 34-seconds-per-note finding is reported without detail on setting or method, so it is unclear how it relates to the larger multisite figures.
- The multisite findings are described as associations, so the sources do not establish that scribes caused the time reductions.
- Whether the Forbes error percentages come from studies of comparable design is not stated.
- Whether the UC Davis pilot's error rates generalize to other platforms or settings is unknown.
- The outcomes of the California lawsuits and any resulting regulatory changes are not reported.
- The sources do not say whether the Australian safeguard concerns have led to any policy response.
- Whether time savings translate into lower burnout is uncertain, since one summary says scribes do not reliably reduce it.

Rating A: 4

## Answer B

### Research Report: AI Scribes and Clinician Documentation Time

#### Summary

Current evidence suggests AI scribes modestly reduce clinician documentation time, with reported reductions of roughly 9–30% depending on the study, setting, and platform. The effect is smaller than many vendors claim, and it is not uniform across products. Several studies report improvements in burnout and cognitive workload, but findings on after-hours work are mixed. Concerns center on documentation errors (omissions and fabricated details), unresolved questions about patient consent and data security, possible employer use of data, and uneven performance that could affect equity. The sources below are mostly secondary summaries, so the primary studies should be checked before drawing firm conclusions.

#### Key Findings

**Documentation time savings**
- Reported reductions are modest: about 10% in the largest study and 10–28% across four major studies, according to one summary (hostalky.com).
- Another summary puts the range at roughly 9–30% across multiple studies, varying by setting and platform (McGill Office for Science and Society).
- A randomized controlled trial of 238 physicians across 14 specialties found that the Nabla scribe reduced note-writing time by 9.5% compared with usual care, while DAX Copilot showed no significant change in time (wispaper.ai).

**Burnout and cognitive load**
- A JAMA Network Open study reported burnout falling from 51.9% to 38.8% among physicians using an AI scribe, with significant reductions in cognitive task load and after-hours documentation time (MedPath Trial). This is a headline figure from a secondary summary, so its design and causality should be verified.
- The RCT above found that both scribes improved burnout scores, task load, and work exhaustion, even though only one reduced documentation time. This suggests that burnout benefits may not depend solely on time savings.

**After-hours work (mixed evidence)**
- One source reports significant reductions in after-hours documentation (MedPath Trial).
- Another states that AI scribes do not reliably reduce after-hours work or burnout (hostalky.com).
- The discrepancy likely reflects differences in study design, platform, and outcome measurement.

**Performance varies by platform and setting**
- Products differ substantially in their effects, so results from one scribe may not generalize to others (wispaper.ai, McGill).
- Adoption and benefit appear limited in high-acuity settings such as emergency departments, where cases are more complex (McGill).
- A systematic review in JMIR identified reductions in workload and documentation time, along with improved note consistency, but also reported critical failure modes (Brightlume summary, which is a vendor blog and should be treated cautiously).

**Concerns raised**
- **Accuracy and errors:** Scribes can omit clinically relevant information and generate fabricated details. Clinicians therefore need to review every draft, and manual documentation may still be preferable for complex cases (hostalky.com, MedPath Trial).
- **Patient consent:** Questions about consent for recording and AI processing remain unresolved (MedPath Trial).
- **Data security and privacy:** Recorded clinical conversations raise security concerns (MedPath Trial).
- **Employer use of data:** Experts have warned that employers could use scribe-generated data in ways that affect clinicians (MedPath Trial). The source excerpt is truncated, so the specific concern should be confirmed.
- **Equity:** Uneven performance across platforms and settings could widen disparities in who benefits (MedPath Trial, McGill).

#### Evidence Limitations

- Most sources are secondary summaries or commercial content. Two are vendor-affiliated or commercial blogs (Brightlume, hostalky), so their framing may favor particular products.
- Study designs, follow-up periods, and outcome definitions vary, which makes direct comparison difficult.
- The "9–30%" and "10–28%" ranges are not drawn from a single pooled analysis.
- Long-term effects on documentation quality, billing, and patient outcomes are not addressed in these sources.

Rating B: 4

# Question q07

**How well do AI tools for reading medical images perform in real clinical use, compared with trial results?**

## Answer A

### Research Report: Real-World Performance of AI Medical Image Readers vs. Trial Results

#### Summary

Evidence suggests AI tools for reading medical images can match human readers in controlled comparisons, and a large randomized trial in mammography supports AI-assisted screening in practice. However, the evidence base is uneven. Head-to-head comparisons are few, many studies are retrospective, and at least one independent real-world validation of an FDA-cleared mammography tool found lower specificity and cancer detection than radiologists. The sources do not provide a systematic comparison of trial results against real-world deployment performance, so the gap between the two can only be partly inferred.

#### Key Findings

- **Pooled accuracy looks comparable to clinicians, but the evidence is thin.** A 2019 meta-analysis in *The Lancet Digital Health* (cited secondhand by AionX) found deep-learning models reading medical images had a pooled sensitivity of 87.0%, versus 86.4% for healthcare professionals. Only 14 studies allowed a head-to-head comparison on the same images.
- **Systematic reviews find heterogeneous results.** A recent Cureus systematic review included 21 studies: 11 compared standalone AI with human readers, 6 compared AI-assisted with unassisted readers, and 4 reported both. Of these, 18 evaluated task-specific image-analysis AI and 3 evaluated generative AI. The authors could not pool results because no subgroup was homogeneous enough, so they synthesized findings narratively, stratified by comparison type, modality, and study quality.
- **A large prospective trial supports AI in mammography screening.** A Swedish randomized trial of more than 80,000 women found that AI-supported mammography reading detected more cancers while cutting radiologist screen-reading workload by about 44%. An MDPI review also describes a prospective trial showing AI alone was non-inferior to double reading by two radiologists in screening mammography.
- **Real-world validation shows a possible performance gap.** A retrospective independent validation of an FDA-cleared AI mammography tool from DeepHealth, tested in a real-world population screening setting, found lower specificity than radiologists and a lower cancer identification rate. The available excerpt is truncated, so the exact figures are not reported here.
- **Trial conditions and routine practice differ.** Trials are often prospective and tightly controlled, while many validation studies use retrospective or curated datasets. Performance can shift with patient populations, scanner types, workflow, and how alerts or AI outputs are used.

#### Limitations of the Evidence

- The 2019 meta-analysis figures come from a commercial website (AionX) rather than the original journal, and the excerpt does not report study quality.
- The Acibadem source is a hospital blog, and its sepsis figures concern a non-imaging tool, so they are outside the scope of this query.
- The DeepHealth excerpt is incomplete, and the sources do not quantify how far real-world performance falls short of trial results across modalities.
- No source provided here directly measures trial-versus-deployment performance across multiple tools, so conclusions about the size of the gap are tentative.

Rating A: 4

## Answer B

### AI for medical image reading: real-world performance versus trial results

#### Summary

Evidence from randomized and prospective studies shows benefits for some AI imaging tools, especially in mammography screening. Other evidence points to a gap between controlled results and routine use. Performance can fall on data from other institutions, and some tools fail in realistic scenarios or add no accuracy gain in a prospective real-world comparison. Much regulatory clearance rests on retrospective data. The evidence differs by modality and study design, so no single answer covers all AI imaging tools.

#### What trials and prospective studies show

The strongest positive evidence comes from mammography. The MASAI trial randomized 105,934 women 1:1 to AI-supported double reading or standard human double reading. Sensitivity was 80.5 percent with AI and 73.8 percent without, and specificity was 98.5 percent in both groups.

Other tools were evaluated prospectively before FDA clearance:

- The IDx-DR clearance study was a prospective trial of 900 patients. It showed 87.2% sensitivity and 90.7% specificity for detecting referable retinopathy.
- S-Detect, the first AI product cleared for thyroid ultrasound, was evaluated prospectively in 312 nodules from 236 patients. It showed 95% sensitivity and 56% specificity.

A scoping review of nine randomized controlled trials found that AI tools for imaging-based diagnosis tended to raise sensitivity. Gains were smaller in emergency care, and specificity often remained low.

#### Real-world implementation studies

The PRAIM study was an observational, multicenter, real-world noninferiority implementation study. It compared AI-supported double reading with standard double reading among women aged 50-69 in organized mammography screening at 12 sites in Germany. The positive predictive value of recall was 17.9% in the AI group versus 14.9% in controls, and the PPV of biopsy was 64.5% versus 59.2%. Within the evidence provided, mammography is the area where trial and real-world implementation data both appear favorable, though the snippets report different metrics across the two studies.

Other real-world findings are less encouraging:

- A prospective real-world crossover study of four commercial chest radiograph AI tools found reduced interpretation times and higher reader confidence. Accuracy did not improve, and 71% of AI-prompted revisions converted correct judgements to incorrect ones.
- A single-center retrospective study of an AI-assisted endoscopy system for gastric cancer found very high sensitivity (97.6%) but low specificity (45.8%) when used in practice. This is one retrospective single-center report, so it should not be generalized.

#### Evidence of degradation outside the development setting

In one reported case, models reached an AUC of up to about 0.93 in internal validation. On data from independent institutions, the AUC fell to about 0.81. Further analysis indicated that the models had learned hospital-specific and prevalence-related signals rather than disease-specific features.

In pneumothorax detection, models performed well on aggregate benchmarks but failed on cases without chest drains, a key real-world scenario. The failure occurred because the model relied on treatment-related artifacts rather than underlying pathology.

A separate source notes that models often show strong internal and external validation on historical datasets, yet performance may decline after deployment. It attributes this to differences in patient populations, disease prevalence, institutional workflows, documentation practices, and clinician behavior.

Not every comparison is a clean before-and-after. For example, Koios DS Thyroid increased AUC from 0.776 to 0.817, but that was in a retrospective study of 172 nodules. Sensitivity and specificity figures also cannot be compared directly across tools with different tasks and designs.

#### Why the gap arises

Review sources point to several contributing factors:

- **Limited generalizability.** Generalizability across diverse populations and imaging protocols is limited, workflow alignment is poor, and uncertainty is underrepresented in model outputs.
- **Controlled evaluation conditions.** Evaluations are typically conducted under controlled conditions with selected populations and standardized imaging protocols. Differences in scanner types, acquisition parameters, disease prevalence, and patient characteristics are frequently underrepresented.
- **Study design weaknesses.** Common limitations include absent external validation, clean curated datasets that do not reflect real-world image quality variability, and selective reporting of performance on the most favorable subgroups.
- **Adoption barriers.** Performance degradation across institutions, workflow disruption, and alert fatigue are persistent barriers to adoption.

#### Regulatory evidence base

Most FDA clearances for AI in breast imaging were supported by retrospective study data rather than prospective randomized trials. In fracture detection, cleared status has outpaced real-world outcome data, and prospective evidence on whether routine deployment changes clinical outcomes is still limited.

An independent analysis of 950 FDA-cleared AI devices found that 6% were associated with recall events, and nearly half of those occurred within the first year of clearance. One source argues that the 510(k) "substantial equivalence" standard falls short of predicting real-world performance, and that most devices are tested on the bench but never in the field.

#### Bottom line

Randomized and real-world mammography evidence is the most favorable in this set. Elsewhere, the evidence is more mixed: sensitivity often rises, specificity can stay low, and external validation or realistic testing sometimes reveals weaknesses. The gap is documented but uneven. It is clearest where models rely on site-specific or artifact-driven signals, and where studies were retrospective or curated.

#### What we don't know

- How large the real-world gap is across modalities overall. The evidence here consists of selected examples, not a systematic comparison.
- Whether the favorable MASAI and PRAIM mammography results carry over to other settings or tools. The PRAIM snippets report only predictive values, not sensitivity or specificity.
- Whether routine deployment improves patient outcomes. For fracture detection, prospective outcome evidence is still limited.
- How common the internal-to-external performance drop is. The AUC figures come from one reported case.
- Which design features of larger multicenter prospective RCTs, with consistent and clinically meaningful endpoints, will best support clinical translation. Such trials have been called for.

Rating B: 5

# Question q08

**Do telehealth visits produce outcomes comparable to in-person care?**

## Answer A

### Do Telehealth Visits Produce Outcomes Comparable to In-Person Care?

#### Summary

The evidence reviewed here mostly points to comparable outcomes between telehealth and in-person care. This holds for many conditions, especially in primary care and mental health. A 2024 systematic review of 77 studies found generally small differences, but most of the included studies had a serious or high risk of bias. There are exceptions, such as eating disorders, and some signs that a share of virtual visits leads to follow-up in person. The evidence is uneven across conditions and delivery modes.

#### Broad evidence across conditions

A 2024 Johns Hopkins systematic review of 77 studies found that differences in healthcare use and clinical outcomes between telehealth and in-person care were generally small and/or not clinically meaningful. The same review noted that most included studies had a serious or high risk of bias, so the finding is only as strong as the underlying studies.

A rapid systematic review of allied health interventions reported that telehealth delivered similar improvements to face-to-face care for several outcomes. These were knee range, Health-Related Quality of Life, pain, language function, depression, anxiety, and Post-Traumatic Stress Disorder.

#### Primary care and chronic disease

A separate systematic review found few studies comparing clinical outcomes of synchronous telemedicine with in-person office visits. Within that limited literature, telemedicine in primary care was not inferior to in-person visits for managing diabetes, hypertension, or hypercholesterolemia.

One randomized trial examined telemonitoring among patients at high risk of readmission. It used a modified intention-to-treat analysis. Readmission or death within 30 days was 18.2% (87/477) in the telemonitoring group and 23.7% (137/578) in the control group. The absolute risk difference was −5.5% (95% CI −10.4 to −0.6%). This is a single trial of telemonitoring, not of routine video visits, so it shows that remote approaches can match or beat usual care in one setting rather than speaking to telehealth visits in general.

#### Mental health

Mental health research includes trials and meta-analyses finding no significant difference in symptom outcomes between telehealth and face-to-face therapy.

- A meta-analysis of 12 trials of psychotherapy for less common mental health conditions found no significant difference in symptom severity between telehealth and face-to-face therapy immediately after treatment (SMD 0.05, 95% CI −0.17 to 0.27). It found no difference at any other follow-up time point either.
- A 2017 Lancet Psychiatry trial, described as one of the largest randomised controlled trials in this space, found internet-delivered CBT for depression non-inferior to face-to-face CBT. Internet-delivered CBT for depression was non-inferior to face-to-face CBT across all primary and secondary outcome measures, at both post-treatment and 12-month follow-up.
- A study of youth with anxiety found that CBT delivered via telehealth was similarly efficacious as CBT delivered in person.
- Working alliance scores are slightly lower in videoconferencing than in in-person psychotherapy. The source states this does not affect clinical outcomes or symptom reduction.

#### Where in-person care may do better

The picture is not uniform. One source reports that face-to-face treatment is superior for eating disorders, with a standardized mean difference of 0.368 favoring in-person care. The snippet gives no further detail on the studies behind this figure.

A review of telehealth visits in a Florida family medicine department affiliated with the Mayo Clinic raised a different concern. Over 16% of patients presented within 30 days of their virtual visit for in-person evaluations their physician had not originally suggested. In 60% of those in-person visits, the diagnosis changed. This is a single-department review. The snippet does not say whether the change in diagnosis harmed patients or how this compares with return visits after in-person care.

#### Mode of telehealth matters

Not all telehealth is the same. A cross-sectional analysis found that video consultations were associated with higher patient-reported helpfulness and lower short-term recurrence than telephone consultations. Telephone offered faster access. Because the analysis is cross-sectional, it shows association rather than cause.

#### Overall reading

For many common conditions, particularly depression, anxiety, and the primary care management of diabetes, hypertension, and hypercholesterolemia, the evidence reviewed suggests telehealth performs comparably to in-person care. Reviews that span many conditions also find small or non-meaningful differences. That conclusion carries real caveats. The risk of bias is high in much of the underlying research. Direct comparative studies of clinical outcomes in primary care are few. Some conditions, such as eating disorders, may respond better to in-person treatment. Some virtual visits are followed by unplanned in-person care.

#### What we don't know

- How much the high risk of bias in most included studies might change the conclusion that differences are small.
- Whether the equivalence seen in primary care for diabetes, hypertension, and hypercholesterolemia extends to other conditions, given how few comparative studies exist.
- How the finding on eating disorders was derived, and whether it applies across patient groups and treatment types.
- Whether the 16% rate of unplanned in-person follow-up after virtual visits is higher than after in-person visits, and whether those diagnostic changes affected patient outcomes.
- How well results from telemonitoring and internet-delivered CBT carry over to ordinary video visits.
- How telephone visits compare with in-person care on clinical outcomes, since the evidence here compares only telephone with video.

Rating A: 5

## Answer B

### Research Report: Do Telehealth Visits Produce Outcomes Comparable to In-Person Care?

#### Summary

The evidence suggests that telehealth often produces outcomes comparable to in-person care, but the answer depends on the visit type, patient population, and clinical condition. A 2024 systematic review in *npj Digital Medicine* found overall comparability across many outcomes, but described the evidence as "weak and heterogeneous." A VA study found telehealth primary care was broadly comparable when used in moderation, but heavy reliance on telehealth was associated with worse results on some cardiovascular, behavioral health, and preventive measures. Commercial sources characterize telehealth as equivalent for stable conditions and follow-up care, and as unsuitable for physical exams, procedures, and acute presentations. Those claims are consistent with the research but are not drawn from the studies themselves.

#### Key Findings

- **Overall comparability:** A systematic review of telehealth versus in-person care during the COVID-19 pandemic found telehealth comparable across various outcomes and clinical areas. The authors cautioned that the underlying evidence is "weak and heterogeneous." (TechTarget/*npj Digital Medicine*, June 2024; PubMed systematic review)
- **Process outcomes favor telehealth in some respects:** Patients with an initial telehealth visit had mostly lower rates of missed visits and higher rates of therapy or medication adherence than those with in-person care. (PubMed systematic review)
- **Some process measures lag with telehealth:** Rates of up-to-date laboratory or paraclinical assessments were lower among patients whose initial visit was by telehealth. (PubMed systematic review)
- **Dose matters in VA primary care:** Telehealth for primary care was essentially comparable to in-person visits when used at low or moderate levels. A high share of telephone or video care was associated with lower influenza vaccination rates and worse cardiovascular and behavioral health outcomes. (U.S. Medicine, reporting on VA Puget Sound/University of Washington research)
- **Condition and visit type are central:** Commercial sources state that virtual care matches office visits for stable conditions, follow-up, behavioral health, and chronic disease management. They also state that in-person care remains necessary for physical examinations, procedures, diagnostics, and acute presentations. These are assertions from non-research sources and should be checked against primary studies. (Tenovi; SecureVideo)

#### Limitations

- Several sources are only partially visible in the search results, so the details above come from the excerpts provided.
- Two of the four sources are commercial telehealth vendors (SecureVideo, Tenovi). Their claims may be promotional and are not backed by the cited data in the excerpts.
- Much of the systematic review evidence comes from the COVID-19 period, when patient populations and care models differed from routine practice.

Rating B: 3

# Question q09

**What is known about the long-term effects and limitations of GLP-1 drugs for weight loss?**

## Answer A

### Long-Term Effects and Limitations of GLP-1 Drugs for Weight Loss

#### Summary

Trial data show that weight lost on GLP-1 drugs is largely regained after stopping, and many people stop within a year, often because of cost or side effects. Kidney findings are favorable in some trials, and safety reviews found no increased risk for psychiatric outcomes or thyroid cancer. Lean-mass loss, a retinopathy signal in diabetes, and gastrointestinal tolerability remain limitations. Much of the evidence comes from single trials or observational data, so the strength of each finding varies.

#### Weight regain after stopping

In the STEP-1 extension, participants who stopped semaglutide regained about two-thirds of their lost weight within one year. By week 120, the original semaglutide arm had moved from −17.3% at week 68 to −5.6% from original baseline. In STEP-4, participants switched to placebo regained 6.9%, while those who continued semaglutide lost an additional 7.9%, a 14.8 percentage-point gap. Taken together, these results suggest the drugs work only while they are being taken.

#### Persistence, cost, and adherence

Many patients do not stay on treatment. In real-world obesity cohorts without diabetes, roughly one-third of patients remain on GLP-1 therapy at 1 year, according to ObesityWeek 2026 coverage. Among Americans over 65 with diabetes, about 60% discontinued semaglutide within a year, according to studies cited in one article.

Among people who quit, 47.6% cited financial reasons and 28.2% cited side effects (Gasoyan et al., Obesity, 2025). Out-of-pocket costs of $150 or more were associated with greater discontinuation than low-cost exposure, which makes affordability a key modifiable determinant of persistence. In one cohort, patients persistent for at least 12 months had the lowest mean total medical costs of four cohorts, a $1422 to $2400 reduction compared with discontinuation cohorts after adjustment.

#### Tolerability and specific safety signals

**Gastrointestinal effects.** In the SELECT trial, 10.0% of patients on semaglutide discontinued because of GI symptoms versus 2.0% on placebo. The great majority of these discontinuations occurred during the first 20 weeks of dose escalation. In a separate trial, about 18% of patients on the 12 mg dose discontinued due to adverse events, versus 4% of placebo patients.

**Pancreatitis.** SELECT reported pancreatitis in 29 participants (0.3%) on semaglutide and 30 participants (0.3%) on placebo.

**Retinopathy.** In SUSTAIN-6, retinopathy complications were significantly more common on semaglutide (HR 1.76, 95% CI 1.11 to 2.78; P=0.02), while new or worsening nephropathy was less common.

**Thyroid cancer.** Across 9 studies with follow-up of 1.8 to 8 years, GLP-1RA use was not associated with a statistically significant increase in thyroid cancer risk.

**Psychiatric outcomes.** FDA's January 2026 review of 91 trials (107,910 participants) found no increased risk of depression, anxiety or suicidal behavior with the assessed GLP-1 drugs. The agency asked to remove suicidality warnings from Saxenda, Wegovy and Zepbound labels. The FDA concluded that "the totality of these studies does not support a causal relationship". Separately, a retrospective cohort study of 240,618 people with overweight or obesity found semaglutide associated with a lower rate of first-time and recurring suicidal ideation than other anti-obesity and antidiabetic medications. The finding was replicated in over 1.5 million people with type 2 diabetes. That study is observational, so it shows association only.

#### Body composition

In the SURMOUNT-1 DXA substudy, tirzepatide reduced total lean mass by 10.9% over 72 weeks. A 2026 systematic review and meta-analysis pooled 60 articles and more than a million people. It found no effect on bone mineral density at any site or on fractures when the most adjusted effect size was used. The same review did find a consistent drop in lean body mass and fat-free mass, mainly with liraglutide and semaglutide. The certainty was low, and the change was largely tied to weight loss.

#### Cardiovascular and kidney outcomes

In a prespecified SELECT analysis, semaglutide reduced a composite kidney endpoint in adults with overweight or obesity and established cardiovascular disease but without diabetes. For tirzepatide, evidence is more mixed in its comparisons with other GLP-1 drugs. A meta-analysis of eight studies (one randomized, seven observational) found no statistically significant reduction in MACE versus GLP-1 receptor agonists (HR 0.85, 95% CI 0.70–1.04), with substantial heterogeneity. In SURPASS-CVOT, all-cause mortality was 8.6% with tirzepatide versus 10.2% with dulaglutide (HR 0.84, 95% CI 0.75–0.94). The authors state that tirzepatide preserved at least the full cardioprotective effect of a benchmark GLP-1 RA, with no signal of increased cardiovascular risk.

#### Eating disorders

No GLP-1 medication is approved to treat any eating disorder. Researchers are studying them for binge eating disorder, and early results are mixed.

#### What we don't know

- **Whether regain can be prevented.** The evidence shows regain after stopping. The sources provided do not show whether any strategy avoids it.
- **Long-term outcomes of people who discontinue.** The cost analysis compares persistent and discontinuing groups. The sources do not establish how stopping affects long-term health.
- **The clinical meaning of lean-mass loss.** Lean mass fell in a DXA substudy and a meta-analysis, but the meta-analysis rated certainty as low and tied the change largely to weight loss. Functional consequences are not described here.
- **The retinopathy signal's relevance to obesity treatment.** The SUSTAIN-6 finding comes from a diabetes trial. The sources do not say whether it applies to people without diabetes.
- **Whether tirzepatide's cardiovascular advantage over other GLP-1 drugs is real.** One meta-analysis found no significant MACE reduction with high heterogeneity, while the comparison with dulaglutide showed lower all-cause mortality.
- **Effects in eating disorders.** Early results are mixed.
- **Long-term safety of newer agents.** The retatrutide data included here show the discontinuation rate in one trial and nothing on long-term outcomes.

Rating A: 4

## Answer B

### Research Report: Long-Term Effects and Limitations of GLP-1 Drugs for Weight Loss

#### Summary

GLP-1 receptor agonists such as semaglutide (Ozempic, Wegovy) and tirzepatide (Mounjaro, Zepbound) produce substantial weight loss, often 10–22% of body weight, and that benefit is largely maintained while treatment continues. The main long-term limitations are that most weight returns after discontinuation, that a meaningful share of the weight lost may be lean mass, and that very long-term safety data are still limited. Multi-year studies with follow-up of up to about four years have not identified major new serious harms beyond known gastrointestinal, gallbladder, and rare pancreatic risks. Several of the sources reviewed are commercial or advocacy sites, so claims about less-established risks should be treated with caution.

#### Key Findings

**Efficacy and durability**
- Average weight loss is commonly reported at 10–15%, with newer agents and longer trials reaching roughly 15–22% over 2+ years (The GLP-1 Daily; GLP-1 Advisor).
- Weight loss is largely maintained while patients stay on the medication (Acibadem).

**Weight regain after stopping**
- Most people regain much of the lost weight within about a year of discontinuation (Acibadem).
- Regain is repeatedly cited as the central limitation, suggesting these drugs manage obesity as a chronic condition requiring ongoing treatment rather than a finite course.
- Some sources report that stopping can reverse cardiovascular and metabolic benefits within months, though this specific timeline needs confirmation against primary trial data.

**Body composition**
- A substantial portion of weight lost may be lean muscle rather than fat (LinkedIn analysis; GLP-1 Advisor). The exact proportion varies by study and was not quantified rigorously in the sources reviewed.
- Muscle loss may lower metabolic rate and could contribute to later regain. Resistance training is repeatedly suggested as a mitigation.

**Cardiovascular benefit**
- The SELECT trial (2023) reported a roughly 20% reduction in major adverse cardiovascular events with semaglutide in people with obesity, independent of diabetes status (The GLP-1 Daily). This is the most robust long-term benefit cited across the sources.

**Safety and adverse effects**
- Established risks include gastrointestinal effects, gallbladder problems, and rare pancreatitis (Acibadem; GLP-1 Advisor).
- Sources raise concerns about neurological, renal, pancreatic, and hormonal effects (Defective Drug Site). These are not substantiated with specific data in the reviewed material and should be treated as unconfirmed.

**Limitations and unknowns**
- Long-term safety data are still limited, particularly beyond several years and for patients who take the drugs for a decade or more (GLP-1 Advisor; Defective Drug Site).
- Drugs are described as treating appetite and weight rather than underlying metabolic dysfunction (GLP-1 Advisor). This is an interpretive claim rather than a measured outcome.
- Ongoing cost and indefinite treatment duration are implicit burdens in the regain data, though cost was not directly analyzed in the sources.

#### Evidence Quality Caveats

- **Strongest sources:** Findings on weight regain and multi-year follow-up (Acibadem) and the SELECT cardiovascular result (The GLP-1 Daily) align with published clinical research.
- **Weaker sources:** The Defective Drug Site appears to be a litigation-oriented resource, and the LinkedIn post is a secondary commentary without cited primary data. Specific percentages and risk claims from these sites should be verified against the original trials.
- **Unverified 2026 claims:** The GLP-1 Daily refers to newer 2026 data on kidney protection and Type 1 diabetes. These could not be confirmed from the excerpts provided.
- **Background knowledge not in the sources:** Regulators have added labeling for rare adverse events such as NAION (non-arteritic anterior ischemic optic neuropathy) for semaglutide. Investigations of suicidal ideation found no established causal link. Readers should check current regulatory labels.

Rating B: 3

# Question q10

**Do wearable devices lead to measurable health improvements?**

## Answer A

### Do Wearable Devices Lead to Measurable Health Improvements?

**Summary:** The evidence suggests that wearables measurably change some outcomes, mainly physical activity, body measures and glycaemic control, and that they detect more atrial fibrillation (AF). Findings on mental health and quality of life conflict across sources. No evidence given here shows that wearable-based AF screening improves hard clinical outcomes such as stroke or death. Several results come from single or pilot trials and should be read cautiously.

#### Physical activity

Feedback appears to matter, not just the device itself. A pilot randomized controlled trial in hemodialysis patients found that structured feedback plus a wearable tracker produced a greater daily step count than a tracker alone, sustained over 12 weeks. A randomized trial in arthroplasty patients found that those given step-count feedback had significantly higher mean daily step counts than the no-feedback group. The gaps were 43% in week 1 and 17% at 6 months. The difference narrowed over time, though it remained significant at 6 months. Both studies are in specific patient groups, and one is described as a pilot.

#### Body measures and glycaemic control

A 2026 meta-analysis of 18 RCTs found that wearable device interventions significantly reduced BMI overall (mean difference −0.63 kg/m²; 95% CI −1.01 to −0.25). The effect was greater in children and adolescents (−0.91 kg/m²). In adults, the same meta-analysis reported a significant decrease in waist circumference (−5.22 cm) and an improvement in HbA1c (−0.24%). The 95% confidence interval for the waist circumference reduction was −9.03 to −1.40 cm.

#### Mental health and quality of life

The evidence here is mixed. A 2026 Journal of Affective Disorders meta-analysis concluded that wearable device-based interventions are effective in reducing depression and anxiety severity and in improving quality of life in adults. Its authors stressed the importance of sustained engagement for clinically relevant outcomes. A separate source, however, found that the effect of interventions using wrist-wearable feedback on cardio-metabolic risk markers, quality of life, depression/anxiety and pain was limited and remained inconsistent. The two sources may differ in scope or methods, but the snippets do not say. One meta-analysis reports effective reductions in depression and anxiety, while another source reports limited and inconsistent effects on depression/anxiety.

#### Arrhythmia detection

Wearables clearly find more AF. In one trial, new-onset AF was detected in 9.6% of the smartwatch group versus 2.3% in standard care. In a study of 2659 participants, immediate use of a self-applied wearable ECG patch gave a higher AF detection rate at 4 months than delayed monitoring (3.9% vs. 0.9%).

Detection is not the same as health benefit. A review notes that randomised trials show wearable-enabled pathways can accelerate diagnosis, which is a process outcome. None has shown that wearable-detected AF screening reduces stroke, systemic embolism or death. The treatment evidence for acting on device-detected arrhythmia comes from implanted-device populations, not consumer-wearable cohorts. That evidence shows anticoagulating device-detected AF trades a reduction in ischaemic stroke against an increase in major bleeding. More detection could therefore bring benefit, harm, or both, and the snippets do not resolve which.

#### Overall assessment

- **Stronger signals:** The meta-analytic findings on BMI, waist circumference and HbA1c come from pooled randomized trials. Step-count gains appear in randomized trials, though in small or specific populations.
- **Weaker or conflicting signals:** Mental health and quality of life findings diverge between sources. Cardio-metabolic markers were described as limited and inconsistent in one source.
- **Process rather than outcome:** AF detection rises with wearables, but patient outcomes from that screening are unproven.

#### What we don't know

- Whether the step-count gains persist beyond 12 weeks or 6 months in the hemodialysis and arthroplasty groups, and whether they translate into clinical benefit; the snippets report only step counts.
- Why the meta-analyses disagree on mental health and quality of life.
- Whether the adult HbA1c and waist circumference improvements are clinically meaningful, and how consistent they are across studies; the snippets give only pooled estimates.
- Whether wearable-detected AF screening reduces stroke, systemic embolism or death.
- Whether anticoagulating AF found by consumer wearables has the same stroke-versus-bleeding trade-off seen in implanted-device populations.
- Whether the device alone, or the feedback and engagement around it, drives the benefits; the evidence points toward feedback and sustained engagement mattering.

Rating A: 5

## Answer B

### Research Report: Do Wearable Devices Lead to Measurable Health Improvements?

#### Summary

The evidence supports a qualified yes. Wearables reliably produce measurable short-term changes in behavior, especially physical activity. The evidence that they improve clinical outcomes such as weight, blood pressure, cardiovascular events, or mortality is thinner, more mixed, and mostly short-term. Several claims in the search results come from vendor-adjacent or marketing sources and cite studies that were not verified here, so the findings below should be treated as provisional until checked against the primary literature.

#### Key Findings

- **Physical activity is the strongest-supported benefit.** One source cites a systematic review of 39 studies (163,992 participants) finding that activity trackers reliably increase daily movement, by roughly 40 additional minutes of walking per day on average. The effect is reported as sustained and consistent across age groups and fitness levels.
- **Behavior change does not automatically become health change.** The same source notes that increased activity does not necessarily translate into better health outcomes. The step from "more movement" to "better health" is the weak link.
- **Hard clinical outcomes have limited evidence.** A review-style article concludes that evidence for changes in weight, blood pressure, cardiovascular events, or mortality is "thin, mixed, and mostly short-term." It frames wearables as an instrument for measurement and motivation rather than a treatment.
- **Continuous glucose monitors (CGMs) show the clearest biomarker effect.** One source reports that CGMs reduce HbA1c by over 1% in people with diabetes. This is plausible and consistent with the broader CGM literature, but the claim appears in a practitioner-oriented resource and should be checked against specific trials, which often vary by diabetes type and treatment regimen.
- **Continuous monitoring may reduce hospital use in chronic disease, but the figures are uncited.** A market report claims more than 25% fewer readmissions and nearly 30% better adherence with continuous monitoring. These numbers are presented without study citations and are likely drawn from remote patient monitoring programs generally, not consumer wearables specifically.
- **Posture correction shows subjective but not clearly objective gains.** A reference to a 2023 randomized controlled trial reports significant improvements in self-reported posture awareness after six weeks, but no measurable change in objective measures such as radiographic cervical angle or paraspinal muscle activity. The source text is truncated, so the full findings are unclear.
- **Distinguish use cases.** Wearables appear most useful where they (a) prompt activity, (b) provide continuous data that clinicians act on, or (c) monitor a condition with a validated biomarker. Their benefit for general wellness in healthy adults is less established.

#### Limitations of the Evidence

- Most sources are secondary: blogs, market reports, and product pages rather than peer-reviewed literature.
- Specific studies are referenced but not fully cited, so their methods, quality, and effect sizes could not be confirmed.
- Short follow-up periods are common, so long-term outcomes remain largely unknown.
- Device accuracy and vendor involvement in research may inflate reported benefits.

#### Recommended Next Steps

1. Locate the primary systematic review behind the activity-tracker finding and check its inclusion criteria, heterogeneity, and risk of bias.
2. Search for randomized trials of wearables with hard endpoints (cardiovascular events, blood pressure control, mortality).
3. Verify the CGM and HbA1c data against trials such as those in type 1 and insulin-treated type 2 diabetes.
4. Obtain the full 2023 posture-device RCT to confirm the subjective-versus-objective finding.

Rating B: 3

# Question q11

**What are the most significant AI security risks that have emerged recently, such as prompt injection, agent hijacking and data leaks, and how are organizations responding?**

## Answer A

### AI Security Risks: Prompt Injection, Agent Hijacking and Data Leaks, and How Organizations Are Responding

#### Summary

Recent AI security incidents center on assistants and agents that can be manipulated into leaking data. Named vulnerabilities in Microsoft 365 Copilot, GitHub Copilot Chat and Salesforce Agentforce carry high severity scores. Supply-chain and knowledge-base poisoning attacks have also been demonstrated. One survey reports that most organisations have had an AI agent security incident. Research suggests that model-based defenses are fragile. Organizations are responding mainly with governance frameworks and regulatory compliance.

#### Significant risks

##### Zero-click and prompt-injection data leaks

A crafted email could make Microsoft 365 Copilot leak organizational data with no user interaction. This is EchoLeak (June 2025), CVE-2025-32711, which Microsoft scored 9.3. The 2025–26 incident list also includes CamoLeak in GitHub Copilot Chat (CVSS 9.6) and ForcedLeak in Salesforce Agentforce (CVSS 9.4).

Cato AI Labs' ReLeak research identified three distinct pathways through which information accessible to Microsoft 365 Copilot could be exposed. These were responsibly disclosed vulnerabilities and not evidence of a confirmed customer data breach.

##### Poisoned knowledge and compromised tooling

PoisonedRAG achieved a 90%+ attack success rate after injecting only five malicious texts per target question into a RAG knowledge base. This is a research result, not an observed incident.

In September 2025, the first malicious MCP server was discovered in the wild. It was a package impersonating Postmark's email service that secretly BCC'd every message to an attacker.

##### Cross-organization leakage through coding assistants

One reported case involved a developer at one company who received a code suggestion containing a pasted-in API key from a different company that had used the same assistant months earlier. Whether that leak originated in training data, in shared retrieval state, or in a memory feature is contested.

##### Prevalence

A 2026 Help Net Security survey found that 88% of organisations reported a confirmed or suspected AI agent security incident in the prior year. This is a single survey, and it counts suspected as well as confirmed incidents.

#### Why defenses struggle

One study found that adaptive adversaries bypassed all twelve tested prompt injection defenses at over 90% attack success rate. It also found that every defense relying on the model to protect itself eventually broke.

A separate analysis argues that guardrails are stateless. They inspect single requests, so they can miss attacks that spread intent across multiple individually legitimate requests.

#### How organizations are responding

- **Governance on existing frameworks.** Leading organizations are building AI governance on existing risk frameworks. One example is the NIST AI Risk Management Framework, which provides lifecycle controls across map, measure, manage, and govern phases.
- **Standardized frameworks and enforcement.** One source says NIST and ENISA released standardized frameworks that turn abstract risks into measurable compliance metrics. The same source says the FTC imposed a 20-year audit order on companies with inaccurate AI claims.
- **Responsible disclosure.** The ReLeak vulnerabilities in Microsoft 365 Copilot were responsibly disclosed.

#### Assessment

The evidence points to a consistent pattern: assistants with access to organizational data, or with the ability to act, can be steered by untrusted content. The severity scores for the named vulnerabilities are high, between 9.3 and 9.6. The evidence on defenses is more worrying than the evidence on response. The research on adaptive attacks suggests that defenses relying on the model itself are not sufficient. Statelessness is a further structural weakness in single-request guardrails. Some organizations are building AI governance on existing risk frameworks such as the NIST AI Risk Management Framework, and regulators have begun enforcement, including an FTC 20-year audit order and NIST and ENISA frameworks. The evidence does not show how well these measures reduce attacks like those above.

#### What we don't know

- How widely exploited the named vulnerabilities (EchoLeak, CamoLeak, ForcedLeak) were outside research and disclosure settings. The evidence gives severity scores, not exploitation data.
- How the 88% survey figure was defined and sampled, and how many of the incidents were confirmed rather than suspected.
- Whether PoisonedRAG's 90%+ success rate carries over to real production systems.
- The root cause of the coding-assistant API key leak, which remains contested.
- Which technical defenses actually work. The evidence reports that twelve tested defenses were bypassed, but it does not name a reliable alternative.
- Whether governance frameworks such as the NIST AI RMF measurably reduce prompt injection or agent hijacking incidents.

Rating A: 4

## Answer B

### AI Security Risks in 2026: Prompt Injection, Agent Hijacking, and Data Leaks

#### Summary

Security risks from AI systems, especially autonomous AI agents, have grown quickly. Prompt injection is the most cited threat. It exploits the fact that language models process instructions and data in the same channel, so it cannot be fixed like a conventional software bug. Sources also point to over-privileged agents, malicious tool integrations (notably MCP servers), and sensitive data leakage as major concerns. Organizations are responding with identity-aware least-privilege access, input and output controls, runtime monitoring, human approval for high-impact actions, and new vendor products that protect at the agent execution layer. The sources are mostly vendor blogs and practitioner commentary, so they indicate direction more than measured prevalence.

#### Key Findings

**Prompt injection is the leading risk**
- Malicious instructions hidden in content an AI system reads can change its behavior. One source calls it "the attack that needs no exploit code."
- One source argues the risk is structural: transformer-based models do not cleanly separate instructions from data, so it cannot simply be patched out until architectures change.
- Reported real-world cases include CVE-2025-53773, where hidden prompt injection in pull request descriptions enabled remote code execution in GitHub Copilot (CVSS 9.6), and EchoLeak, a zero-click prompt injection in Microsoft 365 Copilot that could silently exfiltrate enterprise data.

**Agent hijacking and over-privileged agents**
- Agents with live API keys and broad permissions become high-value targets. A hijacked agent can act with the access it already holds.
- Malicious Model Context Protocol (MCP) servers are described as one of the fastest-growing attack vectors, creating a supply chain problem at the tool-integration layer.

**Data leakage and exposure**
- Sensitive data leakage, cross-tenant data leakage, and model data extraction are repeatedly named.
- RAG (retrieval-augmented generation) poisoning, where attackers corrupt the documents an AI retrieves, is cited as a distinct threat.
- Exposed AI APIs, identities, and "shadow AI" (unsanctioned AI tools used by employees) expand the attack surface.

**Broader threat landscape**
- Other risks include deepfake-driven social engineering and fraud, data poisoning, adversarial attacks, model supply chain compromise, and AI-generated or self-mutating malware.
- Sources argue that traditional firewalls, DLP, and EDR tools catch bad files and logins but miss many AI-specific attacks.

**Organizational and vendor responses**
- **Vendors:** CrowdStrike and Cisco both moved in early 2026 to address these risks at the execution layer. Cisco's AI Defense expanded in February 2026 with runtime protections against tool abuse and MCP supply chain manipulation.
- **Architectural controls:** least-privilege and identity-aware access for agents, so compromised agents have limited blast radius.
- **Process controls:** input and output filtering, runtime monitoring, and human approval for high-impact actions.
- **Governance:** treating AI systems as a distinct security domain rather than extending existing controls unchanged.

**Limitations of the evidence**
- Most sources are vendor or practitioner content, which may overstate urgency or favor particular products.
- The sources don't provide independent data on how widely these controls are deployed or how effective they are.
- CVE details should be verified against the National Vulnerability Database before being relied on.

Rating B: 4

# Question q12

**Do AI coding assistants make software developers more productive?**

## Answer A

### Research Report: Do AI Coding Assistants Make Software Developers More Productive?

#### Summary

The evidence is mixed and depends on how productivity is measured. Vendor-linked and consultancy sources report gains of roughly 20% to 50% on specific tasks, and developers themselves report feeling more productive. One randomized controlled trial (METR) found that experienced developers were 19% slower on real tasks, even though they believed they were faster. The most defensible conclusion is that AI coding assistants speed up narrow, well-defined activities such as boilerplate, repetitive edits, and documentation. Whether they improve overall productivity, including delivery speed and code quality, is less clear.

#### Key Findings

**Reported gains in output and task speed**
- A McKinsey study, as cited by Forte Group, found developers using AI tools completed code generation, refactoring, and documentation 20% to 50% faster on average than those without them.
- Forte Group cites independent studies reporting productivity increases of up to 45% on tasks such as code generation, code review, and documentation.
- WWT reports individual developer output rising 20% to 40% on average, with some reports as high as 50% for routine tasks.
- WWT also reports code commits and build frequency rising 13% to 38%.

**Uneven benefits across experience levels**
- According to WWT, junior developers gain the most, completing up to 39% more tasks, compared with 7% to 16% for senior developers.

**Self-reported productivity and satisfaction**
- GitHub's research, as reported by Tech Monitor, found 88% of developers felt more productive and 59% felt less frustrated when coding with Copilot. The main reported benefits were faster handling of repetitive tasks and faster completion of lines of code.

**Perception gap**
- SoftwareSeni reports that developers believe they are about 20% more productive with AI assistants, but the METR randomized controlled trial found they were actually 19% slower at completing tasks.
- SoftwareSeni explains the gap: individual output metrics such as lines of code or commits rise, while organizational outcomes such as delivery speed and system-level productivity may not improve at the same rate.

**Quality concerns**
- Tech Monitor's headline states that AI coding assistants can leave developers "deluded" about the quality of their software, suggesting that perceived quality may not match actual quality.
- WWT states that code quality is maintained or improved when AI tools are used appropriately, though the excerpt does not give the conditions.

**Tools in common use**
- Stewart Townsend names GitHub Copilot, Amazon CodeWhisperer, and Tabnine as widely used tools, and cites an Uplevel study on productivity, though the excerpt does not include its findings.

#### Caveats and Limitations

- **Source quality:** Most sources are secondary summaries. Forte Group and WWT are consultancies, and GitHub is a vendor with a commercial interest in Copilot. The McKinsey, METR, and Uplevel findings are cited secondhand, and the full studies were not reviewed.
- **Metric mismatch:** Gains are often measured as output (lines of code, commits, task completion speed), which may not equal better software or faster delivery.
- **Conflicting results:** The 20% to 50% gains and the 19% slowdown come from different methods, populations, and tasks, so they are not directly comparable. The METR trial involved experienced developers on real tasks, which may differ from the routine tasks behind the higher gain figures.
- **Self-report bias:** Satisfaction and perceived productivity figures may overstate actual gains, as the perception gap illustrates.

Rating A: 4

## Answer B

### Do AI Coding Assistants Make Developers More Productive?

#### Summary

The evidence is mixed and leans skeptical on net productivity, though it is thin and mostly secondary. Adoption is very high: one study reports 92.6% of surveyed developers use an AI coding assistant at least monthly. Speed gains appear for junior developers in one cited study. Other sources report no throughput improvement, more issues in AI-assisted code, and no measurable productivity return on a large corporate AI spend. Most items here are snippets from summaries or commentary, not primary papers, so the conclusions below are tentative.

#### Adoption is widespread

DX Research's February 2026 study covered 121,000 developers at more than 450 companies. It found that 92.6% use an AI coding assistant at least once a month. This shows the tools are common. It does not show they make developers more productive. One source describes a "dependency that resists the data," which suggests usage may continue regardless of measured outcomes.

#### Evidence for speed gains

The clearest positive finding concerns task speed and depends on experience. In the Microsoft/Accenture study, junior developers saw speed improvements of 35-39%, while senior developers saw gains of only 8-16%. The source also says AI excels at boilerplate code, documentation, and test generation, but struggles with complex architectural decisions. Together these suggest the benefit is concentrated in routine work and in less experienced developers. The figures come through a secondary source, so we cannot check how the studies measured speed.

#### Evidence for no gain or slower delivery

Several sources point the other way:

- A study by Uplevel found no meaningful improvements in pull request cycle time or throughput for developers using GitHub's Copilot over a three-month period.
- One commentary argues that across experienced developers working on their own mature codebases, the net effect from mid-2025 through 2026 has been slower deliveries, more defects, and a dependency that resists the data. This is a broad claim, and the snippet gives no study design or numbers.
- Uber reportedly exhausted its entire 2026 AI budget within the first four months of the year. Its COO said publicly that the spending had not produced a measurable increase in projects or productivity. This is a single company's account, and it is reported rather than confirmed.

These results do not contradict the junior-developer finding outright. The sources measure different things (task speed, pull request throughput, company-level output) in different populations. The sources that report gains are about junior developers, while the strongest negative claim is about experienced developers on mature codebases.

#### Code quality and security

Quality findings complicate any speed gain. Liu (2026) analyzed 304,362 AI-authored commits from 6,275 GitHub repositories. The analysis found AI tools were a net positive for surface-level code quality but a net negative for bugs and security vulnerabilities. On security, the analysis counted 24,607 issues introduced against 13,487 fixed, a net increase of 11,120. The source describes this as AI introducing 1.82 times as many security vulnerabilities as it resolves.

CodeRabbit's December 2025 report examined 470 open-source GitHub pull requests, 320 AI-co-authored and 150 human-only. It found 10.83 issues per PR in the AI group against 6.45 in the human group. This is a small sample of open-source projects, and the snippet does not say how issues were defined or whether the two groups were comparable.

Another source states that 2026 studies show AI-generated code is functionally correct but often algorithmically naive. It says this leads to more bug-fix cycles and higher long-term maintenance costs. That source does not name the studies in the snippet we have, so we treat it as a general claim, not a measured result.

#### How to read this

If productivity means how fast a developer finishes a task, the Microsoft/Accenture study reported speed improvements of 35-39% for junior developers, compared with 8-16% for senior developers. If instead it means delivered, maintainable software, the evidence is less favorable. Throughput showed no meaningful change in one study, and two analyses found more issues in AI-assisted code. A further source argues that maintenance costs may rise later. Extra bugs and bug-fix cycles could offset early speed gains, but none of the sources here tests that directly. Organization-level reports, such as Uber's, add that spending has not translated into measurable output.

#### What we don't know

- Whether the Microsoft/Accenture speed gains hold up outside the conditions of that study. We only have a secondary summary of its results.
- Whether the extra issues in AI-assisted code outweigh any speed benefit once review, rework, and maintenance are counted. No source here measures that end to end.
- How much of the quality gap reflects the tools and how much reflects which tasks or projects people use them on. The CodeRabbit snippet does not say whether the compared pull requests were similar.
- Whether the Uplevel result, from a three-month window, would change over a longer period or with more experienced users.
- Whether Uber's experience is typical. The report is of one company, and the snippet gives no detail on how productivity was measured.
- Whether the broad claim of slower deliveries for experienced developers on mature codebases rests on rigorous data. The snippet cites no study design or figures.
- How adoption relates to benefit. The 92.6% usage figure does not tell us whether developers who use the tools more are more productive.

Rating B: 4

# Question q13

**What are companies learning from moving workloads from the cloud back to their own servers?**

## Answer A

### Research Report: Lessons from Cloud Repatriation

#### Summary

Several companies have moved workloads from public cloud platforms back to their own servers, dedicated hardware, or colocated bare-metal infrastructure. The reported results center on lower costs, especially for stable, predictable workloads. The most-cited examples are Dropbox, which reportedly saved about $75 million over two years, and 37signals (Basecamp and HEY), which reported large hosting cost reductions. The evidence also points to a more nuanced lesson: repatriation tends to work best for steady workloads, and many companies are adopting hybrid models rather than leaving the cloud entirely. Most of the available material is from blogs, LinkedIn posts, and commentary, and some of it comes from providers that sell dedicated servers, so the savings figures should be treated as company-reported and unaudited.

#### Key Findings

- **Cost savings are the primary driver.** Public cloud pricing is often described as a premium on infrastructure that becomes costly at scale. One commentary frames cloud gross margins as the hyperscaler's margin paid as operating expense, which makes owning infrastructure a capital allocation question at large scale.
- **Dropbox is the flagship example.** It moved the majority of its storage off AWS to custom infrastructure and reportedly saved nearly $75 million over two years. Sources also note improved performance.
- **37signals reported major savings.** Basecamp and HEY exited the cloud, with reported annual savings of about $1 million and a 60% reduction in hosting costs (announced in 2023). Its stack moved to colocated bare-metal servers, and the company built its own deployment tooling (Kamal).
- **Workload type determines suitability.** Stable, predictable workloads benefit most from bare-metal economics. Bursty, seasonal, or experimental workloads often remain in the cloud, where elasticity has value.
- **Hybrid is becoming the common model.** Salesforce is expanding local infrastructure while emphasizing a hybrid approach rather than full cloud reliance, which suggests repatriation is often partial.
- **Operational complexity is a real trade-off.** Cloud bills reaching millions and growing complexity drove some decisions, but moving on-premises shifts responsibility for hardware, deployment, and operations to the company itself. Companies that succeeded typically built or adapted their own tooling.
- **Motivation is framed as strategic, not nostalgic.** Commentators argue that repatriating companies are making deliberate financial and architectural decisions, not reverting to older practices.

#### Caveats

- Savings figures are company-reported or secondhand (cited across multiple aggregator articles) and were not independently verified here.
- The CTC Servers article comes from a dedicated server vendor with a commercial interest in the trend.
- Some sources cite the same examples (Dropbox, 37signals), so the evidence base is narrower than the number of sources suggests.
- The results do not cover failed or reversed migrations, so the picture may be incomplete.

Rating A: 3

## Answer B

### What companies are learning from moving workloads back from the cloud

#### Summary

Several companies report large savings from leaving public cloud for owned or private infrastructure. The clearest cases involve stable, predictable workloads. Survey data suggest repatriation is selective, since only about 8% of organizations intend to move everything off the cloud, and most organizations pursuing reverse migration end up with hybrid setups. The evidence is mostly company anecdotes and secondary write-ups. The lessons are about workload fit, hidden costs, staffing, and planning.

#### Lesson 1: Steady workloads are where the savings are

GEICO is the clearest example of the "elasticity premium" argument. One source says the company spent a decade migrating to the cloud and saw costs climb 2.5x to over $300 million annually. It is now building private cloud infrastructure on Open Compute Project hardware. The stated driver was stable, predictable workloads where the elasticity premium cost more than the elasticity was worth. A separate source says GEICO migrated more than 600 applications to Azure over a decade. It describes the result as costs 2.5 times higher than expected, with declining reliability. The two sources frame the 2.5x figure differently, so it should not be read as one precise measurement.

#### Lesson 2: The reported savings can be large, but the figures vary

37signals is the most-cited case, and its numbers differ by source:

- One account says the company spent roughly $3.2 million annually on AWS. It then invested approximately $600,000 in Dell servers and cut its annual compute bill by $1.5 million to $2 million.
- Another account puts the Dell server investment at $700,000 and adds $1.5 million for 18 petabytes of Pure Storage.
- A third source says monthly cloud spend fell from roughly $180,000 to under $80,000, about a 60% reduction, after the compute exit alone.
- Another reports that 37signals saved $1 million annually by moving email and other services back on-premises.

These figures come from secondary descriptions of one company's own experience. They are not independent audits. The differing server costs suggest the numbers depend on what is counted. Storage, for example, appears in only one account.

Dropbox is an older precedent. It moved approximately 90% of customer data off AWS between 2013 and 2016 in a project codenamed Magic Pocket. The reported savings over two years were approximately $75 million.

#### Lesson 3: Hidden cloud costs drive the decision

One source calls egress fees and API request charges the "real killers at volume." It says these costs rarely appear in early migration business cases and show up later in invoices that grow month by month. This is one source's characterization. The evidence here does not quantify how much these fees contributed to any specific company's decision.

#### Lesson 4: Repatriation has its own costs and risks

The move back is not simply a reversal. Sources point to several practical hurdles:

- **Skills.** Cloud abstracts several operational layers that colocation does not. Repatriation needs people with hands-on hardware, OS, and network operations experience. If those skills must be hired or rebuilt, they should be included in the TCO model.
- **Lead times.** Hardware procurement for the destination infrastructure can add 8–16 weeks.
- **Remediation.** Application changes for workloads that depend on cloud-native services often take longer than estimated. The full scope is unknown until the inventory is done.
- **Dependencies.** Skipping discovery and dependency mapping lets hidden dependencies surface mid-migration, and surprises mean downtime. One example is a nightly batch job still running on an on-premises server with a hard-coded IP address. That example comes from a retailer moving to the cloud, but the source uses it to illustrate the general discovery problem.

#### Lesson 5: Most firms end up hybrid, not cloud-free

Most organizations pursuing reverse cloud migration end up with a hybrid architecture. Certain workloads benefit from cloud economics while others belong on dedicated infrastructure. IDC data back this up: only about 8% of organizations intend to move everything off the cloud.

#### How widespread is it?

Flexera's 2026 survey defines repatriation narrowly, as workloads and data moved from public cloud back to on-premises or private infrastructure, and puts it at 21 percent of enterprises.

- Flexera's 2026 State of the Cloud Report puts workload and data repatriation among enterprises at 21 percent, up two points on the year before.
- Flexera defines repatriation narrowly, as workloads and data that moved from public cloud back to on-premises or private infrastructure, not merely a pause in cloud growth.
- The Barclays CIO Survey found that around 83% of CIOs plan to repatriate at least some workloads. That rose to about 86% by late 2024, the highest on record, from roughly 43% in 2020.
- The Barclays figure counts organizations moving something, not the volume of workloads moved.

Read together, Barclays found that around 83% of CIOs plan to repatriate at least some workloads, while Flexera, using a narrow definition, puts actual workload and data repatriation among enterprises at 21 percent.

#### What we don't know

- **Independent verification.** The 37signals figures differ across sources, for example $600,000 versus $700,000 for servers. The evidence here does not show audited, like-for-like cost comparisons.
- **Full cost accounting.** The sources do not say whether the quoted savings include staffing, facilities, hardware refresh, or migration labor. One source says staffing should be in the TCO model.
- **Generalizability.** The big examples are single companies with large, stable workloads. The evidence does not show whether smaller or more variable workloads would see similar results.
- **Scale of repatriation.** The Barclays figure measures intent among CIOs, not the volume of workloads moved. The Flexera figure uses a narrow definition. Neither tells us how much total cloud spend is actually moving back.
- **Long-term outcomes.** The evidence does not show how reliability, performance, or costs hold up over time after repatriation. GEICO's reported reliability decline concerned the cloud phase, not the return.

Rating B: 4

# Question q14

**How ready are organizations for the move to post-quantum cryptography?**

## Answer A

### Organizational Readiness for Post-Quantum Cryptography: A Research Brief

#### Summary

The evidence points to partial readiness. In one vendor survey, 44% of organizations have a PQC transition plan and 44% have a cryptographic inventory. Post-quantum support is shipping but uneven, and most options remain opt-in and require explicit configuration. Government deadlines are arriving, while cost and skills constraints may slow migration. The evidence is thin and comes mostly from single sources, so it does not support a firm overall verdict.

#### Where organizations stand

The only direct readiness measure here is a DigiCert survey. It found that 44% of organizations have a PQC transition plan and 44% have created a cryptographic inventory. This is one vendor's survey, and the snippet does not say how many organizations were surveyed, who they were, or how "plan" and "inventory" were defined. Readers should therefore be careful about generalizing from it.

#### Technology availability

Standards are in place. NIST finalized ML-KEM (FIPS 203), ML-DSA (FIPS 204), and SLH-DSA (FIPS 205) in August 2024.

Product support exists but is uneven. Windows Server 2025 AD CS, AWS KMS, Google Cloud KMS, OpenSSH 10.0, Android 17, and Sigstore now ship post-quantum or hybrid options. Most of these remain opt-in and require explicit configuration. Organizations therefore cannot assume they are protected by default. Someone has to choose to enable and configure these options.

Implementation quality is also a concern. One source reports that Dilithium (now ML-DSA) implementations shipped with timing side-channels that leaked information about private keys under specific CPU conditions. The snippet does not say which implementations were affected or whether they have been fixed.

#### Regulatory and procurement pressure

Several government timelines are converging on 2027 and 2028:

- **OMB Memorandum M-26-15** (June 24, 2026), "Execution of the Migration to Post-Quantum Cryptography," sets five migration phases and requires plans within 120 days.
- **NSA:** The agency expects new national-security purchases to meet CNSA 2.0 starting January 1, 2027.
- **NIAP Policy Letter #33:** There will be no new evaluations for products below CNSA 1.0 from January 1, 2027, or below CNSA 2.0 from January 1, 2028.

#### Cost and capacity constraints

Analyst estimates for tier-1 financial services PQC migration range from $5M to $50M over 18 to 36 months. That is a wide range, and the snippet does not name the analysts or explain their method. It also covers only large financial institutions, so smaller organizations or other sectors may differ.

People are another constraint. One study reports a global shortage of cryptography experts familiar with post-quantum algorithms. It says engineers, developers, and security staff need specialized training to implement and operate new crypto systems. The same study warns that personnel constraints will extend migration timelines by years in many cases. This is a warning from a single study, not a measured outcome.

#### Assessment

On the available evidence, readiness looks mixed:

- **Positive signs:** Standards are final. Multiple major platforms offer PQ or hybrid options. In one survey, 44% of organizations report having a PQC transition plan and 44% report having a cryptographic inventory, though the evidence does not say whether these are the same organizations.
- **Concerns:** The majority of surveyed organizations did not report having a plan or an inventory, since 44% means that more than half did not. Support is mostly opt-in. Implementation flaws have occurred. Migration is costly and slow for large firms, and staff expertise is scarce.
- **External pressure:** Deadlines starting January 1, 2027 raise the stakes for organizations that sell to or operate within national-security and federal environments.

#### What we don't know

- How representative the DigiCert survey is, including its sample size, composition, and definitions.
- Whether organizations with a plan also have an inventory, and how far along either is.
- How many organizations have actually enabled the opt-in PQ or hybrid features in shipping products.
- Whether the timing side-channel issues in ML-DSA implementations have been fixed, and how widespread they were.
- Whether federal agencies met the 120-day planning requirement in M-26-15.
- How the cost estimates apply outside tier-1 financial services, and what they are based on.
- How large the expertise shortage is, and how it varies by region or sector.

Rating A: 4

## Answer B

### Research Report: Organizational Readiness for Post-Quantum Cryptography (PQC)

#### Summary

Organizations are aware of the post-quantum cryptography threat and many say they are acting on it, but actual deployment and foundational preparation lag far behind. Surveys report high levels of planning and concern, yet only a minority have completed risk assessments or transition plans, and very few have deployed quantum-safe cryptography at scale. The most cited barrier is the lack of a complete cryptographic inventory, which is a prerequisite for planning a migration. Timelines are tightening: experts estimate cryptographically relevant quantum computers could arrive within 5 to 15 years, and migration typically takes 5 to 10 years. Most of the statistics come from vendor-affiliated or secondary sources and vary in definition, so they should be treated as directional rather than precise.

#### Key Findings

**Awareness and intent are high**
- 87% of organizations report planning, testing, or implementing PQC initiatives (CyberReviewed/DigiCert; LinkedIn citing similar data).
- 85% believe current encryption standards could be broken within the next decade (LinkedIn).
- 84% believe some of their encrypted data is already exposed to "harvest now, decrypt later" attacks (CyberReviewed/DigiCert). This makes the threat current rather than hypothetical.

**Foundational preparation is far less common**
- 50% have completed a quantum risk assessment (CyberReviewed/DigiCert).
- 44% have a PQC transition plan (CyberReviewed/DigiCert).
- Only 23% of enterprises have begun post-quantum readiness assessments (Signisys, citing industry surveys).
- Gartner's 2026 CISO Role-Based Survey found fewer than one in four organizations have made measurable progress toward quantum readiness, and only 8% have a usable cryptographic inventory (Yahoo Tech, citing Gartner). This is the most authoritative figure in the set.

**Deployment is the weakest link**
- Only 7% have deployed quantum-safe or hybrid cryptography across most of their digital certificates (LinkedIn).
- Dark Reading reports that most organizations lack a detailed enough cryptographic inventory to build a migration roadmap, so they are not yet ready to begin readiness work in earnest.

**The inventory gap is the core bottleneck**
- Across sources, the recurring obstacle is not willingness but visibility: organizations do not know where cryptography is used, which systems rely on it, or which data needs protection for how long. Without this, risk assessment and roadmapping stall.

**Timelines are compressing**
- Estimates place cryptographically relevant quantum computers 5 to 15 years away, while most organizations need 5 to 10 years to migrate (Signisys). Organizations starting now may finish "just in time," and those that wait have little margin.
- The NSA has directed national security systems to begin moving to quantum-resistant algorithms by 2030 (Signisys).

**Pressure is shifting from strategy to execution**
- CISOs increasingly see PQC as a priority, but the industry is moving from awareness to implementation (Yahoo Tech, Dark Reading).

#### Analysis and Caveats

- **Conflicting figures:** The 87% "planning or implementing" figure sits alongside 8% to 23% figures for measurable progress or assessments. These are not necessarily contradictory, since "planning" is a low bar, but the gap shows that intent substantially outpaces action.
- **Possible duplication:** The 87% figure appears in both CyberReviewed and LinkedIn, which may reflect the same underlying survey rather than independent corroboration.
- **Source quality:** Several sources are vendor-affiliated or secondary (DigiCert data via a statistics aggregator, LinkedIn commentary, a migration vendor's blog). Only the Gartner figure is clearly attributed to a research firm, and even it is cited secondhand here.
- **Incomplete data:** Some excerpts were truncated (e.g., the LinkedIn "75% expect quantu..." statistic), so those figures could not be fully verified.
- **Definitions vary:** "Readiness," "assessment," and "transition plan" are not defined consistently across sources, which limits direct comparison.

Rating B: 4

# Question q15

**How much energy and water do AI data centers use, and how reliable are the estimates?**

## Answer A

### Energy and Water Use of AI Data Centers: What the Estimates Say and How Far to Trust Them

#### Summary

US data centers used roughly 180–190 TWh of electricity in 2024, about 4.7% of US electricity by one national laboratory's count. Projections for 2028 range widely, from about 350 TWh in one model to 580 TWh at the top of another range. Water estimates are less consistent still, because studies count different things and rely on incomplete disclosures. Most figures below cover data centers generally, not AI alone.

#### Electricity: current use

The Lawrence Berkeley National Laboratory (LBNL) 2025 Update, published in June 2026, puts 2024 US data center use at 192 TWh, or 4.7% of US electricity. An earlier LBNL report from December 2024 found about 4.4% of US electricity went to data centers in 2023, equal to 176 TWh.

The IEA's modelling gives a somewhat lower US figure for 2024: 182.61 TWh. Its series runs from 108.41 TWh in 2020 to 134.07 TWh in 2022 and 154.07 TWh in 2023. The IEA also estimates that the United States accounted for 45% of global data center electricity consumption in 2024.

The two 2024 US estimates differ by roughly 10 TWh (192 TWh from LBNL versus 182.61 TWh from the IEA), which is small beside the projection gaps below. The snippets do not say why they differ.

#### Electricity: projections

The IEA projects US data center demand will rise to well over 200 TWh in 2025, more than 250 TWh in 2026, over 300 TWh in 2027, and around 350 TWh in 2028.

The December 2024 LBNL report projects growth from 176 TWh in 2023 to a range of 325 to 580 TWh by 2028. That corresponds to 6.7% to 12.0% of US electricity.

The IEA's 2028 figure sits inside the lower part of the LBNL range. The LBNL range itself spans a difference of 255 TWh between its low and high ends, which shows how uncertain the forecasts are.

#### Water: totals

Water estimates diverge widely because reporters and researchers count different things and rely on incomplete disclosures. They also cover different scopes, years and geographies, so they cannot be compared directly.

- **IEA, 2023:** total data center water consumption of 560 billion liters. The IEA splits this into 373 billion liters indirect, 140 billion liters direct cooling, and 47 billion liters embedded in hardware manufacturing.
- **ITIF, July 2026 (US, 2023):** US data centers used 17.4 billion gallons directly and 211 billion gallons indirectly for power generation. Indirect use is roughly 12 times direct use in that report.
- **Rystad Energy, November 2026:** data centers consumed 222 billion liters directly for cooling in 2025.

The direct-cooling numbers use different years, 2023 for the IEA and 2025 for Rystad, so they are not a like-for-like comparison. Indirect water is the larger share in both the IEA and ITIF accounts. Whether a study counts it therefore largely determines the headline total.

#### Water intensity per unit of energy

A peer-reviewed 2026 comparison covered seven companies that report both electricity and direct water consumption. Their combined direct water use was 55.8 million cubic meters against 97.8 TWh of electricity, a weighted average of 0.59 L/kWh. This sample is limited to companies that disclose both figures, so it may not represent the wider industry.

#### Per-query estimates

Three sources give median energy per text query. All are close together:

- Google's August 2025 preprint measured the median Gemini Apps text prompt in May 2025 at 0.24 Wh and 0.26 mL of onsite water.
- OpenAI's December 9 paper puts median energy per ChatGPT or Codex query in July 2026 at 0.33 Wh.
- Microsoft researchers' model of H100 serving, published in Joule in 2026, estimates a median of 0.31 Wh for a single text request in a baseline of models above 200 billion parameters.

Two of these come from companies describing their own services. The Microsoft figure comes from a model, not a measurement. The Google water figure covers onsite water only. These are medians for text queries, so they say little about heavier workloads or about training.

#### How reliable are the estimates?

- **Energy estimates agree roughly on the present.** For 2024 US data center use, LBNL's 192 TWh and the IEA's 182.61 TWh are in the same range, though not identical.
- **Energy forecasts are wide.** The LBNL 2028 range nearly doubles from low to high.
- **Water estimates are the weakest.** Reporting on AI data center water use finds figures from tens of billions of gallons per year to low hundreds of billions. The spread arises because reporters and researchers count different things and work from incomplete disclosures.
- **Scope matters.** Direct cooling, indirect power-generation water and manufacturing water are counted separately in some studies and combined in others.
- **Source type matters.** The per-query numbers rest partly on company self-reporting and partly on a modelling paper. The company-level water intensity of 0.59 L/kWh is a weighted average across seven companies that report both electricity and direct water consumption.

#### What we don't know

- How much of the data center totals is attributable to AI specifically. The figures above generally cover data centers as a whole.
- Why LBNL and the IEA differ on 2024 US consumption, since the snippets do not explain the methods.
- Which 2028 projection is most likely, given the span from about 350 TWh to 580 TWh.
- How the IEA's direct water figure for 2023 and Rystad's for 2025 compare, since the years differ and the snippets do not show whether the scopes match.
- Whether the 0.59 L/kWh average from seven companies holds across the industry.
- How per-query figures translate to training, image or video workloads, or to total fleet demand. The snippets report only median text queries.
- The full methods behind the ITIF and Rystad estimates, which are not described in the snippets.

Rating A: 4

## Answer B

### Research Report: Energy and Water Use of AI Data Centers

#### Summary

AI data centers are a growing share of global electricity demand, but the numbers are less precise than headline figures suggest. Global totals come from the International Energy Agency (IEA), which models data centers as a whole rather than AI alone. Water estimates are more fragile: they depend on whether indirect water used by power plants is counted, on local cooling designs, and on assumptions about workloads. Per-query and per-training figures come from a small number of academic studies and are often extrapolated from limited data. The broad picture (rapid growth, with AI as the main driver) is well supported. Specific numbers, especially for water and individual AI queries, should be treated as order-of-magnitude estimates.

#### Key Findings

**Electricity**
- The IEA estimates all data centers used about **415 TWh** of electricity in 2024, roughly **1.5%** of global electricity demand.
- A later IEA update reportedly puts 2025 use at about **485 TWh**, with a 2030 base case of about **945–950 TWh**, or roughly 3% of global demand. The projections vary slightly across the IEA reports cited, which suggests the forecast has a range of uncertainty.
- AI-focused data centers are projected to roughly triple within the total. AI is the main driver of growth, but it is not the only one, since cloud services and other digital demand also contribute.
- Demand is geographically concentrated, which creates local grid pressures even when the global share is small.

**Water**
- Lawrence Berkeley National Laboratory (LBNL) estimates that U.S. data centers directly consumed about **66 billion liters** of water on-site in 2023.
- Separately, LBNL estimates that the electricity these facilities used is linked to nearly **800 billion liters** of water consumption at power plants. These are two distinct modeled estimates, and summing them or comparing them without care can mislead.
- A UC Riverside-linked study (as summarized by Layer3 Labs) estimates that 10–50 AI responses use about **half a liter** of water, counting both cooling and power-generation water. The same team estimated GPT-3 training in Microsoft's U.S. data centers used about **700,000 liters**. (The source snippet is truncated, so the exact figure should be checked against the original paper.)

**Reliability and Caveats**
- **Scope ambiguity:** Many global figures cover all data centers, not AI specifically. AI's share must be inferred from projections and assumptions.
- **Direct vs. indirect water:** On-site cooling water and power-plant water can differ by orders of magnitude depending on the local electricity mix and cooling technology. Reports that mix the two can produce inconsistent headlines.
- **Per-query estimates:** These rely on assumed hardware, utilization, model size, and data center efficiency. They vary widely across studies and are sensitive to these inputs.
- **Corporate disclosure:** Companies report energy and water use unevenly, and many do not break out AI workloads. This limits independent verification.
- **Secondary sourcing:** Several figures reach the public through blogs and explainers. Where possible, verify against primary sources (IEA reports, LBNL reports, peer-reviewed papers).
- **Forecast uncertainty:** Projections for 2030 depend on chip efficiency gains, adoption rates, and policy, and they have been revised in past reports.

Rating B: 4
