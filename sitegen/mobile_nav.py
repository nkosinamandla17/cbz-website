"""Thumb-zone navigation for phones and tablets: a bottom tab bar and a slide-up menu."""
from .components import link
from .icons import icon
from .links import CALL, INTERNET_BANKING, OPEN_ACCOUNT, WHATSAPP

CONTACT = "about.html#contact"

PAGE_ICONS = {
  "home": "house",
  "banking": "landmark",
  "insurance": "umbrella",
  "investments": "trending-up",
  "agro": "sprout",
  "properties": "building-2",
  "blog": "newspaper",
  "about": "info",
}


def _page_link(page, active):
    current = ' class="active" aria-current="page"' if active else ""
    return f'<a href="{page.filename}" data-page="{page.id}"{current}>{icon(PAGE_ICONS[page.id])}<span>{page.label}</span></a>'


def mobile_nav(pages, active):
    by_id = {p.id: p for p in pages}
    tab = lambda page_id: _page_link(by_id[page_id], by_id[page_id] is active)
    all_pages = "\n".join(f"      {_page_link(p, p is active)}" for p in pages)
    # The sheet reads top to bottom as least to most reachable: key actions sit nearest the thumb.
    return f"""<nav class="tabbar" aria-label="Main">
  {tab("home")}
  {tab("banking")}
  <a {link(OPEN_ACCOUNT)} class="tab-main"><b>{icon("user-plus")}</b><span>Open Account</span></a>
  <a href="{CONTACT}">{icon("phone")}<span>Contact</span></a>
  <button type="button" id="menu-open" aria-haspopup="dialog" aria-controls="menu-sheet">{icon("menu")}<span>Menu</span></button>
</nav>
<dialog class="sheet" id="menu-sheet" aria-label="Menu">
  <div class="sheet-in">
    <nav class="sheet-pages" aria-label="All pages">
{all_pages}
    </nav>
    <div class="sheet-actions">
      <a href="{CALL}">{icon("phone")}<span>Call us</span></a>
      <a {link(WHATSAPP)}>{icon("brand-whatsapp")}<span>WhatsApp</span></a>
      <a {link(INTERNET_BANKING)} class="primary">{icon("log-in")}<span>Internet Banking</span></a>
    </div>
    <button type="button" class="sheet-close" id="menu-close">{icon("x")}<span>Close</span></button>
  </div>
</dialog>"""
