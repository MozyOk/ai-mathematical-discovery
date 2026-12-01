import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MathDiscovery

/-- The area of the lattice parallelogram is bounded by half the sum of squared lengths. -/
theorem twice_abs_det_le_norm_sq_sum (a b c d : ℤ) :
    2 * |a * d - b * c| ≤ a^2 + b^2 + c^2 + d^2 := by
  have upper : 2 * (a * d - b * c) ≤ a^2 + b^2 + c^2 + d^2 := by
    nlinarith [sq_nonneg (a - d), sq_nonneg (b + c)]
  have lower : -(2 * (a * d - b * c)) ≤ a^2 + b^2 + c^2 + d^2 := by
    nlinarith [sq_nonneg (a + d), sq_nonneg (b - c)]
  rcases le_total 0 (a * d - b * c) with h | h
  · simpa [abs_of_nonneg h] using upper
  · rw [abs_of_nonpos h]
    linarith

end MathDiscovery
