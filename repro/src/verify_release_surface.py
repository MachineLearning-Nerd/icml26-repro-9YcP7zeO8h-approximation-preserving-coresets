"""Repository-level evaluator visibility regression."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def main() -> int:
    failures: list[str] = []
    logbook = json.loads((ROOT / "space_patch" / "logbook.json").read_text())
    current = logbook["root"]["children"][0]
    if current["slug"] != "current-verification":
        failures.append("current page is not first")
    if len(current["children"]) != 6:
        failures.append("not all six claim pages are in navigation")
    hub = (ROOT / "space_patch" / current["file"]).read_text()
    if "## Visibility matrix" not in hub:
        failures.append("visibility matrix missing")
    statuses: dict[int, str] = {}
    for claim in range(1, 7):
        page = (
            ROOT
            / "space_patch"
            / "pages"
            / "current-verification"
            / f"claim-{claim}"
            / "page.md"
        )
        if not page.is_file():
            failures.append(f"claim {claim} page missing")
            continue
        text = page.read_text()
        match = re.search(r"Status: \*\*(VERIFIED|FALSIFIED|BLOCKED)\*\*", text)
        if not match:
            failures.append(f"claim {claim} status missing")
        else:
            statuses[claim] = match.group(1)
        required = (
            "## Exact contract and assumptions",
            "raw JSON",
            "independent checker",
            "control output",
            "estimated one",
            "/repro/claims/",
            "/evidence/",
        )
        for token in required:
            if token.lower() not in text.lower():
                failures.append(f"claim {claim} missing {token}")
    expected = {
        1: "VERIFIED",
        2: "VERIFIED",
        3: "VERIFIED",
        4: "FALSIFIED",
        5: "VERIFIED",
        6: "VERIFIED",
    }
    if statuses != expected:
        failures.append(f"status map differs: {statuses}")

    report = ROOT / "reports" / "apc-proof-campaign" / "report.md"
    report_text = report.read_text()
    images = re.findall(r"!\[[^]]*\]\((images/[^)]+)\)", report_text)
    if len(images) != 5:
        failures.append(f"expected five evidence figures, found {len(images)}")
    for relative in images:
        if not (report.parent / relative).is_file():
            failures.append(f"missing report image {relative}")
    if not (ROOT / "notebooks" / "approximation_preserving_coresets.py").is_file():
        failures.append("marimo notebook missing")

    print(
        json.dumps(
            {
                "checker": "evaluator-visible repository surface",
                "claims": statuses,
                "figures": images,
                "canonical_current_first": current["slug"] == "current-verification",
                "passed": not failures,
                "failures": failures,
            },
            sort_keys=True,
        )
    )
    print(f"RELEASE_SURFACE={'PASS' if not failures else 'FAIL'}")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
