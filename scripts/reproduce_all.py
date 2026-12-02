#!/usr/bin/env python3
"""
Master reproducibility runner.
Executes all deterministic experimental scripts in order to regenerate artifacts/tables and artifacts/figures.
"""
import subprocess
import sys
from pathlib import Path

SCRIPTS_IN_ORDER = [
    # Add experimental scripts here as they are created in Phase 3, e.g.:
    # ["python3", "scripts/exp_01_main.py", "--seed", "42"],
]


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    if not SCRIPTS_IN_ORDER:
        print("No experimental scripts registered in SCRIPTS_IN_ORDER yet.")
        return 0

    for cmd in SCRIPTS_IN_ORDER:
        print(f"[REPRODUCE] Running: {' '.join(cmd)}")
        result = subprocess.run(cmd, cwd=repo_root)
        if result.returncode != 0:
            print(f"[ERROR] Command failed with exit code {result.returncode}: {' '.join(cmd)}")
            return result.returncode

    print("[REPRODUCE] All experimental artifacts regenerated successfully.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
