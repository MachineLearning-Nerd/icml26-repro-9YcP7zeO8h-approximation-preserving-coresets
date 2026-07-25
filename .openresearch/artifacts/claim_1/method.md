# Method

The verifier uses exact rational arithmetic on the complete declared domain:
one-dimensional candidate centers `{0,1,2,3,4,5}`, `k=1`, input
`P={0,2,5}`, and the weighted set Ω equal to P with unit weights. The lifting
algorithm is the identity `S′=S`, which uses only Ω and S.

For every candidate S, the verifier computes the smallest α for which S is
α-approximate on Ω. Checking the definition at this smallest α covers every
larger α by monotonicity. No α grid or tolerance is used.

The main verifier writes a JSON certificate. A separate checker re-parses the
contract and recomputes every squared distance, optimum, α, and αβ bound
without importing the verifier. A subprocess negative control changes
`beta=1` to `beta=99/100`; the same verifier must exit nonzero.

This route validates the definition and its quantifier semantics. It is not
evidence for the asymptotic construction theorems.
