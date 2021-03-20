"""Generate navigation links in `_Sidebar.md` and `_Footer.md` for each page."""

from pathlib import Path

from markdown import Markdown

ROOT_DIRNAME = "wiki"
ROOT_PAGE_NAME = "Home.md"
PAGE_PATTERN = "[!_]*.md"

ROOT_URL = "https://github.com/blakeNaccarato/python-challenges/wiki"

SIDEBAR_FILENAME = "_Sidebar.md"
FOOTER_FILENAME = "_Footer.md"


def get_parent(page: Path) -> Path:
    """Get the parent page."""

    if page.name == ROOT_PAGE_NAME:
        parent_page = page  # Make the page its own parent
    else:
        page_directory = page.parent
        parent_directory = page_directory.parent
        # Make the page in the parent directory its parent
        parent_page = list(parent_directory.glob(PAGE_PATTERN))[0]

    return parent_page


def get_neighborhood(page: Path) -> list[Path]:
    """Get the neighborhood of pages, including this page."""

    parent_page = get_parent(page)
    parent_directory = parent_page.parent
    neighborhood = list(parent_directory.glob(f"*/{PAGE_PATTERN}"))

    if page.name == ROOT_PAGE_NAME:
        neighborhood.append(page)

    return neighborhood


def get_neighbors(page: Path, neighborhood: list[Path]) -> tuple[Path, Path]:
    """Given a page and its neighborhood, get the page's next door neighbors."""

    if page.name == ROOT_PAGE_NAME:
        prev_neighbor = page  # Make the page its own previous neighbor
        next_neighbor = neighborhood[0]  # Go to the first page
    else:
        any_subpages = any(p.is_dir() for p in page.parent.iterdir())
        page_position = neighborhood.index(page)
        beginning_of_neighborhood = 0
        end_of_neighborhood = len(neighborhood) - 1

        # Get the previous neighbor
        if page_position == beginning_of_neighborhood:
            prev_neighbor = get_parent(page)
        else:
            prev_neighbor = neighborhood[page_position - 1]

        # Get the next neighbor
        if any_subpages:
            first_child_dir = [p for p in page.parent.iterdir() if p.is_dir()][0]
            first_child_page = list(first_child_dir.glob(PAGE_PATTERN))[0]
            next_neighbor = first_child_page
        elif page_position == end_of_neighborhood:
            # Make the next neighbor of the parent also the next neighbor of this page
            parent = get_parent(page)
            parent_neighborhood = get_neighborhood(parent)
            (_, next_neighbor_of_parent) = get_neighbors(parent, parent_neighborhood)
            next_neighbor = next_neighbor_of_parent
        else:
            next_neighbor = neighborhood[page_position + 1]

    return prev_neighbor, next_neighbor


def get_md_name(page: Path) -> str:
    """Get the human-readable name for a page, as in Markdown."""

    return page.stem.replace("-", " ")


def get_page_url(page: Path) -> str:
    """Get the URL for a page."""

    return f"{ROOT_URL}/{page.stem}"


def make_md_link(text: str, link: str) -> str:
    """Make a link in Markdown format."""

    return f"[{text}]({link})"


def generate_navigation(
    page: Path,
    parent_page: Path,
    prev_neighbor: Path,
    next_neighbor: Path,
):
    """Generate the `_Sidebar.md` file for the page."""

    mainhead = "#"
    line_ending = "  \n"
    page_url = get_page_url(page)

    # Generate "Navigation"
    navigation: list[str] = [f"{mainhead} Navigation{line_ending}"]

    if page.name != ROOT_PAGE_NAME:
        parent_md_link = make_md_link(
            get_md_name(parent_page), get_page_url(parent_page)
        )
        navigation.append(f"Up: {parent_md_link}{line_ending}")

    if parent_page != prev_neighbor:
        prev_md_link = make_md_link(
            get_md_name(prev_neighbor), get_page_url(prev_neighbor)
        )
        navigation.append(f"Prev: {prev_md_link}{line_ending}")

    next_md_link = make_md_link(get_md_name(next_neighbor), get_page_url(next_neighbor))
    navigation.append(f"Next: {next_md_link}{line_ending}")

    # Generate "Contents"
    contents: list[str] = [f"{mainhead} Contents{line_ending}"]

    with open(page) as file:
        content = file.read()
        md = Markdown(extensions=["toc"])
        md.convert(content)

    for token in md.toc_tokens:  # type: ignore  # pylint: disable=no-member
        token_id = token["id"]
        name = token["name"]
        link = make_md_link(name, f"{page_url}#{token_id}")
        contents.append(f"{link}{line_ending}")

    # Write the sidebar
    sidebar = page.parent / SIDEBAR_FILENAME
    with open(sidebar, "w") as file:
        file.writelines(navigation + contents)

    # Write the footer
    footer = page.parent / FOOTER_FILENAME
    with open(footer, "w") as file:
        file.writelines([line.replace("\n", "&nbsp;" * 6) for line in navigation[1:]])


if __name__ == "__main__":
    root = Path(ROOT_DIRNAME)
    pages = list(root.glob(f"**/{PAGE_PATTERN}"))

    for page in pages:
        neighborhood = get_neighborhood(page)
        parent_page = get_parent(page)
        (prev_neighbor, next_neighbor) = get_neighbors(page, neighborhood)
        generate_navigation(page, parent_page, prev_neighbor, next_neighbor)
