# Roadmap

The acceptance thresholds below are pilot criteria, to be frozen with task-level details before running each phase.

## Phase 0: Research Infrastructure

**Hypothesis** — A CPU-only environment can replay the full verification procedure on three known results with pinned versions and public artifacts.

**Experiment** — Run the registered finite checks, build matching universal statements and audit their dependencies on a clean checkout and a CI runner.

**Success** — Three matching proofs, one recorded counterexample per domain, complete run record, green CI with archived results.

**Rejection** — Any missing artifact, unfixed dependency, missing witness or unapproved axiom after one rerun with the same inputs.

## Phase 1: Rediscovery

**Hypothesis** — A blinded fixed-budget pipeline can recover known targets from examples across the three domains.

**Experiment** — Freeze twelve known targets and synthetic variants, split visible examples from sealed adversarial tests, and run random, rule and static LLM generation.

**Success** — Recover and verify at least six targets, including at least one per domain. Report performance of each baseline.

**Rejection** — Below six, a zero-recovery domain, or evidence that solutions leaked from the task packaging.

## Phase 2: Conjecture Generation

**Hypothesis** — With equal budgets, exact counterexamples improve the rate of producing a useful, provable candidate.

**Experiment** — Compare static and iterative prompting and a two-model review arm on the same twelve paired tasks and three repeats. Keep reviewers blind to the arm.

**Success** — At least two additional tasks yield a paired top-four audited proof with iterative feedback and no extra sealed false survivors.

**Rejection** — A nonpositive paired gain or extra sealed false survivors. Preserve intermediate outcomes as inconclusive.

## Phase 3: Generalization

**Hypothesis** — One sound weakening or parameterization of an existing claim enlarges its scope without sacrificing predictive content.

**Experiment** — Extend subset counting to a weight polynomial or derive the equality criterion of the planar determinant bound. Test zero, boundary and degenerate cases and then formalize.

**Success** — One strictly broader or equality-characterizing theorem with semantic review and an audited proof.

**Rejection** — Every candidate is falsified, equivalent in scope, or relies on unregistered extra hypotheses or budget.

## Phase 4: Novelty Investigation

**Hypothesis** — A reproducible novelty review can resolve whether a candidate is known, equivalent, or still uncertain.

**Experiment** — Search Mathlib, OEIS and relevant literature by synonyms and equivalent forms. Record dates, coverage and candidates. Request domain expert review.

**Success** — A traceable disposition for three candidates with independent feedback on any novelty claim.

**Rejection** — An equivalent earlier result defeats a novelty claim. A missing expert assessment leaves that claim unresolved.

## Phase 5: Autonomous Mathematical Discovery

**Hypothesis** — A fixed-budget agent can finish the propose–refute–formalize–record loop on unseen task families with limited human intervention.

**Experiment** — Run sandboxed generation and exact oracles with frozen caps and compare against Phase 2. Count intervention and keep a human publication gate.

**Success** — At least one independently reviewed, meaningful candidate with an audited proof, reproducible logs and at most one substantive intervention, within budget.

**Rejection** — Budget overrun, manual repair beyond the cap, a semantic mismatch, or a result that collapses under independent review.
