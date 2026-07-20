---
name: loop-engineering
description: Use when an AI or software system needs repeated, evidence-based improvement through baselines, controlled experiments, evaluation metrics, reviewer calibration, acceptance decisions, or holdout validation.
---

# Loop Engineering

## Core Principle

Treat every iteration as a decision under a versioned evaluation contract. Never change the system and the ruler in the same comparable round.

## Non-Negotiable Rules

1. Define the decision before changing anything.
2. Freeze the product standard, annotations, reviewer rubric, metric definitions, thresholds, and dataset version for a comparable round.
3. Change one primary variable per round. Record all unavoidable secondary changes.
4. Establish a reproducible baseline before evaluating a candidate.
5. Classify the root cause before choosing what to modify.
6. Set acceptance and rollback gates before seeing candidate results.
7. Preserve rejected rounds and failed runs. Never report only the best attempt.
8. Freeze the complete system before reading holdout data. Run a holdout set once.
9. Require explicit human approval before production promotion when consequences are material.

## Workflow

### 1. Orient

Read existing product standards, datasets, evaluators, experiment records, and production configuration. Reuse local conventions instead of creating a parallel system.

If standards or evaluation layers are unclear, read [references/governance.md](references/governance.md) before planning a round.

### 2. State the Decision

Write:

- the current observed problem;
- the concrete decision this loop must support;
- what is out of scope;
- the cost, time, request, and round limits.

Reject goals such as "make it better." Prefer "decide whether candidate B replaces baseline A without violating gates X and Y."

### 3. Freeze the Evaluation Contract

Version these independently:

- product standard;
- annotation standard or reference labels;
- reviewer rubric and reviewer configuration;
- metric definitions;
- acceptance policy and thresholds;
- dataset manifest and split assignments.

When any evaluation layer changes, rebaseline before comparing candidates. Do not compare scores produced by different metric or rubric versions as if they share one scale.

### 4. Establish the Baseline

Record code/config identity, model and runtime settings, prompt or algorithm version, dataset version, evaluator versions, raw artifacts, aggregate metrics, known failures, cost, and latency.

For stochastic systems, run enough repetitions to observe variance. Never select one favorable run as the baseline.

### 5. Form a Falsifiable Hypothesis

Use this structure:

> If **one primary change** is made, then **specified metrics** should change by **an expected direction or amount**, while **guardrails** remain satisfied; otherwise reject the candidate.

### 6. Run the Development Evaluation

Validate inputs first. Execute the baseline and candidate under the same contract. Preserve raw outputs, parser results, errors, retries, token/request usage, timing, and environment metadata.

Do not silently merge incompatible runs. Label mixed-configuration analysis as diagnostic-only.

### 7. Review and Diagnose

Combine deterministic checks, calibrated AI review, and human review according to risk. Separate structural validity from semantic quality.

Route the dominant root cause before starting another round:

| Root cause | Correct action |
| --- | --- |
| Generation strategy | Create a one-variable prompt, ranking, retrieval, or algorithm candidate |
| Product standard | Version the standard, update dependent labels, then rebaseline |
| Annotation error | Correct with an audit trail, then recompute affected evidence |
| Metric blind spot | Version the metric and recompute baseline and candidate |
| Reviewer bias | Revise the rubric and recalibrate before generator optimization |
| Code or reliability | Create an engineering fix with regression tests |
| Data coverage | Expand development data without touching the reserved holdout |

### 8. Decide

Choose exactly one outcome:

- `accept`: all gates pass and the benefit justifies observed regressions and cost;
- `reject`: evidence does not support replacement;
- `needs_human`: evidence is valid but a documented product judgment is unresolved.

Update the current best only on `accept`. Preserve the candidate and evidence on every outcome.

### 9. Stop or Continue

Stop when the target is reached, a budget is exhausted, the configured non-improvement limit is hit, or the root cause is no longer the layer being optimized.

Do not keep adding prompt instructions after repeated non-improvement. Move to data, evaluator, architecture, or product-standard work as diagnosed.

### 10. Holdout and Promotion

Read [references/evaluation-and-holdout.md](references/evaluation-and-holdout.md) before final validation.

Freeze code, model, prompt, parser, thresholds, and evaluator versions. Run each untouched holdout set once. If it fails, reject the candidate and move the exposed material into development data. Require a new holdout for the next final attempt.

Generate a final approval report. Do not deploy automatically unless the user explicitly authorized that policy in advance.

## Required Artifacts

Adapt paths to the repository, but preserve these logical artifacts:

- versioned evaluation contract;
- dataset manifest with non-overlapping splits;
- baseline artifact;
- one immutable record per round;
- raw and normalized run outputs;
- reviewer records and calibration evidence;
- comparison and decision report;
- holdout report;
- current-best pointer or campaign state.

Use [references/templates.md](references/templates.md) for compact templates. Validate a completed round record with:

```bash
python scripts/validate_round_record.py path/to/round-record.md
```

Use `--json` for machine-readable output.

## Completion Gate

Before claiming improvement, verify all of the following:

- baseline and candidate used the same evaluation contract;
- the primary change is identifiable;
- every gate was defined before the run;
- failures and regressions are visible;
- semantic review evidence is calibrated or explicitly labeled as diagnostic;
- the decision and best-version update agree;
- holdout claims come only from frozen, one-time evaluation;
- the report contains no secrets or restricted source data.
