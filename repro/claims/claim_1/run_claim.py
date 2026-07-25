"""Run the valid certificate, independent checker, and failing control."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path


HERE = Path(__file__).resolve().parent


def run(command: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, text=True, capture_output=True, check=False)


def main() -> int:
    with tempfile.TemporaryDirectory(prefix="claim-1-") as directory:
        certificate = Path(directory) / "certificate.json"
        valid = run(
            [
                sys.executable,
                str(HERE / "verify.py"),
                "--beta",
                "1/1",
                "--output",
                str(certificate),
            ]
        )
        checker = run(
            [sys.executable, str(HERE / "independent_check.py"), str(certificate)]
        )
        control = run(
            [sys.executable, str(HERE / "verify.py"), "--beta", "99/100"]
        )
        control_passed = control.returncode != 0
        summary = {
            "claim": 1,
            "verifier_exit": valid.returncode,
            "checker_exit": checker.returncode,
            "negative_control_exit": control.returncode,
            "negative_control_expected_nonzero": control_passed,
            "passed": (
                valid.returncode == 0
                and checker.returncode == 0
                and control_passed
            ),
        }
        print("CLAIM_1_VALID_OUTPUT")
        print(valid.stdout.strip())
        print("CLAIM_1_CHECKER_OUTPUT")
        print(checker.stdout.strip())
        print("CLAIM_1_NEGATIVE_CONTROL_OUTPUT")
        print(control.stdout.strip())
        print(json.dumps(summary, sort_keys=True))
        print(f"CLAIM_1_STATUS={'VERIFIED' if summary['passed'] else 'BLOCKED'}")
        return 0 if summary["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
