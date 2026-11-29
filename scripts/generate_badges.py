#!/usr/bin/env python3
"""Deterministic K.O.P. status badges and catalogue; Python standard library only."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
# Preserve the original custom badge palettes and typography.
PALETTES = {
    "resolved": ("#dafbe1", "#82d89a", "#116329", "#153a28", "#326844", "#7ee787"),
    "partial": ("#fff8c5", "#e3b341", "#633c01", "#3b2e13", "#79602a", "#f2cc60"),
    "open": ("#ddf4ff", "#80baff", "#0550ae", "#152f4d", "#2b5c8b", "#79c0ff"),
    "none": ("#f6f8fa", "#d0d7de", "#57606a", "#21262d", "#484f58", "#8b949e"),
}
STATUS_WIDTH = {"resolved": 70, "partial": 58, "open": 55, "none": 32}
SCOPE_WIDTH = {"Main": 45, "Extensions": 78}
SCOPES = {"": 0, **SCOPE_WIDTH}
BADGE_KEYS = ("research", "extensions", "lean-main", "lean-extensions")
ANCHORS = {"research": "main-result", "extensions": "extensions",
           "lean-main": "main-result-verification", "lean-extensions": "extension-verification"}


def generate_badge(scope: str, status: str, completed: int | None = None,
                   total: int | None = None) -> str:
    """One static, self-contained SVG; optional count, no remote font or JS."""
    if scope not in SCOPES or status not in PALETTES:
        raise ValueError(f"Unknown scope/status: {scope!r}/{status!r}")
    if (completed is None) != (total is None):
        raise ValueError("Both count values must be supplied together")
    if total is not None:
        if type(completed) is not int or type(total) is not int or not 0 <= completed <= total or total == 0:
            raise ValueError("Counts must be integers with 0 <= completed <= total and total > 0")
        if (status == "resolved") != (completed == total) or (status in {"open", "none"} and completed != 0):
            raise ValueError("Status contradicts count")
    status_label = "—" if status == "none" else status.capitalize()
    parts = []
    if scope:
        parts.append((scope, SCOPES[scope], "scope"))
    parts.append((status_label, STATUS_WIDTH[status], "type"))
    if total is not None:
        label = f"{completed}/{total}"
        # Conservative 8px per character at 11px, with 8px padding each side.
        parts.append((label, 16 + 8 * len(label), "count"))
    width = sum(w for _, w, _ in parts)
    title = " · ".join(t for t, _, _ in parts)
    bg, border, fg, db, ds, df = PALETTES[status]
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="20" '
        f'viewBox="0 0 {width} 20" role="img" aria-label="{escape(title)}">',
        f'<title>{escape(title)}</title>',
        f'<style>.pill{{fill:{bg};stroke:{border}}}.type,.scope,.count{{fill:{fg}}}'
        f'.rule{{stroke:{border}}}.scope{{font-weight:500}}.count{{font-variant-numeric:tabular-nums}}'
        f'@media(prefers-color-scheme:dark){{.pill{{fill:{db};stroke:{ds}}}'
        f'.type,.scope,.count{{fill:{df}}}.rule{{stroke:{ds}}}}}</style>',
        f'<rect class="pill" x=".5" y=".5" width="{width-1}" height="19" rx="9.5"/>',
    ]
    x = 0
    for label, w, kind in parts:
        if x:
            svg.append(f'<path class="rule" d="M{x} 4V16" stroke-width="1" fill="none"/>')
        svg.append(f'<text class="{kind}" x="{x+w/2:g}" y="13.6" text-anchor="middle" '
                   f'font-family="system-ui,sans-serif" font-size="11" font-weight="600">'
                   f'{escape(label)}</text>')
        x += w
    return "".join(svg) + "</svg>\n"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def evidence_ok(directory: Path, ref: str) -> bool:
    if ref.startswith("https://"):
        return True  # remote availability is a separate evidence check
    filename = ref.split("#", 1)[0]
    return bool(filename) and (directory / filename).is_file()


def read_claim(directory: Path, claim: dict, *, lean: bool) -> str:
    status = claim["status"]
    allowed = PALETTES if lean else {"resolved", "partial", "open"}
    require(status in allowed, f"{directory}: invalid status {status}")
    evidence = claim.get("evidence", [])
    require(isinstance(evidence, list) and (status == "none" or bool(evidence)),
            f"{directory}: missing evidence for {status}")
    require(all(isinstance(ref, str) and evidence_ok(directory, ref) for ref in evidence),
            f"{directory}: missing evidence file")
    return status


def derive(directory: Path, data: dict):
    """Derive both denominators from distinct objectives, not manual totals."""
    research = read_claim(directory, data["research"], lean=False)
    main = read_claim(directory, data["lean_main"], lean=True)
    require(main != "resolved" or research == "resolved", f"{directory}: main status mismatch")
    objectives = data["extensions"]
    require(isinstance(objectives, list), f"{directory}: extensions must be a list")
    ids = set()
    established = []
    formal = []
    research_states = []
    for item in objectives:
        key = item["id"]
        require(isinstance(item.get("title"), str) and item["title"].strip(), f"{directory}: missing objective title")
        require(re.fullmatch(r"[a-z0-9][a-z0-9-]*", key) and key not in ids,
                f"{directory}: duplicate or invalid objective id {key}")
        ids.add(key)
        rs = read_claim(directory, item["research"], lean=False)
        ls = read_claim(directory, item["lean"], lean=True)
        require(rs == "resolved" or ls != "resolved", f"{directory}: unresolved objective marked Lean resolved: {key}")
        research_states.append(rs)
        if rs == "resolved":
            established.append(item)
            formal.append(ls)
    n, k, v = len(objectives), len(established), formal.count("resolved")
    ext = "none" if n == 0 else "resolved" if k == n else "partial" if k or "partial" in research_states else "open"
    lext = "none" if not k or all(s == "none" for s in formal) else "resolved" if v == k else "partial" if v or "partial" in formal else "open"
    return {
        "research": ("", research, None, None),
        "extensions": ("", ext, k, n) if n else ("", "none", None, None),
        "lean-main": ("Main" if n else "", main, None, None),
        "lean-extensions": ("Extensions", lext, v, k) if k else ("Extensions", "none", None, None),
    }


def label(spec):
    scope, status, done, total = spec
    pieces = [scope] if scope else []
    pieces.append("—" if status == "none" else status.capitalize())
    if total is not None:
        pieces.append(f"{done}/{total}")
    return " · ".join(pieces)


def badge_markdown(path: str, spec, target: str) -> str:
    return f"[![{label(spec)}]({path})]({target})"


def replace_section(text: str, name: str, body: str) -> str:
    start, end = f"<!-- BEGIN GENERATED {name} -->", f"<!-- END GENERATED {name} -->"
    require(text.count(start) == text.count(end) == 1, f"Missing/duplicate generated section {name}")
    before, remainder = text.split(start, 1)
    _, after = remainder.split(end, 1)
    return before + start + "\n\n" + body.rstrip() + "\n\n" + end + after


def catalogue_row(slug, data, specs):
    base = f"problems/{slug}/README.md"
    assets = f"assets/badges/{slug}"
    def cell(key):
        target = f"{base}#{ANCHORS[key]}"
        spec = specs[key]
        if spec == ("", "none", None, None):
            return "—" if key == "extensions" and not data["extensions"] else f"[—]({target})"
        return badge_markdown(f"{assets}/{key}.svg", spec, target)
    lean = cell("lean-main")
    if data["extensions"]:
        lean += "<br>" + cell("lean-extensions")
    return f'| [{data["title"]}]({base}) | {data["field"]} | {cell("research")} | {cell("extensions")} | {lean} |'


def build(root: Path) -> dict[Path, bytes]:
    outputs = {}
    rows = []
    for metadata in sorted((root / "problems").glob("*/status.json")):
        directory = metadata.parent
        slug = directory.name
        require(bool(re.fullmatch(r"[a-z0-9][a-z0-9-]*", slug)), f"Invalid problem slug {slug}")
        data = json.loads(metadata.read_text(encoding="utf-8"))
        for key in ("title", "field"):
            require(isinstance(data[key], str) and data[key].strip() and not any(c in data[key] for c in "|\n\r[]"), f"{slug}: invalid {key}")
        specs = derive(directory, data)
        rows.append(catalogue_row(slug, data, specs))
        readme = directory / "README.md"
        text = readme.read_text(encoding="utf-8")
        for key, spec in specs.items():
            dest = root / "assets" / "badges" / slug / f"{key}.svg"
            # No meaningless 0/0 or unused extension assets for a main-only problem.
            if key in {"extensions", "lean-extensions"} and not data["extensions"]:
                continue
            if spec == ("", "none", None, None):
                body = "—"
            else:
                outputs[dest] = generate_badge(*spec).encode()
                body = f"![{label(spec)}](../../assets/badges/{slug}/{key}.svg)"
            text = replace_section(text, f"BADGE {key}", body)
        outputs[readme] = text.encode("utf-8")
    require(bool(rows), "No problem status metadata found")
    # Refuse to silently omit an existing problem from the catalogue.
    readme = root / "README.md"
    text = readme.read_text(encoding="utf-8")
    existing = set(re.findall(r"^\| \[[^\]]+\]\(problems/([^/]+)/README\.md\)", text, re.M))
    declared = {p.parent.name for p in (root / "problems").glob("*/status.json")}
    require(existing <= declared, f"Missing status.json: {sorted(existing-declared)}")
    header = "| Problem | Field | Research status | Extensions | Lean&nbsp;verification |\n| --- | --- | :---: | :---: | :--- |"
    outputs[readme] = replace_section(text, "CATALOGUE", header + "\n" + "\n".join(rows)).encode()
    return outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if any generated output differs; write nothing")
    args = parser.parse_args()
    try:
        outputs = build(ROOT)
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f"Badge generation failed: {exc}", file=sys.stderr)
        return 1
    different = []
    for path, data in outputs.items():
        if not path.is_file() or path.read_bytes() != data:
            different.append(path)
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
    stale = sorted(p for p in (ROOT / "assets" / "badges").glob("*/*.svg")
                   if p.name in {f"{key}.svg" for key in BADGE_KEYS} and p not in outputs)
    if stale and not args.check:
        for path in stale:
            path.unlink()
    different.extend(stale)
    if args.check and different:
        print("Stale generated files:\n" + "\n".join(str(p.relative_to(ROOT)) for p in different), file=sys.stderr)
        return 1
    print(f"{'Checked' if args.check else 'Generated'} {len(outputs)} outputs; {len(different)} changed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
