"""Builds the CBZ website. Run: python build_site.py"""
from pathlib import Path

from sitegen.multipage import render_page
from sitegen.pages import PAGES
from sitegen.spa import render_spa

OUT = Path(__file__).resolve().parent


def write(filename, html):
    (OUT / filename).write_text(html, encoding="utf-8")
    print("wrote", filename, len(html), "characters")


def main():
    for page in PAGES:
        write(page.filename, render_page(page, PAGES))
    write("cbz-website.html", render_spa(PAGES))


if __name__ == "__main__":
    main()
