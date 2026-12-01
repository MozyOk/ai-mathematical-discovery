import Mathlib.Tactic.Ring

namespace MathDiscovery

/-- Sum of the integers from 0 through n, inclusive. -/
def triangular : ℕ → ℕ
  | 0 => 0
  | n + 1 => triangular n + (n + 1)

theorem twice_triangular (n : ℕ) : 2 * triangular n = n * (n + 1) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change 2 * (triangular n + (n + 1)) = (n + 1) * (n + 1 + 1)
    calc
      2 * (triangular n + (n + 1)) = 2 * triangular n + 2 * (n + 1) := by ring
      _ = n * (n + 1) + 2 * (n + 1) := by rw [ih]
      _ = _ := by ring

end MathDiscovery
