"""Run Claim 6 falsification, checker, and weight-erasure control."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path


HERE = Path(__file__).resolve().parent


def run(command: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, capture_output=True, text=True, check=False)


def main() -> int:
    with tempfile.TemporaryDirectory(prefix="claim-6-") as directory:
        certificate = Path(directory) / "counterexample.json"
        counterexample = run(
            [
                sys.executable,
                str(HERE / "verify_counterexample.py"),
                "--output",
                str(certificate),
            ]
        )
        checker = run(
            [sys.executable, str(HERE / "independent_check.py"), str(certificate)]
        )
        control = run(
            [
                sys.executable,
                str(HERE / "verify_counterexample.py"),
                "--erase-weights",
            ]
        )
        passed = (
            counterexample.returncode == 0
            and checker.returncode == 0
            and control.returncode != 0
            and "CLAIM_6_COUNTEREXAMPLE=REJECTED" in control.stdout
        )
        print("CLAIM_6_COUNTEREXAMPLE_OUTPUT")
        print(counterexample.stdout.strip())
        print("CLAIM_6_CHECKER_OUTPUT")
        print(checker.stdout.strip())
        print("CLAIM_6_NEGATIVE_CONTROL_OUTPUT")
        print(control.stdout.strip())
        print(
            json.dumps(
                {
                    "claim": 6,
                    "counterexample_exit": counterexample.returncode,
                    "checker_exit": checker.returncode,
                    "negative_control_exit": control.returncode,
                    "negative_control_rejected_counterexample": (
                        "CLAIM_6_COUNTEREXAMPLE=REJECTED" in control.stdout
                    ),
                    "passed": passed,
                },
                sort_keys=True,
            )
        )
        print(
            "CLAIM_6_HISTORICAL_REJECTED_INTERPRETATION="
            + ("PASS" if passed else "FAIL")
        )
        print(
            "LIMITATION=Section 4.2 restricts the lower bound to retained "
            "input points, so weight encoding is assumption-violating"
        )
        return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
