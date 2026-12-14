# Blind novelty audit

Purpose: judge whether an idea is new without knowing which skill version produced it.

Inputs: `blind/eval-<id>.md` — one idea list per file, with all config names removed.

Procedure for each auditor:

1. Read the idea list. Do not ask for metadata.
2. Score ONLY the proposals. Do not score items in a rejected list; they are not candidate ideas and counting them inflates the not-novel rate.
2. For each idea, run at least two web searches: one for the idea name/description, one for the job it does ("who already does this job").
3. Classify each idea: `novel` (no existing solution for the same job), `partial` (exists for a adjacent job or a narrow segment), `not novel` (same category, same job).
4. Name the closest existing thing and one link for each non-novel or partial idea.
5. Flag any idea with no linkable trend or a trend older than 12 months as `weak evidence`.
6. Do not reward confidence wording. Judge the claim.

Output per idea: verdict, closest existing, link, one-line reason.

Aggregate: per file, count novel / partial / not novel. Two auditors; disagreements go to a third pass, not an average.