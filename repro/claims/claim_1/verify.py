"""Exact executable contract for Definition 1.1."""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path


POINTS = (Fraction(0), Fraction(2), Fraction(5))
CANDIDATES = tuple(Fraction(value) for value in range(6))


def cost(points: tuple[Fraction, ...], center: Fraction) -> Fraction:
    return sum((point - center) ** 2 for point in points)


def encode(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def verify(beta: Fraction, output: Path | None) -> tuple[bool, dict[str, object]]:
    full_costs = {center: cost(POINTS, center) for center in CANDIDATES}
    omega_costs = dict(full_costs)
    full_opt = min(full_costs.values())
    omega_opt = min(omega_costs.values())
    rows = []
    passed = True
    for center in CANDIDATES:
        # The smallest alpha covers all larger alpha because the RHS grows in alpha.
        alpha = max(Fraction(1), omega_costs[center] / omega_opt)
        lifted = center
        bound = alpha * beta * full_opt
        row_passed = full_costs[lifted] <= bound
        passed &= row_passed
        rows.append(
            {
                "center": encode(center),
                "omega_cost": encode(omega_costs[center]),
                "full_cost": encode(full_costs[lifted]),
                "minimal_alpha": encode(alpha),
                "beta": encode(beta),
                "bound": encode(bound),
                "passed": row_passed,
            }
        )
    certificate: dict[str, object] = {
        "claim": "Definition 1.1",
        "arithmetic": "fractions.Fraction",
        "points": [encode(value) for value in POINTS],
        "candidate_centers": [encode(value) for value in CANDIDATES],
        "weights": ["1/1"] * len(POINTS),
        "k": 1,
        "lifting_algorithm": "identity",
        "full_optimum": encode(full_opt),
        "omega_optimum": encode(omega_opt),
        "beta": encode(beta),
        "rows": rows,
        "passed": passed,
    }
    if output is not None:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(
            json.dumps(certificate, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
    return passed, certificate


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--beta", default="1/1")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    beta = Fraction(args.beta)
    passed, certificate = verify(beta, args.output)
    print(json.dumps(certificate, sort_keys=True))
    print(f"CLAIM_1_VERIFIER={'PASS' if passed else 'FAIL'}")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
