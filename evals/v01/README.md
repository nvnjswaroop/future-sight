# Future Sight

A skill that helps AI suggest project ideas for the future instead of copies of what already exists.

## The problem

Ask an AI "what should I build?" and you usually get something that already exists. Models learn from the past, so the most likely idea is a repeat of an old one.

## What Future Sight does

It makes the AI reason forward instead of backward:

1. **Pin down the territory** you want to build in.
2. **Map what exists** with a web search, then fence it off so none of it gets suggested.
3. **Find trend lines** that are getting cheaper, faster, or more regulated.
4. **Extrapolate** 2-5 years ahead.
5. **Find future gaps**: problems that will exist and have no solution yet.
6. **Filter for novelty** with a fresh search per idea. Existing products and "X plus AI" ideas get rejected.
7. **Present ideas** with the future problem, why now, a minimal first version, the closest existing thing, a confidence level, and what would prove the idea wrong.

## An honest note

This does not predict the future. It produces reasoned bets tied to trends you can check, and it labels how sure each one is (High, Medium, Speculative).

## Output format

Each idea comes back like this:

```
### [Idea name]
Future problem: who will have what problem, and when
Why now: the trends behind it, with evidence
Minimal first version: the smallest thing one person can build to test it
Closest existing thing: what exists today and how this differs
Confidence: High / Medium / Speculative, with a reason
What would prove this wrong: one early signal to watch
```

## Install

**Claude (claude.ai or app):** download `future-sight.skill` from the releases page and upload it where you manage your skills.

**From the repo:** copy the `future-sight` folder into your skills directory.

## Use it

Just ask naturally:

- "Give me project ideas that will matter in a few years"
- "What should I build for a hackathon that nobody has built yet?"
- "Is this idea original, or does something like it exist?"

Web search should be on for the best results, since the novelty check depends on it.

## Files

```
future-sight/
├── SKILL.md                      # the skill itself
├── README.md
└── references/
    └── foresight-lenses.md       # lenses for spotting trends
```

## Contributing

Ideas for new lenses, better novelty checks, or domain-specific versions are welcome. Open an issue or a pull request.
