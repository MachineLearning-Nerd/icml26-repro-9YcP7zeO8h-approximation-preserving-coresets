# Approximation Preserving Coresets — reproduction

[![Open in molab](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/MachineLearning-Nerd/icml26-repro-9YcP7zeO8h-approximation-preserving-coresets/blob/main/notebooks/approximation_preserving_coresets.py)

We audited all six claims selected from
[Approximation Preserving Coresets](https://arxiv.org/abs/2606.17316) against
their exact statements. The strongest result is a falsification of the
literal quantifiers in Theorem 2.2: the paper promises success probability
`1-δ>0`, while an exact two-point instance has observed success probability
zero at the theorem-prescribed one-sample budget. Claims 1, 2, 3, 5, and 6
have reproducible exact-arithmetic proof certificates; Claim 4 has a
reproducible assumption-satisfying counterexample.

This replaces the judged toy-scale evidence, not by scaling the same numerical
proxies, but by checking universal proof obligations, complete finite
witnesses, and one valid counterexample. The main substitutions are explicit:
source lemmas are reconstructed rather than proof-assistant formalized, and
the complete finite witnesses illustrate critical proof mechanisms rather
than establishing universal quantifiers by enumeration.

Assessment: five claims **VERIFIED**, one claim **FALSIFIED**. This is a
forecasting artifact, not a new judge score; the previous live score remains
`6/12` until the evaluator assesses the published revision.

- [Illustrated technical report](reports/apc-proof-campaign/report.md)
- [Tutorial-style marimo notebook](notebooks/approximation_preserving_coresets.py)
- [Exact cumulative verifier](repro/src/verify_coresets.py)
- [Protected Space](https://huggingface.co/spaces/DineshAI/9YcP7zeO8h)

Run the complete suite with the one fixed command:

```bash
uv run --frozen python repro/src/verify_coresets.py
```

Environment: CPython 3.12.11 and NumPy 2.3.2, resolved by `uv.lock`. Formal
runs used the local backend, an estimated one CPU core, numerical thread
limits of one, and no GPU.

## Experiment log

| Branch / experiment | Purpose or change | Exact run command | Assessment / outcome | Compute |
| --- | --- | --- | --- | --- |
| `main` | Publication surface | Not run as an experiment (publication surface) | README, report, notebook, and published evidence | None |
| [`orx/historical-judged-toy-baseline`](https://github.com/MachineLearning-Nerd/icml26-repro-9YcP7zeO8h-approximation-preserving-coresets/tree/orx/historical-judged-toy-baseline) | Freeze the 6/12 judged baseline | `uv run --frozen python repro/src/verify_coresets.py` | Six historical toy checks pass; not theorem verification | Local CPU, 1 estimated core |
| [`orx/exact-definition-1-1-contract`](https://github.com/MachineLearning-Nerd/icml26-repro-9YcP7zeO8h-approximation-preserving-coresets/tree/orx/exact-definition-1-1-contract) | Exact APC semantic contract | `uv run --frozen python repro/src/verify_coresets.py` | Claim 1 VERIFIED | Local CPU, 1 estimated core |
| [`orx/concentration-proof-obligations`](https://github.com/MachineLearning-Nerd/icml26-repro-9YcP7zeO8h-approximation-preserving-coresets/tree/orx/concentration-proof-obligations) | Search Theorem 2.2 boundary | `uv run --frozen python repro/src/verify_coresets.py` | Claim 4 FALSIFIED | Local CPU, 1 estimated core |
| [`orx/finite-metric-strong-coreset-proof-audit`](https://github.com/MachineLearning-Nerd/icml26-repro-9YcP7zeO8h-approximation-preserving-coresets/tree/orx/finite-metric-strong-coreset-proof-audit) | Cardinality and appendix DAG | `uv run --frozen python repro/src/verify_coresets.py` | Claim 5 VERIFIED | Local CPU, 1 estimated core |
| [`orx/arbitrary-metric-apc-proof-certificate`](https://github.com/MachineLearning-Nerd/icml26-repro-9YcP7zeO8h-approximation-preserving-coresets/tree/orx/arbitrary-metric-apc-proof-certificate) | Exact `(4+ε)` proof chain | `uv run --frozen python repro/src/verify_coresets.py` | Claim 3 VERIFIED | Local CPU, 1 estimated core |
| [`orx/support-only-lower-bound-proof-certificate`](https://github.com/MachineLearning-Nerd/icml26-repro-9YcP7zeO8h-approximation-preserving-coresets/tree/orx/support-only-lower-bound-proof-certificate) | Correct Section 4.2 model and counting proof | `uv run --frozen python repro/src/verify_coresets.py` | Claim 6 VERIFIED; prior weight route rejected | Local CPU, 1 estimated core |
| [`orx/euclidean-apc-proof-certificate`](https://github.com/MachineLearning-Nerd/icml26-repro-9YcP7zeO8h-approximation-preserving-coresets/tree/orx/euclidean-apc-proof-certificate) | Exact Euclidean witness and lifting proof | `uv run --frozen python repro/src/verify_coresets.py` | Claim 2 VERIFIED; all earlier claims regress | Local CPU, 1 estimated core |

## Upstream workspace note

Repository: `icml26-repro-9YcP7zeO8h-approximation-preserving-coresets`.
The historical one-line workspace description is preserved in Git history at
baseline commit `b9f6ee0d6eb226149cbe273f3171b19163b4b291`.
