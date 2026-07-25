# Claim 3 source audit

Headline Theorem 1.3 (`S1.Thmtheorem3`) and full Theorem 4.1
(`S4.Thmtheorem1`) cover arbitrary finite metrics. Algorithm 4 repeatedly
applies the paper's exact `SenSample` primitive to the weighted output of the
previous round. Algorithm 5 maps every proposed center to its nearest retained
support point.

Lemma 4.2 supplies two and only two preservation events needed by the lift:
all `k`-subsets of the final support and one fixed optimum for `P`. Lemma 4.3
supplies the factor four on the coreset. The final paragraph leaves a
`4+O(epsilon)` rescaling implicit; the certificate makes it exact with
`eta=epsilon/(8+epsilon)`.

The per-round parameters have `delta_i<=1/4` and `L_i>=B`, so the
small-logarithm boundary that falsifies Theorem 2.2 globally is not reached in
this application.
