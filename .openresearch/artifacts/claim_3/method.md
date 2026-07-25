# Method

The certificate reconstructs the six-link APC chain from Lemmas 4.2 and 4.3.
With internal accuracy `eta=epsilon/(8+epsilon)`, the terminal factor is
exactly

`4(1+eta)/(1-eta)=4+epsilon`.

This identity is proved symbolically and checked independently on 8,128 exact
rational ε values. The final sample size is
`C k eta^-2 log(k/eta) B^2`; since `epsilon/9<eta<epsilon/8`, it is
`O(k epsilon^-2 log(k/epsilon))`, hence the claimed soft-O size.

For each round, `a=log(k/eta)>log 9>2` and `L_i>=4`, so
`L_i(a+L_i)<=a L_i^2`; this is the missing domination behind the stated
sample schedule. In reverse iterated-log order, the accuracy terms satisfy
`a_0<=1/2`, `a_(j+1)<=a_j^2`, while the failure terms satisfy
`b_0<=1/16`, `b_(j+1)<=b_j^2`. The two series are therefore bounded by
absolute constants, establishing constant simultaneous success probability.

The nearest-support factor is tested on a six-point star metric. Its hub
solution costs five and moving to a leaf costs sixteen, a ratio `16/5`. This
passes factor four but rejects the factor-three control. All 216 triangle
inequalities are checked.
