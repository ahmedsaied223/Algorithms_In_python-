#!/usr/bin/env python3
"""Run every Python file in this folder (except this one).

Usage:
    python main.py                  # run all, keep going on failures
    python main.py --stop-on-error  # stop at the first failure
    python main.py --timeout 60     # kill any script running over 60 seconds
"""

import argparse
import subprocess
import sys
import time
from pathlib import Path
from typing import Optional


def find_scripts(folder: Path) -> list[Path]:
    """Return all .py files in the folder, sorted by name, excluding this file."""
    this_file = Path(__file__).resolve()
    return sorted(
        p for p in folder.glob("*.py")
        if p.resolve() != this_file and not p.name.startswith("_")
    )


def run_script(script: Path, timeout: Optional[int]) -> tuple[bool, float]:
    """Run one script in its own process. Returns (success, seconds)."""
    start = time.perf_counter()
    try:
        result = subprocess.run(
            [sys.executable, str(script)],
            cwd=script.parent,
            timeout=timeout,
        )
        ok = result.returncode == 0
    except subprocess.TimeoutExpired:
        print(f"!! {script.name} timed out after {timeout}s")
        ok = False
    return ok, time.perf_counter() - start


def main() -> int:
    parser = argparse.ArgumentParser(description="Run all Python files in this folder.")
    parser.add_argument("--stop-on-error", action="store_true",
                        help="stop after the first script that fails")
    parser.add_argument("--timeout", type=int, default=None,
                        help="per-script timeout in seconds")
    args = parser.parse_args()

    folder = Path(__file__).resolve().parent
    scripts = find_scripts(folder)

    if not scripts:
        print("No Python files found to run.")
        return 0

    results: list[tuple[str, bool, float]] = []

    for script in scripts:
        print(f"\n{'=' * 60}\n>>> Running {script.name}\n{'=' * 60}")
        ok, elapsed = run_script(script, args.timeout)
        results.append((script.name, ok, elapsed))
        if not ok and args.stop_on_error:
            print(f"\nStopping: {script.name} failed.")
            break

    print(f"\n{'=' * 60}\nSUMMARY\n{'=' * 60}")
    for name, ok, elapsed in results:
        print(f"{'PASS' if ok else 'FAIL'}  {name:<35} {elapsed:6.2f}s")

    failed = sum(1 for _, ok, _ in results if not ok)
    print(f"\n{len(results) - failed} passed, {failed} failed.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())