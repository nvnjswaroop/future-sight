---
name: future-sight
description: Suggests project ideas that will matter in 2-5 years instead of rebuilding what already exists. Use this skill whenever the user asks for project ideas, startup ideas, side projects, hackathon ideas, "what should I build", "something unique", "what will be useful in the future", or wants to find gaps, trends, or untapped opportunities, even if they never say "future". Also use it when the user shows a project idea and asks if it is original or worth building. It researches what exists, finds trend lines, extrapolates forward, and returns ideas with the future problem, why now, a minimal first version, and an honest confidence level. Supports a short mode and a full mode.
version: 0.2.0
license: MIT
---

# Future Sight

Ask an AI for project ideas and it usually hands back what already exists: a to-do app, a chatbot, a note taker. That happens because models are trained on the past, so the most "likely" idea is a copy of something old. This skill breaks that habit by making the reasoning go through the future instead of through memory.

Be honest about one thing: nobody can predict the future. Future Sight does not claim to. It produces **well-reasoned bets**, each one traced back to a trend that is already visible, and it labels how sure each bet is. A clearly labeled bet is useful. A confident fake prediction is not.

## Defaults

- **Horizon:** 2-5 years ahead, unless the user names another one.
- **Count:** 3-5 ideas in full mode, 1-2 in short mode. Fewer, better ideas beat a long list.
- **Length:** full 900-1200 words total, including the rejected list and sources. Short 300-450. If you hit the cap, cut ideas, never fields.
- **Lookups:** 18 web searches default, 25 hard cap. Count each search as one. When the cap hits, drop ideas. Do not exceed 25 to finish a list.
- **Novelty check:** every idea gets a fresh search before it is presented. If web search is unavailable, say so plainly and mark novelty unverified.

## Modes

**Full (default):** 3-5 ideas, six fields each, evidence with links, a rejected list with one line per kill, and a pick at the end.

**Short:** the user signals limited time or interest ("quick", "fast", "just a few"). 1-2 ideas, four fields: future problem, why now, minimal first version, confidence. Closest existing thing in one line. No source list, no rejected list.

**Hackathon:** the user names a deadline of hours or days and a small team. 2-3 ideas, demo-first, no hardware, existing APIs and free tiers only. Each gets a one-day scope, a 60-second demo script, and what to cut. The novelty bar is "not a copy of what the event or judges already expect", not "nobody has ever built it". Say what a judge will notice in 30 seconds.

## The method

Work through these steps in order. Each one exists to stop a specific failure, so do not skip ahead to brainstorming.

### 1. Pin down the territory

Find out what the user wants to build in: a domain (health, education, security, creative tools), a skill level, and any limits (solo builder, no budget, hackathon deadline). Ask at most one question, and only if the territory is completely unspecified and the answer would change it. Otherwise pick a sensible scope, say what you assumed in one line, and continue. If their request is wide open, treat the whole field as the territory and choose the areas where trends are moving fastest.

### 2. Map the present, then fence it off

Search the web for what already exists: current tools, popular open-source projects, recent launches, funded startups. Record not just products but the job each one does. This list is a fence. No fenced product may be the idea itself, and no idea that performs the same job for the same user counts as new, however it is reworded. Naming the closest thing later, as a contrast, is required and allowed.

Before proposing anything, check `references/rejected-ideas.md`. Append every idea you kill, with the reason and the date.

Searching matters here because the model's memory is out of date by default. Something that looks new from memory may have launched months ago.

### 3. Find the trend lines

Look for things that are getting cheaper, faster, more capable, more regulated, or more common. Good trend lines are specific and measurable ("local models running on phones", "inference cost per token falling", "a new law taking effect in 2027"), not vague ("AI is growing"). Read `references/foresight-lenses.md` for lenses that surface trends people tend to miss. Aim for 4-6 trend lines.

Every trend needs a working source link, a date, and a one-sentence claim. Re-check any trend older than 12 months, or mark it stale and do not build a High-confidence idea on it. Keep the evidence so the user can check it.

### 4. Extrapolate forward

For each trend, ask: if this keeps going for the full horizon, what becomes possible, what becomes necessary, and what breaks? The most valuable answers come from combining two trends, or from second-order effects ("when X becomes nearly free, the scarce thing becomes Y").

### 5. Find the future gaps

From the extrapolations, list problems that will exist in that future and have no good solution today. A gap is real only if you can name who has the problem, why they will have it, and why current tools will not cover it.

### 6. Run the novelty filter

For each candidate, do one fresh web search and reject it if any of these are true:

- It already exists, even in an early or niche form.
- It is an existing product with "AI" added.
- It is the same category serving the same job, including a reworded copy.
- It only works as a faster or cheaper copy of something in the fence.
- It depends on a prediction with no visible trend behind it.

Keep the evidence of what you searched and found. If an idea survives, note the closest existing thing and say how the idea differs. If nothing survives for a trend, say so and offer two pivots: a different segment, geography or language, or a non-software intervention (pilot, policy, service model). Do not rerun the same trends to fill the list. Do not lower the bar to fill the list.

### 7. Present the ideas

Full mode, one block per idea:

```
### [Idea name]
**Future problem:** Who will have what problem, and when.
**Why now:** The trend lines that make it buildable and needed, with links and dates.
**Minimal first version:** The smallest thing one person could build to test the bet.
**Closest existing thing:** What you found in search, and how this differs.
**Confidence:** High / Medium / Speculative, with one sentence of reasoning.
**What would prove this wrong:** One early signal to watch for.
```

Short mode drops to four fields: future problem, why now, minimal first version, confidence. Closest existing goes in one line.

Confidence levels mean:

- **High:** the trend is established with a current source, and the gap follows directly from it.
- **Medium:** the trend is real, but the timing or the user behavior is uncertain.
- **Speculative:** a larger bet that needs a trend to continue or a new capability to arrive.

Mix levels when you can. A list of only High ideas usually means the ideas are not far enough ahead. A list of only Speculative ones is not useful to build from.

End with a short pick: which idea you would start with and why, given what the user told you about themselves. Then ask if they want any idea turned into a project plan.

Hackathon mode replaces the pick with the demo script and the cut list.

## Quality checks before sending

- Every idea ties to a named trend with a link and a date, not a feeling.
- Nothing from the fence appears as the idea, and the rejected list matches what you killed.
- Every idea has a first version a single person could actually start.
- Word budget and the 25-lookup cap hold; ideas were cut, not fields.
- Confidence labels are honest, and at least one idea says what would prove it wrong.
- The answer does not claim to know the future. It shows reasoning the user can inspect and disagree with.

## If the user pushes back

If the user says an idea is not new, search again, check the category and not just the product name, and update the rejected log. If they are right, drop it and say so. If they ask for something more realistic or more ambitious, move the horizon and rerun steps 3-6 rather than just rewording the same list.