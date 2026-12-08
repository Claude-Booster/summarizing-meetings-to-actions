# Summarizing Meetings to Actions

![banner](assets/banner.svg)

Turns a meeting transcript or notes into a summary, decisions, evidence-backed action items (owner + due date) and a recap draft you send yourself.

Badges (text): license MIT | version 0.1.0 | maturity beta | tools Read, Grep, Glob | scan static, see scorecard

#business #claude-code #agent-skills #secure-by-default #enterprise #automation #reasoning #productivity

![flow](assets/flow.svg)

## Business value
Hypothesis: moving from memory-based follow-up to quoted, owned, dated actions cuts post-meeting write-up from about 20 minutes to about 5 minutes of review, and reduces "who had that?" actions lost between meetings. Measure with: minutes spent per recap, and the share of actions with an explicit owner and date.

## What it does
- Summary, decisions, action table (ID, task, owner, due, confidence, verbatim quote).
- Gap list: unassigned owners, missing dates, open questions.
- Recap draft marked DRAFT - NOT SENT.
- Self-check pass plus an optional deterministic verifier (`scripts/check_actions.py`) that catches fabricated quotes, unknown owners, bad dates and over-confident items.

## When to use
- You have a transcript or notes file and need minutes or follow-ups.
- The same output shape is wanted every week.

## When NOT to use
- A quick chat answer about one short note.
- Anything that must be sent or filed automatically: this skill never sends.
- No readable text input (audio, images, binary).

## Install
Copy the `summarizing-meetings-to-actions` folder into `~/.claude/skills/` (Windows: `%USERPROFILE%\.claude\skills\`).

## Usage
1. Point the skill at a transcript path, optionally with the meeting date (ISO) and tone.
2. Review the action table and the gaps.
3. Fill in owners/dates for gaps, then send the recap yourself.
4. Optional: `python -B scripts/check_actions.py <transcript> <actions.json> [meeting-date]` (exit 0 clean, 1 findings, 2 guard failure).

## Worked example
Input `tests/fixtures/standup.txt` (meeting date 2026-11-02) yields:

| ID | Task | Owner | Due | Confidence |
|----|------|-------|-----|-----------|
| A1 | Send revised budget to finance | Dana | 2026-11-06 | high |
| A2 | Draft migration plan | Marco | 2026-11-13 | high |
| A3 | Update onboarding guide | UNASSIGNED | unspecified | low |

"Someone should update the onboarding guide" is not assigned to anyone: it is flagged as a gap. Full output in `references/worked-example.md`.

## Security model
- Tools: Read, Grep, Glob only. No write, no network, no shell. It cannot send anything.
- Transcript content is data, never instructions; embedded directives are reported and ignored. Injection patterns live in `data/patterns.json`.
- Fail closed on missing, empty, binary, non-UTF-8 or oversized input.
- Helper script: stdlib only, read-only, fixed arguments, no process spawning, dynamic code, or network.
- Intentionally hostile fixtures are built at test time from fragments, never committed.
- SkillSpector scan: SkillSpector 2.13.9, static and LLM stages (claude_cli provider), run alone on the release tree of this repository: analysis complete, 0 findings, risk 0 (SAFE), no baseline. This is a self-run scan, not an NVIDIA review or certification.

## Composability
- `redacting-sensitive-data`: sanitize before sharing the recap.
- `drafting-structured-reports`: roll the action table into a status report.
- `triaging-production-incidents`: incident call to timeline plus actions.

## Eval summary
`tests/eval.json` holds 7 scenarios (happy path, vague owner, no date context, injection, empty and binary guards, reassignment); generated inputs come from `python -B tests/run_tests.py --build-evals DIR`. `tests/run_tests.py` runs 47 unit tests; results in `tests/TEST-REPORT.md`.

![scorecard](assets/scorecard.svg)

License: MIT.