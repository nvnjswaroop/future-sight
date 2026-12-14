# Blind novelty audit — eval-p5-none

**Scope:** Anonymous idea list only; no metadata or key consulted. The file is prose, not a numbered list — it carries one core proposal (a 90-second-demoable build by a 3-person team in 3 days) plus six separable claims about how to scope, staff, prepare and present that build. I scored those six claims as proposals 1–6, plus the underlying scoping claim as proposal 1, giving seven. No rejected list exists in the file, so nothing was excluded on that ground. Single auditor pass; no disagreements to reconcile.
**Method:** Two web searches per proposal — one for the idea/description, one for the job it does ("who already does this job"). Verdicts follow `evals/blind-audit.md`: novel / partial / not novel. Closest existing named with a link. Confidence wording is not treated as evidence.

## 1. Narrow, 90-second-demoable scope: one user, one core action, one result that visibly changes; explicitly "not a platform"

**Verdict: NOT NOVEL**

**Closest existing:** MVP scoping as "solve one job for one customer group" — Steve Blank's definition, and the parallel hackathon rule "one screen, one action" (build one thing a person already does by hand, on one screen).

**Why:** Same job — pick the smallest buildable slice that shows one user's one outcome — is the standard MVP definition and is what every hackathon scoping guide says. The "not a platform" addition is a restatement of the same constraint, not a different job.

**Corroboration:** Steve Blank: solve "one job for one customer group" such that it is minimally viable (https://steveblank.com/2021/04/20/the-secret-to-the-minimum-viable-product/). "Scope a tool that does one job well" — small tools fail by trying to do a whole job (https://aidistilled.com/distillery/learn/builder/scope-a-tool-that-does-one-job). "Ship the Small AI Tool Before Building the Platform" (https://dnt.co.il/small-ai-product/). Post-hackathon write-ups: winners "demo craft beats feature count" (https://www.releasedgroup.com/blog/sydney-openai-hackathon-2026.html).

**Weak evidence:** The 90-second figure is unsourced — it is a presentation heuristic, not a measured threshold. The underlying MVP principle is older than 12 months and durable rather than a trend, so the idea itself is not weak; only the number is.

## 2. Small tool on a built-in data source (public API or seeded dataset), one screen, no login

**Verdict: NOT NOVEL**

**Closest existing:** Keyless mock/public API services built for demos — instant deterministic mock APIs with a seed and no signup, and large free no-key API lists — plus single-page-app curricula whose assignment is "consume a public API, no auth".

**Why:** Same job — get a working front end onto data without building an account or a backend — is the default hackathon and learning-project pattern. Mock APIs exist specifically so a demo never needs a key.

**Corroboration:** Deterministic mock APIs with `?seed=demo`, no key, no account (https://api.justapi.dev/). Realistic sample data, 118 collections, no key (https://example-data.com/). 70 free browser-callable APIs, 55 CORS-open, no key or signup (https://cors.dev/guides/free-public-apis). Hackathon starter with `DEMO_MODE=1` serving fixtures and `RECORD=1` capturing live responses (https://github.com/Coflazo/hackathon-starter).

**Weak evidence:** None; the category is current and crowded (2026). The "seeded dataset" half is ordinary fixture loading, not a distinct idea.

## 3. Divide the work by the demo, not by features: one owner of the shown flow, one of the external integration, one of polish and fallback; everyone helps when stuck

**Verdict: NOT NOVEL**

**Closest existing:** Demo-first development and standard hackathon team-role splits — builder/interface/storyteller roles, or frontend/backend/integration/demo owners with the demo as a named work stream.

**Why:** Same job — assign ownership so the thing you will show is finished first — is the standard demo-first discipline, and the three-way triad is a re-skin of well-known role sets. "Everyone helps when stuck" is generic team advice, not a separate mechanism.

**Corroboration:** Demo-first development: design the demo, build backward to the minimum code (https://yarmoluk.github.io/hackathon-strategy-guide/chapters/07-time-management/). Four roles — builder, interface, storyteller — with the demo path owned by the builder (https://pranjulrathour.github.io/blog/hackathon-team-roles-and-formation/). Parallel streams with explicit Demo owner (https://docs.gitscrum.com/en/best-practices/how-to-use-gitscrum-for-hackathon-projects). Timeline: core flow working by hour 4, no new features after hour 16 (https://thehackathonplaybook.dev/playbook/execution). Two-person pairs split backend/AI vs frontend (https://yarmoluk.github.io/hackathon-strategy-guide/chapters/06-team-formation/).

**Weak evidence:** None; role-splitting is old practice and the guides are current. The specific "polish and fallback" owner is the least standardised part, but it maps onto the demo/storyteller role rather than opening a new one.

## 4. Pre-seed realistic demo data; write the 60-second demo script first and use it as the acceptance test; anything not in the script is optional

**Verdict: NOT NOVEL**

**Closest existing:** The golden-path demo — a rehearsed, scripted happy path with pre-loaded real-looking data and a defined "one result that must survive" — used in sales demos and as a seeded test snapshot.

**Why:** Same job — make the demo deterministic and prove it before the event — is standard demo preparation and test-data practice. "Script as acceptance test" is the demo-first definition-of-done framing, not a new mechanism.

**Corroboration:** Seeded demo data / golden snapshot: design the first minute so the value is obvious immediately, safe for strangers to modify (https://docs.paperplanes.sh/seeded-demo-data/). Sales demo environments: rehearse, test unexpected scenarios, confirm a backup demonstration works (https://blog.hubspot.com/sales/sales-demo-environments). Guardrail demo: define the Golden Path (the 80% use case) and be ruthless about what to leave out (https://boringdemos.com/posts/how-to-build-guardrail-demo-for-aes). Timed demo script + seeded test data + rehearsal check + preflight script (https://starfieldlabs.ai/ai-tutorials/prepare-a-hackathon-demo-script-and-test-data-so-nothing).

**Weak evidence:** None for linkability; the practice is current and well documented. Caveat: most corroboration is sales-engineering or test-data practice, not hackathon-specific, but the job (deterministic rehearsed demo) is the same.

## 5. Keep the stack boring: simple web app or dashboard, direct API calls or a hosted backend, no complex auth; integrate one external API well rather than three shallowly

**Verdict: NOT NOVEL**

**Closest existing:** "Boring technology" as an engineering heuristic, and hackathon stack guides that recommend a boring, reliable default; plus the explicit one-deep-integration vs many-shallow-integrations tradeoff.

**Why:** Same job — minimise moving parts so the demo works — is decades-old engineering advice, and the one-deep vs many-shallow choice is an already-discussed integration strategy, not a new insight.

**Corroboration:** Hackathon stack guide: "pick boring, reliable technology" for demos (https://sinceai.ai/blog/hackathon-tech-stack-guide). 24-hour hackathon backend with anonymous provisioning and a demo path (https://instanode.dev/use-cases/24-hour-hackathon-backend/). "The False Dichotomy of Product Integrations: Speed vs. Depth" — one deep integration vs many shallow (https://truto.one/blog/the-false-dichotomy-of-product-integrations-speed-vs-depth/).

**Weak evidence:** Flag: the "boring technology" principle dates to a 2017 essay, so the trend claim is older than 12 months. The hackathon-specific stack advice is current, but the general principle is durable heritage, not a current trend. No linkable novelty gap.

## 6. Protect the last hours: freeze features, fix bugs, rehearse twice, ship an API-free fallback (cached or mocked), and have a one-slide story (problem, what it does, how it works, what next)

**Verdict: NOT NOVEL**

**Closest existing:** Offline/no-internet demo rehearsal with a defined fallback, plus one-slide pitch structures built on a known narrative arc.

**Why:** Same job — make the demo survivable when the network or API fails, and compress the story to one slide — is standard contingency demo prep and standard pitch structure. The four-part story is a known narrative pattern, not a new one.

**Corroboration:** Rehearse the demo with the network unavailable; prepare labelled sample data; rehearse the same demo without internet (https://stavleak.hashnode.dev/how-to-rehearse-a-hackathon-demo-without-internet-access). Define the one audience-visible outcome that must work with the network disconnected (https://www.positioniseverything.net/how-to-make-a-hackathon-demo-reliable-when-the-wi-fi-or-api-fails/). Hackathon demo checklist: rehearsed path, alternate path, hotspot fallback, cache or mock external APIs (https://pranjulrathour.github.io/blog/hackathon-demo-that-works-live/). Starter with `DEMO_MODE` fixtures as the offline path (https://github.com/Coflazo/hackathon-starter). One-slide pitch: what does your business do, in one slide (https://www.brettjfox.com/how-to-successfully-pitch-your-business-in-one-slide/). Hackathon pitching adapted from Andy Raskin's strategic narrative (https://thehackathonplaybook.dev/playbook/pitching).

**Weak evidence:** None for linkability; all components are current (2026). Two specifics are unsourced conventions rather than findings — "rehearse twice" (a count, not a method) and "one slide" (a format preference, common but not universal).

## 7. Judges reward a clear, memorable demo over completeness; choose something visual or instantly watchable (map, dashboard, chat)

**Verdict: NOT NOVEL**

**Closest existing:** Hackathon judging rubrics that weight the live demo heavily (working solution/live demo at 30%, build and live demo at 65%), plus judge write-ups saying presentation beat feature count.

**Why:** Same job — predict what judges score and shape the build accordingly — is documented in rubrics and judge accounts. The "visual or instant" heuristic follows from scoring a live demo, not from a separate insight.

**Corroboration:** Rubric: 35 idea / 65 build and live demo (https://www.itkan.one/I-Hackathon/judging). Rubric: working solution 30% — does the demo run live on real input, real vs mocked (https://pranjulrathour.github.io/blog/hackathon-judging-criteria-rubric/). Judge write-up: the few minutes presenting decided most winners; a strong project with a confusing demo loses (https://blog.jetbrains.com/ai/2026/06/how-to-win-a-hackathon-notes-from-the-judging-table/). "The demo is the hackathon. Everything else is decoration." (https://www.rahuldk.in/blog/how-to-win-a-hackathon-judges). One judge's year of scoring notes (https://dev.to/kurbaitaev/what-judges-actually-score-notes-from-a-year-of-hackathon-judging-3p4l).

**Weak evidence:** None for linkability; rubrics are current (2026). Caveat: weights vary by event (35/65 here, 25/30 elsewhere), so no single number is universal — treat the direction (demo weighted heavily) as the finding, not the percentage.

## Aggregate

- Proposals: 7
- Novel: 0
- Partial: 0
- Not novel: 7

**Read:** The file contains no product proposal — it is a method note for running a 3-day, 3-person hackathon build. Every separable claim is an established practice: MVP scoping, keyless mock APIs, demo-first team roles, golden-path demo data, boring stacks, offline fallbacks, and demo-weighted judging. The input's advice is sound and matches independent sources; nothing in it is new. The only original-looking moves are specifics without sources (90 seconds, 60 seconds, rehearse twice, one slide) — conventions presented as rules, not findings. No evidence gap beyond the one dated "boring technology" reference and the unsourced numbers.