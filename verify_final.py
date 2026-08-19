"""Lightweight final-state verifier for the published repository."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
EXPECTED_BRANCHES = {
    "main",
    "baseline/historical-toy",
    "audit/definition-contract",
    "audit/concentration-counterexample",
    "audit/strong-coreset",
    "audit/metric-apc",
    "audit/lower-bound-model-ambiguity",
    "audit/support-only-lower-bound",
    "audit/euclidean-apc",
    "release/evaluator-visible",
    "release/final-gate",
    "release/space-manifest",
}
EXPECTED_IDENTITY = (
    "MachineLearning-Nerd",
    "37579156+MachineLearning-Nerd@users.noreply.github.com",
)
REQUIRED_FILES = {
    "README.md",
    "STATUS.md",
    "CLAIM_EVIDENCE.md",
    "BRANCH_AUDIT.md",
    "SOURCE_AUDIT.md",
    "ENVIRONMENT.md",
    "REPORT.md",
    "AUTHOR_THANK_YOU.md",
    "CITATION.cff",
    "claims.json",
    "reproduction_verdicts.json",
    "AUTONOMOUS_STATE.json",
    "EVIDENCE_MANIFEST.json",
    "space_patch/logbook.json",
    "space_patch/pages/current-verification/page.md",
    "repro/src/verify_coresets.py",
}


def git(*args: str) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        check=True,
        text=True,
        capture_output=True,
    )
    return result.stdout


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    failures: list[str] = []

    for relative in sorted(REQUIRED_FILES):
        if not (ROOT / relative).is_file():
            failures.append(f"missing required file: {relative}")

    claims_path = ROOT / "claims.json"
    manifest_path = ROOT / "EVIDENCE_MANIFEST.json"
    if claims_path.is_file():
        claims = json.loads(claims_path.read_text(encoding="utf-8"))
        rows = claims.get("claims", [])
        statuses = {row.get("id"): row.get("status") for row in rows}
        expected_statuses = {
            "C1": "VERIFIED",
            "C2": "VERIFIED",
            "C3": "VERIFIED",
            "C4": "FALSIFIED",
            "C5": "VERIFIED",
            "C6": "VERIFIED",
        }
        if statuses != expected_statuses:
            failures.append(f"claim status map differs: {statuses}")
        if claims.get("overall") != "MIXED_RESULTS":
            failures.append("overall status is not MIXED_RESULTS")
        if len(rows) != 6:
            failures.append("claim ledger does not contain six rows")

        for row in rows:
            evidence_dir = ROOT / row["evidence_dir"]
            for filename in (
                "claim_contract.json",
                "raw_results.json",
                "checker_output.txt",
                "negative_control_output.txt",
                "EVAL.md",
            ):
                if not (evidence_dir / filename).is_file():
                    failures.append(
                        f"{row['id']} missing evidence file: "
                        f"{row['evidence_dir']}/{filename}"
                    )

        verdicts_path = ROOT / "reproduction_verdicts.json"
        if verdicts_path.is_file():
            verdicts = json.loads(verdicts_path.read_text(encoding="utf-8"))
            if verdicts.get("repository") != "MachineLearning-Nerd/icml26-approximation-preserving-coresets-proof-audit":
                failures.append("reproduction verdict repository differs")
            if verdicts.get("overall_verdict") != "MIXED_RESULTS":
                failures.append("reproduction verdict overall status differs")
            if verdicts.get("publication_allowed") is not False:
                failures.append("reproduction publication gate changed")
            verdict_rows = verdicts.get("claims", [])
            verdict_statuses = {row.get("id"): row.get("status") for row in verdict_rows}
            if verdict_statuses != statuses:
                failures.append(f"reproduction verdict status map differs: {verdict_statuses}")
        else:
            failures.append("missing reproduction_verdicts.json")

        state_path = ROOT / "AUTONOMOUS_STATE.json"
        if state_path.is_file():
            state = json.loads(state_path.read_text(encoding="utf-8"))
            if state.get("phase") != "published_and_verified":
                failures.append("autonomous state is not final")
            if state.get("overall_verdict") != "MIXED_RESULTS":
                failures.append("autonomous state overall status differs")
            if state.get("publication_allowed") is not False:
                failures.append("autonomous state publication gate changed")
            if not state.get("last_known_git_commit"):
                failures.append("autonomous state has no last-known commit")
        else:
            failures.append("missing AUTONOMOUS_STATE.json")
    else:
        claims = {}

    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("hash_algorithm") != "sha256":
            failures.append("manifest hash algorithm is not sha256")
        for relative, expected in manifest.get("files", {}).items():
            path = ROOT / relative
            if not path.is_file():
                failures.append(f"manifest file missing: {relative}")
            elif digest(path) != expected:
                failures.append(f"manifest hash mismatch: {relative}")

    local_branches = set(
        git("for-each-ref", "--format=%(refname:short)", "refs/heads").splitlines()
    )
    if local_branches != EXPECTED_BRANCHES:
        failures.append(
            "local branch set differs: "
            + ", ".join(sorted(local_branches))
        )

    all_refs = git(
        "for-each-ref",
        "--format=%(refname:short)",
        "refs/heads",
        "refs/remotes",
    ).splitlines()
    if any("orx/" in ref or ref.endswith("/master") or ref == "master" for ref in all_refs):
        failures.append("legacy orx/master ref remains")

    commits = git(
        "log",
        "--all",
        "--format=%an%x09%ae%x09%cn%x09%ce%x09%B",
    )
    for line in commits.splitlines():
        if line.startswith("Co-Authored-By:"):
            failures.append("Co-Authored-By trailer remains")
            break
    identity_lines = [
        line for line in commits.splitlines() if line.count("\t") == 3
    ]
    for line in identity_lines:
        author_name, author_email, committer_name, committer_email = line.split(
            "\t", 3
        )
        if (author_name, author_email) != EXPECTED_IDENTITY:
            failures.append(f"non-canonical author: {author_name} <{author_email}>")
        if (committer_name, committer_email) != EXPECTED_IDENTITY:
            failures.append(
                f"non-canonical committer: "
                f"{committer_name} <{committer_email}>"
            )

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if "icml26-approximation-preserving-coresets-proof-audit" not in readme:
        failures.append("README lacks final repository name")
    if "AUTHOR_THANK_YOU.md" not in readme:
        failures.append("README lacks thank-you note link")
    if "CITATION.cff" not in readme:
        failures.append("README lacks citation metadata link")

    print(
        json.dumps(
            {
                "passed": not failures,
                "required_files": len(REQUIRED_FILES),
                "manifest_files_checked": len(
                    json.loads(manifest_path.read_text(encoding="utf-8")).get(
                        "files", {}
                    )
                )
                if manifest_path.is_file()
                else 0,
                "local_branches": sorted(local_branches),
                "claims": claims.get("overall") if claims else None,
                "failures": failures,
            },
            indent=2,
            sort_keys=True,
        )
    )
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
