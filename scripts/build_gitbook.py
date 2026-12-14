#!/usr/bin/env python3
"""Build the GitBook version of this publication into ./spec/.

The GovStack Process source layout (toc.yml, metadata.yml, authors.yml,
introduction/, chapters/, resources/, assets/) stays the single source of truth.
This script derives a GitBook Git Sync tree from it:

    .gitbook.yaml                 root: ./spec/
    spec/README.md                landing page (metadata.yml + authors.yml + README.md)
    spec/SUMMARY.md               navigation (from toc.yml)
    spec/introduction/*.md        pages (front matter title -> H1, *.yml -> *.md)
    spec/chapters/*.md
    spec/resources/*.md
    spec/.gitbook/assets/*        images (copied from assets/)

Usage:
    python3 scripts/build_gitbook.py           # (re)generate spec/
    python3 scripts/build_gitbook.py --check   # fail if spec/ is out of date

Requires PyYAML (pip install pyyaml).
"""

from __future__ import annotations

import argparse
import filecmp
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required: pip install pyyaml")

REPO = Path(__file__).resolve().parent.parent
OUT_DIR_NAME = "spec"
ASSETS_REL = ".gitbook/assets"
SECTIONS = ("introduction", "chapters", "resources")

FRONT_MATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
LINK = re.compile(r"(!?)\[((?:\\.|[^\]\\])*)\]\(([^)\s]+)\)")
REF_NUM = re.compile(r"(?<![\\\w])\[(\d{1,3})\](?!\()")
SOURCE_REF = re.compile(
    r"\b(introduction|chapters|resources)/([\w-]+)\.(md|yml),\s*([^.\n]+)"
)

warnings: list[str] = []


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def kebab(stem: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", stem.lower()).strip("-")


def target_name(src: Path) -> str:
    """introduction/terminology.yml -> introduction/terminology.md, a_b.md -> a-b.md."""
    return f"{src.parent.name}/{kebab(src.stem)}.md"


def strip_md(text: str) -> str:
    text = re.sub(r"[*_`]", "", text)
    return LINK.sub(lambda m: m.group(2), text).strip()


def github_slug(text: str) -> str:
    s = strip_md(text).lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def gitbook_slug(text: str) -> str:
    """Anchor GitBook generates for a heading.

    GitBook keeps dots, drops other punctuation and prefixes headings that
    start with a digit with ``id-`` (e.g. "2.1 A practical example" ->
    "id-2.1-a-practical-example").
    """
    s = strip_md(text).lower()
    s = re.sub(r"[^\w\-. ]", "", s)
    s = re.sub(r"\s+", "-", s.strip())
    return f"id-{s}" if s[:1].isdigit() else s


def headings_of(markdown: str) -> list[str]:
    out, fenced = [], False
    for line in markdown.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        m = None if fenced else HEADING.match(line)
        if m:
            out.append(m.group(2))
    return out


def split_front_matter(text: str) -> tuple[dict, str]:
    m = FRONT_MATTER.match(text)
    if not m:
        return {}, text
    return yaml.safe_load(m.group(1)) or {}, text[m.end():]


def rel(from_page: str, to_path: str) -> str:
    """Relative link between two paths inside spec/ (both relative to spec/)."""
    return os.path.relpath(to_path, start=os.path.dirname(from_page) or ".").replace(os.sep, "/")


def ref_link(n: str, page: str) -> str:
    return f"[\\[{int(n)}\\]]({rel(page, 'resources/references.md')}#r{int(n):02d})"


# --------------------------------------------------------------------------- #
# Source model
# --------------------------------------------------------------------------- #
class Page:
    def __init__(self, src: Path):
        self.src = src  # relative to repo, e.g. chapters/governance_model.md
        self.out = target_name(src)
        self.meta: dict = {}
        self.body = ""
        self.title = ""
        self.gh_to_gb: dict[str, str] = {}  # github anchor -> gitbook anchor
        self.by_text: dict[str, str] = {}  # normalised heading text -> gitbook anchor


def load_toc() -> tuple[list[tuple[str, list[str]]], list[Path]]:
    """Return [(group title, [source paths])] and the flat ordered list."""
    toc = yaml.safe_load((REPO / "toc.yml").read_text(encoding="utf-8"))["toc"]
    groups: list[tuple[str, list[str]]] = []
    for section, items in toc.items():
        section_title = section.replace("_", " ").title()
        for item in items:
            if isinstance(item, str):
                # Plain files are grouped under the section name (e.g. "Introduction").
                if not groups or groups[-1][0] != section_title:
                    groups.append((section_title, []))
                groups[-1][1].append(f"{section}/{item}")
            elif isinstance(item, dict):
                # Named sub-groups (e.g. "Framework design and governance").
                for title, files in item.items():
                    groups.append((str(title), [f"{section}/{f}" for f in files]))
            else:
                raise ValueError(f"Unsupported toc entry under {section}: {item!r}")
    flat = [Path(p) for _, files in groups for p in files]
    return groups, flat


def index_headings(page: Page, markdown: str) -> None:
    for h in headings_of(markdown):
        gb = gitbook_slug(h)
        page.gh_to_gb.setdefault(github_slug(h), gb)
        norm = re.sub(r"^[\d.]+\s*", "", strip_md(h)).lower()
        page.by_text.setdefault(norm, gb)
        page.by_text.setdefault(strip_md(h).lower(), gb)


# --------------------------------------------------------------------------- #
# Markdown pages
# --------------------------------------------------------------------------- #
def figure(src: str, alt: str, caption: str) -> str:
    cap = f"<p>{caption}</p>" if caption else ""
    alt = alt.replace('"', "&quot;")
    return f'<figure><img src="{src}" alt="{alt}"><figcaption>{cap}</figcaption></figure>'


def convert_body(page: Page, pages: dict[str, Page]) -> str:
    lines = page.body.strip("\n").splitlines()
    out: list[str] = []
    i = 0
    image_only = re.compile(r"^\s*!\[((?:\\.|[^\]\\])*)\]\(([^)\s]+)\)\s*$")
    while i < len(lines):
        m = image_only.match(lines[i])
        if m:
            alt, target = m.groups()
            caption = ""
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            cap = re.match(r"^\s*\*\*(Figure\b.+?)\*\*\s*$", lines[j]) if j < len(lines) else None
            if cap:
                caption, i = cap.group(1), j
            out.append(figure(rewrite_target(target, page, pages, image=True), alt, caption))
            i += 1
            continue
        out.append(LINK.sub(lambda mm: rewrite_link(mm, page, pages), lines[i]))
        i += 1
    return "\n".join(out)


def rewrite_link(m: re.Match, page: Page, pages: dict[str, Page]) -> str:
    bang, text, target = m.groups()
    return f"{bang}[{text}]({rewrite_target(target, page, pages, image=bool(bang))})"


def rewrite_target(target: str, page: Page, pages: dict[str, Page], image: bool = False) -> str:
    if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith("/"):
        return target  # absolute URL or mailto
    path, _, anchor = target.partition("#")
    src_dir = page.src.parent
    if not path:  # same-page anchor
        return "#" + page.gh_to_gb.get(anchor, anchor)
    resolved = Path(*(src_dir / path).parts)
    # normalise ../
    parts: list[str] = []
    for p in resolved.parts:
        if p == "..":
            parts.pop() if parts else None
        elif p != ".":
            parts.append(p)
    resolved_s = "/".join(parts)
    if resolved_s.startswith("assets/"):
        return rel(page.out, f"{ASSETS_REL}/{resolved_s[len('assets/'):]}")
    tgt = pages.get(resolved_s)
    if tgt is None:
        warnings.append(f"{page.src}: link to unknown page {target!r} left unchanged")
        return target
    new = rel(page.out, tgt.out)
    if anchor:
        new_anchor = tgt.gh_to_gb.get(anchor)
        if new_anchor is None:
            warnings.append(f"{page.src}: anchor #{anchor} not found in {tgt.src}")
            new_anchor = anchor
        new += "#" + new_anchor
    return new


def render_markdown_page(page: Page, pages: dict[str, Page]) -> str:
    parts = []
    if page.meta.get("description"):
        parts.append(yaml.safe_dump({"description": page.meta["description"]},
                                    allow_unicode=True, sort_keys=False, width=1000).join(["---\n", "---\n"]))
    parts.append(f"# {page.title}\n")
    status = str(page.meta.get("status", "")).strip()
    if status and status.lower() not in {"published", "final", "stable", "released"}:
        parts.append(f'{{% hint style="warning" %}}\nStatus of this page: **{status}**.\n{{% endhint %}}\n')
    parts.append(convert_body(page, pages).strip() + "\n")
    return "\n".join(parts)


# --------------------------------------------------------------------------- #
# Terminology (YAML -> Markdown)
# --------------------------------------------------------------------------- #
def source_links(text: str, page: Page, pages: dict[str, Page]) -> str:
    def repl(m: re.Match) -> str:
        section, stem, ext, heading = m.groups()
        tgt = pages.get(f"{section}/{stem}.{ext}")
        heading = heading.strip()
        if tgt is None:
            warnings.append(f"{page.src}: source page {section}/{stem}.{ext} not in toc")
            return m.group(0)
        href = rel(page.out, tgt.out)
        if heading.lower() == tgt.title.lower():
            return f"[{tgt.title}]({href})"
        anchor = tgt.by_text.get(heading.lower())
        if anchor is None:
            warnings.append(f"{page.src}: section {heading!r} not found in {tgt.src}")
            return f"[{tgt.title}]({href}), {heading}"
        return f"[{tgt.title}: {heading}]({href}#{anchor})"

    text = SOURCE_REF.sub(repl, text)
    return REF_NUM.sub(lambda m: ref_link(m.group(1), page.out), text)


def render_terminology(page: Page, pages: dict[str, Page], raw: str) -> str:
    data = yaml.safe_load(raw) or {}
    terms = data.get("terms", [])
    # Leading comment block becomes the intro (first line is the file's own title).
    comment = []
    for line in raw.splitlines():
        if not line.startswith("#"):
            break
        comment.append(line.lstrip("#").strip())
    intro = " ".join(l for l in comment[1:] if l).strip()

    known = {t["term"].lower(): gitbook_slug(t["term"]) for t in terms}
    out = [f"# {page.title}\n"]
    if intro:
        out.append(source_links(intro, page, pages) + "\n")
    for t in terms:
        out.append(f"## {t['term']}\n")
        out.append(" ".join(str(t["definition"]).split()) + "\n")
        facts = []
        if t.get("abbreviation"):
            facts.append(f"* **Abbreviation:** {t['abbreviation']}")
        if t.get("origin"):
            facts.append(f"* **Origin:** {t['origin']}")
        if t.get("source"):
            facts.append(f"* **Source:** {source_links(' '.join(str(t['source']).split()), page, pages)}")
        notes = t.get("notes") or []
        if notes:
            facts.append("* **Notes:**")
            facts += [f"  * {source_links(' '.join(str(n).split()), page, pages)}" for n in notes]
        related = t.get("related") or []
        if related:
            links = []
            for r in related:
                anchor = known.get(r.lower())
                if anchor is None:
                    warnings.append(f"{page.src}: related term {r!r} is not defined")
                    links.append(r)
                else:
                    links.append(f"[{r}](#{anchor})")
            facts.append(f"* **Related terms:** {', '.join(links)}")
        if facts:
            out.append("\n".join(facts) + "\n")
    return "\n".join(out)


# --------------------------------------------------------------------------- #
# Landing page and summary
# --------------------------------------------------------------------------- #
def readme_section(heading: str) -> str:
    text = (REPO / "README.md").read_text(encoding="utf-8")
    m = re.search(rf"^##\s+{re.escape(heading)}\s*\n(.*?)(?=^##\s|\Z)", text, re.S | re.M)
    return m.group(1).strip() if m else ""


def readme_title() -> str:
    m = re.search(r"^#\s+(.+)$", (REPO / "README.md").read_text(encoding="utf-8"), re.M)
    return m.group(1).strip() if m else ""


def render_landing(groups: list[tuple[str, list[str]]], pages: dict[str, Page]) -> str:
    meta = yaml.safe_load((REPO / "metadata.yml").read_text(encoding="utf-8")) or {}
    authors = (yaml.safe_load((REPO / "authors.yml").read_text(encoding="utf-8")) or {}).get("authors", [])
    title = readme_title() or meta.get("name", "Publication")
    abstract = " ".join(str(meta.get("abstract", "")).split())
    versions = meta.get("versions") or []
    latest = next((v for v in versions if v.get("latest")), versions[0] if versions else {})

    out = []
    if abstract:
        out.append(yaml.safe_dump({"description": abstract}, allow_unicode=True,
                                  sort_keys=False, width=1000).join(["---\n", "---\n"]))
    out.append(f"# {title}\n")

    review = readme_section("Review and feedback")
    if latest:
        lines = [f"**Version {latest.get('version')}**"
                 + (f" — {latest['short_description']}" if latest.get("short_description") else "")]
        if review:
            lines.append(review)
        out.append('{% hint style="info" %}\n' + "\n\n".join(lines) + "\n{% endhint %}\n")

    rows = [("Name", meta.get("name")), ("URN", f"`{meta['urn']}`" if meta.get("urn") else None),
            ("Owner", f"`{meta['owner_group']}`" if meta.get("owner_group") else None),
            ("Version", latest.get("version")), ("Release date", latest.get("release_date") or "Not yet released"),
            ("Repository", f"[{meta['repository']}]({meta['repository']})" if meta.get("repository") else None)]
    out.append("\n".join(f"* **{k}:** {v}" for k, v in rows if v) + "\n")

    process = re.search(r"^The publication is compiled.*$", (REPO / "README.md").read_text(encoding="utf-8"), re.M)
    if process:
        out.append(process.group(0).strip() + "\n")

    if authors:
        out.append("## Authors\n")
        out.append("| Name | Role |\n| --- | --- |\n" + "\n".join(
            f"| {a.get('name')} | {', '.join(a.get('roles') or [])} |" for a in authors) + "\n")

    out.append("## Contents\n")
    for group, files in groups:
        out.append(f"**{group}**\n\n" + "\n".join(
            f"* [{pages[f].title}]({pages[f].out})" for f in files) + "\n")
    return "\n".join(out)


def render_summary(groups: list[tuple[str, list[str]]], pages: dict[str, Page], landing_title: str) -> str:
    out = ["# Table of contents\n", f"* [{landing_title}](README.md)\n"]
    for group, files in groups:
        out.append(f"## {group}\n")
        out.append("\n".join(f"* [{pages[f].title}]({pages[f].out})" for f in files) + "\n")
    return "\n".join(out)


# --------------------------------------------------------------------------- #
# Validation
# --------------------------------------------------------------------------- #
def validate(out: Path) -> list[str]:
    errors = []
    md_files = sorted(out.rglob("*.md"))
    anchors = {f: {gitbook_slug(h) for h in headings_of(f.read_text(encoding="utf-8"))} for f in md_files}
    for f in md_files:
        text = f.read_text(encoding="utf-8")
        targets = [m.group(3) for m in LINK.finditer(text)]
        targets += re.findall(r'<img src="([^"]+)"', text)
        for t in targets:
            if re.match(r"^[a-z][a-z0-9+.-]*:", t, re.I):
                continue
            path, _, anchor = t.partition("#")
            dest = (f.parent / path).resolve() if path else f.resolve()
            if not dest.exists():
                errors.append(f"{f.relative_to(out)}: missing target {t}")
            elif anchor and dest.suffix == ".md" and anchor not in anchors.get(dest, set()):
                errors.append(f"{f.relative_to(out)}: missing anchor {t}")
    return errors


# --------------------------------------------------------------------------- #
# Build
# --------------------------------------------------------------------------- #
def build(out: Path) -> None:
    groups, flat = load_toc()
    pages: dict[str, Page] = {}
    for src in flat:
        page = Page(src)
        raw = (REPO / src).read_text(encoding="utf-8")
        if src.suffix == ".md":
            page.meta, page.body = split_front_matter(raw)
            body_headings = headings_of(page.body)
            page.title = str(page.meta.get("title") or (body_headings[0] if body_headings else src.stem))
            if page.body.lstrip().startswith("# "):  # page already has an H1
                page.body = page.body.lstrip().split("\n", 1)[1] if "\n" in page.body.lstrip() else ""
            index_headings(page, f"# {page.title}\n{page.body}")
        elif src.suffix in {".yml", ".yaml"}:
            page.title = src.stem.replace("_", " ").title()
            page.body = raw
            data = yaml.safe_load(raw) or {}
            index_headings(page, "\n".join(f"## {t['term']}" for t in data.get("terms", [])))
        else:
            raise ValueError(f"Unsupported page type: {src}")
        pages[str(src)] = page

    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    for key, page in pages.items():
        dest = out / page.out
        dest.parent.mkdir(parents=True, exist_ok=True)
        if page.src.suffix == ".md":
            text = render_markdown_page(page, pages)
        else:
            text = render_terminology(page, pages, page.body)
        dest.write_text(text.rstrip() + "\n", encoding="utf-8")

    assets = REPO / "assets"
    if assets.is_dir():
        for a in sorted(assets.iterdir()):
            if a.is_file() and not a.name.startswith("."):
                (out / ASSETS_REL).mkdir(parents=True, exist_ok=True)
                shutil.copy2(a, out / ASSETS_REL / a.name)

    landing_title = readme_title() or "Introduction"
    (out / "README.md").write_text(render_landing(groups, pages).rstrip() + "\n", encoding="utf-8")
    (out / "SUMMARY.md").write_text(render_summary(groups, pages, landing_title).rstrip() + "\n", encoding="utf-8")


def same_tree(a: Path, b: Path) -> bool:
    cmp = filecmp.dircmp(a, b)
    if cmp.left_only or cmp.right_only or cmp.funny_files:
        return False
    _, mismatch, errors = filecmp.cmpfiles(a, b, cmp.common_files, shallow=False)
    if mismatch or errors:
        return False
    return all(same_tree(a / d, b / d) for d in cmp.common_dirs)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="fail if spec/ differs from a fresh build")
    args = ap.parse_args()

    target = REPO / OUT_DIR_NAME
    if args.check:
        with tempfile.TemporaryDirectory() as tmp:
            fresh = Path(tmp) / OUT_DIR_NAME
            build(fresh)
            errors = validate(fresh)
            up_to_date = target.is_dir() and same_tree(fresh, target)
    else:
        build(target)
        errors = validate(target)
        up_to_date = True

    for w in warnings:
        print(f"warning: {w}", file=sys.stderr)
    for e in errors:
        print(f"error: {e}", file=sys.stderr)
    if not up_to_date:
        print(f"error: {OUT_DIR_NAME}/ is out of date; run scripts/build_gitbook.py", file=sys.stderr)
    if errors or not up_to_date:
        return 1
    print(f"{OUT_DIR_NAME}/ OK" + (" (up to date)" if args.check else " (generated)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
