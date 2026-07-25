# Command record

The formal reproduction command was identical on every node:

```bash
uv run --frozen python repro/src/verify_coresets.py
```

Formal launches, in tree order:

```bash
orx exp run 38eae188-2cd7-434c-9f96-4f1a25e036f8 --backend local
orx exp run 6f94aeba-892d-4262-bd26-94e0a926da19 --backend local
orx exp run e81be5b2-7fe4-4bc5-a890-752deb5a75de --backend local
orx exp run 6891ee27-c7b5-41d8-95d0-c808164eba51 --backend local
orx exp run f7c8c46b-83fd-4ec4-acb0-c000c86c433a --backend local
orx exp run 74133db6-62b1-464c-9fd0-a587a9acdead --backend local
orx exp run bc8bf46c-ea3d-467d-ab7d-8f0aab252294 --backend local
orx exp run ffbbaf39-e6dd-461f-bd22-c5ada4ac76e2 --backend local
orx exp run 92f20822-1d93-46cb-ae1a-b5fd42a2083e --backend local
```

Startup and release audit commands:

```bash
orx skill
orx skill orx-experiment-tree
orx skill orx-evidence
orx skill orx-git
orx skill orx-compute
orx projects --json
orx runs ce6da153-da70-439e-98cc-7792f4f9fa65
orx paper 2606.17316 --full
hf download DineshAI/9YcP7zeO8h --repo-type space --revision 60efd8454fd2ae4d6bbe5c919da5e147a5bfb4c4 --max-workers 1
marimo check --strict notebooks/approximation_preserving_coresets.py
uv run --frozen python release/build_candidate.py JUDGED_DIR CANDIDATE_DIR
uv run --frozen python release/validate_candidate.py CANDIDATE_DIR .openresearch/artifacts/protected_space/judged_manifest.sha256
```

`JUDGED_DIR` and `CANDIDATE_DIR` are fresh temporary directories. Secret
values and generated wrappers are intentionally absent.
