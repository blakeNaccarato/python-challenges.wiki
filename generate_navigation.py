"""Generate navigation links in `_Sidebar.md` and `_Footer.md` for each page."""

from pathlib import Path

from markdown import Markdown

ROOT_DIRNAME = "wiki"
ROOT_PAGE_NAME = "Home.md"
PAGE_PATTERN = "[!_]*.md"

WIKI_ROOT = "https://github.com/blakeNaccarato/python-challenges/wiki"

SIDEBAR_FILENAME = "_Sidebar.md"
FOOTER_FILENAME = "_Footer.md"


# * -------------------------------------------------------------------------------- * #
# * MAIN


def main():
    """Runs only if this file is run directly, rather than imported."""
    root = Path(ROOT_DIRNAME)
    descendants = get_descendants(root)

    for page in descendants:
        siblings = get_all_siblings(page)
        parent = get_parent(page)
        (prev_sibling, next_sibling) = get_nearest_siblings(page, siblings)
        generate_navigation(page, parent, prev_sibling, next_sibling)


# * -------------------------------------------------------------------------------- * #
# * MARKDOWN PAGE GENERATION


def generate_navigation(
    page: Path,
    parent: Path,
    prev_sibling: Path,
    next_sibling: Path,
):
    """Generate the `_Sidebar.md` file for the page."""

    mainhead = "# "
    line_ending = "  \n"
    page_url = get_page_url(page)

    # Generate "Navigation"
    navigation: list[str] = [f"{mainhead}Navigation{line_ending}"]

    if page.name != ROOT_PAGE_NAME:
        parent_md_link = make_md_link(get_md_name(parent), get_page_url(parent))
        navigation.append(f"Up: {parent_md_link}{line_ending}")

    if parent != prev_sibling:
        prev_md_link = make_md_link(
            get_md_name(prev_sibling), get_page_url(prev_sibling)
        )
        navigation.append(f"Prev: {prev_md_link}{line_ending}")

    next_md_link = make_md_link(get_md_name(next_sibling), get_page_url(next_sibling))
    navigation.append(f"Next: {next_md_link}{line_ending}")

    # Generate "Contents"
    contents: list[str] = [f"{mainhead}Contents{line_ending}"]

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


# * -------------------------------------------------------------------------------- * #
# * FAMILY FUNCTIONS


def get_parent(page: Path) -> Path:
    """Get the parent of a page."""

    if page.name == ROOT_PAGE_NAME:
        # Make the Home page its own parent
        parent = page

    else:
        # Make the page in the parent directory its parent
        page_directory = page.parent
        parent_directory = page_directory.parent
        # If each page has its own directory, glob should get only one page
        parent = list(parent_directory.glob(PAGE_PATTERN))[0]

    return parent


def get_descendants(page: Path) -> list[Path]:
    """Get all descendants of a page."""

    return list(page.glob(f"**/{PAGE_PATTERN}"))


def get_children(page: Path) -> list[Path]:
    """Get the children of a page."""

    parent_directory = page.parent
    return list(parent_directory.glob(f"*/{PAGE_PATTERN}"))


def get_all_siblings(page: Path) -> list[Path]:
    """Get the siblings of a page, including itself."""

    parent = get_parent(page)
    children_of_parent = get_children(parent)
    siblings = children_of_parent

    if page.name == ROOT_PAGE_NAME:
        # Make the Home page a sibling of its children
        siblings.append(page)

    return siblings


def get_nearest_siblings(page: Path, siblings: list[Path]) -> tuple[Path, Path]:
    """Get a page's nearest siblings."""

    if page.name == ROOT_PAGE_NAME:
        prev_sibling = page  # The Home page is its own previous sibling
        next_sibling = siblings[0]  # The next page is its next sibling
    else:
        any_subpages = any(p.is_dir() for p in page.parent.iterdir())
        page_position = siblings.index(page)

        is_first_child = page_position == 0
        is_last_child = page_position == len(siblings) - 1

        # Get the previous sibling
        if is_first_child:
            prev_sibling = get_parent(page)
        else:
            prev_sibling = siblings[page_position - 1]

        # Get the next sibling

        if any_subpages:
            # Make a page with children have its first child as a sibling
            first_child_dir = [p for p in page.parent.iterdir() if p.is_dir()][0]
            first_child = list(first_child_dir.glob(PAGE_PATTERN))[0]
            next_sibling = first_child

        elif is_last_child:
            # Make the next sibling of the parent also the next sibling of this page
            parent = get_parent(page)
            parent_siblings = get_all_siblings(parent)
            (_, next_sibling_of_parent) = get_nearest_siblings(parent, parent_siblings)
            next_sibling = next_sibling_of_parent
        else:
            next_sibling = siblings[page_position + 1]

    return prev_sibling, next_sibling


# * -------------------------------------------------------------------------------- * #
# * MARKDOWN HELPER FUNCTIONS


def get_md_name(page: Path) -> str:
    """Get the human-readable name for a page, as in Markdown."""

    return page.stem.replace("-", " ")


def get_page_url(page: Path) -> str:
    """Get the URL for a page."""

    return f"{WIKI_ROOT}/{page.stem}"


def make_md_link(text: str, link: str) -> str:
    """Make a link in Markdown format."""

    return f"[{text}]({link})"


# * -------------------------------------------------------------------------------- * #
# * RUN MAIN

if __name__ == "__main__":
    main()
