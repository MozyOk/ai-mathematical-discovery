"""Enumerate registered formula grammars and test exact integer cases."""

from collections.abc import Callable, Iterable
from itertools import combinations, product

from sympy import expand, symbols

Candidate = tuple[int, ...]
Case = tuple[int, ...]
Check = Callable[[Candidate, Case], bool]


def evaluate(
    candidates: Iterable[Candidate],
    discovery: list[Case],
    holdout: list[Case],
    check: Check,
) -> dict:
    results = []
    for candidate in dict.fromkeys(candidates):
        for split, cases in (("discovery", discovery), ("holdout", holdout)):
            witness = next((case for case in cases if not check(candidate, case)), None)
            if witness is not None:
                results.append({
                    "candidate": candidate,
                    "status": "refuted",
                    "split": split,
                    "counterexample": witness,
                })
                break
        else:
            results.append({"candidate": candidate, "status": "survived_finite_check"})
    return {
        "discovery_cases": len(discovery),
        "holdout_cases": len(holdout),
        "candidates": results,
    }


def number_theory() -> dict:
    cases = [(n, sum(range(n + 1))) for n in range(201)]

    def check(candidate: Candidate, case: Case) -> bool:
        a, b, c, d = candidate
        n, total = case
        return a * total == b * n**2 + c * n + d

    candidates = list(product((1, 2), range(-1, 3), range(-1, 3), range(-1, 3)))
    # Canonicalize scalar multiples before testing exact equalities.
    n, total = symbols("n total")
    normalized = {}
    for a, b, c, d in candidates:
        key = expand(total - (b * n**2 + c * n + d) / a)
        normalized.setdefault(key, (a, b, c, d))
    return evaluate(normalized.values(), cases[:3], cases[3:], check) | {
        "generated": len(candidates),
        "case_fields": ["n", "sum_0_through_n"],
    }


def combinatorics() -> dict:
    cases = [
        (n, sum(1 for size in range(n + 1) for _ in combinations(range(1, n + 1), size)))
        for n in range(13)
    ]
    candidates = list(product(range(1, 5), range(2)))

    def check(candidate: Candidate, case: Case) -> bool:
        base, offset = candidate
        n, count = case
        return count == base ** (n + offset)

    # 1^(n+1) and 1^n denote the same constant.
    unique = [candidate for candidate in candidates if candidate != (1, 1)]
    return evaluate(unique, cases[:2], cases[2:], check) | {
        "generated": len(candidates),
        "case_fields": ["n", "subset_count"],
        "subsets_enumerated": sum(count for _, count in cases),
    }


def lattice() -> dict:
    discovery, holdout = [], []
    for case in product(range(-4, 5), repeat=4):
        (discovery if max(map(abs, case)) <= 1 else holdout).append(case)
    candidates = list(product(range(-1, 2), range(3)))

    def check(candidate: Candidate, case: Case) -> bool:
        offset, scale = candidate
        a, b, c, d = case
        return 2 * abs(a * d - b * c) <= offset + scale * sum(x**2 for x in case)

    return evaluate(candidates, discovery, holdout, check) | {
        "generated": len(candidates),
        "case_fields": ["a", "b", "c", "d"],
    }


EXPERIMENTS = {
    "EXP-001": number_theory,
    "EXP-002": combinatorics,
    "EXP-003": lattice,
}
