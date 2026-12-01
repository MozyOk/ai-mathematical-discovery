"""Reject missing audits and dependencies outside Lean's standard axioms."""

import re
from pathlib import Path
import sys

AUDIT = Path(__file__).with_name("Audit.lean")
EXPECTED = set(re.findall(r"^#print axioms (\S+)$", AUDIT.read_text(), re.MULTILINE))
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def main() -> None:
    seen = {}
    for line in sys.stdin:
        match = re.fullmatch(r"'([^']+)' (does not depend on any axioms|depends on axioms: \[(.*)\])", line.strip())
        if not match:
            continue
        name, _, dependencies = match.groups()
        if name in seen:
            raise SystemExit(f"Duplicate audit for {name}")
        seen[name] = {value.strip() for value in (dependencies or "").split(",") if value.strip()}

    if not EXPECTED or seen.keys() != EXPECTED:
        raise SystemExit(f"Incomplete audit: expected {sorted(EXPECTED)}, saw {sorted(seen)}")
    for name, dependencies in seen.items():
        unexpected = dependencies - ALLOWED
        if unexpected:
            raise SystemExit(f"{name} depends on unapproved axioms: {sorted(unexpected)}")
    print(f"Axiom audit passed for {len(seen)} declarations.")


if __name__ == "__main__":
    main()
