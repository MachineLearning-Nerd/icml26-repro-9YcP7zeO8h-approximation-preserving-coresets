# Branch and attribution audit

## Repository identity

| Field | Before normalization | Target after normalization |
| --- | --- | --- |
| Repository | MachineLearning-Nerd/icml26-repro-9YcP7zeO8h-approximation-preserving-coresets | MachineLearning-Nerd/icml26-approximation-preserving-coresets-proof-audit |
| Default branch | main | main |
| Visibility | Public | Public |
| Branch naming | 10 public orx/* branches plus publication/space-85fdefde | Purpose-based names without the orx prefix |
| Commit attribution | Dinesh Jinjala <dinesh.jinjala@mareana.com> on the audit chain | MachineLearning-Nerd <37579156+MachineLearning-Nerd@users.noreply.github.com> |

The original branch tips below are preserved in the local history bundle created before normalization:

~~~text
/tmp/icml-apc-before-history.XMAeFY/icml-apc-before-history.bundle
SHA-256: 5115838dfaca74a2a9f82ba241e06283d05c23d1e4f6d7fede428ee197a3e4a8
~~~

The bundle is a local recovery artifact, not a repository file. It contains the complete pre-normalization history and all 15 refs that were present locally.

## Old-to-new branch map

| Old public branch | Source tip before rewrite | Final branch | Normalized anchor | Role |
| --- | --- | --- | --- | --- |
| main | 2515878055bd6b1cd51d4af8ae4e0312d65e51f9 | main | d77db5a32db6e237f84c55fb0b5fcaf00d91edcc | Canonical published surface |
| orx/historical-judged-toy-baseline | 3c12055d78476c6d835b7bdd3708b29f8e1267fa | baseline/historical-toy | 10877f68da72cdf572aed6c296dcaa887060675f | Frozen six-check numerical baseline |
| orx/exact-definition-1-1-contract | 2028da341487725335bd36a8b700d487ed0be21f | audit/definition-contract | 789d30a227b88a7b2001f1e666d4d2c4c419a704 | Definition 1.1 contract |
| orx/concentration-proof-obligations | 1f7395e8958a99f5ae9d3f383a42bd803131a13 | audit/concentration-counterexample | dfdd1b70c115e1332acc490df4aa53d665919534 | Theorem 2.2 counterexample |
| orx/finite-metric-strong-coreset-proof-audit | cc3d3342676acf46134e97011d0dd494a915bf30 | audit/strong-coreset | 6187d83a43d2bf96fe8eedbb492fc9ec27a1afc4 | Corollary 2.3 proof-DAG audit |
| orx/arbitrary-metric-apc-proof-certificate | dc7b9e4f1dc7fef11078feec42fb6622acc479ee | audit/metric-apc | 1f3b918198c56aee8b60c17a2755675a5d33b3d8 | Arbitrary-metric APC certificate |
| orx/lower-bound-quantifier-audit | e831a86cef4348b80ce6dc5e45961198800b22e4 | audit/lower-bound-model-ambiguity | 026936ba976b85058957273912efebc6479c1c32 | Historical unrestricted-weight route, rejected |
| orx/support-only-lower-bound-proof-certificate | 010147e9184825ad241fa18997bfbc72d1e86131 | audit/support-only-lower-bound | bebae665662f318d05ca908e89017f6ed1af6059 | Current Section 4.2 support-only certificate |
| orx/euclidean-apc-proof-certificate | 9c772cccc78460e2299b1d1281ea870666698e19 | audit/euclidean-apc | d5dec17fc8de1f133206c6b66e4e8ee16fd5eaae | Euclidean APC certificate |
| orx/evaluator-visible-cumulative-release-candidate | bef3d762a11de4cf0781cd48ff237a61453fcaff | release/evaluator-visible | c16b5e2f114b03ba40e9c474c4f895a98e8fd9aa | Cumulative evaluator-facing package |
| orx/final-release-and-post-publication-gate | 2525f491ab5197603ccfa59427637a090de31206 | release/final-gate | f287fec3e8d0e3fe97f62b1fdcfb10d2d1c1375e | Frozen cumulative run and gate |
| publication/space-85fdefde | 2515878055bd6b1cd51d4af8ae4e0312d65e51f9 | release/space-manifest | 70eb97842bff5268e7e17ae915658dc296c338db | Published Space manifest mirror |

The fourth column records the normalized branch anchor captured while this audit table was written. It is the current tip for every non-main branch. The main branch moved once more to commit this table and its manifest hash; the authoritative final main tip is the remote readback and fresh-clone check described below.

## Final branch policy

- main is the only default branch and contains the complete documentation surface.
- baseline/* identifies historical numerical evidence.
- audit/* identifies a claim contract or a deliberate model audit.
- release/* identifies evaluator/publication packaging.
- The old orx/* refs and master are deleted from the public repository after their clean replacements are pushed.
- No branch is presented as an author-maintained or official paper implementation.

## Attribution policy

The audit chain is rewritten so every reachable commit has:

~~~text
Author:    MachineLearning-Nerd <37579156+MachineLearning-Nerd@users.noreply.github.com>
Committer: MachineLearning-Nerd <37579156+MachineLearning-Nerd@users.noreply.github.com>
~~~

No Co-Authored-By trailer is retained. This changes repository attribution only; it does not attribute the paper or its scientific claims to MachineLearning-Nerd.

## Final-state verification

After publication, verify the remote from a fresh clone:

~~~bash
git ls-remote --heads https://github.com/MachineLearning-Nerd/icml26-approximation-preserving-coresets-proof-audit.git
python3 verify_final.py
~~~

The expected public branch set is exactly:

~~~text
main
baseline/historical-toy
audit/definition-contract
audit/concentration-counterexample
audit/strong-coreset
audit/metric-apc
audit/lower-bound-model-ambiguity
audit/support-only-lower-bound
audit/euclidean-apc
release/evaluator-visible
release/final-gate
release/space-manifest
~~~
