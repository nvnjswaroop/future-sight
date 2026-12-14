# Blind novelty audit — eval-p3-I

**Scope:** Anonymous idea list only; no metadata or key consulted. Three ideas; single auditor pass; no disagreements to reconcile.
**Method:** Three web searches per idea — one for the idea/description, one for the job it does ("who already does this job"), one to verify commercial status. Verdicts follow `evals/blind-audit.md`: novel / partial / not novel. Confidence wording is not treated as evidence; the claim is judged instead. Closest existing thing named with a link for every non-novel or partial idea.

## 1. Claim-ready agent evidence for small firms

**Verdict: NOT NOVEL**

**Closest existing:** Agent Audit — a commercial, generally-available product (GA Q3 2026) that wraps an agent in a hash-chained, RFC 3161-notarised receipt stream, pins the authority in force at the moment of each action as an "as-of" record, and generates per-audience export packs — including a live **Insurance Claim** pack for Lloyd's brokers / cyber underwriters, produced as a printable HTML pack plus a signed JSON manifest, with an offline verifier that checks integrity and completeness. https://www.agentaudit.co.uk/pricing/

**Why:** Same job — produce a verifiable, insurer-readable record of what an agent did, what it touched, and what authority it held — already sold, already priced, and already shaped to the intake format the idea proposes (a per-incident pack a broker or adjuster can read without access to the seller's systems). The idea's own "closest existing" cites arXiv and protocol research (NovaFabric, SecAI_OS) and stops at runbooks and dashboards; it misses the live commercial product that sells exactly this. The small-firm buyer is a segmentation, not a different job.

**Corroboration:** PyPI `agentaudits` describes the same properties (hash chain, optional RFC 3161, PII fingerprinting) as proprietary commercial software with paid tiers; the customers page confirms GA Q3 2026 with design partners. The demand side is also already being priced in: Cowbell's standalone AI liability policy (announced 10 Nov 2026, live 1 Jan 2027) underwrites on three AI-specific factors that include AI observability, autonomy and governance, and HSB has sold AI liability to small businesses since March 2026 — so at least one live insurer is already asking for the observability the idea would sell, not merely asking for it later. https://cowbell.insure/news-events/pr/cowbell-launches-standalone-ai-liability-insurance-for-u-s-smes

**Weak evidence:** The specific incident figures — 85 publicly reported incidents between January and November 2026, one agent running 54 hours and reaching 15.6 million records — were not verified in this pass and should be treated as unverified. The trend itself is current (Nov 2026 – Jan 2027), so no trend-age flag. The idea's claim that insurers "will start asking" once policies reach the market understates the evidence: observability is already an underwriting factor in at least one live policy, which makes the demand real now and the product's differentiation narrower than the framing implies.

## 2. Grid-aware scheduling for independent data centers

**Verdict: NOT NOVEL**

**Closest existing:** Giga Power Systems — a full-service market-participation platform built by operators for flexible-load data centers and bitcoin mining: enrollment in demand response, ancillary services and day-ahead markets, hour-by-hour offers, telemetry and remote control, fleet aggregation, auditable performance, plus hardware procurement. Marketed explicitly as "by operators, for operators" so independent sites can participate without an in-house energy desk. http://gigaenergy.com/giga-power-systems

**Why:** Same job — turn a data center's flexible load into contracted, verified grid capacity and shift work toward cheaper or cleaner hours — already sold, with the same progression the idea describes (monitor, forecast, shift, report dollar and carbon delta). The claimed differentiator, turnkey operation for operators without a dedicated energy team including contract and incentive handling, is precisely the full-service positioning Giga sells.

**Corroboration:** BluWave-ai's Data Center Autopilot targets colocation and hyperscale operators, moves workloads to lower-cost/cleaner grid periods, monetizes demand response, and reports carbon and cost. https://www.bluwave-ai.com/products-data-center-autopilot Curtail sells verified dispatchable capacity for multi-tenant data centers with per-tenant permissions, an audit trail and settlement. https://www.curtailenergy.com/ Veriprajna positions itself specifically at independent colocation operators with grid-flexibility orchestration plus capacity-market intelligence. The academic side the idea points to is real but is not the obstacle — the commercial side is.

**Weak evidence:** The market figures (data-center electricity use up 17% in 2025 vs 3% global demand, PJM queue near 690 days, median 2025 interconnection wait 60 months vs 20 in 2005) were not verified in this pass. The trend is current, so no trend-age flag. "Reports the dollar and carbon delta per shift" is a reporting cadence detail; BluWave and Curtail already report cost and carbon, so this is a feature, not a different job.

## 3. Retirement capability capture for small utilities

**Verdict: PARTIAL**

**Closest existing:** Enarra Memo — an AI interview service for experts who are retiring or changing jobs: short recurring interviews, the expert approves the resulting knowledge cards, and employees get answers from those cards with sources; a risk radar shows which experience is leaving and when. https://enarra.fi/en/memo

**Why:** The capture-and-make-usable half of the job is already sold, including for utilities. Omnora does the same thing at scale (four one-hour AI interviews per expert, producing playbooks, video, an AI chat answer and an MCP server); Intuitive Stack extracts decisions and exceptions from recorded walkthroughs with expert correction; Glitter AI turns screen recordings into reason-bearing SOPs. Glean's utility guide describes the same sequence — risk-map retirement-exposed roles, capture in the flow of work, structure into runbooks and decision trees, centralize in a permission-aware store. What is not clearly covered is the specific gate the idea adds: a quiz that must be passed before someone operates a process or plant alone, tied to authorization to operate. That is a narrow segment, and the only part of the idea not already claimed by a capture vendor.

**Corroboration:** Trainual's SOP ownership loop already includes assigning SOPs by role, checking understanding with a quiz, and having a backup run each critical task; ScreenSteps sells certification reminders on its knowledge guides. So the quiz/certification mechanism exists generically — the combination of tacit capture plus operability gating is what is missing, and that combination is narrow enough to be a real wedge but not a new category. Generic documentation and LMS tools do not fail here for lack of capture; the capture vendors above are the counterexample to the idea's premise.

**Weak evidence:** The idea cites an AWWA guide from 2006 — older than 12 months — so that evidence line is weak by the audit's own rule. The BofA figures (more than 240,000 jobs a month to fill; 18 sectors losing about 10.1% of workforces) were not verified in this pass. The claim that generic documentation and LMS tools don't capture tacit sequence is contradicted by the capture products above, which do exactly that with AI interviews.

## Aggregate

- Ideas: 3
- Novel: 0
- Partial: 1
- Not novel: 2

**Read:** All three are jobs already sold or nearly sold; what the list offers is a buyer, a format or a segment, not a different piece of work. Idea 1 is the weakest as written because its stated closest existing is research-only and misses a live commercial product whose insurance pack targets the same broker intake, and whose underwriting already asks for the observability the idea would supply. Idea 2 has incumbents across both the market-participation and the carbon-aware-scheduling axes, so the "no dedicated energy team" angle is a distribution claim, not a gap. Idea 3 is the only one with an uncovered piece, and it is narrow — the authorization-to-operate gate — which makes it the most defensible wedge of the three while still being a partial rather than a novel job. The rejected list was not re-audited here; its vendor claims are checkable separately and were not treated as evidence.