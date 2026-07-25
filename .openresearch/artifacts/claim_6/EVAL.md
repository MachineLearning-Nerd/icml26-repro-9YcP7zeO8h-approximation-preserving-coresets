# Claim 6 evaluation

Status: **Historical rejected interpretation**. Current verdict: **BLOCKED**
pending a support-only proof audit.

Run `bcced51d-75b7-40b1-a78d-a3c4cdb33beb` executed the fixed command at Git
SHA `e831a86cef4348b80ce6dc5e45961198800b22e4`. The exact verifier checked all
343 triangle inequalities and two same-support inputs; both decoded lifts had
ratio one. The independent implementation exited 0. Erasing the informative
weight made the second lift cost nine against optimum three and the
counterexample verifier exited 1 as required.

The later full-source audit found that Section 4.2 explicitly scopes the lower
bound to summaries consisting only of retained input points. The informative
weight therefore violates that local assumption. This run is preserved as a
model-ambiguity diagnostic and must not be presented as current falsification
evidence.

Cumulative runtime was 6.805413 seconds (10-second job duration), using the
local backend. The estimate was one CPU core; eight host logical cores were
exposed and all numerical thread settings were fixed to one.
