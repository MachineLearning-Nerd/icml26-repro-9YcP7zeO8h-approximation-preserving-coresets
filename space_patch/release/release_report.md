# Release report

- Previous live judged score: `6/12`
- Conservative projected score range after the proposed change: `8/12–12/12`
- Best-supported possible new score: `12/12` **forecast, not a judge result**
- Baseline HF Head: `60efd8454fd2ae4d6bbe5c919da5e147a5bfb4c4`
- Baseline Judge Head: `60efd8454fd2ae4d6bbe5c919da5e147a5bfb4c4`

## Claim forecast

| Claim | Current points | Possible points | Confidence | Evidence status | Basis and remaining risk |
| --- | ---: | ---: | --- | --- | --- |
| 1 | 1 | 2 | HIGH | VERIFIED | Exact semantics over a complete declared finite domain; evaluator may expect a broader interpretation of a definition |
| 2 | 1 | 2 | MEDIUM | VERIFIED | Exact Algorithm 2/3 factor, family-size, and probability certificate; source lemmas are not proof-assistant formalized |
| 3 | 1 | 2 | MEDIUM | VERIFIED | Exact Algorithm 4/5 factor and size certificate; concentration internals remain source-level |
| 4 | 1 | 2 | HIGH | FALSIFIED | Counterexample satisfies every stated assumption and works for every absolute C; risk is an evaluator silently adding an unstated sample floor |
| 5 | 1 | 2 | MEDIUM | VERIFIED | Universal cardinality derivation and appendix DAG; Bernstein details are not formalized |
| 6 | 1 | 2 | MEDIUM | VERIFIED | Correct support-only model, calibrated counting proof, and exhaustive witness; packing tail is not formalized |

Current total score: `6/12` (live judge, unchanged).

Conservative projected total score range: `8/12–12/12`.

Best-supported possible total score: `12/12` (forecast only).

All six claims changed from TOY evidence: Claims 1, 2, 3, 5, and 6 are now
VERIFIED; Claim 4 is FALSIFIED. No claim remains BLOCKED. The historical
unrestricted-weight Claim 6 route remains preserved and explicitly rejected.

## Publication action

After every gate passes, stage exactly the text paths in
`release/upload_allowlist.txt` and create one API commit on the existing Space
`DineshAI/9YcP7zeO8h`; do not delete or upload any historical binary. Then
verify the published hashes and evaluator traversal, mark the paper awaiting
judge, and fast-forward the exact published text source to GitHub `main`.

## Compute and lineage

Nine local one-core experiment jobs through the cumulative candidate used 160
seconds of recorded job time in total, including the preserved rejected
interpretation. Hugging Face CPU runtime and cost were both zero because every
formal task was confidently under five minutes and single-core. GPU runtime
and cost were zero.

Winning lineage:
historical baseline → Claim 1 → Claim 4 → rejected Claim 6 interpretation →
Claim 5 → Claim 3 → current Claim 6 → Claim 2 → cumulative release candidate.

Winning cumulative branch:
`orx/evaluator-visible-cumulative-release-candidate`, Git
`bef3d762a11de4cf0781cd48ff237a61453fcaff`, run
`ca37e341-4963-45e5-9f10-c432649406f2`. That 30-second run passed every
current claim and the release-surface regression.

The experiment tree is a stacked sequence, with the rejected interpretation
retained in its historical node and corrected in a later descendant. No
completed result branch was rebased or modified.

The fixed command on every experiment node is:

```bash
uv run --frozen python repro/src/verify_coresets.py
```

## Evidence and release gates

Canonical page: `pages/current-verification/page.md`.

Per-claim evidence: `evidence/claim_1` through `evidence/claim_5` and
`evidence/claim_6_current`. The assumption-violating historical route remains
at `evidence/claim_6`.

Candidate preflight from a fresh judged download:

- judged file paths retained: 17/17;
- historical page hashes preserved: yes;
- candidate manifest entries checked: 118;
- text-only upload paths: 104;
- canonical blind traversal: pass;
- secret scan: pass;
- marimo strict check: pass;
- five SVGs parsed and all report links resolved.

The exact final allowlist and SHA-256 manifest are generated inside the fresh
candidate at `release/upload_allowlist.txt` and
`release/candidate_manifest.sha256`. The upload staging step copies only
those allowlisted UTF-8 text files.
