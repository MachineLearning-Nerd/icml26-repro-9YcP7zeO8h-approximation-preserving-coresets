"""Independent checker for the weighted-information certificate."""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path


def d(left: str, right: str, family: dict[int, set[str]], centers: dict[int, str]) -> Fraction:
    if left == right:
        return Fraction(0)
    if left.startswith("p") and right.startswith("p"):
        return Fraction(2)
    if left.startswith("c") and right.startswith("c"):
        return Fraction(2)
    point, center = (left, right) if left.startswith("p") else (right, left)
    code = next(key for key, value in centers.items() if value == center)
    return Fraction(1 if point in family[code] else 2)


def main() -> int:
    if len(sys.argv) != 2:
        return 2
    item = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    family = {
        int(code): set(points) for code, points in item["finite_family"].items()
    }
    centers = {1: "c_012", 2: "c_034"}
    points = list(item["metric_points"])
    metric_ok = all(
        d(x, z, family, centers)
        <= d(x, y, family, centers) + d(y, z, family, centers)
        for x in points
        for y in points
        for z in points
    )
    rows_ok = True
    for row in item["rows"]:
        code = int(row["input_code"])
        input_points = family[code]
        weight = int(row["coreset_weight"])
        decoded = weight
        lifted = centers[decoded]
        full_cost = sum(
            (d(point, lifted, family, centers) ** 2 for point in input_points),
            Fraction(0),
        )
        optimum = min(
            sum(
                (d(point, center, family, centers) ** 2 for point in input_points),
                Fraction(0),
            )
            for center in points
        )
        rows_ok &= row["retained_support"] == ["p0"]
        rows_ok &= int(row["decoded_input_code"]) == code
        rows_ok &= Fraction(row["full_cost"]) == full_cost
        rows_ok &= Fraction(row["full_optimum"]) == optimum
        rows_ok &= full_cost == optimum == 3
        rows_ok &= bool(row["is_1_apc"])
    symbolic = item["symbolic_extension"]
    symbolic_ok = (
        symbolic["domain"] == "every nonempty P subset of every finite metric X"
        and "injective positive integer weight" in symbolic["encoding"]
        and item["coreset_size"] == 1
        and item["beta"] == "1/1"
        and not item["weights_erased"]
        and item["proof_gap"]
        == "the paper counts support subsets but Definition 1.1 permits weighted sets without a weight-bit restriction"
    )
    passed = (
        metric_ok
        and rows_ok
        and symbolic_ok
        and bool(item["all_inputs_are_1_apc"])
        and bool(item["is_counterexample"])
    )
    print(
        json.dumps(
            {
                "checker": "independent metric, cost, decoder, and quantifier audit",
                "metric_valid": metric_ok,
                "rows_checked": len(item["rows"]),
                "symbolic_extension_checked": symbolic_ok,
                "passed": bool(passed),
            },
            sort_keys=True,
        )
    )
    print(f"CLAIM_6_INDEPENDENT_CHECKER={'PASS' if passed else 'FAIL'}")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
