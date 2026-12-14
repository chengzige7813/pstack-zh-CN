#!/usr/bin/env python3
"""Report upstream changes since the localized repository's recorded baseline."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BASELINE_FILE = ROOT / ".upstream-baseline"
UPSTREAM_REF = "upstream/main"


def git(*args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(ROOT), *args],
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if result.returncode:
        detail = result.stderr.strip() or result.stdout.strip()
        raise RuntimeError(f"git {' '.join(args)} failed: {detail}")
    return result.stdout.strip()


def main() -> int:
    if not BASELINE_FILE.is_file():
        raise RuntimeError(f"Missing upstream baseline file: {BASELINE_FILE}")

    baseline = BASELINE_FILE.read_text(encoding="utf-8").strip()
    if not baseline:
        raise RuntimeError("The upstream baseline file is empty.")

    git("rev-parse", "--verify", f"{baseline}^{{commit}}")
    current = git("rev-parse", "--verify", f"{UPSTREAM_REF}^{{commit}}")
    changes = git(
        "diff",
        "--name-status",
        "--find-renames",
        baseline,
        UPSTREAM_REF,
    )

    print(f"Recorded baseline: {baseline}")
    print(f"Fetched upstream: {current}")
    if not changes:
        print("No upstream changes since the recorded baseline.")
        return 0

    print("Upstream changes requiring review:")
    for line in changes.splitlines():
        print(f"  {line}")
    print("Review each change and update its Chinese counterpart before advancing the baseline.")
    return 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except RuntimeError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(2)
