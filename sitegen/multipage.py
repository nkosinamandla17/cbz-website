"""Renders each page as its own HTML file."""
from .layout import document, header, nav_link
from .mobile_nav import mobile_nav


def render_page(page, pages):
    links = "".join(nav_link(p, p is page, f'href="{p.filename}"') for p in pages)
    head = header(links, 'href="index.html"')
    return document(page.title, head, page.body, mobile_nav(pages, page))
