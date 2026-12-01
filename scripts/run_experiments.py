"""Run the three registered calibration experiments and write a JSON record."""

import argparse
import json
import os
import platform
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter

import sympy

from experiments.calibrate import EXPERIMENTS

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="out/calibration.json", type=Path)
    args = parser.parse_args()

    registration = json.loads((ROOT / "experiments/preregistration.json").read_text())
    report = {
        "schema_version": 1,
        "protocol": registration["protocol"],
        "method": registration["method"],
        "started_at_utc": datetime.now(timezone.utc).isoformat(),
        "runtime": {
            "python": platform.python_version(),
            "sympy": sympy.__version__,
            "os": platform.system(),
            "architecture": platform.machine(),
            "cpu_visible": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else os.cpu_count(),
            "gpu_used": False,
        },
        "provenance": {
            "ai_model_in_run": None,
            "prompt_in_run": None,
            "attempts_per_experiment": 1,
            "paid_api_cost_usd": 0,
            "human_interventions_during_run": 0,
            "stages_measured": ["enumeration", "finite_refutation"],
        },
        "experiments": {},
    }
    failed = []
    for identifier, run in EXPERIMENTS.items():
        start = perf_counter()
        result = run()
        result["wall_seconds"] = perf_counter() - start
        target = tuple(registration["experiments"][identifier]["known_target"])
        rows = result["candidates"]
        refuted = sum(row["status"] == "refuted" for row in rows)
        result["summary"] = {
            "unique": len(rows),
            "refuted": refuted,
            "survived": len(rows) - refuted,
            "known_target_survived": any(
                row["candidate"] == target and row["status"] == "survived_finite_check"
                for row in rows
            ),
        }
        report["experiments"][identifier] = result
        if not result["summary"]["known_target_survived"] or refuted == 0:
            failed.append(identifier)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    if failed:
        raise SystemExit(f"Registered calibration criteria failed: {', '.join(failed)}")


if __name__ == "__main__":
    main()
