"""Exact counterexample family for Theorem 2.2's delta quantifier."""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path


def encode(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def build(epsilon: Fraction) -> tuple[bool, dict[str, object]]:
    # P={0,1}, A=S={0}, k=N=m=1.  Algorithm 1's four terms are exact.
    mu_zero = Fraction(1, 4) * (
        Fraction(1, 2) + 0 + 0 + Fraction(1, 2)
    )
    mu_one = Fraction(1, 4) * (
        Fraction(1, 2) + 1 + 1 + Fraction(1, 2)
    )
    full_cost = Fraction(1)
    outcomes = []
    success_probability = Fraction(0)
    for point, probability in ((0, mu_zero), (1, mu_one)):
        sampled_cost = Fraction(point * point, 1) / probability
        relative_error = abs(sampled_cost - full_cost) / full_cost
        preserved = relative_error <= epsilon
        if preserved:
            success_probability += probability
        outcomes.append(
            {
                "sampled_point": point,
                "probability": encode(probability),
                "inverse_probability_weight": encode(1 / probability),
                "coreset_cost": encode(sampled_cost),
                "full_cost": encode(full_cost),
                "relative_error": encode(relative_error),
                "preserved": preserved,
            }
        )
    # For every C>0 choose delta=exp(-epsilon^2/(2C)).  The raw sample
    # expression simplifies symbolically to 1/2, independently of C.
    raw_sample_expression = Fraction(1, 2)
    rounded_m = 1
    is_counterexample = (
        mu_zero + mu_one == 1
        and raw_sample_expression > 0
        and raw_sample_expression <= 1
        and rounded_m == 1
        and success_probability == 0
    )
    certificate: dict[str, object] = {
        "claim": "Theorem 2.2",
        "metric": {"points": [0, 1], "distance_0_1": 1},
        "P": [0, 1],
        "A": [0],
        "solution_family": [[0]],
        "k": 1,
        "N": 1,
        "epsilon": encode(epsilon),
        "mu": {"0": encode(mu_zero), "1": encode(mu_one)},
        "outcomes": outcomes,
        "success_probability": encode(success_probability),
        "constant_quantifier": "for every C>0",
        "delta_definition": "delta_C=exp(-epsilon^2/(2C))",
        "delta_domain_proof": "C>0 => -epsilon^2/(2C)<0 => 0<delta_C<1",
        "raw_sample_expression": encode(raw_sample_expression),
        "rounding": "ceil",
        "m": rounded_m,
        "required_success": "1-delta_C>0",
        "is_counterexample": is_counterexample,
    }
    return is_counterexample, certificate


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--epsilon", default="1/4")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    is_counterexample, certificate = build(Fraction(args.epsilon))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(certificate, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
    print(json.dumps(certificate, sort_keys=True))
    print(
        "CLAIM_4_COUNTEREXAMPLE="
        + ("VALID" if is_counterexample else "REJECTED")
    )
    return 0 if is_counterexample else 1


if __name__ == "__main__":
    sys.exit(main())
