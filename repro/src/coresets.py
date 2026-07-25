"""Small, transparent implementations used by the historical baseline.

This module reconstructs the algorithms visible in the judged Space.  It is
deliberately retained as toy evidence; later experiment nodes supersede it
with exact claim contracts and independent proof/checking routes.
"""

from __future__ import annotations

from itertools import combinations
from math import floor

import numpy as np


def kmeans_cost(points: np.ndarray, centers: np.ndarray) -> float:
    distances = ((points[:, None, :] - centers[None, :, :]) ** 2).sum(axis=2)
    return float(distances.min(axis=1).sum())


def weighted_kmeans_cost(
    points: np.ndarray, weights: np.ndarray, centers: np.ndarray
) -> float:
    distances = ((points[:, None, :] - centers[None, :, :]) ** 2).sum(axis=2)
    return float(weights @ distances.min(axis=1))


def lloyd(
    points: np.ndarray, k: int, *, seed: int, restarts: int = 8, rounds: int = 30
) -> tuple[np.ndarray, float]:
    rng = np.random.default_rng(seed)
    best_centers: np.ndarray | None = None
    best_cost = float("inf")
    for _ in range(restarts):
        centers = points[rng.choice(len(points), k, replace=False)].copy()
        for _ in range(rounds):
            d2 = ((points[:, None, :] - centers[None, :, :]) ** 2).sum(axis=2)
            labels = d2.argmin(axis=1)
            new = centers.copy()
            for j in range(k):
                if np.any(labels == j):
                    new[j] = points[labels == j].mean(axis=0)
            if np.allclose(new, centers):
                break
            centers = new
        cost = kmeans_cost(points, centers)
        if cost < best_cost:
            best_centers, best_cost = centers.copy(), cost
    assert best_centers is not None
    return best_centers, best_cost


def random_solutions(
    points: np.ndarray,
    k: int,
    optimum: np.ndarray,
    *,
    count: int,
    seed: int,
) -> list[np.ndarray]:
    rng = np.random.default_rng(seed)
    solutions = [optimum]
    for _ in range(count - 1):
        if rng.random() < 0.5:
            solutions.append(points[rng.choice(len(points), k, replace=False)])
        else:
            scale = max(float(points.std()), 1e-9)
            solutions.append(optimum + rng.normal(0, 0.35 * scale, optimum.shape))
    return solutions


def sensitivity_distribution(
    points: np.ndarray, centers: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """Algorithm 1's four-term distribution for an unweighted input."""
    d2 = ((points[:, None, :] - centers[None, :, :]) ** 2).sum(axis=2)
    labels = d2.argmin(axis=1)
    assigned = d2[np.arange(len(points)), labels]
    total = max(float(assigned.sum()), np.finfo(float).tiny)
    k = len(centers)
    mu = np.zeros(len(points), dtype=float)
    for j in range(k):
        mask = labels == j
        size = int(mask.sum())
        if not size:
            continue
        cluster_cost = float(assigned[mask].sum())
        average = cluster_cost / size
        within = assigned[mask] / max(cluster_cost, np.finfo(float).tiny)
        mu[mask] = 0.25 * (
            1.0 / (k * size)
            + within / k
            + assigned[mask] / total
            + average / total
        )
    mu /= mu.sum()
    return mu, labels


def sensitivity_sample(
    points: np.ndarray, centers: np.ndarray, m: int, *, seed: int
) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    mu, _ = sensitivity_distribution(points, centers)
    indices = rng.choice(len(points), m, replace=True, p=mu)
    return points[indices], 1.0 / (m * mu[indices])


def max_relative_error(
    points: np.ndarray,
    sample: np.ndarray,
    weights: np.ndarray,
    solutions: list[np.ndarray],
) -> float:
    errors = []
    for centers in solutions:
        full = kmeans_cost(points, centers)
        estimate = weighted_kmeans_cost(sample, weights, centers)
        errors.append(abs(estimate - full) / max(full, np.finfo(float).tiny))
    return float(max(errors))


def subset_mean_success(
    cluster: np.ndarray, epsilon: float, *, trials: int, seed: int
) -> float:
    rng = np.random.default_rng(seed)
    mean = cluster.mean(axis=0)
    optimum = ((cluster - mean) ** 2).sum()
    sample_size = max(1, int(np.ceil(3 / epsilon)))
    successes = 0
    for _ in range(trials):
        trial_mean = cluster[
            rng.choice(len(cluster), sample_size, replace=True)
        ].mean(axis=0)
        trial_cost = ((cluster - trial_mean) ** 2).sum()
        successes += trial_cost <= (1 + epsilon) * optimum
    return successes / trials


def floyd_warshall(adjacency: np.ndarray) -> np.ndarray:
    distances = adjacency.copy()
    for pivot in range(len(distances)):
        distances = np.minimum(
            distances,
            distances[:, pivot, None] + distances[None, pivot, :],
        )
    return distances


def metric_cost(
    distances: np.ndarray,
    points: np.ndarray,
    centers: np.ndarray,
    weights: np.ndarray | None = None,
) -> float:
    values = distances[np.ix_(points, centers)].min(axis=1) ** 2
    return float(values.sum() if weights is None else weights @ values)


def nearest_lift_factor(
    distances: np.ndarray, query: np.ndarray, centers: np.ndarray
) -> float:
    lifted = query[np.argmin(distances[np.ix_(centers, query)], axis=1)]
    before = metric_cost(distances, query, centers)
    after = metric_cost(distances, query, lifted)
    return after / max(before, np.finfo(float).tiny)


def greedy_packing(
    n: int, r: int, tau: float, *, seed: int, attempts: int = 30_000
) -> list[tuple[int, ...]]:
    rng = np.random.default_rng(seed)
    cap = floor(tau * r)
    family: list[tuple[int, ...]] = []
    seen: set[tuple[int, ...]] = set()
    for _ in range(attempts):
        item = tuple(sorted(int(v) for v in rng.choice(n, r, replace=False)))
        if item in seen:
            continue
        seen.add(item)
        item_set = set(item)
        if all(len(item_set.intersection(other)) <= cap for other in family):
            family.append(item)
    return family


def packing_is_valid(
    family: list[tuple[int, ...]], cap: int
) -> bool:
    return all(
        len(set(left).intersection(right)) <= cap
        for left, right in combinations(family, 2)
    )
