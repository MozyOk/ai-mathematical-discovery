# Initial statements

| ID | Natural-language statement | Lean declaration | Computed scope |
| --- | --- | --- | --- |
| EXP-001 | For every natural n, twice the sum from 0 through n equals n(n+1). | `MathDiscovery.twice_triangular` | n from 0 to 200 |
| EXP-002 | Every finite set of natural numbers with cardinality n has 2^n subsets. | `MathDiscovery.subset_count` | Canonical representatives {1,…,n}, n from 0 to 12 |
| EXP-003 | For all u=(a,b) and v=(c,d) in ℤ², 2 times the absolute determinant is bounded by the sum of squared Euclidean norms. | `MathDiscovery.twice_abs_det_le_norm_sq_sum` | Each coordinate from −4 to 4 |

For EXP-002 cardinality is invariant under bijection, so enumeration of one representative per n supplies finite calibration. The Lean theorem quantifies over all finite sets of naturals. EXP-003 includes dependent and zero vectors and assumes neither a basis nor a nonzero determinant.

## Follow-up candidates

- EXP-001 — Generalize the polynomial to arithmetic progressions and identify redundant assumptions.
- EXP-002 — Recover the weighted identity Σ t^|S| = (1+t)^n. Use it to test whether the search can improve a candidate after observing a counterexample.
- EXP-003 — Characterize equality in the determinant bound over ℤ². The two square identities used in the inequality suggest testing quarter-turn symmetries and the zero case.
