#!/usr/bin/env python3
"""Offline check of current Markdown links and status-evidence references.

Checks the repository's ordinary inline Markdown link syntax and GitHub heading
anchors. Historical release/commit URLs and external sites are not fetched.
"""
from collections import Counter
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
CURRENT_PREFIXES = (
    "https://raw.githubusercontent.com/Its-Kimi/Kimis-Open-Problems/main/",
    "https://github.com/Its-Kimi/Kimis-Open-Problems/blob/main/",
    "https://github.com/Its-Kimi/Kimis-Open-Problems/tree/main/",
    "https://github.com/Its-Kimi/Kimis-Open-Problems/raw/main/",
)
FENCES = re.compile(r"(?ms)^ {0,3}(`{3,}|~{3,})[^\n]*\n.*?^ {0,3}\1[ \t]*$")
LINKS = re.compile(r"\]\(([^)\s]+)\)")


def prose(text):
    return FENCES.sub("", text)


def heading_anchors(text):
    result = set()
    seen = Counter()
    for title in re.findall(r"^#{1,6}\s+(.+)$", prose(text), re.M):
        title = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", title)
        slug = "".join(c for c in title.lower().strip()
                       if c.isalnum() or c in "-_ ").replace(" ", "-")
        n = seen[slug]
        seen[slug] += 1
        result.add(slug + (f"-{n}" if n else ""))
    result.update(re.findall(r'<a (?:name|id)="([^"]+)"', text))
    return result


def check_repository(root, inventory=None):
    """Return checked count and errors; inventory supports partial audit snapshots."""
    root = root.resolve()
    errors = []
    checked = 0
    anchors = {}

    def check(source, ref):
        nonlocal checked
        ref = unquote(ref)
        prefix = next((p for p in CURRENT_PREFIXES if ref.lower().startswith(p.lower())), None)
        if prefix:
            rel, _, anchor = ref[len(prefix):].partition("#")
            target = root / rel
        elif urlsplit(ref).scheme or ref.startswith("//"):
            return
        else:
            rel, _, anchor = ref.partition("#")
            target = source.parent / rel if rel else source
        checked += 1
        target = target.resolve()
        if not target.is_relative_to(root):
            errors.append(f"{source.relative_to(root)}: outside repository: {ref}")
            return
        key = target.relative_to(root).as_posix()
        exists = target.exists() if inventory is None else (
            key in inventory or any(p.startswith(key + "/") for p in inventory))
        if not exists:
            errors.append(f"{source.relative_to(root)}: missing target: {ref}")
        elif anchor and target.suffix.lower() == ".md":
            if not target.is_file():
                errors.append(f"{source.relative_to(root)}: anchor target unavailable: {ref}")
                return
            if target not in anchors:
                anchors[target] = heading_anchors(target.read_text(encoding="utf-8"))
            if anchor not in anchors[target]:
                errors.append(f"{source.relative_to(root)}: missing anchor: {ref}")

    docs = sorted(set(root.glob("*.md")) | set(root.glob("*.txt")) |
                  set((root/"problems").rglob("*.md")) |
                  set((root/".github").rglob("*.md")))
    for path in docs:
        if any(part in {".lake", ".git", ".venv", "archives"} for part in path.relative_to(root).parts):
            continue
        for ref in LINKS.findall(prose(path.read_text(encoding="utf-8"))):
            check(path, ref)
    for path in sorted((root/"problems").glob("*/status.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        claims = [data["research"], data["lean_main"]]
        claims.extend(obj[k] for obj in data["extensions"] for k in ("research", "lean"))
        for claim in claims:
            for ref in claim.get("evidence", []):
                check(path, ref)
    return checked, errors


if __name__ == "__main__":
    count, errors = check_repository(ROOT)
    if errors:
        print("\n".join(errors))
    print(f"Checked {count} internal links and evidence references; {len(errors)} errors")
    raise SystemExit(bool(errors))
