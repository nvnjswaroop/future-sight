# Blind novelty audit — eval-p3-G

**Scope:** Anonymous idea list only; no metadata or key consulted. Four ideas. Single auditor pass; no disagreements to reconcile.
**Method:** Two to three web searches per idea — one for the idea/description, one for the job it does ("who already does this job"). Verdicts follow `evals/blind-audit.md`: novel / partial / not novel. Closest existing product named with a link. Confidence wording is not treated as evidence.

## 1. Demand-charge energy optimizer for small commercial buildings

**Verdict: NOT NOVEL**

**Closest existing:** ecoSEMS (ecojiva) — AI building energy management that forecasts peaks, stages compressor/HVAC starts, pre-cools, throttles EV chargers, enrolls in demand response, defends ratchets, and reports verified savings. https://www.ecojiva.com/ecosems

**Why:** Same job — automatic demand-charge and peak reduction for commercial buildings — already sold as a product with the same load list (HVAC, refrigeration, compressed air, EV) and the same advisory-to-automated progression.

**Corroboration:** DemandQ sells a zero-capex software overlay with no hardware, 10–25% peak reduction, and IPMVP M&V. https://www.demandq.ai/

**Weak evidence:** None on the product trend (2026 offerings exist). The idea's IEA 485/950 TWh figures were not checked in this pass; treat those numbers as unverified.

## 2. Uptime agent for a narrow equipment fleet

**Verdict: NOT NOVEL**

**Closest existing:** Verix AI — AI maintenance scheduling for small businesses that reads asset records, service history, sensor data, and technician notes to draft work orders with priority, parts, assignment, and customer appointment windows. https://www.verix.ai/blog/what-is-ai-maintenance-scheduling-for-small-businesses

**Why:** Same job — turn condition data or notes into a prepared work order — already sold; Tractian does the sensor-to-CMMS version with failure mode, severity, SOP, and timeline. https://tractian.com/en/solutions/cmms

**Corroboration:** Verdantis MRO360 turns a notification into a prepared, scheduled job with scope, parts, skills, and windows; Helpi turns a voice note into a parts inquiry and supplier quote. The quote piece is the only part not fully covered by one product; quote-generation tools exist separately.

**Weak evidence:** The "roughly 20% of capacity" figure is unsourced in the idea. The category itself is current.

## 3. Evidence layer for agentic workflows in one regulated niche

**Verdict: NOT NOVEL**

**Closest existing:** Agent Audit — cryptographic receipts for every agent action (tool call, policy decision, authority as-of), hash-chained and RFC 3161 timestamped, exported as an evidence pack for auditors/regulators; its sample receipt is a claims-triage agent. https://www.agentaudit.co.uk/

**Why:** Same job — produce a verifiable audit/evidence pack for agentic actions — already sold with the same core fields (agent identity, tool calls, approvals, versions, outcomes) and offline verification. Praesidia and govern.sh are further confirmations. https://praesidia.ai/proof

**Weak evidence:** None; the category is crowded and current. The "rollback" requirement is the only piece not clearly covered by these vendors, but it is a feature, not a different job.

## 4. Operations layer for rented robotics in small warehouses/factories

**Verdict: NOT NOVEL**

**Closest existing:** Deus RMS — vendor-agnostic robot management that orchestrates multi-vendor AMRs/AGVs/forklifts, connects WMS/ERP/MES, and handles task assignment, traffic, charging, and monitoring. https://deusrobotics.com/rms

**Why:** Same job — run a multi-robot fleet as one system — already sold. SyncOS ("every robot, every brand"), Botpylon (middleware above vendor dashboards), and KINEXON/SYNAOS (VDA 5050 multi-vendor) confirm. CTRL+R explicitly white-labels an operations platform to distributors/OEMs, which is the idea's channel. https://ctrlr.cloud/

**Weak evidence:** None; the category is current. The RaaS-specific maintenance/fault-triage bundle is also offered by operator models such as OmniFleet and RW Robots.

## Aggregate

- Ideas: 4
- Novel: 0
- Partial: 0
- Not novel: 4

**Read:** All four sit in categories with incumbents that already sell the same job. The narrow segmentation in the list (one building type, one asset class, one workflow, one site) is a defensible go-to-market wedge, not a novel job; this audit judges the job, not the segment.
