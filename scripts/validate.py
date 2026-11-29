#!/usr/bin/env python3
"""Read-only, offline repository validation. Run from any working directory."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
CHECKS = (
    ("Regression tests", ["-m", "unittest", "discover", "-s", "scripts"]),
    ("Generated metadata and catalogue", ["scripts/generate_badges.py", "--check"]),
    ("Internal references and evidence", ["scripts/check_repository.py"]),
)


def main():
    for label, args in CHECKS:
        print(f"== {label} ==", flush=True)
        result = subprocess.run([sys.executable, "-E", *args], cwd=ROOT)
        if result.returncode:
            print(f"FAIL: {label}", file=sys.stderr)
            return result.returncode
    print("PASS: repository consistency gate")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
