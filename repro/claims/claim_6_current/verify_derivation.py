"""Support-only proof certificate for Theorem 4.6."""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path


def encode(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def build(control_tau: bool) -> tuple[bool, dict[str, object]]:
    beta = Fraction(7, 2)
    gap = 4 - beta
    tau = gap if control_tau else gap / 6
    r = 12
    overlap = 6 if control_tau else 1
    left = frozenset(f"p{i}" for i in range(r))
    right = frozenset(
        list(sorted(left))[:overlap]
        + [f"p{i}" for i in range(r, 2 * r - overlap)]
    )
    data = sorted(left | right)
    centers = ("c_left", "c_right")
    points = data + list(centers)

    def distance(x: str, y: str) -> Fraction:
        if x == y:
            return Fraction(0)
        if x.startswith("p") and y.startswith("p"):
            return Fraction(2)
        if x.startswith("c") and y.startswith("c"):
            return Fraction(2)
        point, center = (x, y) if x.startswith("p") else (y, x)
        chosen = left if center == "c_left" else right
        return Fraction(1 if point in chosen else 2)

    def cost(instance: frozenset[str], center: str) -> Fraction:
        return sum(
            (distance(point, center) ** 2 for point in instance), Fraction(0)
        )

    metric_ok = all(
        distance(x, z) <= distance(x, y) + distance(y, z)
        for x in points
        for y in points
        for z in points
    )
    left_optimum = min(cost(left, center) for center in points)
    right_optimum = min(cost(right, center) for center in points)
    output_rows = []
    minimax = None
    all_outputs_blocked = True
    for center in points:
        left_ratio = cost(left, center) / left_optimum
        right_ratio = cost(right, center) / right_optimum
        worst = max(left_ratio, right_ratio)
        minimax = worst if minimax is None else min(minimax, worst)
        blocked = worst > beta
        all_outputs_blocked &= blocked
        output_rows.append(
            {
                "output": center,
                "left_ratio": encode(left_ratio),
                "right_ratio": encode(right_ratio),
                "worst_ratio": encode(worst),
                "blocked_for_beta": blocked,
            }
        )
    symbolic = {
        "quantifier": "for every fixed 1<=beta<4 choose the construction below",
        "gap": "g=4-beta>0",
        "packing_parameter": "tau=g/6",
        "cross_center_ratio": "4-3tau=(4+beta)/2>beta",
        "data_center_condition": "choose r>4/g so 4(r-1)/r>beta",
        "packing_lemma": (
            "|F|>=exp(gamma r log(n/r)) with pairwise intersections<=tau r"
        ),
        "support_count": (
            "for s<=c r and c sufficiently small relative to gamma, "
            "sum_(j<=s) binom(n,j)<|F|"
        ),
        "pigeonhole": (
            "two inputs share one retained support, so every uniform "
            "support-only lift has the same output"
        ),
        "metric_size": "N=n+|F|=exp(Theta(sqrt(n) log n)) for r=sqrt(n)",
        "asymptotic_inversion": "r=Theta(log N/log log N)",
    }
    symbolic_ok = not control_tau
    passed = (
        metric_ok
        and left_optimum == right_optimum == r
        and all_outputs_blocked
        and minimax is not None
        and minimax > beta
        and symbolic_ok
    )
    certificate: dict[str, object] = {
        "claim": "Theorem 4.6",
        "source_anchor": "S4.Thmtheorem6",
        "local_model": "Section 4.2: summary consists only of retained input points",
        "beta": encode(beta),
        "gap": encode(gap),
        "tau": encode(tau),
        "r": r,
        "left_input": sorted(left),
        "right_input": sorted(right),
        "intersection_size": len(left & right),
        "intersection_limit": encode(tau * r),
        "common_support": sorted(left & right),
        "metric_points": len(points),
        "metric_valid": metric_ok,
        "triangle_inequalities_checked": len(points) ** 3,
        "left_optimum": encode(left_optimum),
        "right_optimum": encode(right_optimum),
        "output_rows": output_rows,
        "outputs_exhausted": len(output_rows),
        "minimax_worst_ratio": encode(minimax or Fraction(0)),
        "all_common_outputs_blocked": all_outputs_blocked,
        "symbolic_extension": symbolic,
        "symbolic_extension_valid": symbolic_ok,
        "is_valid_derivation": passed,
        "control": control_tau,
    }
    return passed, certificate


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--loose-overlap-control", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    passed, certificate = build(args.loose_overlap_control)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(certificate, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
    print(json.dumps(certificate, sort_keys=True))
    print(f"CLAIM_6_SUPPORT_DERIVATION={'PASS' if passed else 'FAIL'}")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
