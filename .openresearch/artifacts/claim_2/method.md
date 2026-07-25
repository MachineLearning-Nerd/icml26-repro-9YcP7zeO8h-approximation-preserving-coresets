# Method

Let the final requested accuracy be `epsilon` and run Algorithms 2 and 3 with
`eta=epsilon/5`. The exact transfer chain gives

`cost(P,S') <= alpha (1+eta)^2/(1-eta) OPT(P)`.

Cross multiplication shows this is at most
`alpha(1+epsilon)OPT(P)` for every `0<epsilon<1`.

If the strong first coreset has size `B=poly(k,eta^-1)`, the set of means has
size at most `B^ceil(3/eta)` and the k-center witness family has size at most
that quantity to the k-th power. Thus
`log N=O(k eta^-1 log(k/eta))`, and Theorem 2.2 gives a second sample of
`Otilde(k eta^-3)=Otilde(k epsilon^-3)` points.

For each weighted cluster, `s=ceil(3/eta)` iid draws from normalized weights
have expected excess one-center cost `OPT/s`. Markov bounds one-trial failure
by `1/(s eta)<=1/3`. With `ceil(log_3(3k))` trials per cluster, a union bound
over k clusters is at most `1/3`.
