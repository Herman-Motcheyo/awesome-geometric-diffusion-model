#!/usr/bin/env python3
"""Generate README.md, papers.bib and site/index.html from papers.yaml.

Usage:
    python scripts/build.py          # regenerate files
    python scripts/build.py --check  # validate + fail if generated files are stale (CI)
"""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "papers.yaml"
HEADER = ROOT / "scripts" / "readme_header.md"
FOOTER = ROOT / "scripts" / "readme_footer.md"
SITE_TPL = ROOT / "scripts" / "site_template.html"
README = ROOT / "README.md"
BIB = ROOT / "papers.bib"
SITE = ROOT / "site" / "index.html"

FIELD_ORDER = ("title", "authors", "venue", "year", "arxiv", "url", "code", "project", "note", "key", "kind")
ALLOWED = set(FIELD_ORDER)
KINDS = {"paper", "post", "course", "library"}
ARXIV_RE = re.compile(r"^\d{4}\.\d{4,5}$")
ID_RE = re.compile(r"^[a-z0-9-]+$")
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


# ---------------------------------------------------------------- data

def load():
    with open(DATA, encoding="utf-8") as f:
        return yaml.safe_load(f)


def all_sections(data):
    for g in data["groups"]:
        for s in g["sections"]:
            yield g, s


def all_entries(data):
    for _, s in all_sections(data):
        yield from s["papers"]


def validate(data):
    errors, ids, seen_arxiv, seen_titles = [], set(), {}, {}
    for g in data["groups"]:
        for x in [g] + g["sections"]:
            if not ID_RE.match(x["id"]):
                errors.append(f"id {x['id']!r}: use lowercase letters, digits, hyphens")
            if x["id"] in ids:
                errors.append(f"duplicate group/section id {x['id']!r}")
            ids.add(x["id"])
    for _, sec in all_sections(data):
        for p in sec["papers"]:
            where = f"[{sec['id']}] {p.get('title', '?')[:60]}"
            for f in ("title", "year"):
                if f not in p:
                    errors.append(f"{where}: missing {f}")
            if p.keys() - ALLOWED:
                errors.append(f"{where}: unknown fields {sorted(p.keys() - ALLOWED)}")
            if "arxiv" not in p and "url" not in p:
                errors.append(f"{where}: needs 'arxiv' or 'url'")
            if p.get("kind", "paper") not in KINDS:
                errors.append(f"{where}: kind must be one of {sorted(KINDS)}")
            a = p.get("arxiv")
            if a is not None:
                if not ARXIV_RE.match(str(a)):
                    errors.append(f"{where}: bad arXiv id {a!r} (quote it in YAML)")
                if a in seen_arxiv:
                    errors.append(f"{where}: duplicate arXiv id {a} (also in {seen_arxiv[a]})")
                seen_arxiv[a] = sec["id"]
            t = p.get("title", "").lower()
            if t in seen_titles:
                errors.append(f"{where}: duplicate title (also in {seen_titles[t]})")
            seen_titles[t] = sec["id"]
    return errors


def link(p):
    return f"https://arxiv.org/abs/{p['arxiv']}" if p.get("arxiv") else p["url"]


def date(p):
    """'Feb 2026' from the arXiv id when available, else the year."""
    a = p.get("arxiv")
    if a:
        return f"{MONTHS[int(a[2:4]) - 1]} 20{a[:2]}"
    return str(p["year"])


def venue(p):
    if p.get("venue"):
        return f"{p['venue']} {p['year']}"
    kind = p.get("kind", "paper")
    return {"post": "Blog post", "course": "Course", "library": "Library"}.get(kind, "arXiv") + f" {p['year']}"


def main_label(p):
    return {"post": "Website", "course": "Website", "library": "Github" if "github.com" in link(p) else "Website"}.get(
        p.get("kind", "paper"), "Paper")


def sorted_papers(sec):
    # newest first; within a year, most recent arXiv id first
    return sorted(sec["papers"], key=lambda p: (int(p["year"]), p.get("arxiv") or ""), reverse=True)


def anchor(title):
    a = re.sub(r"[^\w\- ]", "", title.lower())
    return a.replace(" ", "-")


# ---------------------------------------------------------------- README

def render_md(p):
    star = " ⭐" if p.get("key") else ""
    lines = [f"**{p['title']}**{star} <br>"]
    if p.get("authors"):
        lines.append(f"*{p['authors']}* <br>")
    links = [f"[[{main_label(p)}]({link(p)})]"]
    if p.get("code") and p["code"] != link(p):
        links.append(f"[[Github]({p['code']})]")
    if p.get("project"):
        links.append(f"[[Project]({p['project']})]")
    lines.append(f"{venue(p)}. {' '.join(links)} <br>")
    if p.get("note"):
        lines.append(f"<sub>{p['note']}</sub> <br>")
    lines.append(date(p) if p.get("arxiv") else "")
    return "\n".join(l for l in lines if l) + "\n"


def build_readme(data):
    entries = list(all_entries(data))
    n_papers = sum(1 for p in entries if p.get("kind", "paper") == "paper")
    out = [HEADER.read_text(encoding="utf-8").replace("{{N_PAPERS}}", str(n_papers))
           .replace("{{N_ENTRIES}}", str(len(entries))).rstrip(), "", "## Contents\n"]
    for g in data["groups"]:
        out.append(f"- [{g['title']}](#{anchor(g['title'])})")
        for s in g["sections"]:
            out.append(f"  - [{s['title']}](#{anchor(s['title'])}) ({len(s['papers'])})")
    out.append("")
    for g in data["groups"]:
        out.append(f"# {g['title']}\n")
        if g.get("description"):
            out.append(f"{g['description']}\n")
        for s in g["sections"]:
            out.append(f"## {s['title']}\n")
            if s.get("description"):
                out.append(f"> {s['description']}\n")
            out.extend(render_md(p) for p in sorted_papers(s))
    out.append(FOOTER.read_text(encoding="utf-8").rstrip())
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- BibTeX

def bib_key(p):
    first = (p.get("authors") or "anon").split(",")[0].split("&")[0].split()[0]
    first = re.sub(r"[^A-Za-z]", "", first) or "anon"
    word = re.sub(r"[^A-Za-z]", "", p["title"].split()[0]) or "paper"
    return f"{first.lower()}{p['year']}{word.lower()}"


def bib_entries(data):
    """{id(entry): bibtex}, papers only, in document order."""
    entries, used = {}, set()
    for p in all_entries(data):
        if p.get("kind", "paper") != "paper":
            continue
        key = bib_key(p)
        base, i = key, 2
        while key in used:
            key, i = f"{base}{i}", i + 1
        used.add(key)
        fields = [f"  title = {{{p['title']}}}"]
        if p.get("authors"):
            fields.append(f"  author = {{{p['authors'].replace(', ', ' and ').replace(' & ', ' and ')}}}")
        fields.append(f"  year = {{{p['year']}}}")
        if p.get("venue"):
            fields.append(f"  note = {{{p['venue']}}}")
        if p.get("arxiv"):
            fields += [f"  eprint = {{{p['arxiv']}}}", "  archivePrefix = {arXiv}"]
        fields.append(f"  url = {{{link(p)}}}")
        entries[id(p)] = f"@misc{{{key},\n" + ",\n".join(fields) + "\n}"
    return entries


def build_bib(data):
    return "% Auto-generated from papers.yaml — do not edit by hand.\n\n" + \
        "\n\n".join(bib_entries(data).values()) + "\n"


# ---------------------------------------------------------------- site

def build_site(data):
    bibs = bib_entries(data)
    groups = []
    for g in data["groups"]:
        secs = []
        for s in g["sections"]:
            secs.append({
                "id": s["id"], "title": s["title"], "short": s.get("short", s["title"]),
                "description": s.get("description", ""),
                "papers": [{**{k: p[k] for k in FIELD_ORDER if k in p},
                            "link": link(p), "date": date(p), "venue": venue(p), "label": main_label(p),
                            "bib": bibs.get(id(p), "")} for p in sorted_papers(s)],
            })
        groups.append({"id": g["id"], "title": g["title"], "description": g.get("description", ""), "sections": secs})
    payload = {"repo": data.get("repo_url") or "", "groups": groups}
    entries = list(all_entries(data))
    blob = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = SITE_TPL.read_text(encoding="utf-8")
    subs = {
        "__N_PAPERS__": sum(1 for p in entries if p.get("kind", "paper") == "paper"),
        "__N_SECTIONS__": sum(1 for _ in all_sections(data)),
        "__N_CODE__": sum(1 for p in entries if p.get("code")),
        "__N_KEY__": sum(1 for p in entries if p.get("key")),
    }
    for k, v in subs.items():
        html = html.replace(k, str(v))
    return html.replace("__DATA__", blob)


# ---------------------------------------------------------------- main

def main():
    data = load()
    errors = validate(data)
    if errors:
        print("Validation errors:\n  " + "\n  ".join(errors))
        sys.exit(1)
    outputs = {README: build_readme(data), BIB: build_bib(data), SITE: build_site(data)}
    if "--check" in sys.argv:
        stale = [f.name for f, c in outputs.items() if not f.exists() or f.read_text(encoding="utf-8") != c]
        if stale:
            print(f"Out of date: {stale}. Run `python scripts/build.py` and commit.")
            sys.exit(1)
        print("OK")
        return
    SITE.parent.mkdir(exist_ok=True)
    for f, c in outputs.items():
        f.write_text(c, encoding="utf-8")
    n = sum(1 for _ in all_entries(data))
    print(f"Wrote README.md, papers.bib and site/index.html ({n} entries, {sum(1 for _ in all_sections(data))} sections)")


if __name__ == "__main__":
    main()
