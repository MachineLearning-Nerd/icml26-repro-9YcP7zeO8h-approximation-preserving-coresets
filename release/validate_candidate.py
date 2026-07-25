"""Evaluator-visible and release-safety checks for a built Space candidate."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path


CLAIMS = range(1, 7)
SECRET_PATTERNS = (
    re.compile(r"hf_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_manifest(path: Path) -> dict[str, str]:
    entries: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        digest, relative = line.split("  ", 1)
        entries[relative] = digest
    return entries


def require(condition: bool, message: str, failures: list[str]) -> None:
    if not condition:
        failures.append(message)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("candidate_dir", type=Path)
    parser.add_argument("judged_manifest", type=Path)
    args = parser.parse_args()
    candidate = args.candidate_dir.resolve()
    protected = parse_manifest(args.judged_manifest.resolve())
    failures: list[str] = []
    opened: list[str] = []

    candidate_paths = {
        str(path.relative_to(candidate))
        for path in candidate.rglob("*")
        if path.is_file() and ".cache" not in path.parts
    }
    require(set(protected) <= candidate_paths, "old file set is not a subset", failures)
    for relative, expected in protected.items():
        if relative.startswith("pages/"):
            require(
                sha256(candidate / relative) == expected,
                f"historical page hash changed: {relative}",
                failures,
            )

    readme = (candidate / "README.md").read_text(encoding="utf-8")
    opened.append("README.md")
    require("#/current-verification" in readme, "README lacks canonical link", failures)
    logbook = json.loads((candidate / "logbook.json").read_text(encoding="utf-8"))
    opened.append("logbook.json")
    children = logbook["root"]["children"]
    require(
        children[0]["slug"] == "current-verification",
        "current verification is not first in navigation",
        failures,
    )
    current_children = children[0]["children"]
    require(len(current_children) == 6, "navigation lacks six claim pages", failures)
    for entry in children:
        page = candidate / entry["file"]
        require(page.is_file(), f"navigation target missing: {entry['file']}", failures)
    for entry in current_children:
        page = candidate / entry["file"]
        require(page.is_file(), f"claim page missing: {entry['file']}", failures)

    hub = candidate / "pages" / "current-verification" / "page.md"
    hub_text = hub.read_text(encoding="utf-8")
    opened.append(str(hub.relative_to(candidate)))
    matrix_header = (
        "| Claim | Canonical page | Code visible | Data inline | Raw link | "
        "Checker | Control | Exact claim tested | Reviewer verdict |"
    )
    require(matrix_header in hub_text, "visibility matrix header missing", failures)
    for linked in re.findall(r"\]\((/[^)#]+)\)", hub_text):
        linked_path = candidate / linked.removeprefix("/")
        require(linked_path.is_file(), f"hub linked file missing: {linked}", failures)
        if linked_path.is_file():
            linked_path.read_text(encoding="utf-8")
            opened.append(str(linked_path.relative_to(candidate)))

    for claim in CLAIMS:
        page = (
            candidate
            / "pages"
            / "current-verification"
            / f"claim-{claim}"
            / "page.md"
        )
        text = page.read_text(encoding="utf-8")
        opened.append(str(page.relative_to(candidate)))
        for token in (
            "Status: **",
            "Confidence: **",
            "## Exact contract and assumptions",
            "Run `",
            "Git",
            "estimated one",
            "independent checker",
            "control",
            "limitations",
            "/repro/claims/",
            "/evidence/",
            "raw JSON",
            "checker output",
            "control output",
        ):
            require(token.lower() in text.lower(), f"claim {claim} lacks {token}", failures)
        expected_status = "FALSIFIED" if claim == 4 else "VERIFIED"
        require(expected_status in text, f"claim {claim} status mismatch", failures)

        evidence_dir = candidate / "evidence" / (
            "claim_6_current" if claim == 6 else f"claim_{claim}"
        )
        for filename in (
            "claim_contract.json",
            "source_audit.md",
            "method.md",
            "raw_results.json",
            "checker_output.txt",
            "negative_control_output.txt",
            "limitations.md",
            "EVAL.md",
        ):
            require(
                (evidence_dir / filename).is_file(),
                f"claim {claim} missing evidence/{filename}",
                failures,
            )
        json.loads((evidence_dir / "claim_contract.json").read_text(encoding="utf-8"))
        json.loads((evidence_dir / "raw_results.json").read_text(encoding="utf-8"))
        linked_paths = re.findall(r"\]\((/[^)#]+)\)", text)
        for linked in linked_paths:
            linked_path = candidate / linked.removeprefix("/")
            require(
                linked_path.is_file(),
                f"claim {claim} linked file missing: {linked}",
                failures,
            )
            if linked_path.is_file():
                linked_path.read_text(encoding="utf-8")
                opened.append(str(linked_path.relative_to(candidate)))

    fixed_command = "uv run --frozen python repro/src/verify_coresets.py"
    require(fixed_command in hub_text, "fixed command absent from hub", failures)
    for relative in (".python-version", "pyproject.toml", "uv.lock"):
        require((candidate / relative).is_file(), f"environment file missing: {relative}", failures)

    for path in sorted(candidate.rglob("*")):
        if not path.is_file() or ".cache" in path.parts:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pattern in SECRET_PATTERNS:
            require(
                pattern.search(content) is None,
                f"possible secret in {path.relative_to(candidate)}",
                failures,
            )

    allowlist = (
        candidate / "release" / "upload_allowlist.txt"
    ).read_text(encoding="utf-8").splitlines()
    require(allowlist == sorted(set(allowlist)), "upload allowlist not exact/sorted", failures)
    for relative in allowlist:
        path = candidate / relative
        require(path.is_file(), f"allowlisted file missing: {relative}", failures)
        if path.is_file():
            try:
                path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                failures.append(f"allowlisted file is not text: {relative}")

    manifest = parse_manifest(candidate / "release" / "candidate_manifest.sha256")
    for relative, expected in manifest.items():
        require((candidate / relative).is_file(), f"manifest file missing: {relative}", failures)
        if (candidate / relative).is_file():
            require(
                sha256(candidate / relative) == expected,
                f"manifest hash mismatch: {relative}",
                failures,
            )

    result = {
        "passed": not failures,
        "claims_visible": 6,
        "opened_from_canonical_entrypoint": opened,
        "old_file_set_subset": set(protected) <= candidate_paths,
        "historical_pages_hash_preserved": not any(
            failure.startswith("historical page hash") for failure in failures
        ),
        "allowlisted_text_files": len(allowlist),
        "manifest_entries_checked": len(manifest),
        "failures": failures,
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
