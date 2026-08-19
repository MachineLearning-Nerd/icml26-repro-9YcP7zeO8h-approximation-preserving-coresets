# ICML 2026 — Approximation Preserving Coresets

Independent paper-first proof-certificate audit for *Approximation Preserving Coresets* by Milind Prabhu, Chris Schwiegelshohn, and Sudarshan Shyam.

Final repository: [MachineLearning-Nerd/icml26-approximation-preserving-coresets-proof-audit](https://github.com/MachineLearning-Nerd/icml26-approximation-preserving-coresets-proof-audit)

This repository began as icml26-repro-9YcP7zeO8h-approximation-preserving-coresets. It is a distinct, proof-oriented sibling of [icml26-approx-preserving-coresets](https://github.com/MachineLearning-Nerd/icml26-approx-preserving-coresets), which contains a separate finite-proxy audit of the same paper. The distinction is recorded in [SOURCE_AUDIT.md](SOURCE_AUDIT.md).

## Result at a glance

| Item | Current record |
| --- | --- |
| Overall audit result | MIXED_RESULTS |
| Scoped claim results | 5 certificate verdicts VERIFIED; Claim 4 FALSIFIED |
| Paper source | arXiv 2606.17316v1 |
| OpenReview | 9YcP7zeO8h |
| Authors | Milind Prabhu; Chris Schwiegelshohn; Sudarshan Shyam |
| Implementation scope | Exact arithmetic, symbolic proof obligations, exhaustive finite witnesses, independent checkers, and negative controls |
| Full replication scope | Not claimed: the paper's real-data experiments and all analytic details are not rerun here |

VERIFIED means that the stated contract is supported by the repository's scoped proof certificate and independent check. It does not mean that a proof assistant has formalized every analytic lemma. FALSIFIED means that the literal stated contract has an assumption-satisfying counterexample. See [STATUS.md](STATUS.md) for the complete boundary.

## What the paper does

The paper introduces approximation-preserving coresets (APCs), weighted summaries that preserve the ability to lift a good clustering solution on the summary into a controlled-quality solution on the full input. It develops Euclidean and arbitrary-metric constructions, a sensitivity-sampling concentration result, a finite-metric strong-coreset corollary, and a lower bound near the factor-4 barrier.

The paper's experimental section uses Adult, MNIST, and CoverType and compares clustering procedures and runtimes. Those real-data pipelines are not bundled in this repository. The official code URL recorded during the source audit returned HTTP 401, so no inaccessible upstream implementation is presented as reproduced evidence.

## Claim results and production paths

| Claim | Paper target | Evidence-producing path | Result |
| --- | --- | --- | --- |
| C1 | Definition 1.1, APC semantics | repro/claims/claim_1/verify.py → exact certificate → independent_check.py → beta negative control | VERIFIED, high confidence on the declared finite domain |
| C2 | Theorem 1.2 / 3.1, Euclidean (1+epsilon) APC | repro/claims/claim_2/verify_derivation.py → factor/count/probability certificate → independent checker → one-fewer-repetition control | VERIFIED, medium confidence |
| C3 | Theorem 1.3 / 4.1, arbitrary-metric (4+epsilon) APC | repro/claims/claim_3/verify_derivation.py → APC-chain certificate → independent checker → factor-three star control | VERIFIED, medium confidence |
| C4 | Theorem 2.2, sensitivity-sampling concentration | repro/claims/claim_4/verify_counterexample.py → exact two-point enumeration → independent checker → epsilon control | FALSIFIED, high confidence for the literal unqualified statement |
| C5 | Corollary 2.3, finite-metric strong coreset | repro/claims/claim_5/verify_derivation.py → cardinality/proof-DAG certificate → independent checker → false-bound control | VERIFIED, medium confidence |
| C6 | Theorem 4.6, support-only lower bound below 4 | repro/claims/claim_6_current/verify_derivation.py → calibrated packing/counting certificate → exhaustive minimax checker → loose-overlap control | VERIFIED, medium confidence |

Every claim has a machine-readable contract, raw result, checker output, negative-control output, method, source anchor, and limitations under .openresearch/artifacts/. The same six claims are surfaced in the frozen evaluator-facing package under space_patch/pages/current-verification/.

The complete evidence ledger is [CLAIM_EVIDENCE.md](CLAIM_EVIDENCE.md), and the machine-readable version is [claims.json](claims.json).

## Reproduce the audit

The fixed cumulative command is:

~~~bash
uv run --frozen python repro/src/verify_coresets.py
~~~

The release-surface regression check is:

~~~bash
python3 repro/src/verify_release_surface.py
~~~

Expected current verdict:

~~~text
Claims 1, 2, 3, 5, and 6: VERIFIED
Claim 4: FALSIFIED
Overall: MIXED_RESULTS
~~~

The historical six-check numerical baseline is intentionally retained at repro/HISTORICAL_BASELINE.md; it is not conflated with the current proof-certificate verdicts.

## Branch map

The public branches are named by purpose. The old orx/* names are historical identifiers only and are retired after normalization.

| Final branch | Purpose |
| --- | --- |
| main | Canonical README, claim ledger, source/environment/branch audits, citation, thank-you note, and published evidence surface |
| baseline/historical-toy | Immutable six-check numerical baseline and locked environment |
| audit/definition-contract | Definition 1.1 exact semantic contract |
| audit/concentration-counterexample | Theorem 2.2 exact counterexample |
| audit/strong-coreset | Corollary 2.3 cardinality and proof-DAG audit |
| audit/metric-apc | Arbitrary-metric APC factor and size certificate |
| audit/lower-bound-model-ambiguity | Historical unrestricted-weight interpretation, explicitly rejected under Section 4.2 |
| audit/support-only-lower-bound | Current support-only Theorem 4.6 certificate |
| audit/euclidean-apc | Euclidean APC factor, witness-count, and lifting certificate |
| release/evaluator-visible | Cumulative evaluator-facing report, notebook, and evidence package |
| release/final-gate | Frozen cumulative run and publication-gate provenance |
| release/space-manifest | Published Space manifest mirror |

The exact old-to-new mapping, source tips, and final remote invariants are in [BRANCH_AUDIT.md](BRANCH_AUDIT.md).

## Repository contents

- repro/claims/ contains one executable verifier, runner, and independent checker per claim.
- .openresearch/artifacts/ contains contracts, source anchors, raw results, controls, and scoped limitations.
- space_patch/ contains the evaluator-visible claim pages and release manifest.
- reports/apc-proof-campaign/ contains the technical report and evidence figures.
- notebooks/approximation_preserving_coresets.py is the tutorial-style executable notebook.
- STATUS.md, CLAIM_EVIDENCE.md, SOURCE_AUDIT.md, ENVIRONMENT.md, and BRANCH_AUDIT.md explain what is and is not established.
- CITATION.cff and AUTHOR_THANK_YOU.md provide attribution and acknowledgement guidance.
- REPORT.md, reproduction_verdicts.json, and AUTONOMOUS_STATE.json record the final scoped verdict, machine-readable claim statuses, and publication state.

## Citation

Please cite the paper when using its ideas, definitions, or results:

~~~bibtex
@article{prabhu2026approximation,
  title   = {Approximation Preserving Coresets},
  author  = {Prabhu, Milind and Schwiegelshohn, Chris and Shyam, Sudarshan},
  journal = {arXiv preprint arXiv:2606.17316},
  year    = {2026},
  doi     = {10.48550/arXiv.2606.17316},
  url     = {https://arxiv.org/abs/2606.17316}
}
~~~

The repository citation metadata is in [CITATION.cff](CITATION.cff).

## Thank you

Thank you to Milind Prabhu, Chris Schwiegelshohn, and Sudarshan Shyam for developing the APC framework and for making the paper's definitions, constructions, and limitations precise enough to audit claim by claim. This repository is an independent educational/research audit; it is not an official implementation, endorsement, or claim of authorship by the paper authors.

## Attribution and license boundary

The audit code, evidence packaging, and documentation are maintained by MachineLearning-Nerd. The paper, its text, figures, terminology, and scientific claims remain the authors' work. Consult the paper and upstream sources for their applicable licenses. No paper author is a contributor to this repository unless separately recorded by Git history.
