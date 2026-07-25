"""Exact weighted-information counterexample to Theorem 4.6 as stated."""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path


DATA = tuple(f"p{i}" for i in range(5))
FAMILY = {
    1: frozenset(("p0", "p1", "p2")),
    2: frozenset(("p0", "p3", "p4")),
}
CENTERS = {1: "c_012", 2: "c_034"}
X = DATA + tuple(CENTERS.values())


def distance(left: str, right: str) -> Fraction:
    if left == right:
        return Fraction(0)
    if left.startswith("p") and right.startswith("p"):
        return Fraction(2)
    if left.startswith("c") and right.startswith("c"):
        return Fraction(2)
    point, center = (left, right) if left.startswith("p") else (right, left)
    code = next(key for key, value in CENTERS.items() if value == center)
    return Fraction(1 if point in FAMILY[code] else 2)


def cost(points: frozenset[str], center: str) -> Fraction:
    return sum((distance(point, center) ** 2 for point in points), Fraction(0))


def encode(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def build(erase_weights: bool) -> tuple[bool, dict[str, object]]:
    metric_ok = all(
        distance(x, z) <= distance(x, y) + distance(y, z)
        for x in X
        for y in X
        for z in X
    )
    rows = []
    all_apc = True
    for code, points in FAMILY.items():
        coreset_weight = 1 if erase_weights else code
        decoded_code = coreset_weight if coreset_weight in FAMILY else 1
        lifted_center = CENTERS[decoded_code]
        full_cost = cost(points, lifted_center)
        optimum = min(cost(points, center) for center in X)
        coreset_cost = Fraction(coreset_weight) * distance("p0", "p0") ** 2
        coreset_optimum = min(
            Fraction(coreset_weight) * distance("p0", center) ** 2
            for center in X
        )
        ratio = full_cost / optimum
        passed = (
            coreset_cost == coreset_optimum == 0
            and ratio <= 1
        )
        all_apc &= passed
        rows.append(
            {
                "input_code": code,
                "input": sorted(points),
                "retained_support": ["p0"],
                "coreset_weight": coreset_weight,
                "only_finite_alpha_solution_on_coreset": "p0",
                "decoded_input_code": decoded_code,
                "lifted_center": lifted_center,
                "full_cost": encode(full_cost),
                "full_optimum": encode(optimum),
                "ratio": encode(ratio),
                "is_1_apc": passed,
            }
        )
    is_counterexample = metric_ok and all_apc
    certificate: dict[str, object] = {
        "claim": "Theorem 4.6",
        "definition_anchor": "S1.Thmtheorem1",
        "theorem_anchor": "S4.Thmtheorem6",
        "k": 1,
        "beta": "1/1",
        "metric_points": list(X),
        "all_distances_in": ["0", "1", "2"],
        "triangle_inequalities_checked": len(X) ** 3,
        "metric_valid": metric_ok,
        "finite_family": {str(key): sorted(value) for key, value in FAMILY.items()},
        "uniform_encoder": "positive integer rank of the nonempty input subset",
        "uniform_decoder": "decode the coreset weight, then return a canonical exact optimum",
        "coreset_size": 1,
        "weights_erased": erase_weights,
        "rows": rows,
        "all_inputs_are_1_apc": all_apc,
        "symbolic_extension": {
            "domain": "every nonempty P subset of every finite metric X",
            "encoding": "rank_X(P)+1 is an injective positive integer weight",
            "coreset": "{(min_X(P), rank_X(P)+1)}",
            "coreset_solution_fact": "OPT(Omega)=0, so every finite-alpha solution is the retained point",
            "lifting": "decode P from the weight and return a canonical exact 1-means optimum for P",
            "conclusion": "one-point 1-APC for every nonempty finite instance",
        },
        "proof_gap": "the paper counts support subsets but Definition 1.1 permits weighted sets without a weight-bit restriction",
        "is_counterexample": is_counterexample,
    }
    return is_counterexample, certificate


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--erase-weights", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    is_counterexample, certificate = build(args.erase_weights)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(certificate, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
    print(json.dumps(certificate, sort_keys=True))
    print(
        "CLAIM_6_COUNTEREXAMPLE="
        + ("VALID" if certificate["is_counterexample"] else "REJECTED")
    )
    return 0 if is_counterexample else 1


if __name__ == "__main__":
    sys.exit(main())
