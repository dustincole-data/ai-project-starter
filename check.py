#!/usr/bin/env python3
"""check.py — the project's acceptance gate: one command, one PASS/FAIL.

"Did I break anything?" Run this after a change: green = safe to commit, red =
something is broken. It runs each configured check and passes only if they all
pass. It verifies; it does not modify your project.

Configure it by editing CHECKS below — each entry is a (name, shell command)
pair. A check passes when its command exits 0 (the normal convention for tests,
linters, and builds). No third-party dependencies; standard library only.

Usage:
  python check.py            # human-readable PASS/FAIL
  python check.py --json     # machine-readable (for CI, hooks, or agents)

Exit code: 0 if every check passes, 1 otherwise.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys

# ---------------------------------------------------------------------------
# Configure your project's checks here. Uncomment / edit for your stack.
# A check passes when its command exits 0.
CHECKS: list[tuple[str, str]] = [
    # ("tests", "pytest -q"),
    # ("lint",  "ruff check ."),
    # ("types", "mypy ."),
    # ("build", "npm run build"),
    # ("tests", "npm test"),
]
# ---------------------------------------------------------------------------


def run_check(name: str, command: str) -> dict:
    """Run one check; it passes iff the command exits 0."""
    try:
        proc = subprocess.run(command, shell=True, capture_output=True, text=True)
    except Exception as e:  # a check that can't even start fails the gate
        return {"name": name, "ok": False, "detail": f"could not run: {e}"}
    ok = proc.returncode == 0
    detail = f"exit {proc.returncode}"
    if not ok:  # surface the tail of output so a failure explains itself
        tail = (proc.stderr or proc.stdout or "").strip().splitlines()[-3:]
        if tail:
            detail += " - " + " / ".join(line.strip() for line in tail)
    return {"name": name, "ok": ok, "detail": detail}


def run(checks: list[tuple[str, str]]) -> dict:
    if not checks:
        return {"checks": [], "ok": True, "configured": False}
    results = [run_check(name, cmd) for name, cmd in checks]
    return {"checks": results, "ok": all(r["ok"] for r in results), "configured": True}


def main() -> None:
    ap = argparse.ArgumentParser(description="Project acceptance gate (one PASS/FAIL).")
    ap.add_argument("--json", action="store_true", help="emit JSON only")
    args = ap.parse_args()

    report = run(CHECKS)

    if args.json:
        print(json.dumps(report, indent=2))
    elif not report["configured"]:
        print("No checks configured yet - add your project's checks in CHECKS "
              "(top of check.py). The gate passes vacuously until then.")
    else:
        print("Acceptance gate")
        for r in report["checks"]:
            print(f"  [{'PASS' if r['ok'] else 'FAIL'}] {r['name']:<12} {r['detail']}")
        print("RESULT:", "PASS" if report["ok"] else "FAIL")

    sys.exit(0 if report["ok"] else 1)


if __name__ == "__main__":
    main()
