# Claim 6 current source audit

Theorem 4.6 is scoped by the opening paragraph of Section 4.2: the summary
consists only of retained input points, and a post-processing algorithm using
only that support and the metric cannot distinguish inputs with identical
supports. This local model resolves the tension with weighted Definition 1.1.

The proof should be read as: for every fixed `beta<4`, choose the packing
parameter sufficiently small and obtain a hard metric. It is not one finite
metric that simultaneously handles every β arbitrarily close to four.

One line says “assuming `s<=r`” before the pigeonhole inequality. Hidden
packing constants do not justify that inequality for every `s` up to `r`.
The calibrated proof uses `s<=c r`, where `c>0` is sufficiently small relative
to the packing exponent `gamma`; this is exactly what an `Omega(r)` lower
bound requires.
