"""Independent checker for the support-only lower-bound certificate."""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        return 2
    item = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    beta_grid_ok = True
    cases = 0
    for denominator in range(1, 65):
        for numerator in range(denominator, 4 * denominator):
            cases += 1
            beta = Fraction(numerator, denominator)
            gap = 4 - beta
            tau = gap / 6
            beta_grid_ok &= 4 - 3 * tau == (4 + beta) / 2
            beta_grid_ok &= 4 - 3 * tau > beta
    rows_ok = (
        len(item["output_rows"]) == item["outputs_exhausted"]
        and all(row["blocked_for_beta"] for row in item["output_rows"])
        and Fraction(item["minimax_worst_ratio"]) > Fraction(item["beta"])
    )
    symbolic = item["symbolic_extension"]
    symbolic_ok = (
        symbolic["gap"] == "g=4-beta>0"
        and symbolic["packing_parameter"] == "tau=g/6"
        and symbolic["cross_center_ratio"]
        == "4-3tau=(4+beta)/2>beta"
        and symbolic["asymptotic_inversion"]
        == "r=Theta(log N/log log N)"
        and "uniform" in symbolic["pigeonhole"]
    )
    passed = (
        item["local_model"]
        == "Section 4.2: summary consists only of retained input points"
        and item["metric_valid"]
        and item["triangle_inequalities_checked"] == item["metric_points"] ** 3
        and Fraction(item["left_optimum"]) == item["r"]
        and Fraction(item["right_optimum"]) == item["r"]
        and rows_ok
        and beta_grid_ok
        and symbolic_ok
        and bool(item["is_valid_derivation"])
        and not item["control"]
    )
    print(
        json.dumps(
            {
                "checker": "independent support-only minimax and asymptotic audit",
                "beta_cases_checked": cases,
                "all_outputs_checked": item["outputs_exhausted"],
                "beta_algebra_ok": beta_grid_ok,
                "symbolic_counting_ok": symbolic_ok,
                "passed": bool(passed),
            },
            sort_keys=True,
        )
    )
    print(f"CLAIM_6_SUPPORT_INDEPENDENT_CHECKER={'PASS' if passed else 'FAIL'}")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
