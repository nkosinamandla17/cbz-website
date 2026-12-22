"""Renders every page into one self-contained, hash-routed HTML file."""
import base64
import re
from pathlib import Path

from .layout import document, header, load_asset, nav_link, script
from .mobile_nav import mobile_nav


ROOT = Path(__file__).resolve().parent.parent


def _embed_images(html):
    """Inline images/ files as data URIs so the file works on its own."""
    def data_uri(match):
        path = ROOT / match[0]
        mime = "image/png" if path.suffix == ".png" else "image/jpeg"
        return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"
    return re.sub(r"images/[\w-]+\.(?:png|jpg)", data_uri, html)


def _route(page_id):
    return f'href="#{page_id}" data-page="{page_id}"'


def render_spa(pages):
    home = pages[0]
    links = "".join(nav_link(p, p is home, _route(p.id)) for p in pages)
    head = header(links, _route("home"))
    mains = ""
    for p in pages:
        active = " active" if p is home else ""
        mains += f'<main class="page{active}" data-page="{p.id}">\n{p.body}\n</main>\n'
    return _embed_images(document(home.title, head, mains, mobile_nav(pages, home), script("spa.js"), load_asset("spa.css")))
