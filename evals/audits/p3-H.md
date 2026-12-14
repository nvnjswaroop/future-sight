# Blind novelty audit — eval-p3-H

**Scope:** Anonymous idea list only; no metadata or key consulted. Three proposals (ideas 1–3) plus a list of rejected ideas; the audit covers the three proposals. Single auditor pass; no disagreements to reconcile.
**Method:** Two or more web searches per idea — one for the idea/description, one for the job it does. Verdicts follow `evals/blind-audit.md`: novel / partial / not novel. Closest existing product named with a link. Confidence wording is not treated as evidence. Checked 14 Dec 2026.

## 1. Battery passport data pipeline for small remanufacturers and repairers

**Verdict: PARTIAL**

**Closest existing:** Mentha — edge impedance spectroscopy that measures a second-life battery module and outputs passport-ready dynamic data (state of health, internal resistance, self-discharge) in milliseconds, aimed at repurposers and second-life operators. The site describes an end-to-end pipeline as operational with benchmarking in progress, so it is a credible adjacent product rather than a shipped small-operator service. https://menthaenergy.com/

**Why:** The job — measure a pack/module, map the result to the dynamic data the Battery Regulation requires, and feed the passport — is already sold for the second-life segment. Mentha covers the test-to-data half; TracePass covers the data-to-published-passport half (AI reads datasheets, fills 91 fields, supplier portal, batch creation, from EUR 49/month). https://www.tracepass.eu/battery

**Corroboration:** Arianee documents that a remanufacturer becomes the responsible economic operator, creates a new linked passport, and must re-measure performance/durability and state of health at the operation; the Commission FAQ confirms status-triggered updates and that state-of-health applies only where there is a BMS. https://www.arianee.com/en/blog/battery-passport-remanufacturers — https://single-market-economy.ec.europa.eu/single-market/digital-product-passport/eu-digital-product-passport-faq-batteries_en

**Weak evidence:** None. The 18 Feb 2027 date, the status-triggered update rule and the BMS-only state-of-health condition are current Commission position. The open question is commercial (who pays for a dedicated small-operator pipeline), not evidentiary.

## 2. Safety-case and classification funnel for machines with learning safety functions

**Verdict: PARTIAL**

**Closest existing:** Provael — generates the adversarial-robustness evidence dossier a notified body reviews for an ML-based safety component under Machinery Regulation Annex I Part A points 5–6, as machine-readable OSCAL plus a print-to-PDF HTML dossier. https://docs.provael.com/latest/compliance/machinery-annex-i-part-a

**Why:** The "what evidence do I give the notified body" half is already a product: Provael builds the assessor-facing dossier for exactly the Part A 5/6 case. The classification intake and route mapping (Part A 5/6 → module B+C/H/G → technical-file outline → questions for the notified body) are not, so far as search shows, sold as a guided funnel.

**Corroboration:** Aegis SafeForge sells safety-case engineering (HARA, FMEA, TARA, RAMS, safety case) with a robotics/machinery profile covering ISO 10218, ISO 13849-1, ISO 12100 and Machinery Regulation compliance. https://aegissafeforge.com/en/robotics — DOCUFY Machine Safety does structured risk assessment and declarations of conformity for machinery. https://docufy.de/en/products/for-your-technical-documentation/docufy-machine-safety-software-risk-assessments — Assurance Forge is open-source safety-case engineering on SACM 2.3/GSN. https://assurance-forge.com/

**Weak evidence:** None. The Annex I points 5–6 wording, the module B+C/H/G-only route and the 20 Jan 2027 application date are verifiable in the regulation and secondary sources. The unsettled part is what the AI Act delegated acts require; that does not weaken the Machinery Regulation trend.

## 3. Maintenance evaluation for coding agents, run against your own repo

**Verdict: NOT NOVEL**

**Closest existing:** RepoGauge — mines a repo's commit history into a reviewed benchmark, runs every agent on the same tasks, and reports pass rate, cost per solved bug, latency and silent regressions, with gold-validation and resolved-slice stages. https://repogauge.org/

**Why:** Same job — build a maintenance eval from your own history and price it per solved bug — is already a product with the same stages (mine, review, export, run, report). The idea's "one person in a weekend" is a deployment claim, not a new job.

**Corroboration:** basetenlabs' self-serve eval sandbox runs merged pull requests through a coding agent and reports solve rate plus cost per solved task. https://github.com/basetenlabs/self-serve-eval-sandbox — repoevals mines candidate tasks from history and reports cost and tokens. https://github.com/vchamarthi/repoevals — AgentHangar turns past work into a private benchmark and ranks cost per successful attempt. https://github.com/agenthangar/evals — Stet builds tasks from merged pull requests and reports cost per task. https://www.stet.sh/ Research benchmarks cover the same maintenance/evolution ground: SWE-CI (100 tasks, CI loop, maintainability) and BOBA-Bench (chains of maintenance requests across 140 repos, regression rate). https://arxiv.org/abs/2603.03823 https://github.com/amazon-agi/BOBA-bench

**Weak evidence:** None. The category is crowded and current (2026 products and benchmarks). The public-benchmark-versus-own-repo distinction is real but already served by these tools.

## Aggregate

- Ideas: 3
- Novel: 0
- Partial: 2
- Not novel: 1

**Read:** All three sit in categories with incumbents or adjacent products that already sell the same job. Ideas 1 and 2 are narrow-segment plays (small remanufacturers; the classification intake before a notified body), not new jobs. Idea 3 is the same job already sold, including the cost-per-solved-bug metric and the repo-derived task set. The defensible wedge for all three is segment and workflow, not novelty; this audit judges the job, not the segment.