#!/usr/bin/env python3
"""Generate README.md and papers.bib from papers.yaml.

Usage:
    python scripts/build.py          # regenerate files
    python scripts/build.py --check  # validate + fail if generated files are stale (CI)
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "papers.yaml"
HEADER = ROOT / "scripts" / "readme_header.md"
FOOTER = ROOT / "scripts" / "readme_footer.md"
README = ROOT / "README.md"
BIB = ROOT / "papers.bib"

REQUIRED = {"title", "year"}
ALLOWED = {"title", "authors", "venue", "year", "arxiv", "url", "code", "note"}
ARXIV_RE = re.compile(r"^\d{4}\.\d{4,5}$")


def load():
    with open(DATA, encoding="utf-8") as f:
        return yaml.safe_load(f)


def validate(data):
    errors, seen_ids, seen_titles = [], {}, {}
    for sec in data["sections"]:
        for p in sec["papers"]:
            where = f"[{sec['id']}] {p.get('title', '?')[:60]}"
            missing = REQUIRED - p.keys()
            if missing:
                errors.append(f"{where}: missing {sorted(missing)}")
            extra = p.keys() - ALLOWED
            if extra:
                errors.append(f"{where}: unknown fields {sorted(extra)}")
            if "arxiv" not in p and "url" not in p:
                errors.append(f"{where}: needs 'arxiv' or 'url'")
            a = p.get("arxiv")
            if a is not None:
                if not ARXIV_RE.match(str(a)):
                    errors.append(f"{where}: bad arXiv id {a!r} (quote it in YAML)")
                if a in seen_ids:
                    errors.append(f"{where}: duplicate arXiv id {a} (also in {seen_ids[a]})")
                seen_ids[a] = sec["id"]
            t = p.get("title", "").lower()
            if t in seen_titles:
                errors.append(f"{where}: duplicate title (also in {seen_titles[t]})")
            seen_titles[t] = sec["id"]
    return errors


def link(p):
    return f"https://arxiv.org/abs/{p['arxiv']}" if p.get("arxiv") else p["url"]


def render_paper(p):
    venue = p.get("venue") or ("arXiv" if p.get("arxiv") else "")
    badge = f"{venue} {p['year']}".strip()
    parts = [f"- **[{p['title']}]({link(p)})**"]
    meta = []
    if p.get("authors"):
        meta.append(p["authors"])
    meta.append(f"*{badge}*")
    if p.get("code"):
        meta.append(f"[[code]]({p['code']})")
    parts.append(" — " + " · ".join(meta))
    line = "".join(parts)
    if p.get("note"):
        line += f"\n  <br><sub>{p['note']}</sub>"
    return line


def anchor(title):
    a = title.lower()
    a = re.sub(r"[^\w\- ]", "", a)
    return a.replace(" ", "-")


def build_readme(data):
    total = sum(len(s["papers"]) for s in data["sections"])
    out = [HEADER.read_text(encoding="utf-8").replace("{{N_PAPERS}}", str(total)).rstrip(), ""]
    out.append("## Contents\n")
    for s in data["sections"]:
        out.append(f"- [{s['title']}](#{anchor(s['title'])}) ({len(s['papers'])})")
    out.append("")
    for s in data["sections"]:
        out.append(f"## {s['title']}\n")
        if s.get("description"):
            out.append(f"> {s['description']}\n")
        # newest first; within a year, most recent arXiv id first
        papers = sorted(s["papers"], key=lambda p: (int(p["year"]), p.get("arxiv") or ""), reverse=True)
        out.extend(render_paper(p) for p in papers)
        out.append("")
    out.append(FOOTER.read_text(encoding="utf-8").rstrip())
    return "\n".join(out) + "\n"


def bib_key(p):
    first = (p.get("authors") or "anon").split(",")[0].split("&")[0].split()[0]
    first = re.sub(r"[^A-Za-z]", "", first) or "anon"
    word = re.sub(r"[^A-Za-z]", "", p["title"].split()[0]) or "paper"
    return f"{first.lower()}{p['year']}{word.lower()}"


def build_bib(data):
    entries, used = [], set()
    for s in data["sections"]:
        for p in s["papers"]:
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
            entries.append(f"@misc{{{key},\n" + ",\n".join(fields) + "\n}")
    return "% Auto-generated from papers.yaml — do not edit by hand.\n\n" + "\n\n".join(entries) + "\n"


def main():
    data = load()
    errors = validate(data)
    if errors:
        print("Validation errors:\n  " + "\n  ".join(errors))
        sys.exit(1)
    readme, bib = build_readme(data), build_bib(data)
    if "--check" in sys.argv:
        stale = [f.name for f, c in ((README, readme), (BIB, bib))
                 if not f.exists() or f.read_text(encoding="utf-8") != c]
        if stale:
            print(f"Out of date: {stale}. Run `python scripts/build.py` and commit.")
            sys.exit(1)
        print("OK")
        return
    README.write_text(readme, encoding="utf-8")
    BIB.write_text(bib, encoding="utf-8")
    n = sum(len(s["papers"]) for s in data["sections"])
    print(f"Wrote README.md and papers.bib ({n} papers, {len(data['sections'])} sections)")


if __name__ == "__main__":
    main()
