# AI as a Mathematical Discovery Engine

Research Gardenの公開実験リポジトリ。AIが数学的な問いを生成し、反例から修正し、形式証明に進める条件を調べます。記事は [Research Garden](https://mozy-research-garden.vercel.app/) に掲載し、ここには実行可能な実験、証明、失敗と判断の記録を置きます。

## Phase 0 calibration

| ID | Known statement | Finite cases | Generated / unique / refuted |
| --- | --- | ---: | ---: |
| EXP-001 | Doubled triangular sum | 201 | 128 / 120 / 119 |
| EXP-002 | Power-set cardinality | 13 cardinalities, 8,191 subsets | 8 / 7 / 6 |
| EXP-003 | Planar determinant bound | 6,561 vector pairs | 9 / 9 / 5 |

The experiment harness enumerates a declared grammar with exact arithmetic. The initial results concern known mathematics and a CPU-only run. See the [registration](experiments/preregistration.json), [statement correspondence](conjectures/README.md), [JSON evidence](research/logs/phase-0-calibration.json) and [counterexamples](research/negative-results/calibration.md).
Local verification on Lean 4.19.0 built all three declarations and passed the axiom audit. See the [verification record](research/logs/phase-0-verification.md) for timing, dependencies and independent-review status.

## Reproduce

Use Python 3.12.14 and [elan](https://github.com/leanprover/elan). Lean 4.19.0 is pinned in `lean-toolchain`. Mathlib v4.19.0 and its transitive Git revisions are pinned in `lakefile.toml` and `lake-manifest.json`. Dependency retrieval needs network access. Experimental execution runs offline after installation.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m scripts.run_experiments
lake exe cache get Mathlib.Tactic.Ring Mathlib.Tactic.Linarith Mathlib.Data.Finset.Powerset
lake build
mkdir -p out
lake env lean scripts/Audit.lean > out/axioms.txt
cat out/axioms.txt
python scripts/check_axioms.py < out/axioms.txt
```

The [CI workflow](.github/workflows/verify.yml) runs these checks for pushes to main and pull requests and retains the run record and axiom output as artifacts. The audit allows only `propext`, `Classical.choice` and `Quot.sound` for the registered declarations. Formal proofs and finite checks have distinct provenance. The proof domain is recorded in [conjectures](conjectures/README.md).

- [Research charter](research/charter.md)
- [Primary literature and reproducibility notes](research/literature/survey.md)
- [Evaluation and baselines](benchmarks/README.md)
- [Roadmap](research/roadmap.md)
- [Agent protocol and next Codex prompt](agents/README.md)

## Licensing and citation

Code and executable artifacts use MIT. Original prose in `research/`, `conjectures/`, `benchmarks/` and `agents/`, and this README, is offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party works retain their own licenses. Use [CITATION.cff](CITATION.cff) and include the exact commit and run ID.
