# Refuted calibration conjectures

The complete tuple list and first witnesses in enumeration order are in [the run record](../logs/phase-0-calibration.json).

| Experiment | Claim | Counterexample |
| --- | --- | --- |
| EXP-001 | 2 S(n) = n² | n=1 gives 2 on the left and 1 on the right. |
| EXP-002 | A set of n elements has 3^n subsets. | n=1 has two subsets. |
| EXP-003 | 2\|det(u,v)\| ≤ normSq(u)+normSq(v)−1 | u=(−1,−1), v=(−1,1) gives 4 ≤ 3. |

All 130 recorded refutations occurred during discovery. These three small grammar searches supply no evidence that the holdout catches overfitting. A follow-up should include holds that agree on the visible samples and diverge on the sealed cases.
