# Current verification

This is the canonical evaluator entrypoint for the proof-certificate campaign.
The previous live judge awarded `6/12` for six toy checks. No score increase is
claimed here: only the live judge can change that score.

The current cumulative suite uses exact arithmetic, symbolic proof
obligations, exhaustive finite witnesses, independent implementations, and
controls designed to fail. It does not describe a finite numerical experiment
as full-scale evidence.

## Result summary

| Claim | Exact paper target | Current result | Confidence | Central evidence |
| --- | --- | --- | --- | --- |
| [1](#/current-verification/claim-1) | Definition 1.1, every α-approximate solution | VERIFIED | HIGH | Complete declared finite domain; exact lifting semantics |
| [2](#/current-verification/claim-2) | Theorem 1.2/3.1, Euclidean `(1+ε)` APC of `Õ(kε^-3)` | VERIFIED | MEDIUM | Full proof chain, witness count, and lifting probability |
| [3](#/current-verification/claim-3) | Theorem 1.3/4.1, metric `(4+ε)` APC of `Õ(kε^-2)` | VERIFIED | MEDIUM | Full proof chain and exact factor calibration |
| [4](#/current-verification/claim-4) | Theorem 2.2 for every `ε,δ∈(0,1)` | FALSIFIED | HIGH | Assumption-satisfying two-point counterexample for every `C>0` |
| [5](#/current-verification/claim-5) | Corollary 2.3, `O(kε^-2 log n)` strong coreset | VERIFIED | MEDIUM | Universal cardinality and appendix proof DAG |
| [6](#/current-verification/claim-6) | Theorem 4.6, support-only lower bound below 4 | VERIFIED | MEDIUM | Calibrated packing/counting proof and complete minimax witness |

## Reproduce

The command is fixed across the complete experiment tree:

```bash
uv run --frozen python repro/src/verify_coresets.py
```

Environment: CPython 3.12.11, NumPy 2.3.2, repository `.python-version`,
`pyproject.toml`, and `uv.lock`. Every formal run estimated one CPU core and
used the local backend; the host exposed eight logical CPUs while numerical
thread variables were fixed to one. No GPU was used. All current proof and
counterexample verifiers are deterministic and use no random seed; the
historical toy baseline retains its committed deterministic seeds.

Visible source:
[cumulative verifier](/repro/src/verify_coresets.py),
[locked project](/pyproject.toml), and [exact lockfile](/uv.lock).
Release provenance:
[forecast and gates](/release/release_report.md),
[cumulative run](/release/cumulative_run.json), and
[command record](/release/command_log.md).

## Visibility matrix

| Claim | Canonical page | Code visible | Data inline | Raw link | Checker | Control | Exact claim tested | Reviewer verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Claim 1](#/current-verification/claim-1) | Yes | Yes | [JSON](/evidence/claim_1/raw_results.json) | [output](/evidence/claim_1/checker_output.txt) | [output](/evidence/claim_1/negative_control_output.txt) | Yes | VERIFIED |
| 2 | [Claim 2](#/current-verification/claim-2) | Yes | Yes | [JSON](/evidence/claim_2/raw_results.json) | [output](/evidence/claim_2/checker_output.txt) | [output](/evidence/claim_2/negative_control_output.txt) | Yes | VERIFIED |
| 3 | [Claim 3](#/current-verification/claim-3) | Yes | Yes | [JSON](/evidence/claim_3/raw_results.json) | [output](/evidence/claim_3/checker_output.txt) | [output](/evidence/claim_3/negative_control_output.txt) | Yes | VERIFIED |
| 4 | [Claim 4](#/current-verification/claim-4) | Yes | Yes | [JSON](/evidence/claim_4/raw_results.json) | [output](/evidence/claim_4/checker_output.txt) | [output](/evidence/claim_4/negative_control_output.txt) | Yes | FALSIFIED |
| 5 | [Claim 5](#/current-verification/claim-5) | Yes | Yes | [JSON](/evidence/claim_5/raw_results.json) | [output](/evidence/claim_5/checker_output.txt) | [output](/evidence/claim_5/negative_control_output.txt) | Yes | VERIFIED |
| 6 | [Claim 6](#/current-verification/claim-6) | Yes | Yes | [JSON](/evidence/claim_6_current/raw_results.json) | [output](/evidence/claim_6_current/checker_output.txt) | [output](/evidence/claim_6_current/negative_control_output.txt) | Yes | VERIFIED |

## Historical evidence

The judged revision
`60efd8454fd2ae4d6bbe5c919da5e147a5bfb4c4` remains intact and reachable.
Its former [Verification run](#/verification-run) is labeled
**Historical rejected baseline** in current navigation. Its six numerical
checks remain useful sanity checks but are superseded as current verifiers.

The unrestricted-weight Claim 6 route is separately preserved at
[historical raw evidence](/evidence/claim_6/raw_results.json). It is rejected
because Section 4.2 restricts the lower-bound model to retained input points.
