# Method

For `n>=2`, enumerate all `k`-center sets in `X`; there are
`N=binom(n,k)`. Mapping each sorted subset to its ordered tuple is an injection
into `X^k`, proving `N<=n^k` universally.

Substitution into the Appendix A concentration budget gives

`k log(k/delta)+log N`

`<= k(log n+log delta^-1)+k log n`

`<= 2k(log n+log delta^-1)`.

Let `R=k epsilon^-2(log n+log delta^-1)`. Since `R>log 2`,
`ceil(2 C R) <= (2 C+1/log 2)R`, so integer rounding preserves the claimed
big-O size. The complete query family is precisely the universal quantifier in
a strong coreset.

The proof-DAG checker also reconstructs Appendix A's final composition: far
and close events each fail with probability at most `delta/2`, while their
normalized errors are each at most `epsilon/2`. Two union/triangle bounds give
failure at most `delta` and total relative error at most `epsilon`.
