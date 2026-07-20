# Evaluation and Holdout Validation

Use this reference when selecting metrics, combining evaluators, or preparing final validation.

## Evaluation Stack

Use the cheapest reliable evaluator for each claim:

| Evaluator | Good at | Cannot prove alone |
| --- | --- | --- |
| Deterministic code | Schema, source grounding, counts, latency, cost, exact matches | Semantic value, nuance, factual explanations |
| Calibrated AI reviewer | Relevance, completeness, open-ended error categories | Final truth without human calibration |
| Human review | Product value, factual correctness, ambiguous trade-offs | Cheap exhaustive coverage at scale |

Bind every reviewer result to the exact source, output, rubric version, and task hash when possible.

## Metric Design

Prefer a portfolio rather than one score:

- validity and grounding gates;
- precision or false-positive measures;
- recall or omission measures;
- severity-weighted semantic errors;
- duplicate and overlap measures;
- latency, requests, tokens, and cost;
- variance across repeated stochastic runs;
- human correction or deletion rate when available.

Report micro and macro aggregates when sample sizes differ. A macro gain can hide a micro regression, and the reverse.

## Comparable Runs

Require the same:

- source dataset and split;
- product and annotation standards;
- reviewer rubric;
- metric definitions and thresholds;
- model and runtime settings unless they are the primary variable;
- parser and post-processing unless they are the primary variable.

Reject strict A/B merging when configurations differ. A mixed snapshot may be used only when clearly labeled diagnostic-only.

## Holdout Protocol

1. Prepare the holdout outside optimizer access.
2. Cover representative difficulty, length, input modes, and known risk dimensions.
3. Keep it disjoint from development and calibration data.
4. Freeze code, configuration, prompts, metrics, thresholds, and evaluators.
5. Validate permissions and structure without exposing labels to optimization.
6. Run the holdout once.
7. Produce aggregate results and a controlled error summary.
8. Request final human approval.

If holdout validation fails:

- reject the candidate;
- preserve the failed evidence;
- move exposed holdout cases into development data;
- diagnose the root cause;
- prepare a new unseen holdout for the next final attempt.

Never keep rerunning the same holdout until it passes.

## Decision Guidance

Accept only when all gates pass and the primary benefit is robust to semantic review, variance, and cost. Reject when evidence is insufficient or regressions outweigh gains. Use `needs_human` only for a concrete unresolved product judgment, not as a substitute for incomplete work.

## Final Report Minimum

- decision and current-best version;
- evaluation contract versions;
- development and holdout dataset identities;
- baseline and candidate configuration;
- automatic and semantic metrics;
- regressions, failures, retries, and uncertainty;
- requests, tokens, latency, and estimated cost;
- holdout protocol compliance;
- remaining risks;
- required human approval.
