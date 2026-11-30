# Extraction rules

## Cues
- Commitment: "I will", "I'll", "I can take", "let me", "[Name] to", "[Name] will", "action:", "AI:", "by <date>".
- Decision: "we decided", "agreed", "let's go with", "approved", "the decision is", "final answer".
- Open question: "we still need to", "not sure", "TBD", "parking lot", "let's revisit".
- Suggestion without acceptance ("maybe we should") is NOT a decision or action; list under open questions.

## Owner resolution
1. Speaker who says "I will/I'll" owns it.
2. "[Name] to X" or "[Name], can you X?" followed by agreement owns it. No agreement -> owner is the name, confidence medium at most.
3. "we", "someone", "the team", "everyone", "TBD" -> `UNASSIGNED` and listed as a gap.
4. Owner must appear in the transcript text. Never infer from job titles.
5. Reassignment later in the meeting overrides the earlier owner; note it in the log.

## Due date resolution
- ISO `YYYY-MM-DD` only. Explicit calendar date in text -> use it.
- Relative ("Friday", "next week", "end of month") -> resolve only if a meeting date was provided; show the resolution in the log. Otherwise `unspecified`.
- Ambiguous ("soon", "ASAP", "after launch") -> `unspecified`.
- A due date earlier than the meeting date is invalid: flag it.

## Confidence rubric
- high: explicit owner AND explicit due date AND clear acceptance.
- medium: one of owner/date implicit or unconfirmed.
- low: both missing, or conflicting statements.

## Edge cases
- Conflicting statements: keep the latest, record the earlier in the log.
- Duplicate actions: merge, keep all quotes.
- Non-English or mixed text: quote in original, summarize in the user's language.
- Very long input: process in sections but keep one global action list; mention truncation if the size limit is hit.
- Speaker labels missing: owners are `UNASSIGNED` unless named in the sentence.