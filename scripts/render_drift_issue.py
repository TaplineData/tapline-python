"""Turn the live drift findings into the body of the nightly drift issue.

``tests/test_live_drift.py`` appends one JSON object per finding to the file
named by ``TAPLINE_DRIFT_REPORT``. This prints them as Markdown, grouped by
kind and then by service and capture::

    uv run python scripts/render_drift_issue.py "$TAPLINE_DRIFT_REPORT" "$RUN_URL"

Exits 1 when there is schema drift or a client error, so the workflow knows to
open or update the issue; failed calls alone are listed but exit 0. Exits 2
when no endpoint was checked at all, so a broken run cannot close the issue.
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import TypedDict

ACTIONABLE = ("client error", "schema drift")
SECTIONS = {
    "client error": "Client errors: the client raised or warned on a live response",
    "schema drift": "Schema drift: the live response departs from its declared type",
    "call failed": "Calls that failed: not checked",
}
MAX_LINES_PER_CAPTURE = 25


class Finding(TypedDict):
    service: str
    capture: str
    kind: str
    lines: list[str]


def read_findings(report: Path) -> list[Finding]:
    if not report.exists():
        return []
    return [json.loads(line) for line in report.read_text().splitlines() if line.strip()]


def render_issue_body(findings: list[Finding], run_url: str) -> str:
    by_kind: dict[str, list[Finding]] = defaultdict(list)
    for finding in findings:
        by_kind[finding["kind"]].append(finding)
    checked = len(by_kind["checked"])
    out = [f"Nightly live drift check of {checked} endpoints: [workflow run]({run_url}).", ""]
    if not any(by_kind[kind] for kind in ACTIONABLE):
        out.append("No drift found in the endpoints that answered.")
    for kind, heading in SECTIONS.items():
        entries = sorted(by_kind[kind], key=lambda entry: (entry["service"], entry["capture"]))
        if not entries:
            continue
        out += [f"## {heading} ({len(entries)})", ""]
        for entry in entries:
            lines = entry["lines"]
            out.append(f"### `{entry['service']}/{entry['capture']}`")
            out.append("```")
            out += lines[:MAX_LINES_PER_CAPTURE]
            if len(lines) > MAX_LINES_PER_CAPTURE:
                out.append(f"… {len(lines) - MAX_LINES_PER_CAPTURE} more")
            out += ["```", ""]
    return "\n".join(out)


def main() -> int:
    report, run_url = Path(sys.argv[1]), sys.argv[2]
    findings = read_findings(report)
    print(render_issue_body(findings, run_url))
    if not any(finding["kind"] == "checked" for finding in findings):
        return 2
    return 1 if any(finding["kind"] in ACTIONABLE for finding in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
