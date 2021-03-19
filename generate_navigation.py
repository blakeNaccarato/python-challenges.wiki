"""Generate navigation links in `_Sidebar.md` and `_Footer.md` for each page."""

from pathlib import Path
from typing import Optional

PAGE_PATTERN = "[!_]*.md"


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
    current_page: Path, neighborhood: list[Path]
) -> tuple[Optional[Path], Optional[Path]]:
    """Given a page and its neighborhood, get the page's next door neighbors."""

    if current_page not in neighborhood:
        raise ValueError(f"{current_page.name} is not in the neighborhood.")

    current_page_address = get_address(current_page)

    previous_neighbor = None
    next_neighbor = None

    for page in neighborhood:
        page_address = get_address(page)
        if current_page_address - 1 == page_address:
            previous_neighbor = page
        elif current_page_address + 1 == page_address:
            next_neighbor = page
    return previous_neighbor, next_neighbor


if __name__ == "__main__":
    root = Path()
    pages = list(root.glob("**/[!_]*.md"))

    page = pages[4]
    neighborhood = get_neighborhood(page)

    (page_prev, page_next) = get_neighbors(page, neighborhood)
    page_up = get_parent(page)

    print(*neighborhood, sep="\n")
