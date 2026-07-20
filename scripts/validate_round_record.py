#!/usr/bin/env python3
"""Validate a completed Loop Engineering round record."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


REQUIRED_SECTIONS = (
    "Decision Target",
    "Evaluation Contract",
    "Baseline",
    "Falsifiable Hypothesis",
    "Change",
    "Run Results",
    "Review and Diagnosis",
    "Decision",
    "Evidence",
)

REQUIRED_FIELDS = (
    "Product standard",
    "Annotation standard",
    "Reviewer rubric",
    "Metric definition",
    "Acceptance policy",
    "Dataset version",
    "Evaluation contract changed",
    "Rebaselined",
    "Primary variable",
    "Invariants",
    "Outcome",
    "Best updated",
    "Holdout used",
    "System frozen before holdout",
    "Holdout run count",
    "Run artifact",
    "Comparison",
    "Review",
)

PLACEHOLDER_RE = re.compile(r"\b(?:TODO|TBD|FIXME)\b|<[^>\n]+>", re.IGNORECASE)
SECRET_RE = re.compile(
    r"(?:Authorization\s*:\s*Bearer\s+\S+|\bsk-[A-Za-z0-9_-]{8,}|"
    r"(?:API_KEY|ACCESS_TOKEN|SECRET)\s*=\s*\S+)",
    re.IGNORECASE,
)


def _field_value(text: str, label: str) -> str | None:
    match = re.search(
        rf"^-\s*{re.escape(label)}\s*:\s*(.*?)\s*$",
        text,
        re.IGNORECASE | re.MULTILINE,
    )
    return match.group(1).strip() if match else None


def _is_yes(value: str | None) -> bool:
    return (value or "").casefold() in {"yes", "true"}


def _is_no(value: str | None) -> bool:
    return (value or "").casefold() in {"no", "false"}


def validate_round_record_text(text: str) -> list[str]:
    errors: list[str] = []

    if not re.search(r"^#\s+Loop\s+.+?/\s*Round\s+\S+", text, re.MULTILINE):
        errors.append("Missing '# Loop <id> / Round <number>' title")

    for section in REQUIRED_SECTIONS:
        if not re.search(rf"^##\s+{re.escape(section)}\s*$", text, re.MULTILINE):
            errors.append(f"Missing required section: {section}")

    for field in REQUIRED_FIELDS:
        value = _field_value(text, field)
        if value is None:
            errors.append(f"Missing required field: {field}")
        elif not value:
            errors.append(f"Required field is empty: {field}")

    if PLACEHOLDER_RE.search(text):
        errors.append("Record contains an unresolved placeholder")
    if SECRET_RE.search(text):
        errors.append("Record may contain a secret or credential")

    contract_changed = _field_value(text, "Evaluation contract changed")
    rebaselined = _field_value(text, "Rebaselined")
    if _is_yes(contract_changed) and not _is_yes(rebaselined):
        errors.append("Rebaselined must be yes when Evaluation contract changed is yes")
    if contract_changed is not None and not (_is_yes(contract_changed) or _is_no(contract_changed)):
        errors.append("Evaluation contract changed must be yes or no")

    outcome = (_field_value(text, "Outcome") or "").casefold()
    if outcome and outcome not in {"accept", "reject", "needs_human"}:
        errors.append("Outcome must be accept, reject, or needs_human")

    best_updated = _field_value(text, "Best updated")
    if outcome == "accept" and not _is_yes(best_updated):
        errors.append("Best updated must be yes when Outcome is accept")
    if outcome in {"reject", "needs_human"} and not _is_no(best_updated):
        errors.append("Best updated must be no unless Outcome is accept")

    holdout_used = _field_value(text, "Holdout used")
    frozen = _field_value(text, "System frozen before holdout")
    run_count_text = _field_value(text, "Holdout run count")
    try:
        run_count = int(run_count_text or "")
    except ValueError:
        run_count = -1
        if run_count_text is not None:
            errors.append("Holdout run count must be an integer")

    if _is_yes(holdout_used):
        if not _is_yes(frozen):
            errors.append("System frozen before holdout must be yes when Holdout used is yes")
        if run_count != 1:
            errors.append("Holdout run count must be exactly 1 when Holdout used is yes")
    elif _is_no(holdout_used):
        if run_count != 0:
            errors.append("Holdout run count must be 0 when Holdout used is no")
    elif holdout_used is not None:
        errors.append("Holdout used must be yes or no")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path, help="Completed round record Markdown file")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON")
    args = parser.parse_args()

    try:
        text = args.record.read_text(encoding="utf-8")
    except OSError as exc:
        errors = [f"Unable to read record: {exc}"]
    else:
        errors = validate_round_record_text(text)

    payload = {"ok": not errors, "record": str(args.record), "errors": errors}
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    elif errors:
        print("Round record validation failed:")
        for error in errors:
            print(f"- {error}")
    else:
        print("Round record validation passed.")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
