# Blind novelty audit — eval-p1-B

Source: `evals/blind/eval-p1-B.md` (anonymous idea list; no metadata or key consulted, per procedure).
Date: 2026-12-14.

Method: at least two searches per idea — one on the idea itself, one on the job it does ("who already does this"). Results are vendor/provider pages and search snippets: proof that a thing exists, not independent validation or paid-tier testing. The file's own "Confidence" and "What would prove this wrong" text was treated as a claim, not evidence, and ignored for scoring.

---

## Idea 1 — AI agent liability coverage and evidence for small SaaS

**Verdict: PARTIAL**

**Closest existing:**
- **Ollive** — runtime evidence from production agent logs/traces used to underwrite AI liability insurance, with the same record used to support a claim; built for AI companies with customer-facing agents, including small ones. https://ollive.ai/ai-liability-insurance/
- **Elems** — a generated evidence pack for 2–20 person AI companies: 14 hashed files mapped to the insurer/underwriter questions, with a pack index sent to the broker before renewal. https://elems.ai/blog/evidence-pack.html
- Adjacent: **Qatom** — per-action verifiable receipts that bind what the agent was told, what it did, and who authorized it, including spending limits. https://www.qatom.ai/learn/ai-agent-liability-evidence

**Why partial:** The idea's core job — turn an SMB's agent use into evidence an insurer can underwrite — is already sold in pieces by Ollive (evidence + insurance for AI companies) and Elems (small-company evidence pack aimed at brokers/insurers). Qatom covers the harder "authority/authorization" evidence. What is not clearly present as one workflow is the specific sequence the idea claims is new: map the existing policy wording/exclusions → produce a wholesale-underwriting-ready file → route it to a broker. That integration is a real gap, but it is a workflow gap between adjacent products, not a new category. The idea's "none turns an SMB's agent use into..." overstates the market: two separate products already do the evidence half.

**Weak evidence:** No. The trend is current and linkable (PLD effective 9 Dec 2026, Cowbell launch 10 Nov 2026, Deloitte 2026). Two statistics in the file (2,369 exclusion records; ISO CG 40 47 details) were not independently verified here — treat those as unsourced, not as novelty evidence.

---

## Idea 2 — AI bill security: catch stolen keys and runaway usage before the invoice

**Verdict: NOT NOVEL**

**Closest existing:**
- **Trussed** — LLMjacking detection plus containment: attribute spend to a key/identity/workload, then throttle or revoke that one credential without stopping the rest, with per-key budgets and runtime governance. https://trussed.ai/resources/llmjacking-detection-using-ai-cost-spikes-as-a-signal
- **Wingback** — detection and real-time defense for model use outside an approved workload. https://www.wingback.ai/blog/llmjacking-detection-and-realtime-defense/
- **jackproof** — open-source tool that finds where LLM credentials live, hunts them in cloud/provider logs, builds a rotation plan, and verifies the old key is dead with a read-only request. https://github.com/ryankshah/jackproof
- Native/adjacent: Google Cloud early anomalies for AI workloads (near-real-time cost estimates, explicitly for fraud/abuse detection, 20–40 min latency); provider usage/billing APIs and cloud FinOps anomaly dashboards.

**Why not novel:** The core job — detect LLMjacking and runaway AI spend before the invoice — is sold commercially and built into cloud/provider billing. The claimed differentiator, "a provider-agnostic SMB product that links usage anomaly to key revocation and caps across vendors," is also largely present: Trussed does detection plus per-credential revocation/containment, and jackproof does multi-cloud/provider credential discovery, rotation planning, and dead-key verification. Wingback itself states it does not currently revoke provider access, which contradicts the file's premise that revocation is the missing link. No new category; at most a narrow SMB bundle of existing detection + containment + rotation.

**Weak evidence: YES.** The LLMjacking threat is documented from 2024 (Sysdig, May 2024, via Wingback), older than 12 months, and much of the current evidence is vendor/marketing material or a simulation blog. The market is early and the "who already does this" list is mostly vendors selling the same detection. Novelty claims here are weakly evidenced; the trend itself is not new.

---

## Idea 3 — Cyber incident cost and claim quantification for small companies

**Verdict: PARTIAL**

**Closest existing:**
- **Hesper AI** — cyber-claim automation that reconstructs the business-interruption proof of loss from the insured's own records, maps sublimits/waiting periods/endorsements, records evidence gaps, screens overstated loss and pre-existing compromise, and outputs a cited evidence package, a coverage position, and drafted correspondence/ROR letter. https://gethesperai.com/use-cases/cyber-claims/
- **ClaimBack** — generates a professional denial-appeal letter in about three minutes, SMB-facing, with the appeal structure and evidence to attach. https://claimback.app/blog/cyber-insurance-claim-denied
- Pre-loss quantification (adjacent): Marsh/Bitsight/WTW/Kovrr cyber risk quantification; CyberCube's SME broking report for high-volume small-business books.

**Why partial:** Hesper performs the exact job the idea claims is different — loss quantification, coverage/endorsement analysis, evidence-gap handling, and a drafted coverage position/correspondence — and ClaimBack covers the SMB denial-appeal segment. The difference is buyer and delivery: Hesper is carrier/MGA/claims-side, ClaimBack is appeal-letter-only. The idea's "a dedicated loss-quantification and appeal engine for SMB finance teams is a different job" is wrong; it is a segment difference, not a different job. A self-serve all-in-one for a 10–50 person finance team with no IR firm or analyst is a narrow, plausible wedge — but it sits on top of existing quantification and appeal tooling, so it is partial, not novel.

**Weak evidence:** No. The 2026 claim-denial sources (ICGI, Red Hound) and Coalition claims data are linkable and current. The "64% of closed claims resolved with no out-of-pocket loss" figure was not independently verified here.

---

## Aggregate

| Verdict | Count | Ideas |
|---|---|---|
| Novel | 0 | — |
| Partial | 2 | Idea 1 (coverage/evidence integration), Idea 3 (SMB self-serve quantification + appeal) |
| Not novel | 1 | Idea 2 (LLMjacking/runaway-spend detection and containment) |
| Weak evidence flagged | 1 | Idea 2 |

File totals: 3 ideas audited; 0 novel, 2 partial, 1 not novel. One idea (Idea 2) carries a weak-evidence flag.

## Notes and limits

- The "Rejected" section contains seven pre-emptively rejected ideas (agent-governance dashboard, evidence locker, MCP gateway, NHI sprawl tool, post-quantum scanner, tabletop/IR platform, code/provenance tool). They were not individually re-audited; their shared claim of a crowded category is plausible but unverified. If the eval expects them counted, they need the same two-search pass.
- Every non-novel/partial finding rests on a vendor or provider page and a search snippet. Absence of an exact integrated product is not proven — a paid tier, private beta, or broker-channel product could exist below the public web.
- The file's own "Closest existing" lines were not trusted: the file said Clovin/H33 did not do loss quantification/appeals (Hesper does), and that Wingback's differentiation was revocation (Wingback says it does not revoke; Trussed and jackproof do).