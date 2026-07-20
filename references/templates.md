# Loop Engineering Templates

Use these templates as starting points. Replace every placeholder before validation.

## Campaign Setup

```markdown
# Loop <loop-id>

## Objective
- Current problem: <observable problem>
- Final decision: <decision this loop supports>
- Out of scope: <excluded work>
- Maximum rounds: <number>
- Non-improvement limit: <number>
- Request, time, and cost budgets: <limits>

## Evaluation Contract
- Product standard: <version>
- Annotation standard: <version>
- Reviewer rubric: <version>
- Metric definition: <version>
- Acceptance policy: <version>
- Dataset manifest: <version or hash>

## Splits
- Development: <identity and count>
- Calibration: <identity and count>
- Holdout: <not ready / isolated / ready>
```

## Completed Round Record

The validator requires these exact section names and field labels.

```markdown
# Loop <loop-id> / Round <number>

## Decision Target
- Current problem: <observable problem>
- Decision: <replacement or policy decision>
- Out of scope: <excluded work>

## Evaluation Contract
- Product standard: <version>
- Annotation standard: <version>
- Reviewer rubric: <version>
- Metric definition: <version>
- Acceptance policy: <version>
- Dataset version: <version>
- Evaluation contract changed: no
- Rebaselined: no

## Baseline
- Version: <baseline identity>
- Evidence: <artifact path>

## Falsifiable Hypothesis
If <one primary change>, then <metric expectation>, while <gates> remain satisfied; otherwise reject.

## Change
- Primary variable: <one variable>
- Invariants: <fixed conditions>

## Run Results
- Requests: <count>
- Primary metric: <baseline, candidate, delta>
- Gate results: <pass or failures>

## Review and Diagnosis
- Review mode: <human / calibrated AI / diagnostic main flow>
- Root cause: <category>
- Main regression: <result>

## Decision
- Outcome: <accept / reject / needs_human>
- Best updated: <yes / no>
- Holdout used: <yes / no>
- System frozen before holdout: <yes / no / not_applicable>
- Holdout run count: <0 or 1>

## Evidence
- Run artifact: <path>
- Comparison: <path>
- Review: <path>
```

When `Evaluation contract changed` is `yes`, set `Rebaselined` to `yes` and compare only against the new baseline. When `Holdout used` is `yes`, the system must be frozen and the run count must be exactly `1`.

## Final Approval Summary

```markdown
# Loop <loop-id> Final Report

## Decision
- Recommended outcome: <accept / reject / needs_human>
- Current best: <version>
- Candidate: <version>
- Human approval: <pending / approved / rejected>

## Evidence
- Evaluation contract: <versions>
- Development result: <summary and links>
- Holdout result: <not run / passed / failed>
- Regressions and uncertainty: <summary>
- Requests, tokens, time, and cost: <summary>

## Remaining Risk
- <risk and mitigation>
```
