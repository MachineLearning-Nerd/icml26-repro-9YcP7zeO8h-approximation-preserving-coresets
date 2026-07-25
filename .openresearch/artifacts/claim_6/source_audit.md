# Claim 6 source audit

Theorem 4.6, anchor `S4.Thmtheorem6`, states that there exists an `N`-point
metric and input `P` for which every β-APC with `β<4` has size
`Omega(log N/log log N)`.

Definition 1.1, anchor `S1.Thmtheorem1`, explicitly calls Ω a “(weighted)
set” and gives the lifting algorithm Ω and the coreset solution. It states no
restriction on weight precision or bit complexity.

The proof of Theorem 4.6 counts only support subsets:

`|F| > sum_{j<=s} binom(n,j)`.

It then concludes that two inputs have “the same coreset Q.” That inference
does not follow for weighted coresets: the same retained support can have
different weights, and the lifting algorithm receives those weights.

However, Section 4.2 begins with an explicit local restriction: “the summary
consists only of the retained input points.” Under that support-only model,
the weight channel is unavailable. The weight-encoding route therefore does
not satisfy every source assumption and cannot falsify the theorem in context.

There is a second literal-quantifier issue: Definition 1.1 is phrased for a
fixed `P` and says there exists a lifting algorithm, allowing `P` to be built
into that algorithm. The certificate does not rely only on this issue. It
provides one uniform encoder/decoder for all nonempty subsets of each finite
metric `X`.
