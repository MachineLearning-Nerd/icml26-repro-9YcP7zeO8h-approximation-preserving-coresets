# Current claim status

## Claim 1 — Definition 1.1

Status: **BLOCKED pending the committed run**.

Exact source statement: a weighted set Ω is a β-APC for P if, for every
α-approximate k-means solution S on Ω, an algorithm using Ω and S computes an
αβ-approximate solution S′ for P.

Source: arXiv `2606.17316v1`, Definition 1.1, anchor
`S1.Thmtheorem1`; HTML SHA-256
`2d2852b8480dc68705a8fdc04544bbb98ed98e656547a219c35be25db32688eb`.

The committed verifier exhausts all six candidate centers in its declared
finite domain using exact rational arithmetic, checks the smallest admissible
α for each center, and therefore covers every larger α by monotonicity. A
separate implementation recomputes all costs. The negative control lowers β
from `1` to `99/100` and must exit nonzero.

Canonical command:

```bash
uv run --frozen python repro/src/verify_coresets.py
```

Environment: CPython 3.12.11 and NumPy 2.3.2 from the committed `uv.lock`.

Historical notice: the old “Verification run” page is preserved unchanged and
is labeled here as **Historical rejected baseline**. It is superseded by the
current verifier.

## Visibility matrix

| Claim | Canonical page | Code visible | Data inline | Raw link | Checker | Control | Exact claim tested | Reviewer verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Current claim status | Yes | Pending run | Pending run | Yes | Yes | Yes | BLOCKED |
| 2–6 | Not yet built | No | No | No | No | No | No | BLOCKED |
