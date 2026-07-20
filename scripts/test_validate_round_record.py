import unittest

from validate_round_record import validate_round_record_text


VALID_RECORD = """# Loop search-quality / Round 2

## Decision Target
- Current problem: Relevant documents are missed.
- Decision: Decide whether candidate-v2 replaces baseline-v1.
- Out of scope: Changing the embedding model.

## Evaluation Contract
- Product standard: product-v1
- Annotation standard: annotation-v1
- Reviewer rubric: reviewer-v2
- Metric definition: metrics-v1
- Acceptance policy: gates-v1
- Dataset version: development-v3
- Evaluation contract changed: no
- Rebaselined: no

## Baseline
- Version: baseline-v1
- Evidence: artifacts/baseline-v1.json

## Falsifiable Hypothesis
If the title weight increases, recall should improve without reducing precision below the gate.

## Change
- Primary variable: title weight 1.0 to 1.2
- Invariants: model, dataset, metrics, reviewer, and thresholds

## Run Results
- Requests: 100
- Primary metric: recall 0.71 to 0.75
- Gate results: all passed

## Review and Diagnosis
- Review mode: calibrated-main-review
- Root cause: generation_strategy
- Main regression: none observed

## Decision
- Outcome: accept
- Best updated: yes
- Holdout used: no
- System frozen before holdout: not_applicable
- Holdout run count: 0

## Evidence
- Run artifact: artifacts/round-002.json
- Comparison: artifacts/round-002-comparison.json
- Review: reviews/round-002.md
"""


class RoundRecordValidationTests(unittest.TestCase):
    def test_accepts_a_complete_record(self):
        self.assertEqual(validate_round_record_text(VALID_RECORD), [])

    def test_rejects_missing_evaluation_versions(self):
        record = VALID_RECORD.replace("- Reviewer rubric: reviewer-v2\n", "")
        errors = validate_round_record_text(record)
        self.assertTrue(any("Reviewer rubric" in error for error in errors))

    def test_requires_rebaseline_when_the_evaluation_contract_changes(self):
        record = VALID_RECORD.replace(
            "- Evaluation contract changed: no\n",
            "- Evaluation contract changed: yes\n",
        )
        errors = validate_round_record_text(record)
        self.assertTrue(any("Rebaselined" in error for error in errors))

    def test_rejects_reused_holdout_evidence(self):
        record = (
            VALID_RECORD
            .replace("- Holdout used: no\n", "- Holdout used: yes\n")
            .replace(
                "- System frozen before holdout: not_applicable\n",
                "- System frozen before holdout: yes\n",
            )
            .replace("- Holdout run count: 0\n", "- Holdout run count: 2\n")
        )
        errors = validate_round_record_text(record)
        self.assertTrue(any("Holdout run count" in error for error in errors))

    def test_rejects_placeholders_and_secrets(self):
        record = VALID_RECORD.replace(
            "- Comparison: artifacts/round-002-comparison.json",
            "- Comparison: TODO\n- Debug value: Authorization: Bearer sk-live-secret-value",
        )
        errors = validate_round_record_text(record)
        self.assertTrue(any("placeholder" in error.lower() for error in errors))
        self.assertTrue(any("secret" in error.lower() for error in errors))


if __name__ == "__main__":
    unittest.main()
