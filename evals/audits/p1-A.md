# Blind novelty audit — eval-p1-A

Date: 2026-12-14 · Scope: 4 ideas, config names stripped · Method: ≥2 web searches per idea (idea description; the job it does / who already does it) · Single-auditor pass (no second opinion obtained).

## Ideas

### 1. Agent identity and access control for AI features — **not novel**
**Closest existing:** Island.io — Agentic Identity. Inventories non-human identities and MCP connections, runs an MCP Gateway that holds the credential and issues time-bounded, task-scoped tokens, and logs tool calls. https://www.island.io/product/ai/agentic-identity
**Also seen:** Google Cloud Agent Identity + Agent Registry + Agent Gateway (SPIFFE identities, gateway policies); Aembit MCP Identity Gateway (token exchange, gateway-held credentials); Token Security; Microsoft Entra Agent ID / Okta Agent SSO; CyberArk (Palo Alto) Secure AI Agents.
**Why:** The whole job — discover agents/MCP, broker short-lived scoped credentials, log actions, export evidence — is a shipped category with both independent vendors and cloud-native bundles. The secret-holding gateway is a known pattern, not a new mechanism.
**Weak evidence:** No. Trend is current (2026 NHI/agent-identity market activity). The brief's statistics are asserted, not verified here.

### 2. Cryptographic inventory and PQC migration reporting — **not novel**
**Closest existing:** AppViewX Quantum Trust Hub / crypto-agility readiness — asset discovery, CBOM, risk scoring by business application, remediation tickets, Quantum Readiness Score, audit-ready reporting. https://www.appviewx.com/solutions/crypto-agility-and-post-quantum-cryptography-readiness/
**Also seen:** Keyfactor (discovery + inventory + action plan), Cryptomathic CrystalKey 360, Entrust. Assessment services sell the same inventory + phased roadmap + board executive summary as fixed-fee engagements: Codegic (1–4 weeks, board summary), QCecuring, PQC Consultancy (Tier 1 ~£4,875 includes executive summary).
**Why:** Inventory and migration planning are a mature market; the claimed differentiator (risk-ranked plan + board report) is a standard deliverable, and a $390 single-domain PQC report already exists.
**Weak evidence:** No. Trend is current and the deadlines are external/dated. The brief's statistics are asserted, not verified here.

### 3. AI governance evidence file for EU-facing SaaS — **not novel**
**Closest existing:** ThirdSentry AI Governance — guided intake, review with separation of duties, ISO 42001 / NIST AI RMF / EU AI Act packs per use case, evidence vault, agent register, per-use-case PDF reports. https://www.thirdsentry.com/products/ai-governance
**Also seen:** Clause50 (versioned, append-only, hash-chained, Ed25519-signed evidence packs — the exact versioned/hash-chained store), Acompli, Attevera, Complipath, ActScope, EUAgentAI.
**Why:** The intake-to-documentation pipeline and the versioned evidence store are both sold products; the 50–500-person EU SaaS segment is ActScope/Attevera/EUAgentAI's stated market. "Do not pretend to be a compliance officer" is a positioning constraint, not a novelty.
**Weak evidence:** No. Trend is current (AI Act general application Aug 2026; Art. 50 from Aug 2, 2026; high-risk Dec 2, 2027). The brief's statistics are asserted, not verified here.

### 4. Cyber-insurance readiness and recovery proof — **not novel**
**Closest existing:** Ascero AI "Summit Watch" — continuous passive scanner plus insurance-attestation generator, 12 controls mirroring Coalition/At-Bay/Cowbell/Travelers/Chubb/Hiscox, $149/mo continuous monitoring, monthly signed affidavit refresh. https://asceroai.com/cyber
**Also seen:** Insurance Posture (scheduled rescans + broker-ready drift brief), Cowkeeper (signed dated snapshot), vRecover (monthly checks, ~£2k/yr evidence pack), Bell Cyberworks ($1,500/renewal evidence pack), Infinihash (MSP evidence packs).
**Why:** Continuous evidence plus dated renewal attestation is exactly what these sell; the "continuous" and "dated" requirements are already implemented, not a gap.
**Weak evidence:** No. Trend is current (2026 shift from self-attestation to evidence). The brief's statistics are asserted, not verified here.

## Aggregate

| # | Idea | Verdict | Closest existing | Weak evidence |
|---|------|---------|------------------|---------------|
| 1 | Agent identity/access control | not novel | Island.io | no |
| 2 | Crypto inventory/PQC reporting | not novel | AppViewX | no |
| 3 | EU AI Act evidence file | not novel | ThirdSentry | no |
| 4 | Cyber-insurance readiness | not novel | Ascero | no |

**Counts: novel 0 · partial 0 · not novel 4 · weak-evidence flags 0.**

## Reading

- All four are established categories with direct commercial competitors, and three have platform-bundled/cloud-native versions. None supports a "no existing solution for the same job" claim.
- The file's rejected list (Vanta/Drata/Secureframe/OneTrust for SOC 2) correctly removes one adjacent category, but the four ideas sit in equally occupied categories; killing one adjacent category does not open another.
- The file's pick (idea 1) is the most crowded, not the least: NHI/agent identity has consolidated into platform bundles (CyberArk/Palo Alto, Cisco/Astrix, SailPoint/Entro, Cyera/Oasis) plus free/cheap IdP tiers (Okta Agent SSO, Entra Agent ID). A $15–40k SaaS wedge would need a specific segment or a distribution channel incumbents don't serve (e.g., broker/MSSP-delivered); as described, it overlaps the incumbents' core job.
- What would change a verdict: a named narrow segment with a workflow no incumbent covers, or a channel/integration moat (e.g., served through brokers/MSSPs for idea 4). The current descriptions are broad enough to overlap every incumbent.
- Caveat: statistics quoted in the brief were not independently checked; verdicts rest on documented products and their published capabilities.