"""Independent checker: intentionally imports nothing from verify.py."""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path


def parse(value: str) -> Fraction:
    return Fraction(value)


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: independent_check.py CERTIFICATE.json", file=sys.stderr)
        return 2
    certificate = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    points = tuple(parse(value) for value in certificate["points"])
    candidates = tuple(parse(value) for value in certificate["candidate_centers"])
    beta = parse(certificate["beta"])
    recomputed = {
        center: sum((point - center) ** 2 for point in points)
        for center in candidates
    }
    optimum = min(recomputed.values())
    rows = certificate["rows"]
    passed = len(rows) == len(candidates)
    for center, row in zip(candidates, rows, strict=True):
        alpha = max(Fraction(1), recomputed[center] / optimum)
        bound = alpha * beta * optimum
        passed &= parse(row["center"]) == center
        passed &= parse(row["omega_cost"]) == recomputed[center]
        passed &= parse(row["full_cost"]) == recomputed[center]
        passed &= parse(row["minimal_alpha"]) == alpha
        passed &= parse(row["bound"]) == bound
        passed &= recomputed[center] <= bound
        passed &= bool(row["passed"])
    passed &= bool(certificate["passed"])
    print(
        json.dumps(
            {
                "checker": "independent exact-rational recomputation",
                "rows_checked": len(rows),
                "passed": bool(passed),
            },
            sort_keys=True,
        )
    )
    print(f"CLAIM_1_INDEPENDENT_CHECKER={'PASS' if passed else 'FAIL'}")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
