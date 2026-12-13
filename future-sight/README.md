# Future Sight

v0.2.0 — MIT licensed.

A skill that helps AI suggest project ideas for the future instead of copies of what already exists.

## The problem

Ask an AI "what should I build?" and you usually get something that already exists. Models learn from the past, so the most likely idea is a repeat of an old one.

## What Future Sight does

1. **Pin down the territory** you want to build in, with at most one clarifying question.
2. **Map what exists** with a web search, then fence it off — products and the jobs they do — so none of it gets suggested.
3. **Find trend lines** that are getting cheaper, faster, or more regulated, each with a source link and a date.
4. **Extrapolate** 2-5 years ahead.
5. **Find future gaps**: problems that will exist and have no solution yet.
6. **Filter for novelty** with a fresh search per idea. Same product, same category doing the same job, "X plus AI", and cheaper copies get rejected.
7. **Present ideas** in full or short mode, with a rejected list and a pick.

## Modes

- **Full** (default): 3-5 ideas, six fields each, 900-1200 words, sources, rejected list, pick.
- **Short**: 1-2 ideas, four fields, 300-450 words, when the user signals limited time.
- **Hackathon**: 2-3 demo-first ideas for hours/days and a small team, no hardware, free tiers only, with a one-day scope, 60-second demo script and cut list.

It uses at most 18 searches by default, hard cap 25. When the cap hits, it drops ideas rather than search more.

## An honest note

This does not predict the future. It produces reasoned bets tied to trends you can check, and it labels how sure each one is (High, Medium, Speculative). Backtests cannot fix that: a model asked to predict from a past date already knows what happened after it.

## Output format

Full mode, per idea:

```
### [Idea name]
Future problem: who will have what problem, and when
Why now: the trends behind it, with links and dates
Minimal first version: the smallest thing one person can build to test it
Closest existing thing: what exists today and how this differs
Confidence: High / Medium / Speculative, with a reason
What would prove this wrong: one early signal to watch
```

Short mode uses four fields and one line for the closest existing thing.

A rejected idea looks like this: it was killed because it is the same category serving the same job, not because a single product had that name.

## Install

**Hermes:** copy the `future-sight` folder into your Hermes skills directory, then reload skills. (e.g. `%LOCALAPPDATA%\hermes\skills\future-sight\` on Windows)

**Claude (claude.ai or app):** download `future-sight.skill` from the releases page and upload it where you manage your skills.

Web search should be on for the best results, since the novelty check depends on it. If it is unavailable, the skill says so and marks novelty unverified.

## Files

```
future-sight/
├── SKILL.md                      # the skill
├── README.md
├── LICENSE                       # MIT
└── references/
    ├── foresight-lenses.md       # lenses for spotting trends
    ├── worked-example.md         # illustrative full-mode output
    └── rejected-ideas.md         # ideas killed, with reasons and dates
```

## Contributing

Ideas for new lenses, better novelty checks, or domain-specific versions are welcome. Open an issue or a pull request. When you reject an idea, add it to `references/rejected-ideas.md` so it is not re-litigated.