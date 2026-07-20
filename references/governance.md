# Standards and Evaluation Governance

Use this reference when defining or changing the evaluation contract.

## Separate the Layers

| Layer | Question | Typical owner | Version when |
| --- | --- | --- | --- |
| Product standard | What outcome is valuable? | Product owner or domain expert | User value or scope changes |
| Annotation standard | How are reference labels written? | Domain annotators | Boundary or labeling guidance changes |
| Reviewer rubric | How is an output judged? | Evaluation owner | Decision semantics or severity guidance changes |
| Metric definition | How is quality computed? | Evaluation engineer | Formula, denominator, matching, or aggregation changes |
| Acceptance policy | What permits promotion? | Product and engineering owners | Risk tolerance or business gate changes |
| Generation strategy | How is output produced? | System owner | Prompt, model, retrieval, ranking, parser, or algorithm changes |

Do not collapse these layers into one prompt document.

## Determine Product Standards

1. Select representative user tasks.
2. Collect positive, negative, and disputed examples.
3. Write ordered priorities and explicit exclusions.
4. Resolve contradictions with product decisions, not model preference.
5. Assign a stable version.

A standard must be specific enough that two qualified reviewers can explain disagreement using the same vocabulary.

## Determine Annotation Standards

1. Pilot annotations across normal, boundary, and adversarial samples.
2. Record boundary, deduplication, uncertainty, and source-grounding rules.
3. Turn recurring disputes into examples.
4. Require provenance and permission metadata.
5. Audit corrections instead of overwriting history.

When labels change, record the old value, new value, reason, reviewer, date, and affected dataset version.

## Calibrate Reviewers

1. Freeze a representative calibration sample.
2. Collect human reference decisions.
3. Run the reviewer without candidate identity or optimizer context.
4. Measure structured-output rate, decision agreement, and high-severity misses.
5. Revise the rubric until predefined calibration gates pass.

Label non-independent main-flow reviews as diagnostic. Do not call them blind review evidence.

## Define Metrics

Map each metric to one product rule. State:

- unit of analysis;
- numerator and denominator;
- matching and normalization rules;
- micro, macro, or weighted aggregation;
- missing and failed-run treatment;
- confidence interval or repetition policy for stochastic systems;
- metric version.

Adding a metric does not prove improvement. Recompute the baseline and candidate with the same new metric version.

## Set Acceptance Policies

Classify metrics before running:

- **Gate**: any violation rejects the candidate.
- **Optimization**: should improve by a defined amount or trade-off.
- **Observation**: reported for diagnosis but does not decide alone.

Never lower a gate after seeing candidate results. If risk tolerance legitimately changes, version the policy and establish a new baseline.

## Root-Cause Change Matrix

| Evidence | Change | Required reset |
| --- | --- | --- |
| Generator misses valid targets | Generation strategy | New candidate round |
| Product priorities changed | Product standard | Labels, evaluator mapping, and baseline |
| Reference label is wrong | Annotation | Affected metrics and baseline evidence |
| Metric hides visible errors | Metric definition | Baseline and all compared candidates |
| Reviewer disagrees with calibrated humans | Reviewer rubric | Reviewer calibration and reviewed evidence |
| Output truncates or parser crashes | Code/config | Regression tests and baseline reliability check |
| Dataset is too narrow | Development dataset | Dataset version and baseline |

## Invariants

- Do not modify standards, metrics, thresholds, or labels mid-round.
- Do not delete difficult samples to make a candidate pass.
- Do not compare values across evaluation versions without recomputation.
- Do not claim an engineering reliability fix improved semantic quality.
- Do not use holdout results to tune the candidate being validated.
