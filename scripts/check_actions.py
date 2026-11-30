"""Deterministic verifier for meeting action items. Read-only, stdlib only.

Usage: python check_actions.py <transcript> <actions.json> [meeting-date YYYY-MM-DD]
Exit: 0 clean, 1 findings reported, 2 guard failure (fail closed).
Prints one JSON report on stdout.
"""
import datetime
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PATTERNS = os.path.join(HERE, "..", "data", "patterns.json")


class Guard(Exception):
    pass


def norm(text):
    return re.sub(r"\s+", " ", text).strip().lower()


def load_json(path, what):
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError) as exc:
        raise Guard("cannot read %s: %s" % (what, type(exc).__name__))


def read_transcript(path, limit):
    if not os.path.isfile(path):
        raise Guard("transcript path is not a file")
    if os.path.getsize(path) == 0:
        raise Guard("transcript is empty")
    if os.path.getsize(path) > limit:
        raise Guard("transcript exceeds size limit")
    with open(path, "rb") as fh:
        raw = fh.read()
    if b"\x00" in raw:
        raise Guard("transcript looks binary")
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        raise Guard("transcript is not valid UTF-8")


ISO_DATE = r"^\d{4}-\d{2}-\d{2}$"


def parse_date(value):
    if not isinstance(value, str) or not re.match(ISO_DATE, value):
        return None
    try:
        return datetime.date.fromisoformat(value)
    except ValueError:
        return None


def owner_in_text(owner, text):
    pattern = r"(?<!\w)" + re.escape(owner) + r"(?!\w)"
    return re.search(pattern, text, re.IGNORECASE) is not None


def check_action(act, text_n, cfg, meeting):
    issues = []
    ident = str(act.get("id", "?"))
    evidence = norm(str(act.get("evidence", "")))
    if not evidence:
        issues.append("missing evidence quote")
    elif evidence not in text_n:
        issues.append("evidence quote not found verbatim in transcript")
    owner = str(act.get("owner", "")).strip()
    unassigned = owner.lower() in cfg["vague_owners"] and owner != ""
    if not owner:
        issues.append("owner is empty; use UNASSIGNED")
    elif not unassigned and not owner_in_text(norm(owner), text_n):
        issues.append("owner not present in transcript")
    raw_due = act.get("due", "")
    due = raw_due.strip() if isinstance(raw_due, str) else raw_due
    undated = isinstance(due, str) and due.lower() in cfg["unspecified_due"]
    if not undated:
        parsed = parse_date(due)
        if parsed is None:
            issues.append("due is not a valid ISO date")
        elif meeting is not None and parsed < meeting:
            issues.append("due date is before the meeting date")
    conf = str(act.get("confidence", "")).lower()
    if conf not in cfg["confidences"]:
        issues.append("confidence must be high, medium, or low")
    elif conf == "high" and (unassigned or undated):
        issues.append("high confidence requires explicit owner and due date")
    return {"id": ident, "ok": not issues, "issues": issues,
            "gaps": [g for g, f in (("owner", unassigned), ("due", undated)) if f]}


def run(transcript_path, actions_path, meeting_arg):
    cfg = load_json(PATTERNS, "patterns")
    text = read_transcript(transcript_path, int(cfg["max_transcript_bytes"]))
    data = load_json(actions_path, "actions")
    if not isinstance(data, dict) or not isinstance(data.get("actions"), list):
        raise Guard("actions.json must contain an actions list")
    meeting = None
    if meeting_arg:
        meeting = parse_date(meeting_arg)
        if meeting is None:
            raise Guard("meeting date must be YYYY-MM-DD")
    text_n = norm(text)
    decisions = data.get("decisions", [])
    if not isinstance(decisions, list):
        raise Guard("decisions must be a list")
    if not all(isinstance(x, dict) for x in data["actions"] + decisions):
        raise Guard("actions and decisions must contain objects")
    results = [check_action(a, text_n, cfg, meeting) for a in data["actions"]]
    for dec in decisions:
        if not dec.get("evidence") or norm(str(dec["evidence"])) not in text_n:
            results.append({"id": "decision", "ok": False, "gaps": [],
                            "issues": ["decision evidence not found verbatim"]})
    hits = [p for p in cfg["injection_patterns"] if re.search(p, text, re.IGNORECASE)]
    report = {"actions_checked": len(data["actions"]), "results": results,
              "embedded_directive_hits": len(hits)}
    report["ok"] = all(r["ok"] for r in results)
    return report


def main(argv):
    if len(argv) not in (3, 4):
        print(json.dumps({"error": "usage: check_actions.py <transcript> <actions.json> [meeting-date]"}))
        return 2
    try:
        report = run(argv[1], argv[2], argv[3] if len(argv) == 4 else None)
    except Guard as exc:
        print(json.dumps({"error": str(exc)}))
        return 2
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))