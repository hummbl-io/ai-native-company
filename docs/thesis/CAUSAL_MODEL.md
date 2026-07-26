# Causal Model

**Status:** candidate causal model  
**Empirical status:** unvalidated  
**Last updated:** 2026-07-22

This document formalizes how AI-native organizational architecture might produce the outcomes proposed in the working thesis. It is a theory to test, not evidence that the outcomes occur.

## Research question

Under what conditions does an organization designed around governed human-agent workflows produce greater error-adjusted capacity, stronger integration capability, and lower coordination intensity than credible non-agentic or merely AI-enabled alternatives?

## Unit of intervention

The primary intervention is a **governed human-agent workflow**, not a model, prompt, chatbot, or isolated automation.

A governed workflow includes:

- a bounded objective;
- authorized human and agent roles;
- permitted data, tools, and models;
- explicit constraints;
- review and escalation rules;
- observable state transitions;
- acceptance criteria;
- evidence sufficient to reconstruct consequential actions.

## Units of analysis

The theory may be tested at four levels:

1. **workflow** — one recurring sequence of work;
2. **team** — a portfolio of workflows and operators;
3. **company** — aggregate capacity, overhead, risk, and economics;
4. **integration event** — admission of a person, team, tool, office, business unit, or acquired organization.

Evidence at one level does not automatically establish effects at another.

## Core constructs

### Design inputs

- **I — Institutional-context quality:** relevant knowledge, decisions, constraints, provenance, and current state are accessible within correct permissions.
- **A — Authority clarity:** actors know who or what may act, against which resources, under which conditions, and with what review.
- **W — Workflow explicitness and reuse:** recurring work is represented as bounded, inspectable sequences rather than reconstructed informally each time.
- **O — Observability and evidence quality:** consequential actions and outputs can be inspected, attributed, challenged, and corrected.
- **C — Human contestability:** authorized humans can understand, override, escalate, reverse, or reject agent actions in practice.
- **N — Admission discipline:** new people, agents, tools, data, knowledge, and organizational units are evaluated and integrated through repeatable controls.

### Mediating variables

- **R — Retrieval friction:** time and effort required to find current, relevant, permission-correct context.
- **K — Coordination friction:** time and effort required to establish ownership, status, dependencies, approvals, and handoffs.
- **D — Delegation uncertainty:** uncertainty about whether work may be delegated, what limits apply, and who remains accountable.
- **E — Error discovery and correction latency:** time between a meaningful error and its detection, containment, correction, and organizational learning.
- **U — Reusable organizational learning:** validated corrections, decisions, and workflow improvements that become available to later work.

### Primary outcomes

- **P — Error-adjusted productive capacity:** accepted useful output relative to total human attention and total cost.
- **X — Complexity containment:** coordination, governance, and administrative overhead per unit of accepted output.
- **T — Integration capability:** time, cost, and risk required to make a new capability productively and safely usable.
- **M — Knowledge retention and reuse:** preservation, retrieval, and successful reuse of current institutional knowledge.
- **G — Governance quality:** alignment between actual behavior and authorized, reviewable, correctable behavior.
- **H — Human leverage:** improved decision and execution outcomes without reducing humans to ceremonial reviewers or stripping practical control.

## Primary causal chain

```text
Institutional context (I)
Authority clarity (A)
Workflow explicitness (W)
Observability (O)
Human contestability (C)
Admission discipline (N)
            ↓
Lower retrieval friction (R)
Lower coordination friction (K)
Lower delegation uncertainty (D)
Faster error correction (E)
More reusable learning (U)
            ↓
Higher error-adjusted capacity (P)
Lower overhead intensity (X)
Faster and safer integration (T)
Stronger knowledge retention (M)
Better governance alignment (G)
Greater human leverage (H)
```

Every arrow is a hypothesis. Improvement in an input does not guarantee improvement in an outcome.

## Causal mechanisms

### CM1 — Governed context reduces retrieval friction

When relevant institutional context is current, permission-correct, provenance-preserving, and available inside the workflow, humans and agents should spend less time searching, reconstructing prior decisions, and validating stale information.

**Predicted mediator:** lower retrieval time and fewer context-related rework events.

**Boundary condition:** the context must be sufficiently accurate, current, and trusted. More indexed information can increase confusion if provenance, status, contradiction, and permissions are weak.

**Failure mode:** information pollution causes faster access to the wrong context.

### CM2 — Explicit authority reduces delegation uncertainty

When scope, permitted actions, review thresholds, and escalation ownership are defined before execution, operators should spend less time deciding whether work may proceed and should be better able to identify unauthorized behavior.

**Predicted mediator:** lower approval ambiguity and fewer ownership disputes.

**Boundary condition:** authority must be enforceable, intelligible, and aligned with actual organizational power.

**Failure mode:** formal authority differs from practical authority, producing ceremony or shadow work.

### CM3 — Reusable workflows reduce coordination friction

When recurring work has explicit inputs, states, dependencies, acceptance criteria, and exception paths, fewer handoffs should require bespoke reconstruction.

**Predicted mediator:** lower handoff latency, fewer status inquiries, and fewer unresolved dependencies.

**Boundary condition:** the workflow must be recurrent enough to justify representation and flexible enough to handle legitimate variation.

**Failure mode:** brittle standardization suppresses expertise or forces exceptions into unobserved channels.

### CM4 — Observable evidence accelerates correction and learning

When consequential actions preserve sufficient evidence, errors should be easier to detect, attribute, reproduce, and correct. Validated corrections can then modify later workflows or institutional state.

**Predicted mediator:** shorter error-detection and correction latency, lower recurrence, and higher reuse of validated corrections.

**Boundary condition:** evidence must be interpreted by capable reviewers and connected to corrective authority.

**Failure mode:** logging expands without meaningful review, creating observability theater.

### CM5 — Admission discipline improves integration capability

When incoming people, agents, tools, knowledge, teams, and organizations are inventoried, classified, mapped against existing authority and state, and progressively admitted, integration should require less bespoke discovery and create fewer unmanaged dependencies.

**Predicted mediator:** faster policy reconciliation, earlier permission-correct knowledge availability, and fewer unresolved integration exceptions.

**Boundary condition:** integration outcomes may remain dominated by culture, incentives, compensation, client relationships, conflicts, or political authority.

**Failure mode:** the control layer centralizes indiscriminately and destroys valuable local variation.

### CM6 — Contestability enables justified delegation

When humans retain practical ability to understand, challenge, reverse, and improve agent behavior, delegation can expand while preserving accountable control.

**Predicted mediator:** better-calibrated overrides, lower review burden for low-risk work, and stronger intervention for high-risk work.

**Boundary condition:** reviewers must retain competence, time, information, and organizational permission to intervene.

**Failure mode:** humans remain formally accountable but become ceremonial approvers who cannot detect or reverse failures.

## Feedback loops

### Learning loop

```text
execution → evidence → review → validated correction → workflow or state update → later execution
```

This loop is beneficial only when corrections are admitted deliberately. Automatically learning from unverified outputs can institutionalize errors.

### Capacity loop

Greater capacity may create more demand, workflows, tools, and dependencies. Without deliberate retirement and simplification, success can recreate the complexity the architecture is intended to contain.

### Trust loop

Reliable outcomes can support justified trust and broader adoption. Unexplained or uncorrected failures can produce either underuse or automation bias. The desired state is calibrated trust, not maximal trust.

## Necessary assumptions

The primary causal claims depend on at least the following assumptions:

1. **Task observability:** accepted outcomes and meaningful failures can be measured.
2. **Workflow suitability:** at least part of the work is decomposable or recurrent enough for bounded delegation.
3. **Context integrity:** institutional state is sufficiently current, permission-correct, and provenance-preserving.
4. **Practical authority:** formal decision rights correspond to actual ability to act, stop, or escalate.
5. **Meaningful review:** human reviewers retain competence, attention, and independence.
6. **Incentive compatibility:** operators are not rewarded for bypassing the governed path or hiding failures.
7. **Cost completeness:** review, rework, integration, maintenance, and incident costs are counted.
8. **Stable acceptance criteria:** quality is defined before results are evaluated.
9. **No unmeasured work transfer:** apparent gains are not produced by shifting burden to another team or later stage.
10. **Sufficient implementation maturity:** early setup cost and novelty effects are distinguished from steady-state performance.

Violation of an assumption limits or defeats the corresponding causal claim.

## Moderators

The strength and direction of effects may vary with:

- workflow risk and consequence;
- task repeatability and ambiguity;
- data quality and permission complexity;
- regulatory and contractual constraints;
- company size and organizational age;
- partnership versus hierarchical governance;
- leadership authority and change capacity;
- compensation and incentive structures;
- existing process maturity;
- model and tool reliability;
- cybersecurity and vendor concentration;
- integration-event size and cultural distance;
- operator expertise and AI literacy.

The thesis should not assume that one architecture or delegation level is optimal across these conditions.

## Competing explanations and confounders

Observed improvements may be caused by factors other than AI-native architecture, including:

- conventional process standardization;
- stronger management or clearer ownership;
- replacement of legacy software;
- increased staffing or capital investment;
- changes in demand or work mix;
- selection of unusually capable teams;
- removal of low performers or low-value work;
- novelty, attention, or Hawthorne effects;
- broader organizational restructuring;
- improved data quality independent of agents;
- vendor implementation support;
- regression to the mean after a poor baseline period.

Research designs must measure or control these explanations where feasible.

## Countervailing mechanisms

AI-native design may worsen outcomes through:

- governance and documentation overhead;
- automation bias and over-trust;
- human skill erosion;
- institutionalization of incorrect knowledge;
- brittle workflows and excessive centralization;
- shadow AI caused by burdensome controls;
- increased attack surface and vendor dependency;
- diffusion of accountability across humans and agents;
- metric gaming and Goodhart effects;
- accelerated execution of a flawed strategy;
- reduced mentoring and apprenticeship opportunities;
- information overload from excessive evidence production.

The net effect is the beneficial mechanisms minus these countervailing mechanisms and all implementation costs.

## Null and alternative models

### Null model

After accounting for implementation, review, rework, maintenance, and risk, governed human-agent architecture produces no material improvement over the credible baseline.

### Productivity-tool model

Benefits come primarily from better individual tools. Organizational redesign, explicit authority, and evidence architecture add little incremental value.

### Management-quality model

Benefits come from clearer processes, ownership, and leadership. Similar gains would occur without agents.

### Capital-and-scale model

Larger or better-funded companies achieve the outcomes because they can purchase talent, data, and systems; AI-native architecture is correlated with advantage rather than causal.

### Selection model

Early adopters are unusually capable organizations. Their results do not generalize to ordinary firms.

The parent thesis gains credibility only when it explains outcomes beyond these alternatives.

## Testable predictions

### TP1 — Productive capacity

After full execution, review, rework, exception, and maintenance cost is included, governed workflows will show higher accepted completions per human hour than a credible comparison.

### TP2 — Complexity containment

As accepted output grows, coordination and governance hours per accepted completion will remain stable or decline without deterioration in quality or risk outcomes.

### TP3 — Integration capability

Comparable admission or integration events using reusable controls will reach authorized productive use faster and with fewer unresolved exceptions than the baseline.

### TP4 — Knowledge retention

Permission-correct retrieval, provenance accuracy, successful reuse, and reduced key-person dependency will improve without unsustainable maintenance cost.

### TP5 — Governance quality

Unauthorized use, unreviewed consequential releases, repeat incidents, and time to corrective action will decline relative to the baseline.

### TP6 — Human leverage

Risk-proportionate delegation will outperform both human-only work and maximum automation on a combined view of quality, attention, reversibility, skill retention, and accountability.

## Identification strategy

Preferred study designs, subject to feasibility:

1. randomized or staggered rollout across comparable workflows;
2. matched teams or workflows with predefined acceptance criteria;
3. difference-in-differences where parallel trends are plausible;
4. interrupted time series with sufficient pre-intervention observations;
5. repeated within-workflow comparison across risk classes;
6. retrospective case comparison with explicit confounder analysis.

A before-and-after story without a credible counterfactual may support description but should not establish causality.

## Interpretation rule

No company should be labeled AI-native solely because it deploys agents, maintains a knowledge base, or adopts this vocabulary. The thesis receives support only when multiple mechanisms operate as predicted and outcome, cost, risk, and human measures improve against credible alternatives over time.
