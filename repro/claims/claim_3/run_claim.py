"""Run Claim 3 proof certificate, checker, and factor-three control."""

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
    with tempfile.TemporaryDirectory(prefix="claim-3-") as directory:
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
                "--lifting-factor",
                "3",
            ]
        )
        passed = (
            derivation.returncode == 0
            and checker.returncode == 0
            and control.returncode != 0
        )
        print("CLAIM_3_DERIVATION_OUTPUT")
        print(derivation.stdout.strip())
        print("CLAIM_3_CHECKER_OUTPUT")
        print(checker.stdout.strip())
        print("CLAIM_3_NEGATIVE_CONTROL_OUTPUT")
        print(control.stdout.strip())
        print(
            json.dumps(
                {
                    "claim": 3,
                    "derivation_exit": derivation.returncode,
                    "checker_exit": checker.returncode,
                    "negative_control_exit": control.returncode,
                    "passed": passed,
                },
                sort_keys=True,
            )
        )
        print(f"CLAIM_3_STATUS={'VERIFIED' if passed else 'BLOCKED'}")
        return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
