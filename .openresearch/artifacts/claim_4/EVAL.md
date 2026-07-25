# Claim 4 evaluation

Status: **FALSIFIED**.

Run `5a520eba-7553-472a-bc02-2c4ea6376e22` executed the fixed command at Git
SHA `1f7395e8958a99f5ae9d3f383a42bd803131a13e`. The exact counterexample
enumerator exited 0, the independently implemented exhaustive checker exited
0, and the ε=1/2 negative control exited 1 as required.

The counterexample success probability is exactly zero, whereas Theorem 2.2
requires probability at least `1-delta_C>0` for every proposed absolute
constant `C>0`. See `raw_results.json` for the complete exact-rational output.

Compute estimate: one CPU core, under 30 seconds. Actual allocation: local
host with eight logical cores exposed and all numerical thread settings fixed
to one. Cumulative command runtime was 6.193536 seconds; the recorded job
duration was 10 seconds.
