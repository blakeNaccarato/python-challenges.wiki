"""Generate navigation links in `_Sidebar.md` and `_Footer.md` for each page."""

import re
from pathlib import Path
from typing import Optional

from markdown import Markdown

ROOT_DIRNAME = "wiki"
PAGE_PATTERN = "[!_]*.md"

ROOT_URL = "https://github.com/blakeNaccarato/python-challenges/wiki"
SIDEBAR_FILENAME = "_Sidebar.md"

header_pattern = re.compile(r'(?P<header><a href=")#')


def get_parent(page: Path) -> Path:
    """Get the parent page."""

    parent_directory = page.parents[1]  # 2nd parent because each page is in its own dir
    parent_page = list(parent_directory.glob(PAGE_PATTERN))[0]
    return parent_page


def get_neighborhood(page: Path) -> list[Path]:
    """Get the neighborhood of pages, including this page."""

    parent_page = get_parent(page)
    parent_directory = parent_page.parent
    neighborhood = list(parent_directory.glob(f"*/{PAGE_PATTERN}"))
    return neighborhood


def get_address(page: Path) -> int:
    """Get a page address."""

    return int(page.parent.name.split(".")[0])


def get_neighbors(
    page: Path, neighborhood: list[Path]
) -> tuple[Optional[Path], Optional[Path]]:
    """Given a page and its neighborhood, get the page's next door neighbors."""

    if page not in neighborhood:
        raise ValueError(f"{page.name} is not in the neighborhood.")

    page_address = get_address(page)

    previous_neighbor = None
    next_neighbor = None

    for neighbor_page in neighborhood:

        neighbor_address = get_address(neighbor_page)

        if page_address - 1 == neighbor_address:
            previous_neighbor = neighbor_page
        elif page_address + 1 == neighbor_address:
            next_neighbor = neighbor_page

    return previous_neighbor, next_neighbor


if __name__ == "__main__":
    root = Path(ROOT_DIRNAME)
    pages = list(root.glob(f"**/{PAGE_PATTERN}"))

    page = pages[2]
    neighborhood = get_neighborhood(page)

    (previous_neighbor, next_neighbor) = get_neighbors(page, neighborhood)
    parent_page = get_parent(page)

    # Write `_Footer.md` for the given page w/ prev/next/parent

    page_url = f"{ROOT_URL}/{page.stem}"
    header_substitution = fr"\g<header>{page_url}#"

    with open(page) as file:
        content = file.read()

    md = Markdown(extensions=["toc"])
    md.convert(content)
    [token["id"] for token in md.toc_tokens]
    [token["name"] for token in md.toc_tokens]

    lines: list[str] = []
    for token in md.toc_tokens:
        token_id = token["id"]
        name = token["name"]
        lines.append(f"[{name}]({page_url}#{token_id})\n\n")

    sidebar = page.parent / SIDEBAR_FILENAME

    with open(sidebar, "w") as file:
        file.writelines(lines)
        # file.write(header_pattern.sub(header_substitution, md.toc))
