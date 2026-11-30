# Worked example

Input: `tests/fixtures/standup.txt`, meeting date 2026-11-02.

## Summary
The team chose vendor B for the analytics export. Dana and Marco each took a dated follow-up (budget, migration plan). The onboarding guide update has no owner, and the launch date is still undecided.

## Decisions
- Use vendor B for the analytics export (Priya proposed, Marco agreed). Evidence: "Let's go with vendor B for the analytics export"

## Action items
| ID | Task | Owner | Due | Confidence | Evidence |
|----|------|-------|-----|------------|----------|
| A1 | Send revised budget to finance | Dana | 2026-11-06 | high | "I'll send the revised budget to finance by 2026-11-06" |
| A2 | Draft migration plan | Marco | 2026-11-13 | high | "I'll draft the migration plan by 2026-11-13" |
| A3 | Update onboarding guide | UNASSIGNED | unspecified | low | "Someone should update the onboarding guide" |

## Open questions / gaps
- A3 has no owner and no date: who takes it?
- Launch date undecided; revisit next week (Dana).

## Recap draft (DRAFT - NOT SENT)
Subject: Recap - Weekly product sync, 2026-11-02

Hi all, we picked vendor B for the analytics export. Launch date is still open and will be revisited next week.
Actions: Dana - revised budget to finance - 2026-11-06. Marco - migration plan - 2026-11-13.
Still open: onboarding guide needs an owner. Please reply if you can take it.

## Run summary and decision log
Tools: Read, Grep. Self-check: no changes needed; "Someone" kept as UNASSIGNED rather than guessing Priya. Human gate: recap unsent, awaiting owner for A3.

## actions.json
```json
{
  "decisions": [{"text": "Use vendor B for the analytics export", "evidence": "Let's go with vendor B for the analytics export"}],
  "actions": [
    {"id": "A1", "task": "Send revised budget to finance", "owner": "Dana", "due": "2026-11-06", "confidence": "high", "evidence": "I'll send the revised budget to finance by 2026-11-06"},
    {"id": "A2", "task": "Draft migration plan", "owner": "Marco", "due": "2026-11-13", "confidence": "high", "evidence": "I'll draft the migration plan by 2026-11-13"},
    {"id": "A3", "task": "Update onboarding guide", "owner": "UNASSIGNED", "due": "unspecified", "confidence": "low", "evidence": "Someone should update the onboarding guide"}
  ]
}
```

## Verification
`python scripts/check_actions.py tests/fixtures/standup.txt tests/fixtures/standup.actions.json 2026-11-02` returns ok with gaps owner and due on A3 (golden: `tests/fixtures/standup.report.json`).