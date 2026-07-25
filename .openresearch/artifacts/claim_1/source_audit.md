# Claim 1 source audit

Source: arXiv `2606.17316v1`, Definition 1.1, HTML anchor
`S1.Thmtheorem1`. The HTML was retrieved on 2026-07-25 with the explicit
User-Agent recorded in `../source/paper_source.json`.

Exact statement:

> A (weighted) set Ω is called a β-approximation preserving coreset for P
> if, given any α-approximate k-means solution S for Ω, there exists an
> algorithm that uses Ω and S to compute an αβ-approximate k-means solution
> S′ for P.

Quantifier audit:

- `any` quantifies over every α-approximate solution on Ω.
- The lifting algorithm must use Ω and S; it is not allowed to inspect P.
- The output guarantee is relative to `OPT(P)`.
- Definition 1.1 does not itself assert that a small APC exists or assign a
  probability. Those are separate theorem claims.

The imported judge wording says that a solution “yields” the full-data
solution. The source is more precise: an algorithm using Ω and S computes S′.
The executable contract follows the source.
