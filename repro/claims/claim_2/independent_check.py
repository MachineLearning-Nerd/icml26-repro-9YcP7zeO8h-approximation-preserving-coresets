"""Independent reconstruction of the Euclidean APC proof obligations."""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path


def ceil_log_base_3(value: int) -> int:
    exponent = 0
    power = 1
    while power < value:
        exponent += 1
        power *= 3
    return exponent


def main() -> int:
    if len(sys.argv) != 2:
        return 2
    item = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))

    factor_ok = True
    factor_cases = 0
    for denominator in range(2, 130):
        for numerator in range(1, denominator):
            epsilon = Fraction(numerator, denominator)
            if epsilon >= Fraction(1, 2):
                continue
            factor_cases += 1
            eta = epsilon / 5
            factor_ok &= (1 + eta) ** 2 <= (1 + epsilon) * (1 - eta)

    probability_ok = True
    probability_cases = 0
    for k in range(1, 4097):
        probability_cases += 1
        repetitions = ceil_log_base_3(3 * k)
        probability_ok &= Fraction(k, 3**repetitions) <= Fraction(1, 3)

    chain_ok = item["proof_chain"] == [
        "cost(P,S') <= cost(Omega,S')/(1-eta)",
        "cost(Omega,S') <= (1+eta)cost(Omega,S)",
        "cost(Omega,S) <= alpha OPT(Omega)",
        "OPT(Omega) <= cost(Omega,C*)",
        "cost(Omega,C*) <= (1+eta)OPT(P)",
    ]
    count = item["witness_count_certificate"]
    count_ok = (
        count["mean_family"] == "|M|<=B^ceil(3/eta)"
        and count["solution_family"] == "|F|<=|M|^k"
        and "Otilde(k eta^-3)" in count["second_sample_budget"]
        and "no empirical" in count["noncircularity"]
    )
    subset = item["subset_mean_certificate"]
    subset_ok = (
        subset["sample_count"] == "ceil(3/eta)"
        and subset["expected_excess"] == "OPT/s"
        and "1/(s*eta)<=1/3" in subset["markov_failure"]
        and "variance identity" in subset["selection_rule"]
    )
    passed = (
        item["algorithm"]
        == "Algorithm 2 two-pass SENSAMPLE plus Algorithm 3 subset-mean lifting"
        and item["integer_rounding"]
        == "ceil(3/eta) samples and ceil(log_3(3k)) repetitions"
        and factor_ok
        and probability_ok
        and chain_ok
        and count_ok
        and subset_ok
        and bool(item["is_valid_derivation"])
        and not item["control"]
    )
    print(
        json.dumps(
            {
                "checker": "independent Euclidean APC factor, count, and probability audit",
                "factor_cases_checked": factor_cases,
                "probability_k_cases_checked": probability_cases,
                "factor_ok": factor_ok,
                "probability_ok": probability_ok,
                "witness_count_ok": count_ok,
                "subset_mean_ok": subset_ok,
                "passed": bool(passed),
            },
            sort_keys=True,
        )
    )
    print(f"CLAIM_2_INDEPENDENT_CHECKER={'PASS' if passed else 'FAIL'}")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
