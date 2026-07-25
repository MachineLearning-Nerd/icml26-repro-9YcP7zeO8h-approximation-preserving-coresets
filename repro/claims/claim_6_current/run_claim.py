"""Run current support-only Claim 6 proof and loose-overlap control."""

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
    with tempfile.TemporaryDirectory(prefix="claim-6-current-") as directory:
        certificate = Path(directory) / "derivation.json"
        derivation = run(
            [
                sys.executable,
                str(HERE / "verify_derivation.py"),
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
                str(HERE / "verify_derivation.py"),
                "--loose-overlap-control",
            ]
        )
        passed = (
            derivation.returncode == 0
            and checker.returncode == 0
            and control.returncode != 0
        )
        print("CLAIM_6_SUPPORT_DERIVATION_OUTPUT")
        print(derivation.stdout.strip())
        print("CLAIM_6_SUPPORT_CHECKER_OUTPUT")
        print(checker.stdout.strip())
        print("CLAIM_6_SUPPORT_NEGATIVE_CONTROL_OUTPUT")
        print(control.stdout.strip())
        print(
            json.dumps(
                {
                    "claim": 6,
                    "derivation_exit": derivation.returncode,
                    "checker_exit": checker.returncode,
                    "negative_control_exit": control.returncode,
                    "passed": passed,
                },
                sort_keys=True,
            )
        )
        print(f"CLAIM_6_STATUS={'VERIFIED' if passed else 'BLOCKED'}")
        return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
