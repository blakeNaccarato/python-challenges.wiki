"""Generate wiki navigation links in the sidebar and footer of each page."""

import itertools
from pathlib import Path
from typing import Optional

from markdown import Markdown

ROOT_DIRNAME = "wiki"
ROOT_PAGE_NAME = "Home.md"
PAGE_PATTERN = "[!_]*.md"

WIKI_ROOT = "https://github.com/blakeNaccarato/python-challenges/wiki"

SIDEBAR_FILENAME = "_Sidebar.md"
FOOTER_FILENAME = "_Footer.md"

# Heading levels indicated by number of "#" in sequence. Changes header size.
MD_HEAD = "# "
# Two newlines signifies a paragraph break in Markdown.
MD_NEWLINE = "\n" * 2
# Workaround. Markdown converts sequential whitespace (other than \n) to single spaces.
MD_TAB = "&nbsp;" * 4

# * -------------------------------------------------------------------------------- * #
# * MAIN


def main():
    """Runs only if this file is run directly, rather than imported."""

    root = Path(ROOT_DIRNAME)
    descendants = get_descendants(root)

    # contents: list[str] = [f"{MAINHEAD}Contents{LINE_ENDING}"]

    for page in descendants:

        # Write the tree of nearby pages and the TOC for this page into the sidebar

        toc = get_toc(page)
        tree = get_tree(page)

        # sidebar = page.parent / SIDEBAR_FILENAME
        # with open(sidebar, "w") as file:
        #     file.writelines()

        # # Write relative navigation links into the footer

        # relative_nav: list[str] = []
        # (parent_link, prev_link, next_link) = get_relative_navigation(page)

        # if parent_link is not None:
        #     relative_nav.append(f"Up: {parent_link}")
        # if prev_link is not None:
        #     relative_nav.append(f"Prev: {prev_link}")
        # relative_nav.append(f"Next: {next_link}")

        # relative_nav_text = MD_TAB.join(relative_nav)

        # footer = page.parent / FOOTER_FILENAME
        # with open(footer, "w") as file:
        #     file.write(relative_nav_text)


# * -------------------------------------------------------------------------------- * #
# * NAVIGATION TEXT ELEMENTS


def get_tree(page: Path) -> str:
    """Get Markdown links for the tree of pages near a page."""

    parent = get_parent(page)
    siblings = get_siblings(page)
    children = get_children(page)

    parent_links = [get_page_link(parent)]  # for later concatenation w/ lists
    sibling_links = [get_page_link(sibling) for sibling in siblings]
    child_links = [get_page_link(child) for child in children]

    sibling_links = [f"{MD_TAB}{link}" for link in sibling_links]  # indent one tab
    child_links = [f"{MD_TAB * 2}{link}" for link in child_links]  # indent two tabs

    # insert children
    if page.name == ROOT_PAGE_NAME:
        parent_links[0] = bold_md(parent_links[0])
        tree = MD_NEWLINE.join(parent_links + child_links)
    else:
        page_idx = siblings.index(page)
        insert_idx = page_idx + 1
        sibling_links[page_idx] = bold_md(sibling_links[page_idx])
        subtree = list(
            itertools.chain(
                sibling_links[:insert_idx], child_links, sibling_links[insert_idx:]
            )
        )
        tree = MD_NEWLINE.join(parent_links + subtree)

    return tree


def get_toc(page: Path) -> str:
    """Get the table of contents for a page."""

    toc_list: list[str] = []
    page_url = get_page_url(page)

    with open(page) as file:
        content = file.read()
        md = Markdown(extensions=["toc"])
        md.convert(content)

    for token in md.toc_tokens:  # type: ignore  # pylint: disable=no-member
        token_id = token["id"]
        name = token["name"]
        link = get_md_link(name, f"{page_url}#{token_id}")
        toc_list.append(link)

    toc = MD_NEWLINE.join(toc_list)

    return MD_NEWLINE.join(toc)


def get_relative_navigation(page: Path) -> tuple[Optional[str], Optional[str], str]:
    """Get the parent, previous, and next Markdown links."""

    nearest_family = get_nearest_family(page)
    (parent, prev_sibling, next_sibling) = nearest_family

    # Get parent link for any page except for Home
    parent_link = None
    if page.name != ROOT_PAGE_NAME:
        parent_link = get_page_link(parent)

    # Get previous link for pages with a different previous sibling than their parent
    prev_link = None
    if parent != prev_sibling:
        prev_link = get_page_link(prev_sibling)

    # Get next link
    next_link = get_page_link(next_sibling)

    return parent_link, prev_link, next_link


# * -------------------------------------------------------------------------------- * #
# * MARKDOWN


def bold_md(text: str) -> str:
    """Make text bold in Markdown format."""

    return f"**{text}**"


def get_page_link(page: Path) -> str:
    """Get a link to a page in Markdown format."""

    return get_md_link(get_md_name(page), get_page_url(page))


def get_md_link(text: str, link: str) -> str:
    """Get a link in Markdown format."""

    return f"[{text}]({link})"


def get_md_name(page: Path) -> str:
    """Get the human-readable name for a page, as in Markdown."""

    return page.stem.replace("-", " ")


def get_page_url(page: Path) -> str:
    """Get the URL for a page."""

    return f"{WIKI_ROOT}/{page.stem}"


# * -------------------------------------------------------------------------------- * #
# * FAMILY


def get_descendants(page: Path) -> list[Path]:
    """Get a page and all of its descendants."""

    return list(page.glob(f"**/{PAGE_PATTERN}"))


def get_nearest_family(page: Path) -> tuple[Path, Path, Path]:
    """Get a page's parent and its nearest siblings."""

    parent = get_parent(page)
    siblings = get_siblings(page)

    if page.name == ROOT_PAGE_NAME:
        prev_sibling = page  # The Home page is its own previous sibling
        next_sibling = siblings[0]  # The next page is its next sibling
    else:
        page_position = siblings.index(page)

        # Get the previous sibling
        is_first_child = page_position == 0
        if is_first_child:
            prev_sibling = get_parent(page)
        else:
            prev_sibling = siblings[page_position - 1]

        # Get the next sibling
        any_subpages = any(item.is_dir() for item in page.parent.iterdir())
        is_last_child = page_position == len(siblings) - 1
        if any_subpages:
            # Make a page with children have its first child as a sibling
            first_child_dir = [p for p in page.parent.iterdir() if p.is_dir()][0]
            first_child = list(first_child_dir.glob(PAGE_PATTERN))[0]
            next_sibling = first_child
        elif is_last_child:
            # Make the next sibling of the parent also the next sibling of this page
            (*_, next_sibling_of_parent) = get_nearest_family(parent)
            next_sibling = next_sibling_of_parent
        else:
            next_sibling = siblings[page_position + 1]

    return parent, prev_sibling, next_sibling


def get_siblings(page: Path) -> list[Path]:
    """Get a page and its siblings."""

    parent = get_parent(page)
    children_of_parent = get_children(parent)
    siblings = children_of_parent
    return siblings


def get_children(page: Path) -> list[Path]:
    """Get the children of a page."""

    parent_directory = page.parent
    return list(parent_directory.glob(f"*/{PAGE_PATTERN}"))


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


# * -------------------------------------------------------------------------------- * #
# * RUN MAIN

if __name__ == "__main__":
    main()
