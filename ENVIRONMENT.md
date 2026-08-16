# Environment and reproduction boundary

## Locked environment

| Component | Value |
| --- | --- |
| Python | 3.12.11 |
| NumPy | 2.3.2 |
| Dependency resolver | uv with uv.lock |
| Backend | Local CPU |
| Estimated compute | One CPU core |
| Host visibility | Eight logical CPUs |
| Numerical threads | Fixed to one |
| GPU | None |
| Randomness in current proof checks | None; exact arithmetic or exhaustive enumeration |

The environment is declared in .python-version, pyproject.toml, and uv.lock.

## Fixed commands

Run from the repository root:

~~~bash
uv run --frozen python repro/src/verify_coresets.py
python3 repro/src/verify_release_surface.py
~~~

The first command runs the historical baseline and the six current claim paths in cumulative order. Each current claim records its own verifier, independent checker, and negative control. The second command checks that the evaluator-facing package exposes all six claims, links valid evidence, retains the historical page hashes, and contains no obvious secret material.

## Recorded evidence

The historical claim run records include exact runtimes and job boundaries:

| Claim | Recorded runtime | Status |
| --- | ---: | --- |
| C1 | 6.483559 seconds | VERIFIED |
| C2 | 23.534211 seconds | VERIFIED |
| C3 | 14.162542 seconds | VERIFIED |
| C4 | 6.193536 seconds | FALSIFIED |
| C5 | 11.115185 seconds | VERIFIED |
| C6 | 20 seconds job duration | VERIFIED |

The fresh cumulative run performed during this audit completed successfully on the same locked environment. Its historical-baseline output is preserved at .openresearch/artifacts/historical_baseline/raw_results.json; the immutable per-claim records remain under .openresearch/artifacts/.

## Reproducibility limits

- The run proves only the contracts described in the claim artifacts.
- It does not reproduce the paper's real-data experiments or unavailable official code.
- Exact arithmetic and finite exhaustive checks are stronger than numerical smoke tests for the tested obligations, but they do not automatically formalize every theorem proof.
- The historical toy baseline uses its committed deterministic seeds and is kept separate from the current proof-certificate verdicts.
