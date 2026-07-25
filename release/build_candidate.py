"""Build an additive, text-only Space candidate from the judged revision."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROTECTED_MANIFEST = (
    ROOT / ".openresearch" / "artifacts" / "protected_space" / "judged_manifest.sha256"
)
CLAIM_DIRS = (
    "claim_1",
    "claim_2",
    "claim_3",
    "claim_4",
    "claim_5",
    "claim_6",
    "claim_6_current",
)
TEXT_NAMES = {".python-version", "uv.lock"}
TEXT_SUFFIXES = {".json", ".lock", ".md", ".py", ".svg", ".toml", ".txt"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def files_under(root: Path) -> list[Path]:
    return sorted(
        path
        for path in root.rglob("*")
        if path.is_file()
        and ".cache" not in path.relative_to(root).parts
        and "__pycache__" not in path.relative_to(root).parts
        and path.suffix != ".pyc"
    )


def copy_file(source: Path, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)


def copy_tree(source: Path, target: Path) -> None:
    for path in files_under(source):
        copy_file(path, target / path.relative_to(source))


def parse_manifest() -> dict[str, str]:
    entries: dict[str, str] = {}
    for line in PROTECTED_MANIFEST.read_text(encoding="utf-8").splitlines():
        digest, relative = line.split("  ", 1)
        entries[relative] = digest
    return entries


def is_text_path(path: Path) -> bool:
    return path.name in TEXT_NAMES or path.suffix in TEXT_SUFFIXES


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("judged_dir", type=Path)
    parser.add_argument("candidate_dir", type=Path)
    args = parser.parse_args()
    judged = args.judged_dir.resolve()
    candidate = args.candidate_dir.resolve()
    if not judged.is_dir():
        raise SystemExit(f"judged directory not found: {judged}")
    if candidate.exists() and any(candidate.iterdir()):
        raise SystemExit(f"candidate directory must be fresh and empty: {candidate}")
    candidate.mkdir(parents=True, exist_ok=True)

    protected = parse_manifest()
    for relative, expected in protected.items():
        source = judged / relative
        if not source.is_file() or sha256(source) != expected:
            raise SystemExit(f"protected revision mismatch: {relative}")
    copy_tree(judged, candidate)

    copy_tree(ROOT / "space_patch", candidate)
    for relative in (".python-version", "pyproject.toml", "uv.lock"):
        copy_file(ROOT / relative, candidate / relative)
    copy_tree(ROOT / "repro", candidate / "repro")
    for claim_dir in CLAIM_DIRS:
        copy_tree(
            ROOT / ".openresearch" / "artifacts" / claim_dir,
            candidate / "evidence" / claim_dir,
        )
    copy_tree(
        ROOT / "reports" / "apc-proof-campaign",
        candidate / "reports" / "apc-proof-campaign",
    )
    copy_file(
        ROOT / "notebooks" / "approximation_preserving_coresets.py",
        candidate / "notebooks" / "approximation_preserving_coresets.py",
    )

    missing_old = sorted(set(protected) - {
        str(path.relative_to(candidate)) for path in files_under(candidate)
    })
    if missing_old:
        raise SystemExit(f"old file set is not a subset: {missing_old}")
    for relative, expected in protected.items():
        if relative.startswith("pages/") and sha256(candidate / relative) != expected:
            raise SystemExit(f"historical page changed: {relative}")

    upload_paths: list[str] = []
    for path in files_under(candidate):
        relative = str(path.relative_to(candidate))
        judged_path = judged / relative
        changed = not judged_path.is_file() or sha256(path) != sha256(judged_path)
        if not changed:
            continue
        if not is_text_path(path):
            raise SystemExit(f"non-text candidate addition/change: {relative}")
        path.read_text(encoding="utf-8")
        upload_paths.append(relative)

    release_dir = candidate / "release"
    release_dir.mkdir(parents=True, exist_ok=True)
    upload_paths.extend(
        ["release/candidate_manifest.sha256", "release/upload_allowlist.txt"]
    )
    upload_paths = sorted(set(upload_paths))
    (release_dir / "upload_allowlist.txt").write_text(
        "\n".join(upload_paths) + "\n", encoding="utf-8"
    )

    manifest_rows = []
    for path in files_under(candidate):
        relative = str(path.relative_to(candidate))
        if relative == "release/candidate_manifest.sha256":
            continue
        manifest_rows.append(f"{sha256(path)}  {relative}")
    (release_dir / "candidate_manifest.sha256").write_text(
        "\n".join(manifest_rows) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {
                "judged_files": len(protected),
                "candidate_files": len(files_under(candidate)),
                "old_file_set_subset": not missing_old,
                "historical_pages_hash_preserved": True,
                "text_upload_paths": len(upload_paths),
                "candidate_dir": str(candidate),
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
