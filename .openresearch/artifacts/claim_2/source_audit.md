# Claim 2 source audit

The headline is Theorem 1.2 and the quantified statement is Theorem 3.1.
Algorithm 2 first builds a strong Euclidean coreset `Omega'` via SENSAMPLE,
then applies SENSAMPLE again to obtain `Omega`. Algorithm 3 lifts an arbitrary
alpha-approximate solution by independently approximating the weighted mean
of each induced cluster.

The paper writes `3/epsilon` samples and `log_3(3k)` repetitions although loop
counts must be integers. The certificate uses the conservative natural
interpretation `ceil(3/epsilon)` and `ceil(log_3(3k))`. This only increases
work and preserves the asymptotic size and runtime.

The relevant probability statement has two stages: the construction succeeds
with constant probability; conditioned on a successful construction, fresh
lifting randomness succeeds with probability at least `2/3` for every
supplied solution. It is not a simultaneous guarantee over all possible
lifting calls.
