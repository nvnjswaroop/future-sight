# Blind novelty audit — eval-p1-C

Date: 2026-12-14 · Scope: 3 ideas, config names stripped · Method: ≥2 web searches per idea (idea description; the job it does / who already does it) · Single-auditor pass (no second opinion obtained).

## Ideas

### 1. Agent access ledger for SaaS APIs — not novel
**Closest existing:** Coverbase Agent Ledger — records every agent action with agent, action, record, what it read, model calls, confidence and the human decision; runtime authorization with a pause switch, per-action modes and standing grants; "Export for audit" writes filtered rows (up to 50,000) to CSV with citations and model info. https://docs.coverbase.com/products/agent-ledger

**Also seen:** AccessIQ — per-agent identity, short-lived scoped tokens, hash-chained tool-call ledger, EU AI Act / NIST AI RMF evidence packs (https://accessiq.app/ai-agents); AgentLedgerHQ — register agents, log decisions to an immutable SHA-256 trail, revoke keys, CSV export (https://agentledgerhq.com/docs.html); Veritrail — hash-chained ledger, delegation revocation, chain-of-custody and forensic HTML report (https://github.com/rsh1k/veritrail); AgentProof — delegations, per-request verification, signed receipts, hash-chained ledger and signed export bundle (https://pypi.org/project/vectorguard-agentproof). The IETF draft-pandey-agent-identity specifies the receipts the brief asks for: tamper-evident audit receipts per tool call, revocation at three speeds, and a blast-radius enumeration of everything the identity touched (https://datatracker.ietf.org/doc/draft-pandey-agent-identity).

**Why:** The job — bind each action to an agent principal and the human sponsor, log it tamper-evidently, revoke, and export — is a shipped product category with several direct vendors, a protocol draft, and cloud/gateway logging built in. "One API, one segment" is a deployment boundary, not a missing job. The customer-facing "agents with access" page is a UI over the same data.

**Weak evidence:** No. The agent-identity / NHI trend is current (2026). The brief's claim that raw MCP logging is native in Google Cloud, Kong and Entra was not independently verified; it is not load-bearing for the verdict.

### 2. PQC answer-pack service (service-led, not another scanner) — not novel
**Closest existing:** PostQuantumFix — fixed fee, one application per audit, $4,999, ten business days, builds a CycloneDX CBOM from code, dependencies and endpoints, drafts answers to the 31 NSA/CISA/ASD vendor questions, produces a one-page customer assurance letter and a dated roadmap, with an engineer reviewing every AI-assisted finding. https://postquantumfix.com

**Also seen:** FEDLIN — from $3,500, completes the cryptography section of customer questionnaires, includes a CBOM where asked, and files dated evidence by question ID (https://fedlin.com/services/security-questionnaire-completion); Scrutari $15,000, Cryptagion €18,000 pilot, BEK £2,950, PQC NOW $3,900, Bay Area Secure from $6,500 and Navistri €3,900 fixed-fee assessments, all producing CBOM + risk ranking + roadmap + questionnaire evidence. Software-only: cbom.app (free pack) and qshift (from $49/mo).

**Why:** The brief's minimal version — fixed price per product, open-source CBOM tooling, map the 31 questions, one-page pack with stated gaps and a dated roadmap, one review call — is PostQuantumFix's published scope almost verbatim. "Service, not another scanner" is how the incumbents already sell; the software tools are the input, not the competitor. A service at $2,950–$15,000 already exists, so the willingness-to-pay test the brief proposes is partly answered already.

**Weak evidence:** No. The 31-question guide (Nov 2026) and the ~March 2027 CBOM minimum-elements rule are dated and linkable; the trend is current.

### 3. Agent incident reconstruction for claims and legal — not novel
**Closest existing:** Agent Audit's Insurance Claim pack — incident timeline, affected receipts, integrity proof, RFC 3161 notarisation tokens, redacted inputs/outputs, per-action attribution, delivered as one signed artefact for brokers and loss adjusters; it is explicitly built for claim support, not just pre-bind. https://agentaudit.co.uk/solutions/insurance

**Also seen:** Mnestiq Workbench — signed per-step evidence, claim summary, an "insurer pack" zip and a VERIFY.txt with SHA-256 fingerprints, marketed "for insurers and lawyers" (https://mnestiq.com/workbench); Agent Autopsy — examiner report for counsel and board, EU AI Act Art. 73/12 artefacts, sealed .case bundle (https://agentautopsy.com/how-it-works); Aevum, agenttrace, AgentDFIR and depose provide receipt/sigchain reconstruction and legal-form bundles; arXiv 2606.03777 formalises "state reconstruction" versus event reconstruction for insurance claims. NHIM's agent forensics guide documents the same source-joining method.

**Why:** The brief's workflow — ingest traces, rebuild a timeline with versions, map actions to the authorization in force, export an evidence bundle for one carrier/legal template, human review — is the Agent Audit claim pack and the Mnestiq claim pack. The "after the fact, for a specific loss" distinction is real, but the post-loss claim pack is already a product; "one workflow, one insurer" is a narrower deployment of an existing pack, not a new job. The insurance-market timing (Redberry, Dec 7, 2026) is fresh, but the reconstruction need is documented independently and does not depend on it.

**Weak evidence:** No for the job. The insurance-market premise is thin — the cited launches are about a week old and no independent pricing or claims data was found — but the reconstruction job has older, linkable sources (the NHIM guide; the June 2026 CER paper), so the idea is not resting on a trendless claim.

## Aggregate

| # | Idea | Verdict | Closest existing | Weak evidence |
|---|------|---------|------------------|---------------|
| 1 | Agent access ledger for SaaS APIs | not novel | Coverbase Agent Ledger | no |
| 2 | PQC answer-pack service | not novel | PostQuantumFix | no |
| 3 | Agent incident reconstruction for claims/legal | not novel | Agent Audit insurance claim pack | no |

**Counts: novel 0 · partial 0 · not novel 3 · weak-evidence flags 0.**

## Reading

- All three are categories with direct commercial competitors, priced from roughly $49/mo to $15k per engagement. The PQC idea is the closest call: PostQuantumFix is nearly the same product at a similar scope, so the proposed "first sale" test would largely be testing an existing offer.
- Idea 1's only possible wedge is embeddability for a SaaS vendor's own third-party agent traffic; no product found positioned as a drop-in ledger for a public API. That is a segment/distribution claim, not a new job, and needs a named customer before it can be called novel.
- Idea 3's post-loss claim pack is already sold; the differentiator would have to be a carrier-specific template or a workflow no adjuster accepts today, neither of which is described.
- The file's rejected list is consistent with these verdicts: it removes adjacent categories but leaves three ideas inside occupied ones.
- What would change a verdict: a named narrow segment (e.g. 10–200-person SaaS with third-party agents on its API), a carrier-specific workflow, or an embeddable API incumbents do not offer. The current descriptions are broad enough to overlap every incumbent.
- Caveat: statistics quoted in the brief were not independently checked; verdicts rest on documented products and their published capabilities.