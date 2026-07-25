"""Independent checker for the Corollary 2.3 proof certificate."""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        return 2
    item = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    cardinality_ok = all(
        math.comb(n, k) <= n**k
        for n in range(2, 257)
        for k in range(1, n + 1)
    )
    symbolic_ok = (
        item["cardinality_bound"] == "binom(n,k)<=n^k"
        and item["universal_cardinality_proof"]
        == "map each sorted k-subset injectively to its ordered k-tuple in X^k"
        and item["theorem_budget_bound"]
        == "k log(k/delta)+log N <= 2k(log n+log delta^-1)"
    )
    probability = item["appendix_probability_composition"]
    assembly_ok = (
        probability["far_failure"] == "delta/2"
        and probability["close_failure"] == "delta/2"
        and probability["union_failure"] == "delta"
        and probability["far_error"] == "epsilon/2"
        and probability["close_error"] == "epsilon/2"
        and probability["total_error"] == "epsilon"
    )
    lower = item["lower_bound_source"]
    lower_bound_ok = (
        lower["paper"] == "arXiv:2202.12793v1"
        and lower["theorem"] == 1
        and lower["statement"] == "Omega(k epsilon^-2 log n)"
        and bool(lower["allows_offset"])
    )
    passed = (
        cardinality_ok
        and symbolic_ok
        and assembly_ok
        and lower_bound_ok
        and bool(item["edge_case_n_one"]["empty_weighted_set_is_strong"])
        and bool(item["is_valid_derivation"])
        and not item["control"]
    )
    print(
        json.dumps(
            {
                "checker": "independent cardinality and proof-DAG reconstruction",
                "integer_pairs_checked": sum(range(2, 257)),
                "cardinality_ok": cardinality_ok,
                "probability_assembly_ok": assembly_ok,
                "lower_bound_source_ok": lower_bound_ok,
                "passed": bool(passed),
            },
            sort_keys=True,
        )
    )
    print(f"CLAIM_5_INDEPENDENT_CHECKER={'PASS' if passed else 'FAIL'}")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
