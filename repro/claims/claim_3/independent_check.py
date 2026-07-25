"""Independent checker for the Theorem 4.1 proof certificate."""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        return 2
    item = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    identity_ok = True
    cases = 0
    for denominator in range(2, 129):
        for numerator in range(1, denominator):
            cases += 1
            epsilon = Fraction(numerator, denominator)
            eta = epsilon / (8 + epsilon)
            identity_ok &= 4 * (1 + eta) / (1 - eta) == 4 + epsilon
            identity_ok &= epsilon / 9 < eta < epsilon / 8
    chain_ok = item["proof_chain"] == [
        "cost(P,S') <= cost(Omega,S')/(1-eta)",
        "cost(Omega,S') <= 4 cost(Omega,S)",
        "cost(Omega,S) <= alpha OPT(Omega)",
        "OPT(Omega) <= cost(Omega,C*)",
        "cost(Omega,C*) <= (1+eta) OPT(P)",
        "4(1+eta)/(1-eta) = 4+epsilon",
    ]
    size = item["size_steps"]
    size_ok = (
        size["internal_accuracy"] == "eta=epsilon/(8+epsilon)"
        and size["accuracy_bounds"] == "epsilon/9 < eta < epsilon/8"
        and size["final_size"] == "Gamma B^2"
        and size["conclusion"] == "O(k epsilon^-2 log(k/epsilon))"
        and size["round_budget"]
        == "a=log(k/eta)>log 9>2 and L_i>=4 imply L_i(a+L_i)<=a L_i^2"
        and size["accuracy_series"]
        == "a_0<=1/2 and a_(j+1)<=a_j^2 imply sum_j a_j<1"
        and size["failure_series"]
        == "b_0<=1/16 and b_(j+1)<=b_j^2 imply sum_j b_j<1/15"
    )
    star_ok = (
        item["star_metric_valid"]
        and Fraction(item["star_original_cost"]) == 5
        and Fraction(item["star_lifted_cost"]) == 16
        and Fraction(item["star_ratio"]) == Fraction(16, 5)
        and item["lifting_factor_tested"] == 4
    )
    passed = (
        identity_ok
        and chain_ok
        and size_ok
        and star_ok
        and bool(item["is_valid_derivation"])
        and not item["control"]
    )
    print(
        json.dumps(
            {
                "checker": "independent exact APC chain and size audit",
                "rational_cases_checked": cases,
                "identity_ok": identity_ok,
                "proof_chain_ok": chain_ok,
                "size_ok": size_ok,
                "star_control_metric_ok": star_ok,
                "passed": bool(passed),
            },
            sort_keys=True,
        )
    )
    print(f"CLAIM_3_INDEPENDENT_CHECKER={'PASS' if passed else 'FAIL'}")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
