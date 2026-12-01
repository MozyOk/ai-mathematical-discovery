# Evaluation and baselines

The Phase 0 JSON records each coefficient tuple, its first counterexample when found, its split, counts, software, CPU visibility, cost and wall time. The corresponding Lean build log records proof and dependency outcomes. The source, claim, formalization and mathematical proof checks have separate denominators.

| Metric | Numerator and denominator |
| --- | --- |
| Generated and unique | Raw proposals, then equivalence classes under the registered canonicalizer |
| Refutation rate | Distinct candidates with an exact witness / distinct candidates actually checked |
| New holdout refutation rate | Distinct discovery survivors first refuted on the sealed set / discovery survivors checked there |
| Lean statement success | Semantically matching, elaborated statements / claims sent to formalization |
| Lean proof success | Built and audited proofs / claims sent to proof search. Also report end-to-end per submitted proposal. |
| Known theorem rediscovery | Recovered targets / all preregistered targets, reported per task and arm |
| Novelty status | Counts of known, candidate, unresolved search and expert-reviewed. Retain queries, coverage and equivalents. |
| Human intervention | Counts of substantive edits to hypotheses, prompts, tests or proofs by type and stage |
| Time and inference cost | Wall time, CPU if recorded, model requests, input/output tokens, estimated or billed cost with currency and source |
| Single model versus multi-model | Paired tasks with separate generation and review roles, report effect size and confidence interval where feasible |

Report a zero-denominator rate as null. Keep duplicate and invalid outputs in raw counts. Deduplication uses normalized syntax plus documented domain-specific mappings, with ambiguous equivalences adjudicated blind. For inequalities, logical strength and equivalence are different fields.

## Next comparison design

Freeze 12 tasks across the three domains and record the family, aligned math statement, sealed cases and a result ledger before generation. Include close false generalizations, matched for complexity, which survive all visible examples. A separate evaluator exposes only the visible examples. Outside knowledge may leak through pretraining, so label recovery of a known target separately and include synthetic variants with freshly chosen parameters. Use the same deterministic oracle and proof-selection budget in every arm.

| Arm | Generator | Feedback |
| --- | --- | --- |
| Random | Uniform sample from finite, declared grammar, fixed seeds | Oracle as in rule arm |
| Rules | Enumerate the same grammar in frozen simplicity order | Oracle as in random arm |
| LLM, static | One recorded model, fixed proposal schema | No witnesses until generation ends |
| LLM, iterative | Same model and initial prompt | Exact witnesses from a discovery-query pool, never the sealed holdout |
| Two models | Same total token and wall budgets, reviewer uses a second model | Same witness protocol as iterative arm |

Pilot budgets are 32 raw slots per task and arm, 2 CPU minutes of exact checks per task, and up to 8,000 total model tokens per LLM arm where measurable. Run 3 fixed seeds where the interface supports them or 3 recorded repeats. Separate common-grammar comparisons from open-generation runs. Freeze the checker and post-generation proof selection rule before the pilot. Report results by task, model, role and intervention. This small pilot screens methodology and reports uncertainty.

The primary outcome is the paired difference in the proportion of tasks with a semantically aligned, audited proof among the top four submitted distinct candidates at equal budgets. A difference of at least 2/12 tasks without higher sealed-set false survivor count supports a larger replication. A nonpositive difference or more false survivors fails the pilot criterion. Ties and inconclusive runs remain in the ledger.
