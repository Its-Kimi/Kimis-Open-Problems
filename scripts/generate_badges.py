#!/usr/bin/env python3
"""Deterministic K.O.P. status badges and catalogue; Python standard library only."""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from navigation import (LEGEND, AGENT_SUMMARY, MATERIALS_HEADING, load_resources,
                        publication_nav, section_nav, agent_nav, agent_entry)

ROOT = Path(__file__).resolve().parents[1]
# OKLCH (L, C, h) is the authoritative palette. Derive a matching sRGB
# fallback in the generator so modern and legacy SVG viewers agree.
PALETTES = {
    'resolved': ((0.9491, 0.0244, 147.2882), (0.4762, 0.1137, 146.5148), (0.2559, 0.0314, 142.8471), (0.7462, 0.1556, 145.0652)),
    'partial': ((0.964, 0.0219, 58.7872), (0.4948, 0.1416, 40.8917), (0.2568, 0.0341, 46.1121), (0.7403, 0.1573, 45.5755)),
    'open': ((0.9494, 0.0241, 259.824), (0.4834, 0.132, 255.708), (0.2676, 0.0457, 259.1527), (0.7705, 0.1185, 255.9038)),
    'none': ((0.9545, 0.0046, 258.3249), (0.4701, 0.0286, 254.1125), (0.2723, 0.0079, 264.4348), (0.7804, 0.0205, 260.1667)),
}


def srgb_hex(color):
    lightness, chroma, hue = color
    a = chroma * math.cos(math.radians(hue))
    b = chroma * math.sin(math.radians(hue))
    l = (lightness + .3963377774*a + .2158037573*b)**3
    m = (lightness - .1055613458*a - .0638541728*b)**3
    s = (lightness - .0894841775*a - 1.2914855480*b)**3
    channels = (
        4.0767416621*l - 3.3077115913*m + .2309699292*s,
        -1.2684380046*l + 2.6097574011*m - .3413193965*s,
        -.0041960863*l - .7034186147*m + 1.7076147010*s,
    )
    if any(v < -.001 or v > 1.001 for v in channels):
        raise ValueError(f"Badge palette is outside the sRGB gamut: {color}")
    def encode(v):
        v = max(0, min(1, v))
        return round(255*(12.92*v if v <= .0031308 else 1.055*v**(1/2.4)-.055))
    return "#" + "".join(f"{encode(v):02x}" for v in channels)


def color_css(prop, color):
    l, c, h = color
    return f"{prop}:{srgb_hex(color)};{prop}:oklch({l:g} {c:g} {h:g});"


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
    bg, fg, db, df = PALETTES[status]
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="20" '
        f'viewBox="0 0 {width} 20" role="img" aria-label="{escape(title)}">',
        f'<title>{escape(title)}</title>',
        f'<style>.pill{{{color_css("fill", bg)}}}.type,.scope,.count{{{color_css("fill", fg)}}}'
        f'.rule{{{color_css("stroke", fg)}}}.scope{{font-weight:500}}.count{{font-variant-numeric:tabular-nums}}'
        f'@media(prefers-color-scheme:dark){{.pill{{{color_css("fill", db)}}}'
        f'.type,.scope,.count{{{color_css("fill", df)}}}.rule{{{color_css("stroke", df)}}}}}</style>',
        f'<rect class="pill" x="0" y="0" width="{width}" height="20" rx="10" fill="{srgb_hex(bg)}"/>',
    ]
    x = 0
    for label, w, kind in parts:
        if x:
            svg.append(f'<path class="rule" d="M{x} 5V15" stroke="{srgb_hex(fg)}" stroke-opacity=".22" stroke-width="1" fill="none"/>')
        svg.append(f'<text class="{kind}" x="{x+w/2:g}" y="13.6" text-anchor="middle" '
                   f'font-family="system-ui,sans-serif" font-size="11" font-weight="600" fill="{srgb_hex(fg)}">'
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
    if not filename or Path(filename).is_absolute():
        return False
    target = (directory / filename).resolve()
    return target.is_relative_to(directory.resolve()) and target.is_file()


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def exact_keys(obj, keys, context):
    require(isinstance(obj, dict), f"{context}: expected an object")
    require(set(obj) == set(keys),
            f"{context}: missing keys {sorted(set(keys)-set(obj))}; unknown keys {sorted(set(obj)-set(keys))}")


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def load_status(path):
    data = load_json(path)
    exact_keys(data, ("title", "field", "research", "lean_main", "extensions"), path)
    return data


def read_claim(directory: Path, claim: dict, *, lean: bool) -> str:
    exact_keys(claim, ("status", "evidence"), directory)
    status = claim["status"]
    allowed = PALETTES if lean else {"resolved", "partial", "open"}
    require(isinstance(status, str) and status in allowed, f"{directory}: invalid status {status}")
    evidence = claim.get("evidence", [])
    require(isinstance(evidence, list) and (not evidence if status == "none" else bool(evidence)),
            f"{directory}: inconsistent evidence for {status}")
    require(all(isinstance(ref, str) and evidence_ok(directory, ref) for ref in evidence),
            f"{directory}: missing evidence file")
    require(len(evidence) == len(set(evidence)), f"{directory}: duplicate evidence reference")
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
        exact_keys(item, ("id", "title", "research", "lean"), directory)
        key = item["id"]
        require(isinstance(item.get("title"), str) and item["title"].strip(), f"{directory}: missing objective title")
        require(isinstance(key, str) and re.fullmatch(r"[a-z0-9][a-z0-9-]*", key) and key not in ids,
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


def status_text(spec):
    _, status, done, total = spec
    text = "—" if status == "none" else status.capitalize()
    if total is not None:
        text += f" · {done}/{total}"
    return text


def status_summary(specs, *, lean_only=False):
    fields = [("Lean — Main", "lean-main"), ("Lean — Extensions", "lean-extensions")]
    if not lean_only:
        fields = [("Research", "research"), ("Extensions", "extensions")] + fields
    return " · ".join(f"**{name}:** {status_text(specs[key])}" for name, key in fields)


def require_collapsed_section(text, name, *, after):
    """Keep generated alternate views available, but out of the default reading flow."""
    marker = f"<!-- BEGIN GENERATED {name} -->"
    end = f"<!-- END GENERATED {name} -->"
    require(text.count(marker) == text.count(end) == 1, f"Missing/duplicate generated section {name}")
    require(after in text and text.index(after) < text.index(marker),
            f"{name}: machine-readable view must follow primary content")
    sections = list(re.finditer(r"<details>\s*<summary>"+re.escape(AGENT_SUMMARY)+r"</summary>(.*?)</details>", text, flags=re.S))
    matching = [section for section in sections if marker in section.group(1) and end in section.group(1)]
    require(bool(matching), f"{name}: expected a closed details disclosure")
    require(not text[matching[0].end():].strip(), f"{name}: agent disclosure must be the final section")


def update_optional_summary(text, specs, *, lean_only=False):
    name = "STATUS SUMMARY"
    if f"<!-- BEGIN GENERATED {name} -->" in text or f"<!-- END GENERATED {name} -->" in text:
        return replace_section(text, name, status_summary(specs, lean_only=lean_only))
    return text


def text_catalogue_row(slug, data, specs, *, raw=False):
    base = f"problems/{slug}/README.md"
    if raw:
        base = "https://raw.githubusercontent.com/Its-Kimi/Kimis-Open-Problems/main/" + base
    def cell(key):
        return status_text(specs[key])
    return (f'| [{data["title"]}]({base}) | {data["field"]} | {cell("research")} | '
            f'{cell("extensions")} | {cell("lean-main")} | {cell("lean-extensions")} |')


def text_catalogue(rows):
    return ("| Problem | Field | Research status | Extensions | Lean — Main | Lean — Extensions |\n"
            "| --- | --- | --- | --- | --- | --- |\n" + "\n".join(rows))


def build(root: Path) -> dict[Path, bytes]:
    outputs = {}
    # Every current problem directory needs an explicit metadata inventory.
    # Detect brand-new unregistered entries, not only missing old catalogue rows.
    problem_dirs = sorted(p for p in (root / "problems").iterdir() if p.is_dir() and not p.name.startswith("."))
    require(all((p / "status.json").is_file() for p in problem_dirs),
            f"Missing status.json: {[p.name for p in problem_dirs if not (p / 'status.json').is_file()]}")
    rows = []
    text_rows = []
    raw_rows = []
    agent_entries = []
    for metadata in sorted((root / "problems").glob("*/status.json")):
        directory = metadata.parent
        slug = directory.name
        require(bool(re.fullmatch(r"[a-z0-9][a-z0-9-]*", slug)), f"Invalid problem slug {slug}")
        data = load_status(metadata)
        for key in ("title", "field"):
            require(isinstance(data[key], str) and data[key].strip() and not any(c in data[key] for c in "|\n\r[]"), f"{slug}: invalid {key}")
        specs = derive(directory, data)
        resources = load_resources(directory, load_json=load_json, exact_keys=exact_keys)
        agent_entries.append(agent_entry(slug, data["title"], resources, has_lean=(directory/"lean/README.md").is_file()))
        rows.append(catalogue_row(slug, data, specs))
        text_rows.append(text_catalogue_row(slug, data, specs))
        raw_rows.append(text_catalogue_row(slug, data, specs, raw=True))
        readme = directory / "README.md"
        text = readme.read_text(encoding="utf-8")
        require(text.splitlines()[0] == "# " + data["title"], f"{slug}: title must match status.json")
        text = replace_section(text, "PUBLICATION NAV", publication_nav(resources))
        text = replace_section(text, "SECTION NAV", section_nav(text))
        text = replace_section(text, "AGENT NAV", agent_nav(slug, resources))
        for key, spec in specs.items():
            dest = root / "assets" / "badges" / slug / f"{key}.svg"
            # No meaningless 0/0 or unused extension assets for a main-only problem.
            if key in {"extensions", "lean-extensions"} and not data["extensions"]:
                # A formerly scoped entry may retain optional marker blocks.
                # Clear these instead of leaving references to deleted badges.
                if f"<!-- BEGIN GENERATED BADGE {key} -->" in text or f"<!-- END GENERATED BADGE {key} -->" in text:
                    text = replace_section(text, f"BADGE {key}", "—")
                continue
            if spec == ("", "none", None, None):
                body = "—"
            else:
                outputs[dest] = generate_badge(*spec).encode()
                body = f"![{label(spec)}](../../assets/badges/{slug}/{key}.svg)"
            text = replace_section(text, f"BADGE {key}", body)
        require_collapsed_section(text, "STATUS SUMMARY", after=MATERIALS_HEADING)
        require_collapsed_section(text, "AGENT NAV", after=MATERIALS_HEADING)
        outputs[readme] = update_optional_summary(text, specs).encode("utf-8")
        lean_readme = directory / "lean" / "README.md"
        if lean_readme.is_file():
            # Only own the explicit generated section. Do not rewrite other
            # Lean documentation or normalize its existing line endings.
            raw = lean_readme.read_bytes()
            lean_text = raw.decode("utf-8")
            normalized = lean_text.replace("\r\n", "\n")
            require("<!-- BEGIN GENERATED STATUS SUMMARY -->" in normalized, f"{slug}: missing Lean status summary")
            updated = update_optional_summary(normalized, specs, lean_only=True)
            if updated != normalized or "<!-- BEGIN GENERATED STATUS SUMMARY -->" in normalized:
                if "\r\n" in lean_text:
                    updated = updated.replace("\n", "\r\n")
                outputs[lean_readme] = updated.encode("utf-8")
    require(bool(rows), "No problem status metadata found")
    # Refuse to silently omit an existing problem from the catalogue.
    readme = root / "README.md"
    text = readme.read_text(encoding="utf-8")
    existing = set(re.findall(r"^\| \[[^\]]+\]\(problems/([^/]+)/README\.md\)", text, re.M))
    declared = {p.parent.name for p in (root / "problems").glob("*/status.json")}
    require(existing <= declared, f"Missing status.json: {sorted(existing-declared)}")
    header = "| Problem | Field | Research status | Extensions | Lean&nbsp;verification |\n| --- | --- | :---: | :---: | :--- |"
    text = replace_section(text, "CATALOGUE", header + "\n" + "\n".join(rows))
    text = replace_section(text, "COUNT LEGEND", LEGEND)
    require_collapsed_section(text, "TEXT CATALOGUE", after="<!-- END GENERATED CATALOGUE -->")
    outputs[readme] = replace_section(text, "TEXT CATALOGUE", text_catalogue(text_rows)).encode()
    index = root / "llms.txt"
    index_text = replace_section(index.read_text(encoding="utf-8"), "TEXT CATALOGUE", text_catalogue(raw_rows))
    outputs[index] = replace_section(index_text, "PROBLEM RESOURCES", "\n\n".join(agent_entries)).encode()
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
