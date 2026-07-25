"""Independent exact checker for the Theorem 2.2 counterexample."""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path


def parse(value: str) -> Fraction:
    return Fraction(value)


def main() -> int:
    if len(sys.argv) != 2:
        return 2
    item = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    epsilon = parse(item["epsilon"])
    # Re-derive Algorithm 1 without importing the generator.
    cluster_size = Fraction(2)
    cluster_cost = Fraction(1)
    total_cost = Fraction(1)
    average = cluster_cost / cluster_size
    mu = {
        0: Fraction(1, 4)
        * (
            1 / cluster_size
            + 0 / cluster_cost
            + 0 / total_cost
            + average / total_cost
        ),
        1: Fraction(1, 4)
        * (
            1 / cluster_size
            + 1 / cluster_cost
            + 1 / total_cost
            + average / total_cost
        ),
    }
    success = Fraction(0)
    rows_ok = True
    for expected, row in zip(((0, mu[0]), (1, mu[1])), item["outcomes"], strict=True):
        point, probability = expected
        estimate = Fraction(point * point) / probability
        error = abs(estimate - 1)
        preserved = error <= epsilon
        success += probability if preserved else 0
        rows_ok &= row["sampled_point"] == point
        rows_ok &= parse(row["probability"]) == probability
        rows_ok &= parse(row["coreset_cost"]) == estimate
        rows_ok &= parse(row["relative_error"]) == error
        rows_ok &= bool(row["preserved"]) == preserved
    symbolic_ok = (
        item["constant_quantifier"] == "for every C>0"
        and item["delta_definition"] == "delta_C=exp(-epsilon^2/(2C))"
        and parse(item["raw_sample_expression"]) == Fraction(1, 2)
        and item["rounding"] == "ceil"
        and item["m"] == 1
        and item["required_success"] == "1-delta_C>0"
    )
    passed = (
        rows_ok
        and mu[0] + mu[1] == 1
        and success == 0
        and parse(item["success_probability"]) == 0
        and symbolic_ok
        and bool(item["is_counterexample"])
    )
    print(
        json.dumps(
            {
                "checker": "independent exhaustive outcome enumeration",
                "mu_sum": str(mu[0] + mu[1]),
                "success_probability": str(success),
                "symbolic_constant_family_checked": symbolic_ok,
                "passed": bool(passed),
            },
            sort_keys=True,
        )
    )
    print(f"CLAIM_4_INDEPENDENT_CHECKER={'PASS' if passed else 'FAIL'}")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
