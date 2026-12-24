#!/usr/bin/env python3
"""Lightweight writing checks for plain-text/Markdown resume and cover drafts."""
import argparse
import json
import re
from pathlib import Path

PLACEHOLDER = re.compile(r"\[\s*(?:NEED|TODO|TBD)\s*[:\]]|\bTBD\b", re.I)
HYPE = re.compile(r"\b(?:leverage[ds]?|spearhead(?:ed|ing)?|transformative|visionary|passionate|dynamic|results[- ]driven|proven track record|seamless|robust|scrappy|seasoned|veteran)\b", re.I)
AGE = re.compile(r"\b(?:\d{2}\+?\s+years(?:\s+of)?\s+experience|still\s+hands[- ]on)\b", re.I)
PRONOUN = re.compile(r"\b(?:I|my|me|mine)\b")

def inspect(text, kind):
    findings = []
    for n, line in enumerate(text.splitlines(), 1):
        checks = [
            ("error", "draft-placeholder", PLACEHOLDER.search(line)),
            ("warning", "stock-phrase", HYPE.search(line)),
            ("warning", "age-cue", AGE.search(line)),
            ("warning", "em-dash", "—" in line),
        ]
        if kind == "resume":
            checks.append(("warning", "first-person", PRONOUN.search(line)))
        for level, rule, found in checks:
            if found:
                findings.append({"line": n, "severity": level, "rule": rule})
    return findings

def self_test():
    assert not inspect("Built an evaluation workflow.\nLed eight staff.", "resume")
    assert any(x["rule"] == "draft-placeholder" for x in inspect("[NEED: scope]", "resume"))
    assert any(x["rule"] == "first-person" for x in inspect("I led the team.", "resume"))
    assert not any(x["rule"] == "first-person" for x in inspect("I led the team.", "cover"))
    assert any(x["rule"] == "stock-phrase" for x in inspect("Spearheaded a transformative journey.", "resume"))
    assert any(x["rule"] == "age-cue" for x in inspect("20+ years of experience", "resume"))
    assert any(x["rule"] == "em-dash" for x in inspect("Built — then launched.", "resume"))
    print("All writing-check self-tests passed.")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", type=Path)
    parser.add_argument("--kind", choices=["resume", "cover"], default="resume")
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    if not args.path:
        parser.error("path is required unless --self-test is set")
    findings = inspect(args.path.read_text(encoding="utf-8"), args.kind)
    print(json.dumps({"file": args.path.name, "kind": args.kind, "findings": findings,
                      "limitation": "Writing lint only; not factual validation, layout review, or ATS certification."}, indent=2))
    return int(any(f["severity"] == "error" or args.strict for f in findings))

if __name__ == "__main__":
    raise SystemExit(main())
