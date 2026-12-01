# Agent participation

External agents can read the task manifest, return structured candidate records, run the Python oracle and ask Lean to verify a formalization. Keep proposal and independent review in separate sessions with independent context. The experiment runner requires no AI runtime. Record generation and review prompts, exact model labels if surfaced, tool budgets, time, attempts, known costs, and the source of human changes.

## Next Codex prompt

```text
Open the AI as a Mathematical Discovery Engine research repository. Read AGENTS.md,
research/charter.md, benchmarks/README.md and the Phase 1 and 2 roadmap. Implement a
small blinded EXP-002 pilot for the paired hypothesis that counterexample feedback
increases the fraction of sound, provable candidates at equal budget.

First commit preregistration. Freeze the grammar, visible inputs, discovery-query
pool, sealed boundary cases, exact oracle, evaluation rates, random seeds, repeat
count, candidate budget and falsification rule. Include a false candidate n+1
which agrees with subset count for n=0 and 1 and fails at n=2, and synthesize
similarly confusable variants for weighted subset counts. Give the generator the
input examples only. Keep target formulas, answers and sealed tests out of its
context, including tool output. Keep the initial experiment and historical logs intact.

Implement fixed-seed random and fixed-order rule baselines and a shared candidate
schema. Use an external ChatGPT/Codex session for single-model static and
iterative feedback arms if available. Optionally add a budget-matched two-model
arm using the same oracle. Record unrun arms explicitly. Do not fabricate token
counts, model names, independent review or costs. Use the same checker and proof
selection policy for every arm. Report duplicate counts, counterexamples,
failure split, wall time and substantive human intervention.

Formalize the weighted subset-count identity separately as a known reproduction
and check statement semantics. Run lake build and the axiom audit. Preserve all
results and failed trials. Write a short evidence memo with uncertainty. Open a
reviewable PR, with no claim of novelty without relevant sources and domain
expert assessment.
```
