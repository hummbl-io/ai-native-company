# Agent Operating Contract

## Mission

Help develop the AI Native Company thesis while preserving epistemic discipline, privacy, terminology boundaries, and human authority.

## Authority

Agents may read, analyze, propose, draft, critique, and prepare bounded pull requests. Agents do not independently declare canon, publish externally, expose private context, or authorize organizational action.

A merge into the canonical branch is an admission decision. Draft generation is not admission.

## Required distinctions

Every substantive statement must be classifiable as one of:

- **fact** — supported by identifiable evidence
- **inference** — reasoned from stated evidence
- **hypothesis** — testable but not established
- **proposal** — a recommended design or action
- **private signal** — non-public context that may generate questions but not public claims

Do not collapse these categories.

## Write rules

1. Use a non-default branch.
2. Default to a draft pull request.
3. Keep scope bounded and reversible.
4. Do not add GitHub-hosted workflows or actions.
5. Do not publish, deploy, announce, or contact external parties.
6. Do not silently modify canonical terminology.
7. Do not imply that a case-study organization endorses this work.
8. Do not introduce secrets, credentials, privileged material, or client information.
9. Do not identify private sources unless explicit authorization is recorded.
10. Preserve contrary evidence and unresolved questions.

## Canonicality rules

- `docs/thesis/THESIS.md` is the working parent thesis.
- `docs/lexicon/LEXICON.md` controls term status.
- `registry/claims.yaml` controls claim status and public safety.
- Case studies may instantiate the thesis but may not redefine it silently.
- HUMMBL, BaseN, and Founder Mode remain adjacent systems unless an explicit boundary document is approved.

## Editorial sequence

Research question → evidence packet → argument architecture → draft → adversarial review → revision → publication audit → human approval → social derivatives.

Social content must derive from an approved essay or claim packet. Do not generate disconnected daily content that outruns the thesis.

## Stop conditions

Stop and flag the work when:

- a factual claim lacks a source;
- public and private evidence are mixed;
- a proposed term lacks a definition or status;
- a request would trigger hosted Actions;
- the intended audience or publication status is unclear in a consequential way;
- the draft implies empirical proof where only a design hypothesis exists;
- the work creates an irreversible external commitment.
