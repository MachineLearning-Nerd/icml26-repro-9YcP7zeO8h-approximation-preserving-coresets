# Status — Approximation Preserving Coresets

Paper: [Approximation Preserving Coresets](https://arxiv.org/abs/2606.17316), arXiv v1.

Authors: Milind Prabhu, Chris Schwiegelshohn, and Sudarshan Shyam.

OpenReview: [9YcP7zeO8h](https://openreview.net/forum?id=9YcP7zeO8h).

## Overall result

**MIXED_RESULTS** — five scoped proof-certificate verdicts are VERIFIED and the literal Theorem 2.2 contract is FALSIFIED.

This is not a claim that the paper is fully replicated. The certificates reconstruct named algorithms, inequalities, quantifiers, and finite witnesses. Several analytic lemmas are reconstructed rather than proof-assistant formalized, and the paper's Adult, MNIST, CoverType, clustering-comparison, and runtime experiments are not rerun.

## Claim matrix

| Claim | Scoped verdict | Confidence | What the evidence establishes | What it does not establish |
| --- | --- | --- | --- | --- |
| C1 — Definition 1.1 | VERIFIED | High | Exact APC semantics on the complete declared finite domain of six candidate centers | A universal construction theorem |
| C2 — Theorem 1.2 / 3.1 | VERIFIED | Medium | Exact factor algebra, witness-family count, weighted lifting probability, and integer rounding | Proof-assistant formalization of all source concentration lemmas |
| C3 — Theorem 1.3 / 4.1 | VERIFIED | Medium | Exact factor calibration, iterative size/probability chain, and a valid factor-four mechanism control | Proof-assistant formalization of all internal concentration inequalities |
| C4 — Theorem 2.2 | FALSIFIED | High | An assumption-satisfying two-point instance has success probability zero for every proposed absolute C under the literal statement | Whether a corrected theorem with an additive floor or restricted failure domain is true |
| C5 — Corollary 2.3 | VERIFIED | Medium | Universal cardinality algebra, integer edge cases, and the Appendix A proof composition | Proof-assistant formalization of every analytic Bernstein step |
| C6 — Theorem 4.6 | VERIFIED | Medium | Support-only model, calibrated packing/counting certificate, and complete finite minimax witness | A formal proof of the packing lemma's hidden constant |

## Claim 4 boundary

The counterexample is not silently applied to Claims 2 or 3. Their certificates invoke the concentration result in a restricted regime with fixed constant failure budget and a growing solution-family term. Claim 4 targets the literal theorem statement's universal quantification over all epsilon and delta in (0,1), including a regime where the prescribed rounded sample count is one.

## Historical material

- repro/HISTORICAL_BASELINE.md explains the earlier six numerical toy checks and why they are not current theorem evidence.
- audit/lower-bound-model-ambiguity preserves the unrestricted-weight reading of Claim 6 as a rejected interpretation. Section 4.2 explicitly restricts the current lower-bound model to retained input points.
- space_patch/ is a frozen evaluator-facing publication surface. It records the proof-certificate result and keeps the judged baseline reachable.

## Reproduction status

| Area | Status |
| --- | --- |
| Exact claim verifiers | Reproduced locally with the fixed command |
| Independent checkers | Reproduced locally; each current claim has a negative control |
| Historical numerical baseline | Reproduced and retained |
| Paper source metadata | Pinned to arXiv 2606.17316v1 and recorded with hashes |
| Official upstream code | Not used; retrieval returned HTTP 401 during source audit |
| Paper real-data experiments | Not reproduced |
| Universal theorem formalization | Not claimed |
