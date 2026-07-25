# Claim 5 source audit

Corollary 2.3 is at anchor `S2.Thmtheorem3` in arXiv
`2606.17316v1`. Its exact size includes the failure term:

`O(k epsilon^-2(log n + log delta^-1))`

with probability `1-delta`. The preceding sentence identifies the complete
finite solution family as `N=binom(n,k)<=n^k`.

The corollary's `log n` term removes the small-budget boundary that falsifies
Theorem 2.2 as globally quantified. For `n>=2`, the target scale is bounded
below by `log 2`, so an additive sample and ceiling are absorbed by one
absolute big-O constant. For `n=1,k=1`, the only center has zero cost and the
empty weighted set is a strong coreset.

The cited lower-bound source is Cohen-Addad, Larsen, Saulpic, and
Schwiegelshohn, arXiv `2202.12793v1`, Theorem 1. It proves
`Omega(k epsilon^-2 log n)` even with an offset, under the stated regime
`0<epsilon<1/2`, `k,n>=epsilon^-5`, and `log k=O(log n)`. Thus “matching”
applies to the asymptotic parameter regime of that theorem, not literally to
every small parameter.
