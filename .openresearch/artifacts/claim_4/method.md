# Method

Let `P=X={0,1}` with ordinary distance, `k=1`, and let Algorithm 1's
constant-factor solution be `A={0}`. It is optimal, so it satisfies the
algorithm's premise. Use the one-element query family `{S={0}}`, hence `N=1`.

Algorithm 1 gives exact probabilities:

- `mu(0)=1/4`;
- `mu(1)=3/4`.

For `m=1`, sampling 0 produces coreset cost 0 for S, versus full cost 1.
Sampling 1 gives weight `4/3` and coreset cost `4/3`, versus full cost 1.
The relative errors are therefore exactly 1 and 1/3. Both exceed ε=1/4,
so the probability of preserving S is exactly zero.

For every proposed absolute `C>0`, choose
`delta_C=exp(-epsilon^2/(2C))`. Then `delta_C∈(0,1)` and

`C epsilon^-2 log(1/delta_C) = 1/2`.

Since `k=N=1`, the entire sample expression is 1/2 and its ceiling is one.
The theorem requires success probability at least `1-delta_C>0`, contradicting
the exact zero success probability. This is a family indexed by every possible
C, so choosing a larger hidden constant cannot repair the statement.
