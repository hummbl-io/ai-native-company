# Falsification Framework

**Status:** candidate falsification framework  
**Last updated:** 2026-07-22

The thesis must be vulnerable to evidence. A claim that cannot lose is not useful.

This framework aligns the six primary hypotheses with the causal mechanisms in `CAUSAL_MODEL.md` and the measures in `MEASUREMENT_MODEL.md`.

## General falsification posture

The thesis should lose confidence when:

- observed gains disappear after full costs and downstream harm are included;
- a credible non-agentic explanation accounts for the same results;
- effects do not persist beyond novelty, implementation support, or selection effects;
- benefits are confined to low-risk workflows but generalized to the company;
- governance improves documentation without improving actual control or correction;
- capacity increases while human capability, accountability, or customer outcomes deteriorate;
- integration remains dominated by factors the architecture does not materially affect;
- evidence cannot distinguish AI-native architecture from ordinary process improvement.

A null or negative result in one context does not automatically falsify the entire parent thesis. It does narrow the boundary conditions and should reduce confidence in claims made beyond the tested scope.

## H1 — Productive capacity

**Hypothesis:** Governed human-agent workflows increase accepted useful output without equivalent growth in attributable human labor, headcount, or total cost.

**Causal mechanisms:** CM1, CM2, CM3, CM4, and CM6.

**Primary measures:** M1, with M5 and M6 as guardrails.

**Predicted observations:**

- accepted completions per total human hour increase;
- cycle time decreases without lower acceptance quality;
- review and rework do not absorb the execution gain;
- total cost per accepted completion improves or remains justified by higher quality or lower risk;
- gains persist after setup and novelty effects.

**Strong weakening evidence:**

- raw output rises but accepted output does not;
- apparent time savings are transferred to reviewers or downstream teams;
- rework, exception, maintenance, or incident costs erase the gain;
- gains occur only in unusually simple workflows and are generalized beyond them;
- a conventional software or process intervention performs equivalently with less complexity.

**Potentially disconfirming pattern:** Across multiple representative workflows, governed agentic intervention fails to improve error-adjusted throughput or total cost relative to credible baselines after implementation maturity is reached.

## H2 — Complexity containment

**Hypothesis:** Coordination, governance, and administrative overhead per unit of accepted output remains stable or declines as organizational capacity grows.

**Causal mechanisms:** CM2, CM3, and CM4, subject to the capacity feedback loop.

**Primary measures:** M2, with M1 and M5 as guardrails.

**Predicted observations:**

- coordination and governance hours per accepted completion decline or remain stable;
- approval latency decreases within equivalent risk classes;
- unresolved ownership and dependency questions decline;
- tool and agent duplication remains controlled;
- quality and policy outcomes do not deteriorate as output grows.

**Strong weakening evidence:**

- the new control layer adds approvals, roles, and reporting without retiring old burden;
- overhead grows as fast as or faster than accepted output;
- employees route around the system to complete work;
- lower measured overhead is produced by missing or unrecorded coordination work.

**Potentially disconfirming pattern:** Mature implementations consistently require more coordination and governance effort per accepted completion than simpler AI-enabled or human-only alternatives with comparable quality and risk.

## H3 — Integration capability

**Hypothesis:** Explicit organizational state and reusable admission controls reduce the time, cost, and risk of integrating new people, capabilities, teams, tools, offices, or acquired organizations.

**Causal mechanisms:** CM1, CM2, CM3, CM4, and CM5.

**Primary measures:** M3, with M4 and M5 as supporting measures.

**Predicted observations:**

- time to authorized productive access declines;
- permission-correct knowledge becomes available earlier;
- policy, role, data, and tool differences are surfaced earlier;
- unresolved integration exceptions decline faster;
- integration incidents and avoidable rework decline;
- justified local variation is preserved rather than indiscriminately standardized.

**Strong weakening evidence:**

- culture, compensation, politics, conflicts, or tacit knowledge remain the dominant causes of delay and failure;
- reusable controls do not transfer across integration events;
- centralization destroys critical relationships, expertise, or autonomy;
- integration speed improves only because due diligence or safeguards are reduced.

**Potentially disconfirming pattern:** Comparable integration events show no material improvement in time, cost, retention, knowledge availability, or incidents after controlling for event size, leadership commitment, and preexisting process quality.

## H4 — Knowledge retention

**Hypothesis:** Governed institutional state reduces loss of useful organizational knowledge, improves permission-correct reuse, and lowers harmful key-person dependency.

**Causal mechanisms:** CM1 and CM4.

**Primary measures:** M4.

**Predicted observations:**

- retrieval precision, recall, provenance accuracy, and currency improve;
- accepted work successfully reuses prior validated knowledge;
- onboarding time decreases;
- critical workflow dependency on single individuals declines;
- stale or contradicted knowledge is detected before consequential use;
- maintenance cost remains proportionate to value.

**Strong weakening evidence:**

- retrieved content is stale, context-poor, permission-inaccurate, or distrusted;
- repository growth does not improve accepted work;
- maintenance burden grows faster than reuse value;
- tacit expertise is flattened into misleading explicit representations;
- key-person dependency is merely hidden rather than reduced.

**Potentially disconfirming pattern:** Governed knowledge systems do not improve predefined retrieval and reuse tasks or create more consequential context errors than the baseline.

## H5 — Governance advantage

**Hypothesis:** Explicit authority, review, escalation, contestability, and evidence reduce unmanaged AI behavior and improve detection, correction, and accountability.

**Causal mechanisms:** CM2, CM4, and CM6.

**Primary measures:** M5, with M6 as a human-control guardrail.

**Predicted observations:**

- unauthorized tool use and unreviewed consequential releases decline;
- authority and provenance records are complete for consequential actions;
- incident detection, containment, correction, and recurrence improve;
- operators understand and use designated escalation paths;
- high-risk workflows receive more effective review than low-risk workflows.

**Strong weakening evidence:**

- formal governance drives work into shadow channels;
- logging expands while actual control remains weak;
- reviewers approve outputs ceremonially;
- incident counts decline only because detection declines;
- accountability remains diffuse after errors.

**Potentially disconfirming pattern:** Mature governed systems do not reduce unmanaged behavior or improve incident outcomes relative to lighter-weight controls, while imposing materially greater burden.

## H6 — Human leverage and justified delegation

**Hypothesis:** Risk-proportionate governed delegation produces better combined outcomes than both human-only execution and maximum feasible automation.

**Causal mechanisms:** CM2, CM4, and CM6.

**Primary measures:** M6, with M1 and M5 as outcome and governance guardrails.

**Predicted observations:**

- low-risk work requires less human attention without degraded quality;
- high-risk work receives effective intervention and contestation;
- override behavior is calibrated rather than absent or indiscriminate;
- operators retain relevant skill and can reconstruct consequential decisions;
- accountability remains aligned with practical control;
- cognitive load shifts away from routine coordination rather than toward constant monitoring.

**Strong weakening evidence:**

- humans become ceremonial reviewers;
- operator skill and error-detection ability erode;
- review burden becomes constant vigilance;
- maximum automation performs better on risk-adjusted outcomes across the tested domain;
- human-only work remains superior after full costs and quality are included;
- humans retain liability without meaningful control.

**Potentially disconfirming pattern:** Governed delegation fails to outperform at least one credible alternative on the combined dimensions of quality, attention, reversibility, skill retention, and accountability.

## Competing explanations

Every empirical claim should be tested against at least these alternatives:

- ordinary process standardization;
- clearer management and ownership;
- better conventional software;
- changes in staffing, capital, or work mix;
- unusually capable early-adopter teams;
- vendor implementation support;
- novelty or Hawthorne effects;
- broader data-quality improvement;
- removal of low-value or difficult cases from the measured population;
- regression to the mean.

When a competing explanation fits the data as well as the AI-native mechanism, causal confidence should remain low.

## Evidence strength

### Tier 1 — Strong causal evidence

Randomized, staggered, matched, or otherwise credible comparative designs with predefined measures, complete cost accounting, sufficient observation time, and transparent adverse outcomes.

### Tier 2 — Moderate causal evidence

Interrupted time series, difference-in-differences, or repeated comparisons with plausible assumptions and explicit confounder analysis.

### Tier 3 — Descriptive operational evidence

Auditable case records, workflow telemetry, incident evidence, and outcome measures without a strong counterfactual.

### Tier 4 — Correlational or self-reported evidence

Surveys, interviews, reported ROI, adoption statistics, and observational associations.

### Tier 5 — Hypothesis-generating evidence

Vendor marketing, anecdotes, expert opinion, conceptual analogy, and speculative scenarios.

Lower-tier evidence may motivate research but should not independently promote a causal claim to high confidence.

## Confidence-update rule

For each claim:

- increase confidence only when predicted mechanisms and outcomes appear together;
- decrease confidence when adverse or null results recur in representative conditions;
- narrow scope when effects depend strongly on moderators;
- preserve uncertainty when credible alternatives remain unresolved;
- never treat absence of detected failure as proof of safety;
- record changes in the claim registry rather than silently changing prose.

## Evidence standards

Prioritize direct operational evidence, primary sources, controlled comparisons, transparent case records, and explicit negative results. Vendor surveys and self-reported ROI may generate hypotheses but should not independently establish them.
