# Measurement Model

**Status:** candidate measurement model  
**Empirical status:** unvalidated  
**Last updated:** 2026-07-22

This document defines candidate operational measures for testing the AI Native Company thesis. It does not establish targets, benchmarks, maturity grades, or demonstrated outcomes.

## Measurement principles

1. Measure verified outcomes, not raw agent activity.
2. Include execution, review, rework, escalation, maintenance, and incident costs.
3. Separate speed from quality and quality from business value.
4. Compare against a credible baseline or counterfactual.
5. Segment by workflow risk, repeatability, domain, and maturity.
6. Preserve human outcomes, including cognitive load, skill retention, and contestability.
7. Prefer disaggregated measures over a single synthetic maturity score.
8. Define acceptance and quality criteria before observing results.
9. Treat vendor-reported ROI and self-reported productivity as hypothesis-generating unless independently validated.
10. Record missingness and detection limits rather than interpreting absent data as success.

## Units of analysis

Measurements may be taken at four levels:

- **workflow:** one bounded sequence of human-agent work;
- **team:** a recurring set of workflows and operators;
- **company:** aggregate capacity, coordination, governance, and economics;
- **integration event:** admission of a person, team, tool, business unit, office, or acquired organization.

Results should not be generalized across levels without an explicit argument.

## M1 — Error-adjusted productive capacity

**Question:** Does governed human-agent work increase useful output without equivalent growth in human labor or headcount?

### Primary measures

- accepted workflow completions per human hour;
- median and tail cycle time for accepted completions;
- first-pass acceptance rate;
- rework hours per accepted completion;
- exception-handling hours per accepted completion;
- downstream defect or correction rate;
- customer or stakeholder outcome quality where observable;
- total cost per accepted completion, including model, tool, review, maintenance, and incident cost.

### Candidate operationalization

```text
error-adjusted throughput = accepted completions / total attributable human hours
```

The denominator includes execution, review, rework, escalation, exception handling, and maintenance attributable to the measured workflow. A quality-weighted variant may be used only when the quality scale is specified in advance and independently auditable.

### Interpretation constraint

Raw output volume, tokens generated, tasks initiated, or agent utilization do not establish productive capacity.

### Failure condition

The capacity claim is weakened when apparent throughput gains disappear after review, rework, exception handling, maintenance, or downstream harm is included.

## M2 — Complexity containment

**Question:** Does coordination and governance overhead grow more slowly than useful organizational capacity?

### Primary measures

- coordination hours per accepted completion;
- governance and approval hours per accepted completion;
- number and age of unresolved ownership questions;
- approval latency by risk class;
- policy exceptions per 100 workflows;
- duplicated tools or agents serving materially equivalent functions;
- management and administrative cost per unit of verified output;
- ratio of overhead growth to accepted-output growth over a defined period.

### Candidate operationalization

```text
overhead intensity = coordination + governance + exception hours
                     -------------------------------------------
                              accepted completions
```

A company demonstrates complexity containment only when overhead intensity remains stable or declines while quality, human, and risk outcomes do not deteriorate.

### Failure condition

The claim is weakened when the agentic control layer becomes an additional bureaucracy without replacing existing coordination or governance burden.

## M3 — Integration capability

**Question:** Does explicit organizational state and reusable admission control reduce the time, cost, and risk of integrating new capabilities?

### Primary measures

- time to authorized productive access;
- time to first accepted workflow completion;
- time to searchable, permission-correct knowledge availability;
- time to reconcile policies, roles, tools, data, and ownership;
- integration labor hours and total cost;
- unresolved integration exceptions at 30, 60, and 90 days;
- cross-team workflow completion rate;
- retention of critical personnel and relationships;
- security, privacy, policy, and operational incidents attributable to integration.

### Comparison rule

Compare similar integration events where possible. At minimum, normalize for size, domain, regulatory burden, preexisting system quality, leadership commitment, cultural distance, and transaction complexity.

### Failure condition

The claim is weakened when culture, incentives, compensation, conflicts, tacit knowledge, or political authority dominate outcomes and the proposed architecture does not materially improve them.

## M4 — Knowledge retention and reuse

**Question:** Does governed institutional state reduce loss of useful organizational knowledge and key-person dependency?

### Primary measures

- retrieval precision and recall for predefined tasks;
- provenance accuracy;
- percentage of retrieved material that is current and permission-correct;
- successful knowledge reuse in accepted work;
- onboarding time to independent performance;
- critical workflows dependent on one individual;
- stale or contradicted knowledge detected before use;
- maintenance hours per reusable knowledge asset.

### Interpretation constraint

Repository size, embedding count, indexed documents, or retrieval frequency do not establish useful knowledge retention.

### Failure condition

The claim is weakened when captured knowledge is stale, context-poor, distrusted, permission-inaccurate, or more expensive to maintain than the value it creates.

## M5 — Governance advantage

**Question:** Do explicit authority, review, escalation, and evidence reduce unmanaged AI use and improve incident response?

### Primary measures

- unauthorized model or tool use;
- consequential outputs released without required review;
- policy violations per 100 workflows;
- percentage of consequential actions with complete authority and provenance records;
- mean time to detect, contain, correct, and learn from incidents;
- recurrence rate after corrective action;
- percentage of exceptions resolved through the designated authority path;
- operator understanding of escalation and contestability rights.

### Detection constraint

Reported incident counts must be interpreted with detection capability. Better observability can initially increase detected incidents even while underlying risk declines.

### Failure condition

The claim is weakened when formal governance drives work underground, creates ceremonial compliance, or records activity without enabling meaningful accountability or correction.

## M6 — Human leverage and justified delegation

**Question:** Does risk-proportionate delegation improve outcomes relative to both human-only work and maximum automation?

### Primary measures

- decision or output quality by risk class;
- human attention per accepted completion;
- cognitive load and interruption burden;
- frequency and quality of human overrides;
- ability to contest, halt, and reverse agent outputs;
- operator skill retention over time;
- accountability clarity after errors;
- trust calibration rather than raw trust level;
- employee and customer experience where relevant.

### Comparison rule

Where possible, compare three conditions:

1. human-only execution;
2. governed risk-proportionate delegation;
3. maximum feasible automation.

### Failure condition

The claim is weakened when humans become ceremonial reviewers, lose the ability to detect errors, cannot meaningfully contest outputs, or retain formal accountability without practical control.

## Baselines and counterfactuals

Preferred comparisons, in descending order of inferential strength:

1. randomized or staggered rollout across comparable workflows;
2. matched workflows or teams with and without the intervention;
3. difference-in-differences where parallel trends are plausible;
4. interrupted time series with a stable pre-intervention baseline;
5. repeated within-workflow comparison using predefined quality gates;
6. retrospective comparison with explicit confounder analysis;
7. expert judgment or self-report, used only as supplementary evidence.

No before-and-after comparison should be interpreted causally without addressing concurrent changes in staffing, leadership, process design, software, demand, incentives, and data quality.

## Segmentation requirements

At minimum, report results by:

- workflow risk class;
- task repeatability or ambiguity;
- human-only, governed-delegation, or high-automation condition;
- implementation maturity;
- operator experience level;
- business unit or domain where material;
- incident severity;
- baseline quality and process maturity.

Aggregated results can conceal failures in high-risk or low-frequency workflows.

## Minimum viable dataset

For an initial bounded workflow, collect:

- workflow identifier and version;
- risk class;
- baseline or comparison identifier;
- start and completion timestamps;
- accepted, rejected, corrected, or escalated outcome;
- predefined acceptance result;
- human execution, review, rework, escalation, and exception hours;
- model, tool, and infrastructure cost;
- downstream corrections or defects;
- authority path and reviewer role;
- incidents, policy exceptions, and detection method;
- operator feedback on cognitive load, trust calibration, and contestability;
- missing fields and reason for missingness.

## Measurement hazards

- Goodhart effects from optimizing a narrow metric;
- hidden transfer of work to reviewers or downstream teams;
- selective measurement of successful workflows;
- quality scales defined after results are known;
- missing maintenance and integration costs;
- survivorship and selection bias;
- confounding from better management or process redesign;
- averaging across incompatible risk classes;
- mistaking user satisfaction for correctness;
- treating absence of detected incidents as evidence of safety;
- measuring setup cost as steady-state cost or ignoring setup cost entirely;
- failing to track model, workflow, or policy version changes;
- attributing demand growth to productivity gains.

## Evidence packet requirements

Each reported result should identify:

- claim and measurement identifier;
- workflow and population scope;
- baseline or counterfactual;
- observation period;
- inclusion and exclusion rules;
- missing data;
- quality and acceptance definitions;
- confounders considered;
- effect direction and uncertainty;
- adverse or countervailing outcomes;
- whether the result is descriptive, correlational, or plausibly causal.

## Decision rule

No single measure establishes that a company is AI-native or that the thesis is true. Confidence should update only when multiple outcome, cost, risk, and human measures improve against a credible comparison, persist beyond novelty and setup effects, and do not conceal material harm in high-risk segments.
