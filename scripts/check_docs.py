"""Check the static publication without importing the toolkit or running notebooks."""
import json
import sys
import tomllib
from pathlib import Path
from urllib.parse import urlsplit

import yaml
from bs4 import BeautifulSoup
from packaging.requirements import Requirement


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check_metadata(root):
    project = tomllib.loads((root / "pyproject.toml").read_text())
    require((root / project["project"]["readme"]).is_file(), "Missing project readme")
    config = yaml.safe_load((root / "environment.yml").read_text())
    deps = config["dependencies"]
    require(isinstance(deps, list) and deps, "Missing environment dependencies")
    conda = [s for s in deps if isinstance(s, str) and s.strip()]
    groups = [s for s in deps if isinstance(s, dict) and set(s) == {"pip"}]
    require(len(conda) + len(groups) == len(deps) and len(groups) == 1,
            "Expected Conda entries and one pip list")
    pip = groups[0]["pip"]
    require(isinstance(pip, list) and "pip" in conda, "Invalid pip configuration")
    for spec in pip:
        if spec.startswith("git+https://"):
            url = urlsplit(spec[4:])
            require(url.hostname and url.path and not url.username, "Invalid Git URL")
        else:
            Requirement(spec)
    print(f"Metadata only: {len(conda)} Conda entries, {len(pip)} pip entries. No install.")


def article(path):
    body = BeautifulSoup(path.read_text(), "html.parser").find("article")
    require(body is not None, f"Missing article: {path}")
    return body


def check_examples(root):
    site = root / "docs/build/html"
    sources = root / "docs/source/examples"
    published = site / "examples"
    files = published / "examples_ipynb"
    notebooks = sorted((root / "examples").glob("*.ipynb"))
    require(notebooks and {p.name for p in notebooks} == {p.name for p in files.glob("*.ipynb")},
            "Source/download notebook lists differ or are empty")
    index = article(published / "index.html")
    linked = set()
    for src in [sources / "index.rst", *sorted(sources.glob("*/index.rst"))]:
        rel = src.relative_to(sources)
        copy = site / "_sources/examples" / (str(rel) + ".txt")
        require(src.read_bytes() == copy.read_bytes(), f"Stale source: {rel}")
        if rel.parent == Path("."):
            continue
        page = published / rel.with_suffix(".html")
        link = index.find("a", href=page.relative_to(published).as_posix())
        title = src.read_text().splitlines()[0]
        require(link and link.get_text(strip=True) == title, f"Wrong menu title: {rel}")
        body = article(page)
        require(body.h1 and body.h1.get_text().rstrip("¶").strip() == title,
                f"Wrong page title: {rel}")
        for anchor in body.select('a[href^="../examples_ipynb/"]'):
            target = page.parent / urlsplit(anchor["href"]).path
            require(target.is_file(), f"Missing notebook page linked from {rel}")
            linked.add(target.resolve())

    errors = 0
    for src in notebooks:
        download = files / src.name
        copy = site / "_sources/examples/examples_ipynb" / (src.name + ".txt")
        require(src.read_bytes() == download.read_bytes() == copy.read_bytes(),
                f"Stale notebook download or source: {src.name}")
        page = download.with_suffix(".html")
        require(page.resolve() in linked, f"Unlinked notebook: {src.name}")
        cells = json.loads(src.read_bytes())["cells"]
        code = [c for c in cells if c["cell_type"] == "code"]
        blocks = article(page).select(".nbinput")
        require(len(code) == len(blocks), f"Rendered cell count differs: {src.name}")
        for i, (cell, block) in enumerate(zip(code, blocks), 1):
            pre = block.find_all("pre")
            require(pre and pre[-1].get_text().strip() == "".join(cell["source"]).strip(),
                    f"Stale HTML: {src.name}, code block {i}")
        count = sum(o["output_type"] == "error" for c in code for o in c["outputs"])
        errors += count
        print(f"{src.name}: {len(cells)} cells, {count} saved errors")
    if errors:
        print(f"::warning::{errors} saved notebook errors. No cells executed or results verified.")
    print("Static document checks passed.")


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    try:
        check_metadata(root)
        check_examples(root)
    except (ValueError, KeyError, OSError, yaml.YAMLError) as exc:
        sys.exit(str(exc))
