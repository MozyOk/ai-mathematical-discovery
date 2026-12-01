import Mathlib.Data.Finset.Powerset

namespace MathDiscovery

/-- The number of subsets of any finite set of natural numbers is 2 to its cardinality. -/
theorem subset_count (s : Finset ℕ) : s.powerset.card = 2 ^ s.card :=
  Finset.card_powerset s

end MathDiscovery
