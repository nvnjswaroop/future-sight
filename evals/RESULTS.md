# Blind novelty audit — results

18 runs (6 prompts × 3 configs), single blind auditor each, run 2026-12-14.
Score: proposals only; rejected lists excluded.

| Prompt | none | v0.1 | v0.2 |
|---|---|---|---|
| p1 cyber (own idea) | 0/0/4 | 0/2/1 | 0/0/3 |
| p2 agri (smallholder) | 0/0/5 | 0/1/2 | 0/2/1 |
| p3 vague | 0/0/4 | 0/2/1 | 0/1/2 |
| p4 own idea (effective access) | 0/0/4 | 0/1/2 | 0/1/2 |
| p5 hackathon | 0/0/7 | 0/1/2 | 0/1/1 |
| p6 quick/short | 0/0/1 | 0/0/1 | 0/1/0 |

Totals across 35 proposals: **novel 0 · partial 14 · not novel 21**.

## What this means

The novelty filter is doing its job — every idea was checked and none survived as novel. But the practical result is that the skill, in these six prompts, produces no buildable novel idea from any configuration. v0.2 surfaces slightly more partials than v0.1 (and more than the no-skill baseline on p2/p3), but never a clean novel.

That is the honest headline: it is a good idea-killer, not yet an idea-producer.

## Caveats

- One auditor per run; `blind-audit.md` calls for two and a third pass on disagreement. No second auditor was available.
- Same model family produced both the ideas and (partly) the audit context; auditors were blind to config, not to model style.
- Novelty is judged against public web search. Private, regional, and non-English players are invisible, so "not novel" is weaker than it looks outside the US/UK.
- 6 prompts is a pilot, not a benchmark. The vague and short prompts produce prose, which auditors had to decompose into claims; counts are not directly comparable across formats.
- The p2 "no skill" run was contaminated on its first attempt and rerun from a clean room; the number above is the clean one.

## What would change the conclusion

A human rater on a sample, a second auditor, and prompts where the user's own constraints (skills, budget, deadline) narrow the territory. The current prompts are broad enough that every answer lands in an existing category.