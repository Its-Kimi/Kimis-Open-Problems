#!/usr/bin/env python3
"""Fail if an expected Lean declaration is absent or uses a nonstandard axiom."""
import argparse
from pathlib import Path
import re

ALLOWED = frozenset({"propext", "Classical.choice", "Quot.sound"})


def check_report(text, declarations):
    errors = []
    for name in declarations:
        prefix = re.escape("'" + name + "'")
        reports = re.findall(prefix + r" depends on axioms: \[([^\]]*)\]", text)
        empty = re.findall(prefix + r" does not depend on any axioms", text)
        if len(reports) + len(empty) != 1:
            errors.append(f"{name}: expected exactly one axiom report")
            continue
        used = {a.strip() for a in reports[0].split(",") if a.strip()} if reports else set()
        if used - ALLOWED:
            errors.append(f"{name}: unexpected axioms: {', '.join(sorted(used-ALLOWED))}")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path)
    parser.add_argument("declarations", nargs="+")
    args = parser.parse_args()
    errors = check_report(args.log.read_text(encoding="utf-8"), args.declarations)
    if errors:
        print("\n".join(errors))
    else:
        print(f"PASS: {len(args.declarations)} expected declarations use only standard Lean axioms.")
    raise SystemExit(bool(errors))
