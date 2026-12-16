"""Offline checks for AEGIS documentation and citation metadata."""

import os
import re
import struct
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urlsplit

import bibtexparser
import yaml
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
MARKDOWN = MarkdownIt("commonmark").enable(["table", "strikethrough"])
SVG = "{http://www.w3.org/2000/svg}"


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def inventory():
    require((ROOT / ".git").exists(), "Run the checks in a Git checkout.")
    names = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT,
    ).decode("utf-8").split("\0")
    paths = {ROOT / name for name in names if name}
    for path in paths:
        require(path.is_file() and not path.is_symlink(), f"Unsafe or missing file {path}")
        require(path.resolve().is_relative_to(ROOT), f"Path escapes repository {path}")
    return paths


def check_markdown(path, filenames):
    tokens = MARKDOWN.parse(path.read_text(encoding="utf-8"))
    if ".github" not in path.parts:
        headings = [t for t in tokens if t.type == "heading_open" and t.tag == "h1"]
        require(len(headings) == 1, f"Expected one main heading in {path}")
    links = []
    for token in tokens:
        require(token.type != "html_block", f"Use Markdown in {path}")
        for child in token.children or []:
            require(child.type != "html_inline", f"Use Markdown in {path}")
            if child.type not in ("image", "link_open"):
                continue
            image = child.type == "image"
            raw = child.attrGet("src" if image else "href") or ""
            url = urlsplit(raw)
            if image:
                require(child.content.strip(), f"Missing image description in {path}")
            if url.scheme == "https" and url.netloc and not image:
                links.append(raw)
                continue
            require(raw and not (url.scheme or url.netloc or url.fragment or url.query)
                    and not url.path.startswith("/"), f"Use relative file links in {path}")
            target = Path(os.path.abspath(path.parent / unquote(url.path)))
            require(target.is_relative_to(ROOT) and target.relative_to(ROOT).as_posix() in filenames,
                    f"Broken or miscapitalized link in {path.name}: {raw}")
            links.append(target)
    return links


def check_image(path):
    if path.suffix == ".png":
        data = path.read_bytes()
        require(data.startswith(b"\x89PNG\r\n\x1a\n"), f"Invalid PNG {path}")
        if path.name == "social-preview.png":
            require(struct.unpack(">II", data[16:24]) == (1280, 640)
                    and len(data) < 1_000_000, "Check social preview size")
        return
    root = ET.parse(path).getroot()
    require(root.tag == SVG + "svg" and root.get("viewBox"), f"Missing viewBox in {path}")
    for name in ("title", "desc"):
        require((root.findtext(SVG + name) or "").strip(), f"Missing {name} in {path}")
    for element in root.iter():
        require(element.tag not in (SVG + "script", SVG + "foreignObject", SVG + "image"),
                f"Unexpected active or embedded content in {path}")
        for key, value in element.attrib.items():
            require(not key.lower().startswith("on") and not key.endswith("href")
                    and "url(" not in value.lower(), f"Unexpected SVG reference in {path}")


def citations(links):
    source = ROOT / "references"
    items = bibtexparser.loads((source / "bibliography.bib").read_text(encoding="utf-8")).entries
    register = (source / "references.md").read_text(encoding="utf-8")
    keys = re.findall(r"\x60([a-z0-9]+)\x60", register)
    require(items and sorted(keys) == sorted({i["ID"] for i in items})
            and len(items) == len(keys), "Duplicate or inconsistent citation keys")
    review = links[ROOT / "research/literature-review.md"]
    matrix = ROOT / "research/literature-matrix.md"
    require(matrix in review, "Link the comparison matrix from the literature review")
    for entry in items:
        title = entry["title"].strip("{}")
        url = entry["url"]
        require(f"[{title}]({url})" in register and url in review,
                f"Check title or source URL for {entry['ID']}")
        if "eprint" in entry:
            require(f"https://arxiv.org/html/{entry['eprint']}" in links[matrix],
                    f"Check matrix edition for {entry['ID']}")
        if "doi" in entry:
            require("https://doi.org/" + entry["doi"] in links[source / "references.md"],
                    f"Check DOI for {entry['ID']}")
    cff = yaml.safe_load((ROOT / "CITATION.cff").read_text(encoding="utf-8"))
    home = (ROOT / "README.md").read_text(encoding="utf-8")
    author = cff["authors"][0]
    require(cff["title"] in home and cff["version"] in home and
            f"{author['given-names']} {author['family-names']}" in home,
            "Check README citation against CITATION.cff")
    return len(items)


if __name__ == "__main__":
    files = inventory()
    filenames = {p.relative_to(ROOT).as_posix() for p in files}
    links = {p: check_markdown(p, filenames) for p in files if p.suffix == ".md"}
    local = [v for group in links.values() for v in group if isinstance(v, Path)]
    images = {p for p in files if p.suffix in (".svg", ".png")}
    for path in images:
        check_image(path)
    require(images.issubset(local), "Unlinked visual asset")
    for path in files:
        if path.suffix == ".yml":
            require(isinstance(yaml.safe_load(path.read_text(encoding="utf-8")), dict),
                    f"Invalid YAML {path}")
    print(f"{len(links)} documents, {len(local)} local links, "
          f"{len(images)} visuals, {citations(links)} references checked.")
