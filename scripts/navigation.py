# SPDX-License-Identifier: Apache-2.0
"""Shared, deterministic human and machine navigation for registered problems."""
from pathlib import Path
from urllib.parse import quote

REPO = "https://github.com/Its-Kimi/Kimis-Open-Problems"
RAW = "https://raw.githubusercontent.com/Its-Kimi/Kimis-Open-Problems/main/"
BLOB = REPO + "/blob/main/"
LEGEND = "**Extensions:** completed / investigated. **Lean — Extensions:** formally verified / completed. The original problem and its Lean verification are assessed independently."
AGENT_SUMMARY = "For agents and automated readers"
MATERIALS_HEADING = "## Research materials and references"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_path(directory, value, *, suffix=None):
    require(isinstance(value, str) and value and not any(c in value for c in "\\#?\r\n"),
            f"{directory}: invalid resource path {value!r}")
    path = Path(value)
    require(not path.is_absolute() and ".." not in path.parts and path.as_posix() == value,
            f"{directory}: resource must be a canonical problem-relative path: {value}")
    require((directory / path).resolve().is_relative_to(directory.resolve()) and (directory / path).is_file(),
            f"{directory}: missing resource: {value}")
    if suffix:
        require(path.suffix.lower() == suffix, f"{directory}: expected {suffix} resource: {value}")
    return value


def load_resources(directory, *, load_json, exact_keys):
    path = directory / "resources.json"
    data = load_json(path)
    exact_keys(data, ("paper", "audit", "resources"), path)
    paper = data["paper"]
    reserved = {"README.md", "status.json", "resources.json", "lean/README.md"}
    def reserve(value, suffix):
        target = validate_path(directory, value, suffix=suffix)
        require(target not in reserved, f"{path}: duplicate resource {target}")
        reserved.add(target)
    if paper is not None:
        require(isinstance(paper, dict), f"{path}: paper must be an object")
        fields = ("markdown", "pdf", "includes_extensions") if "includes_extensions" in paper else ("markdown", "pdf")
        exact_keys(paper, fields, path)
        require(type(paper.get("includes_extensions", False)) is bool,
                f"{path}: includes_extensions must be a boolean")
        reserve(paper["markdown"], ".md")
        if paper["pdf"] is not None:
            reserve(paper["pdf"], ".pdf")
    if data["audit"] is not None:
        reserve(data["audit"], ".md")
    require(isinstance(data["resources"], list), f"{path}: resources must be a list")
    labels = set()
    for entry in data["resources"]:
        exact_keys(entry, ("label", "path", "description"), path)
        for key in ("label", "description"):
            v = entry[key]
            require(isinstance(v, str) and v.strip() and not any(c in v for c in "\r\n[]<>|"),
                    f"{path}: invalid resource {key}")
        target = validate_path(directory, entry["path"])
        require(target not in reserved and entry["label"] not in labels, f"{path}: duplicate resource {target}")
        reserved.add(target)
        labels.add(entry["label"])
    return data


def link(label, target):
    return f"[{label}]({target})"


def relative(path):
    return quote(path, safe="/-._~")


def absolute(slug, path, *, pdf=False):
    return (BLOB if pdf else RAW) + relative(f"problems/{slug}/{path}")


def paper_label(paper, format_name):
    title = "Paper + extensions" if paper.get("includes_extensions", False) else "Paper"
    return f"{title} ({format_name})"


def publication_nav(data):
    links = [link("Catalogue", "../../README.md#catalogue")]
    paper = data["paper"]
    if paper:
        if paper["pdf"]:
            links.append("**" + link(paper_label(paper, "PDF"), relative(paper["pdf"])) + "**")
        links.append(link(paper_label(paper, "Markdown"), relative(paper["markdown"])))
    if data["audit"]:
        links.append(link("Verification audit", relative(data["audit"])))
    return " · ".join(links)


def section_nav(text):
    headings = set(text.splitlines())
    sections = (
        ("## Main result", "Main result", "#main-result"),
        ("## Extensions", "Extensions", "#extensions"),
        ("## Verification and reproduction", "Verification", "#verification-and-reproduction"),
        (MATERIALS_HEADING, "Research materials", "#research-materials-and-references"),
    )
    return " · ".join(link(label, anchor) for heading, label, anchor in sections if heading in headings)


def agent_nav(slug, data):
    links = []
    if data["paper"]:
        paper = data["paper"]
        label = "Raw canonical paper + extensions" if paper.get("includes_extensions", False) else "Raw canonical paper"
        links.append(link(label, absolute(slug, paper["markdown"])))
    links.extend([link("Structured status inventory", "status.json"),
                  link("Resource index", "resources.json"), link("Agent index", "../../llms.txt")])
    if data["audit"]:
        links.append(link("Audit", relative(data["audit"])))
    return " · ".join(links)


def agent_entry(slug, title, data, *, has_lean):
    rows = [f"### {title}", ""]
    def add(label, path, description, pdf=False):
        rows.append(f"- {link(label, absolute(slug, path, pdf=pdf))}: {description}")
    if data["paper"]:
        paper = data["paper"]
        add(paper_label(paper, "Markdown"), paper["markdown"], "Canonical publication text; read first.")
        if paper["pdf"]:
            add(paper_label(paper, "PDF"), paper["pdf"], "Typeset publication.", pdf=True)
    add("Problem page", "README.md", "Original question, results, extensions and verification scope.")
    add("Structured status inventory", "status.json", "Per-objective statuses and evidence; source of completion counts.")
    add("Resource index", "resources.json", "Canonical inventory of publication and supporting resource paths.")
    if data["audit"]:
        add("Verification audit", data["audit"], "Scope, evidence and pending checks.")
    if has_lean:
        add("Lean project", "lean/README.md", "Formal verification scope and build instructions.")
    for item in data["resources"]:
        add(item["label"], item["path"], item["description"])
    return "\n".join(rows)
