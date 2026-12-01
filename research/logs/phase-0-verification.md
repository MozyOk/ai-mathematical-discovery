# Phase 0 local verification

- Environment: Linux x86_64, 9 visible CPU threads, CPU-only. Python 3.12.14, SymPy 1.14.0, Lean 4.19.0 (6caaee842e94), Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b.
- Preregistration was recorded locally in `df784f9` before the run and published afterward in [the public registration commit](../../commit/cb1c77b47308324e3bdd9ce5a0fd0b263c4d1923). Rule-based calibration was one run per experiment. Python tests: 3/3 passed. Exact counts and run timings are recorded in the adjacent JSON.
- The first selective Mathlib cache call used repository-relative file paths, which the cache CLI could not resolve in a downstream project. Using Lean module names fetched and unpacked 798 files. Retrieval took 32.2 s, with dependencies already cloned.
- `lake build` succeeded in 2.9 s after cache retrieval. `lake env lean scripts/Audit.lean` succeeded. Both observations are local.
- Author semantic check: inclusive endpoints, universal domains and squared norm definition match the three formal declarations. Independent review and novelty assessment are pending. All three target statements are known facts used for calibration.
- The implementation and documentation were prepared with Codex assistance. The deployment does not expose the exact model label, token count or inferred authoring cost. The exact main brief is represented by the charter and preregistration. No model inference or paid API ran inside the experiment.
- Across 136 distinct candidates, 130 (95.6%) were refuted and six survived the finite checks. Three registered known targets were recovered. Three other survivors are looser forms of the same lattice bound in the declared domain. No discovery survivor was first refuted on holdout.
