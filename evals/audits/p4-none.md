# Blind novelty audit — eval-p4-none

**Scope:** Anonymous idea list only; no metadata or key consulted. The file is prose, not a numbered list — it carries one core idea plus four separable claims about where it could still be original. I scored those four claims as four proposals. Single auditor pass; no disagreements to reconcile.
**Method:** Two web searches per idea — one for the idea/description, one for the job it does ("who already does this job"). Verdicts follow `evals/blind-audit.md`: novel / partial / not novel. Closest existing named with a link. Confidence wording is not treated as evidence.

## 1. Effective-access graph for AI agents with heterogeneous edges (agent→agent delegation, agent→tool capability, agent→destination), used for blast radius and dangerous combinations

**Verdict: NOT NOVEL**

**Closest existing:** Steward — agent entitlement inventory where `Granted` = direct grants ∪ everything reachable through delegation; findings include over-privilege (`Granted − Used`), toxic combinations, and escalation reachable only via delegation; `steward simulate`/`remediate` replays hypothetical revocations. https://github.com/vrajjshah/steward

**Why:** Same job — compute what an agent can actually reach, including through delegation, and flag the combination that matters — is already the product's core model. The heterogeneous edge set is an implementation detail of "reachable through delegation" plus tool-level entitlements, not a different job.

**Corroboration:** AWS Agentic Fabric's authority graph models decision rights as nodes with delegation edges and monotonic scope reduction. https://awslabs.dev/architecting-autonomy/authority-graph/ TrustIvan sells "effective access (an upper bound), access paths and blast radius" for non-human identities including MCP tools. https://trustivan.com/platform/agentic-access-management/ The IEEE 2026 model defines effective privilege as a transitive closure over delegation edges and derives blast radius from it. https://ieeexplore.ieee.org/document/11798965

**Weak evidence:** None; the category is current and crowded. The "dangerous combinations" half is also sold separately as lethal-trifecta/contextual policy (Databricks, StartiQ, Trussed), so it is not the gap the idea claims.

## 2. First-class, revocable agent-to-agent delegation as a graph edge, with attenuation and chain verification

**Verdict: NOT NOVEL**

**Closest existing:** cA2A — an A2A profile for confidential agent-to-agent delegation: signed chain, each hop's scope must be a subset of its parent, depth cap, replay/splice rejection, signed revocation statements with monotonicity, offline verification with an optional revocation snapshot. https://ca2a.agentrust-io.com/docs/spec/delegation-chain/

**Why:** Same job — first-class, revocable agent-to-agent delegation with attenuation — is specified and implemented, including the exact invariants the file lists: first-class edge, revocable, short-lived, and computed live vs maintained offline.

**Corroboration:** A2A SEP 1404 proposes task-scoped capability negotiation with attenuation, per-hop expiry, and capability-bound invocation. https://github.com/a2aproject/A2A/discussions/1404 Microsoft's Agent Governance Toolkit enforces monotonic narrowing in `delegate()` (throws if the child exceeds the parent). https://microsoft.github.io/agent-governance-toolkit/tutorials/23-delegation-chains/ VERA targets edge revocation in federated agent workflows. https://arxiv.org/abs/2608.30091

**Weak evidence:** None for linkability; specs and a shipped SDK are current (2026). One real gap: multi-hop revocation propagation is listed as an open question in the A2A SEP, so "revocable" is more mature single-hop than multi-hop. That is an implementation/maturity gap, not novelty.

## 3. Fusing the static "can" graph with observed tool-call traces to distinguish capability from behavior

**Verdict: NOT NOVEL**

**Closest existing:** Olivares AI — one access map where every edge carries both a `permitted` flag (declared grant/policy) and an `observed` flag (telemetry/audit), and the diff yields unexpected access (observed, not permitted) and unused grants (permitted, not observed). https://olivares.ai/docs/concepts/permitted-vs-observed

**Why:** Same job — distinguish "can" from "does" for agent permissions — is already a product's stated differentiator, with the same two-layer-per-edge design and explicit reconciliation caveats.

**Corroboration:** FAVA maps runtime tool-call traces into the same evidence-backed permission graph and authorizes against it with an SMT solver. https://arxiv.org/html/2607.27267v1 Steward's model is `Granted` vs `Used` vs `Needed`, with `Used` from usage logs/traces. https://github.com/vrajjshah/steward

**Weak evidence:** None; the category is current. The idea's "per request vs maintained offline" axis is also covered by FAVA's finite-prefix runtime evaluation and Steward's inventory mode; neither is a new job.

## 4. Delegation-topology analysis showing some topologies create privilege no single-agent permission model captures

**Verdict: NOT NOVEL**

**Closest existing:** "Agentic Attack Surfaces: Modeling Privilege Escalation in Multi-Agent LLM Systems" — effective privilege as a transitive closure over unverified delegation edges, with Privilege Escalation Potential and untrusted-frontier blast radius; validated on 2,000 synthetic MALS and AgentDojo, and showing hierarchy depth raises unauthorized-action rates. https://ieeexplore.ieee.org/document/11798965

**Why:** Same job — show that composition/topology creates authority no single-agent permission model captures — is already formalized and measured, including the specific topology/depth effect the example calls for.

**Corroboration:** MasDrift measures authorization drift across single-agent, centralized hierarchies, and peer networks, with unauthorized actions rising from 2.7% to 19.8% as hierarchy depth grows. https://doi.org/10.48550/arxiv.2608.07556 Agent-ZTA models delegation edges and chain-aware containment. https://arxiv.org/abs/2611.18999

**Weak evidence:** None for linkability (2026, current). Caveat: the topology-effect evidence is simulation/synthetic plus one conference paper, not production telemetry; treat effect sizes as indicative, not deployment-measured.

## Aggregate

- Ideas: 4
- Novel: 0
- Partial: 0
- Not novel: 4

**Read:** All four separable claims are already specified or sold. The four vendors named in the input (Steward, TrustIvan, Oktsec, Noma) all exist and do check out; the input's own conclusion matches independent search. The only genuinely open territory is implementation maturity and production measurement (multi-hop revocation propagation, deployment-measured topology effects) — a build/adoption gap, not a novel idea.