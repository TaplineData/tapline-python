"""Call every endpoint once against the live API and report how its response drifts.

Runs ``tests/test_live_drift.py``: one call per endpoint, with its default
captured request, then the offline drift checks on each real response. Prints
the findings as Markdown, grouped into client errors, schema drift and calls
that failed::

    TAPLINE_API_KEY=… uv run python scripts/check_live_drift.py
    TAPLINE_API_KEY=… uv run python scripts/check_live_drift.py -k birdeye
    TAPLINE_API_KEY=… uv run python scripts/check_live_drift.py --update-issue

A full run spends the credits of every endpoint's default request. ``-k``
narrows it to the endpoints pytest's ``-k`` expression selects.

``--update-issue`` also opens the GitHub issue labelled ``response-drift``, or
replaces its body and comments on it, when there is drift, and closes it when
a run that checked every endpoint finds none. It needs ``gh`` signed in to
this repository.

Exits 1 on schema drift or a client error, 0 when there is none (failed calls
are listed but do not count), and 2 when no endpoint was checked.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import TypedDict

PYTHON_ROOT = Path(__file__).resolve().parents[1]
ISSUE_LABEL = "response-drift"
ISSUE_TITLE = "Live API responses drift from the client types"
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


def run_live_checks(report: Path, selection: str | None) -> None:
    """Run the live drift tests, which append their findings to ``report``."""
    command = [
        sys.executable,
        "-m",
        "pytest",
        "-m",
        "live",
        "tests/test_live_drift.py",
        "-n",
        "4",
        "--dist",
        "loadgroup",
        "-p",
        "no:cacheprovider",
        "-q",
        "-rs",
    ]
    if selection:
        command += ["-k", selection]
    environment = {**os.environ, "TAPLINE_DRIFT_REPORT": str(report)}
    subprocess.run(command, cwd=PYTHON_ROOT, env=environment, check=False)


def read_findings(report: Path) -> list[Finding]:
    if not report.exists():
        return []
    return [json.loads(line) for line in report.read_text().splitlines() if line.strip()]


def render_report(findings: list[Finding], checked_on: str) -> str:
    by_kind: dict[str, list[Finding]] = defaultdict(list)
    for finding in findings:
        by_kind[finding["kind"]].append(finding)
    checked = len(by_kind["checked"])
    out = [f"Live drift check of {checked} endpoints on {checked_on}.", ""]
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


def run_gh(*arguments: str) -> str:
    finished = subprocess.run(["gh", *arguments], check=True, capture_output=True, text=True)
    return finished.stdout.strip()


def update_drift_issue(body: str, has_drift: bool, is_full_run: bool, checked_on: str) -> None:
    """Open or update the drift issue on drift; close it after a clean full run."""
    run_gh(
        "label",
        "create",
        ISSUE_LABEL,
        "--color",
        "D93F0B",
        "--force",
        "--description",
        "A live API response departs from the client's declared types",
    )
    issue = run_gh(
        "issue",
        "list",
        "--label",
        ISSUE_LABEL,
        "--state",
        "open",
        "--json",
        "number",
        "--jq",
        ".[0].number // empty",
    )
    if has_drift and issue:
        run_gh("issue", "edit", issue, "--body", body)
        run_gh("issue", "comment", issue, "--body", f"Still drifting on {checked_on}.")
        print(f"updated issue #{issue}", file=sys.stderr)
    elif has_drift:
        url = run_gh(
            "issue", "create", "--title", ISSUE_TITLE, "--label", ISSUE_LABEL, "--body", body
        )
        print(f"opened {url}", file=sys.stderr)
    elif issue and is_full_run:
        run_gh("issue", "close", issue, "--comment", f"No drift on {checked_on}.")
        print(f"closed issue #{issue}", file=sys.stderr)


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("-k", dest="selection", help="pytest -k expression naming the endpoints")
    parser.add_argument(
        "--update-issue", action="store_true", help="open, update or close the GitHub drift issue"
    )
    arguments = parser.parse_args()
    if not os.environ.get("TAPLINE_API_KEY"):
        parser.error("TAPLINE_API_KEY is not set")

    checked_on = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    with tempfile.TemporaryDirectory() as directory:
        report = Path(directory) / "drift.jsonl"
        run_live_checks(report, arguments.selection)
        findings = read_findings(report)
    body = render_report(findings, checked_on)
    print(body)
    if not any(finding["kind"] == "checked" for finding in findings):
        return 2
    has_drift = any(finding["kind"] in ACTIONABLE for finding in findings)
    if arguments.update_issue:
        update_drift_issue(body, has_drift, arguments.selection is None, checked_on)
    return 1 if has_drift else 0


if __name__ == "__main__":
    sys.exit(main())
