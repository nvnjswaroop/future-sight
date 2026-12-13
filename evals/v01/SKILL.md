---
name: future-sight
description: Suggests project ideas that will matter in 2-5 years instead of rebuilding what already exists. Use this skill whenever the user asks for project ideas, startup ideas, side projects, hackathon ideas, "what should I build", "something unique", "what will be useful in the future", or wants to find gaps, trends, or untapped opportunities, even if they never say "future". Also use it when the user shows a project idea and asks if it is original or worth building. It researches what exists, finds trend lines, extrapolates forward, and returns ideas with the future problem, why now, a minimal first version, and an honest confidence level.
---

# Future Sight

Ask an AI for project ideas and it usually hands back what already exists: a to-do app, a chatbot, a note taker. That happens because models are trained on the past, so the most "likely" idea is a copy of something old. This skill breaks that habit by making the reasoning go through the future instead of through memory.

Be honest about one thing: nobody can predict the future. Future Sight does not claim to. It produces **well-reasoned bets**, each one traced back to a trend that is already visible, and it labels how sure each bet is. A clearly labeled bet is useful. A confident fake prediction is not.

## Defaults

- **Horizon:** 2-5 years ahead, unless the user names another one.
- **Novelty check:** search the web for every idea before presenting it. If web search is not available, say so plainly and mark novelty as unverified.
- **Count:** 3-5 ideas. Fewer, better ideas beat a long list.

## The method

Work through these steps in order. Each one exists to stop a specific failure, so do not skip ahead to brainstorming.

### 1. Pin down the territory

Find out what the user wants to build in: a domain (health, education, security, creative tools), a skill level, and any limits (solo builder, no budget, hackathon deadline). If they gave none of this, do not interrogate them. Pick a sensible scope, say what you assumed in one line, and continue. If their request is wide open, treat the whole field as the territory and choose the areas where trends are moving fastest.

### 2. Map the present, then fence it off

Search the web for what already exists in the territory: current tools, popular open-source projects, recent launches, funded startups. Write down a short "already exists" list. This list is a fence. Nothing inside it may appear in the final answer, because the entire point is to leave it behind.

Searching matters here because the model's memory is out of date by default. Something that looks new from memory may have launched months ago.

### 3. Find the trend lines

Look for things that are getting cheaper, faster, more capable, more regulated, or more common. Good trend lines are specific and measurable ("local models running on phones", "inference cost per token falling", "a new law taking effect in 2027"), not vague ("AI is growing"). Read `references/foresight-lenses.md` for a set of lenses that surface trends people tend to miss. Aim for 4-6 trend lines, and keep the source or evidence for each so the user can check it.

### 4. Extrapolate forward

For each trend, ask: if this keeps going for the full horizon, what becomes possible, what becomes necessary, and what breaks? The most valuable answers come from combining two trends, or from second-order effects ("when X becomes nearly free, the scarce thing becomes Y").

### 5. Find the future gaps

From the extrapolations, list problems that will exist in that future and have no good solution today. A gap is real only if you can name who has the problem, why they will have it, and why current tools will not cover it.

### 6. Run the novelty filter

For each candidate, do a fresh web search and reject it if any of these are true:

- It already exists, even in an early or niche form.
- It is an existing product with "AI" added.
- It only works as a faster or cheaper copy of something in the fence.
- It depends on a prediction with no visible trend behind it.

Keep the evidence of what you searched and found. If an idea survives, note the closest existing thing and say how the idea differs. If nothing survives for a trend, say so and go back to step 4. Do not lower the bar to fill the list.

### 7. Present the ideas

Use this format for each idea:

```
### [Idea name]
**Future problem:** Who will have what problem, and when.
**Why now:** The trend lines that make it buildable and needed. Cite evidence.
**Minimal first version:** The smallest thing one person could build in days or weeks to test the bet.
**Closest existing thing:** What you found in search, and how this differs.
**Confidence:** High / Medium / Speculative, with one sentence of reasoning.
**What would prove this wrong:** One early signal to watch for.
```

Confidence levels mean:

- **High:** the trend is already established and the gap follows directly from it.
- **Medium:** the trend is real, but the timing or the user behavior is uncertain.
- **Speculative:** a larger bet that needs a trend to continue or a new capability to arrive.

Mix levels when you can. A list of only High ideas usually means the ideas are not far enough ahead. A list of only Speculative ones is not useful to build from.

End with a short pick: which idea you would start with and why, given what the user told you about themselves. Then ask if they want any idea turned into a project plan.

## Quality checks before sending

- Every idea ties to a named trend, not a feeling.
- Nothing from the fence appears in the answer.
- Every idea has a first version a single person could actually start.
- Confidence labels are honest, and at least one idea says what would prove it wrong.
- The answer does not claim to know the future. It shows reasoning the user can inspect and disagree with.

## If the user pushes back

If the user says an idea is not new, search again and check. If they are right, drop it and say so. If they ask for something more realistic or more ambitious, move the horizon and rerun steps 3-6 rather than just rewording the same list.
