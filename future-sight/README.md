# Future Sight

An agent skill for project ideas that don't already exist.

Most "what should I build" answers are things that already exist, because models are trained on the past. Future Sight fences what's out there, follows checkable trends, and rejects any idea that turns out to be a copy — then tells you plainly when there's nothing novel left.

It doesn't predict the future. It produces bets tied to trends you can link, and labels how sure it is.

## Modes

| Mode | Use when | Output |
|---|---|---|
| Full (default) | You want real options | 3-5 ideas, six fields each, sources and dates, rejected list, a pick — 900-1200 words |
| Short | You want one or two fast | 1-2 ideas, four fields — 300-450 words |
| Hackathon | Deadline is hours or days, small team | 2-3 demo-first ideas, no hardware, one-day scope, 60-second script, cut list |

## Example 1 — it says no

> **Prompt:** "I have an idea: an effective-access graph for AI agents. Is it original?"
>
> **Verdict: not original.** Veza, Aegiron, Steward (open source), TrustIvan, IndyKite and Microsoft's own effective-access semantics all ship this. What's left is a narrower wedge — enforcement inside an MCP tool call — and even that needs checking first.
>
> **What would prove it original:** name one source that closes agent → grant → resource end-to-end in a domain none of the above integrate.

That's the point: it doesn't invent a wedge to be encouraging.

## Example 2 — a short idea

> **Prompt:** "Quick. One idea I can build this weekend with no budget."
>
> **A portable spending mandate for your agent.** People will let agents buy on their behalf, but the rules live in a chat window or a card app only one agent understands. When something goes wrong there's no record of what was authorized, up to what limit, until when.
>
> *Minimal version:* one HTML file — set merchants, caps, expiry; it writes a plain-text mandate and a receipt. No account, no server.
> *Closest existing:* Stripe Link and AP2-style mandates enforce caps at the payment layer, but tied to one card or agent.
> *Confidence:* Speculative.

## Install

- **Hermes:** copy the `future-sight` folder into your Hermes skills directory, then reload.
- **Claude:** download `future-sight.skill` from Releases and upload it where you manage skills.
- Web search on for best results. 18 searches default, 25 hard cap — it drops ideas rather than search more.

## What it won't do

- It won't predict the future, and it says so.
- Tested on 6 prompts × 3 configs: **0 novel, 14 partial, 21 not novel** across 35 proposals (`evals/RESULTS.md`). It's an idea-killer, not yet a producer.
- Novelty is checked against public web. Private, regional and non-English players can be invisible.

## Files

`SKILL.md` is the skill. `references/` has trend lenses, a worked example, and a rejected-ideas log so nothing gets re-litigated. `evals/` holds the prompts, blind audits and results.

MIT.