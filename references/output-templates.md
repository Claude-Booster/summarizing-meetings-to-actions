# Output templates

## Action table
| ID | Task | Owner | Due | Confidence | Evidence |
|----|------|-------|-----|------------|----------|
| A1 | ... | Name or UNASSIGNED | YYYY-MM-DD or unspecified | high/medium/low | "verbatim quote" |

## Recap draft (brief)
Subject: Recap - <meeting title>, <date>

Hi all, short summary in two sentences.
Decisions: one bullet each.
Actions: Owner - task - due.
Still open: bullets, each naming who must confirm.

DRAFT - NOT SENT. Review owners and dates before distributing.

## Recap draft (formal)
Same fields with headed sections: Purpose, Attendees, Decisions, Action Register, Open Items, Next Meeting.

## actions.json shape
```json
{
  "decisions": [{"text": "...", "evidence": "verbatim quote"}],
  "actions": [
    {"id": "A1", "task": "...", "owner": "Name or UNASSIGNED",
     "due": "YYYY-MM-DD or unspecified", "confidence": "high|medium|low",
     "evidence": "verbatim quote"}
  ]
}
```