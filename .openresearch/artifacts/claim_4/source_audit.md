# Claim 4 source audit

Theorem 2.2 is at HTML anchor `S2.Thmtheorem2` in arXiv
`2606.17316v1`. It explicitly says “for any ε,δ∈(0,1)” and uses

`m = C ε^-2 (k log(k/δ) + log N)`

for an absolute constant `C>0`. No restriction such as `δ≤1/2`, no
`log(2k/δ)`, and no additive `+1` appears in the statement.

Because `m` is an integer while the right side is generally real, the verifier
uses the standard and theorem-favorable interpretation
`m=ceil(C ε^-2 (...))`. Without rounding the statement is not well-typed for
almost every parameter choice.

The counterexample uses the exact sensitivity distribution from Algorithm 1,
not uniform sampling or another coreset routine.
