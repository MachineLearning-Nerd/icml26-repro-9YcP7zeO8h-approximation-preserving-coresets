# Method

Write `g=4-beta>0` and choose `tau=g/6`. The wrong packed center has ratio

`4-3tau=(4+beta)/2>beta`.

Every data-point center has ratio `4(r-1)/r`, which exceeds β when `r>4/g`.
Lemma 4.5 gives `exp(gamma r log(n/r))` packed inputs. The number of supports
of size at most `s=c r` is at most `exp(O(c r log(n/r)))`; choosing `c`
sufficiently small relative to `gamma` forces a collision. A uniform
support-only lift has the same output on both inputs and is bad for at least
one. With `r=sqrt(n)`,
`N=n+|F|=exp(Theta(sqrt(n) log n))`, hence
`r=Theta(log N/log log N)`.

The finite complete witness uses β=`7/2`, `r=12`, and two inputs intersecting
in one point. It exhausts every output in the 25-point metric. The smallest
worst-input ratio is `11/3>7/2`. The loose-overlap control uses intersection
six; a shared output then stays below β and the verifier must fail.
