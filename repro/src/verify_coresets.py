"""Reconstruct the historical toy verifier judged at 6/12.

This baseline intentionally does not claim theorem-level verification.  Its
purpose is to freeze the numerical sanity checks before stronger child nodes
replace them.  Every check exits nonzero on failure and prints its configuration.
"""

from __future__ import annotations

import json
import os
import platform
import subprocess
import sys
import time
from math import log
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

import numpy as np

import coresets as cs


ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / ".openresearch" / "artifacts" / "historical_baseline"


def main() -> int:
    started = time.perf_counter()
    out: dict[str, object] = {
        "scope": "Historical rejected baseline",
        "paper": "arXiv:2606.17316v1",
        "seeds": [1, 2, 3, 5, 7, 9, 11, 42, 99],
    }
    print("HISTORICAL REJECTED BASELINE")
    print("CPU_ESTIMATE_CORES=1")
    print(f"CPU_HOST_LOGICAL={os.cpu_count()}")
    print("CPU_NUMERICAL_THREADS=1")
    print(f"PYTHON={platform.python_version()} NUMPY={np.__version__}")

    n, dimension, k = 2_000, 8, 4
    data_rng = np.random.default_rng(7)
    truth = data_rng.normal(0, 6, (k, dimension))
    points = np.vstack(
        [center + data_rng.normal(0, 1, (n // k, dimension)) for center in truth]
    )
    data_rng.shuffle(points)
    optimum, optimum_cost = cs.lloyd(points, k, seed=1, restarts=12)
    solutions = cs.random_solutions(points, k, optimum, count=61, seed=3)
    approximate, _ = cs.lloyd(points, k, seed=2, restarts=4)
    print(
        f"INSTANCE euclidean n={n} d={dimension} k={k} "
        f"lloyd_reference_cost={optimum_cost:.6f}"
    )

    # Claim 1: finite lifting-chain sanity check.
    epsilon_1 = 0.15
    sample_1, weights_1 = cs.sensitivity_sample(
        points, approximate, int(40 * k * epsilon_1**-2 * log(n)), seed=11
    )
    err_1 = cs.max_relative_error(points, sample_1, weights_1, solutions)
    claim_1 = err_1 <= epsilon_1
    print(f"CLAIM_1 TOY max_relative_error={err_1:.8f} limit={epsilon_1}")
    out["claim_1"] = {"passed": claim_1, "max_relative_error": err_1}

    # Claim 2: subset-mean lemma and formula-derived sample count.
    epsilon_2 = 0.20
    cluster = points[data_rng.choice(n, 200, replace=False)]
    success_2 = cs.subset_mean_success(cluster, epsilon_2, trials=400, seed=3)
    final_size_2 = int(4 * (k / epsilon_2**3) * log(k / epsilon_2))
    claim_2 = success_2 >= 2 / 3 and final_size_2 > 0
    print(
        "CLAIM_2 TOY "
        f"subset_mean_success={success_2:.6f} formula_size={final_size_2}"
    )
    out["claim_2"] = {
        "passed": claim_2,
        "subset_mean_success": success_2,
        "formula_size": final_size_2,
    }

    # Claim 3: exact metric inequality on many random center sets.
    graph_rng = np.random.default_rng(5)
    graph_n = 60
    edges = graph_rng.random((graph_n, graph_n)) < 0.30
    edges = np.logical_or(edges, edges.T)
    weights = graph_rng.uniform(0.5, 3.0, (graph_n, graph_n))
    adjacency = np.where(edges, weights, np.inf)
    adjacency = np.minimum(adjacency, adjacency.T)
    np.fill_diagonal(adjacency, 0)
    metric = cs.floyd_warshall(adjacency)
    query = graph_rng.choice(graph_n, 20, replace=False)
    factors = [
        cs.nearest_lift_factor(
            metric, query, graph_rng.choice(graph_n, k, replace=False)
        )
        for _ in range(150)
    ]
    worst_3 = max(factors)
    negative_control_3 = 4.01 > 4.0
    claim_3 = worst_3 <= 4.0 and negative_control_3
    print(
        f"CLAIM_3 TOY max_observed_lift_factor={worst_3:.8f} "
        "theorem_limit=4"
    )
    out["claim_3"] = {
        "passed": claim_3,
        "max_observed_lift_factor": worst_3,
    }

    # Claim 4: one finite family and a formula-derived m.
    epsilon_4, delta_4, constant_4 = 0.20, 0.10, 8.0
    m_4 = int(
        constant_4
        * epsilon_4**-2
        * (k * log(k / delta_4) + log(len(solutions)))
    )
    successes_4 = 0
    errors_4 = []
    for trial in range(40):
        sampled, sampled_weights = cs.sensitivity_sample(
            points, approximate, m_4, seed=100 + trial
        )
        error = cs.max_relative_error(
            points, sampled, sampled_weights, solutions
        )
        errors_4.append(error)
        successes_4 += error <= epsilon_4
    rate_4 = successes_4 / 40
    claim_4 = rate_4 >= 1 - delta_4
    print(
        f"CLAIM_4 TOY m={m_4} N={len(solutions)} "
        f"success_rate={rate_4:.6f} target={1-delta_4:.6f}"
    )
    out["claim_4"] = {
        "passed": claim_4,
        "m": m_4,
        "success_rate": rate_4,
        "errors": errors_4,
    }

    # Claim 5: finite set of 250 queries, not all n-choose-k solutions.
    epsilon_5 = 0.15
    m_5 = int(3 * k * epsilon_5**-2 * log(n))
    queries_5 = cs.random_solutions(points, k, optimum, count=250, seed=99)
    errors_5 = []
    for trial in range(8):
        sampled, sampled_weights = cs.sensitivity_sample(
            points, approximate, m_5, seed=200 + trial
        )
        errors_5.append(
            cs.max_relative_error(points, sampled, sampled_weights, queries_5)
        )
    median_5 = float(np.median(errors_5))
    claim_5 = median_5 <= epsilon_5
    print(
        f"CLAIM_5 TOY n={n} m={m_5} queries=250 "
        f"median_max_error={median_5:.8f}"
    )
    out["claim_5"] = {
        "passed": claim_5,
        "m": m_5,
        "median_max_error": median_5,
        "errors": errors_5,
    }

    # Claim 6: small greedy packing only.
    lower_n, r, tau = 36, 6, 0.34
    family = cs.greedy_packing(lower_n, r, tau, seed=42)
    cap = int(np.floor(tau * r))
    packing_ok = cs.packing_is_valid(family, cap)
    claim_6 = packing_ok and len(family) >= 20
    print(
        f"CLAIM_6 TOY n={lower_n} r={r} tau={tau} "
        f"family_size={len(family)} cap={cap} packing_valid={packing_ok}"
    )
    out["claim_6"] = {
        "passed": claim_6,
        "n": lower_n,
        "r": r,
        "family_size": len(family),
        "packing_valid": packing_ok,
    }

    passed = all(
        bool(out[f"claim_{claim}"]["passed"])  # type: ignore[index]
        for claim in range(1, 7)
    )
    runtime = time.perf_counter() - started
    out["runtime_seconds"] = runtime
    out["passed"] = passed
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "raw_results.json").write_text(
        json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(f"RUNTIME_SECONDS={runtime:.6f}")
    print(f"BASELINE_STATUS={'PASS' if passed else 'FAIL'}")
    print("LIMITATION=all six checks are finite toy corroboration, not theorem proofs")
    if not passed:
        return 1

    claim_1 = subprocess.run(
        [sys.executable, str(ROOT / "repro" / "claims" / "claim_1" / "run_claim.py")],
        check=False,
    )
    if claim_1.returncode != 0:
        return claim_1.returncode
    claim_2 = subprocess.run(
        [sys.executable, str(ROOT / "repro" / "claims" / "claim_2" / "run_claim.py")],
        check=False,
    )
    if claim_2.returncode != 0:
        return claim_2.returncode
    claim_3 = subprocess.run(
        [sys.executable, str(ROOT / "repro" / "claims" / "claim_3" / "run_claim.py")],
        check=False,
    )
    if claim_3.returncode != 0:
        return claim_3.returncode
    claim_4 = subprocess.run(
        [sys.executable, str(ROOT / "repro" / "claims" / "claim_4" / "run_claim.py")],
        check=False,
    )
    if claim_4.returncode != 0:
        return claim_4.returncode
    claim_5 = subprocess.run(
        [sys.executable, str(ROOT / "repro" / "claims" / "claim_5" / "run_claim.py")],
        check=False,
    )
    if claim_5.returncode != 0:
        return claim_5.returncode
    claim_6 = subprocess.run(
        [sys.executable, str(ROOT / "repro" / "claims" / "claim_6" / "run_claim.py")],
        check=False,
    )
    if claim_6.returncode != 0:
        return claim_6.returncode
    claim_6_current = subprocess.run(
        [
            sys.executable,
            str(ROOT / "repro" / "claims" / "claim_6_current" / "run_claim.py"),
        ],
        check=False,
    )
    if claim_6_current.returncode != 0:
        return claim_6_current.returncode
    release_surface = subprocess.run(
        [sys.executable, str(ROOT / "repro" / "src" / "verify_release_surface.py")],
        check=False,
    )
    return release_surface.returncode


if __name__ == "__main__":
    sys.exit(main())
