# Method

Fix an ordering of finite `X`. Rank every nonempty subset `P` and encode the
rank plus one as the positive integer weight on the least point of `P`.
The one-point weighted coreset has optimum cost zero. Therefore every
finite-α coreset solution must be that retained point. A uniform lifting
algorithm decodes `P` from the weight and returns a canonical exact optimum
for `P`. Its full-data ratio is one, so this is a one-point 1-APC.

The executable finite witness uses the metric form in the paper's proof. The
two inputs `{p0,p1,p2}` and `{p0,p3,p4}` retain the same point `p0`, with
weights one and two. The decoder returns `c_012` or `c_034`; both have exact
full cost and optimum three. All 343 triangle inequalities are checked.

The control erases the second weight. Both inputs then decode to `c_012`.
That center costs nine on `{p0,p3,p4}` versus optimum three, so the purported
1-APC is rejected. This shows that the accepted result depends on precisely
the information channel omitted by the theorem's support count.
