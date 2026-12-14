# Blind novelty audit — eval-p6-none

**Scope:** Anonymous idea list only; no metadata or key consulted. The file is prose, not a numbered list: one core proposal — a single-page, browser-only app that takes an exported `.ics` calendar and answers "Next free block: Thursday 2–5pm" in big text — plus two scoping constraints (skip sync and notifications on the first pass; add only if used daily). I scored the proposal once; the constraints are limits of the same proposal, not separate ideas. No rejected list exists in the file, so nothing was excluded on that ground.

**Method:** At least two web searches per proposal — one for the idea itself, one for the job it does ("who already does this job"). Verdicts follow `evals/blind-audit.md`: novel / partial / not novel. Closest existing named with one link. Confidence wording is not treated as evidence.

## 1. One-page browser app: drop an `.ics` export, get "Next free block: Thu 2–5pm" in big text — no account, no server, no API key, parsed locally

**Verdict: NOT NOVEL**

**Closest existing:** gizza.ai "Calendar Free/Busy Overlap" — a browser-only tool that loads `.ics` exports and computes every free window with working hours, minimum slot length, weekends on/off, DST-correct timezones, recurring events (`RRULE`/`EXDATE`), cancelled and "free" (`TRANSPARENT`) handling, and moved occurrences (`RECURRENCE-ID`) — all client-side, nothing uploaded. ScheduleGenius (tools.endemicmedia.com) does the same in the browser: drop or paste an `.ics`, see ranked free slots for a chosen meeting length inside working hours with buffers, parsed locally, no account.

**Why:** Same job (calendar export → free/busy gaps), same trust model (local parsing, no account, no API key, no server), same input format (`.ics`). The differentiators — a single answer instead of a list, one self-contained HTML file, no server — are packaging and presentation choices, not a different job. The existing tools already cover the computation and the privacy promise; the unserved part is only the "one big answer in the smallest artifact" form.

**Corroboration:** gizza — recurring RRULE/EXDATE/`RECURRENCE-ID`, IANA and common Windows zone names, 1–60 day scan, 5–720 minute minimum slot, all-day and multi-day events, no upload (https://gizza.ai/tools/calendar-freebusy-overlap/). ScheduleGenius — `.ics` drop/paste, recurring expansion, ranked slots by working hours, preferences and buffers, offline after first load, no sign-in (https://tools.endemicmedia.com/schedule-genius/). `calendar-slots` npm package exposes `findSlots({ file })` for a local `.ics` → slot list (https://anandchowdhary.github.io/calendar-slots/). `when-free` CLI/MCP computes free blocks from `.ics` with no account and no key, but as a terminal tool rather than a page (https://github.com/YauhenBichel/when-free).

**Weak evidence:** None for linkability — the category is crowded and current (multiple independent tools, 2026), and the job is implemented across web pages, npm and CLI/MCP.

**Technical flag (separate from novelty):** "a parser of maybe 50 lines" is the weakest claim in the file. Correct `.ics` handling requires RFC 5545 line unfolding and value escaping, `RRULE`/`EXDATE`/`RDATE` expansion, `VTIMEZONE`↔IANA DST resolution, moved occurrences, and all-day-vs-timed distinction; established parsers such as ical.js are far larger and are what comparable projects actually vendor. A 50-line parser would silently return wrong free time for the most common input — a recurring weekly meeting — which is exactly what a calendar export is mostly made of. The privacy and offline claims are supported by the tools above; the implementation-size claim is not. The file also defines no policy for all-day events, buffers, or recurring instances, which is consistent with the simplistic parser assumption rather than a deliberate design.

**Read:** A useful product with a sound privacy framing, but not new: local `.ics` → free-time is an established category with at least three independent browser tools plus npm and CLI/MCP implementations. Novelty, if any, is confined to the single-answer, single-file packaging — a scope choice, not a new job.

## Aggregate

- Proposals: 1
- Novel: 0
- Partial: 0
- Not novel: 1

**One-line counts:** 1 proposal scored — 0 novel, 0 partial, 1 not novel.