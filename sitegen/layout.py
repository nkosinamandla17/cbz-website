"""Page shell shared by the multi-page and single-file sites."""
from pathlib import Path

from .components import link
from .icons import icon
from .images import LOGO_MARK
from .links import BRANCHES, INTERNET_BANKING, INVESTOR_RELATIONS, NEWS, SOCIALS

ASSETS = Path(__file__).parent / "assets"


def load_asset(name):
    # The leading newline puts the content on its own line after the opening tag.
    return "\n" + (ASSETS / name).read_text(encoding="utf-8")


def script(name):
    return f"\n<script>{load_asset(name)}</script>\n"


def nav_link(page, active, attrs):
    cls = ' class="active"' if active else ""
    return f"      <a {attrs}{cls}>{page.label}</a>\n"


def header(links, brand_attrs):
    return f"""<header>
  <div class="wrap nav">
    <a {brand_attrs} class="brand"><img class="logo-mark" src="{LOGO_MARK}" alt="CBZ" /> Holdings</a>
    <nav class="menu">
{links}    </nav>
    <div class="nav-right">
      <span class="search">{icon("search")}</span>
      <a {link(INTERNET_BANKING)} class="signin">Internet Banking</a>
    </div>
  </div>
</header>"""


SOCIAL_LINKS = "".join(
    f'<a {link(url)} aria-label="{name}" title="{name}">{icon("brand-" + slug)}</a>' for slug, name, url in SOCIALS
)

FOOTER = f"""<footer>
  <div class="foot-body">
    <div class="wrap">
      <div class="foot-grid">
        <div class="foot-brand">
          <img class="logo-mark" src="{LOGO_MARK}" alt="CBZ" />
          <p>Your partner for success. Banking, insurance, investments, agro-business and property services in one group.</p>
        </div>
        <div class="foot-col">
          <h4>Quick Access</h4>
          <ul>
            <li><a href="about.html">About Us</a></li>
            <li><a href="banking.html">Banking</a></li>
            <li><a {link(NEWS)}>Group News</a></li>
            <li><a {link(INVESTOR_RELATIONS)}>Investor Relations</a></li>
          </ul>
        </div>
        <div class="foot-col">
          <h4 aria-hidden="true">&nbsp;</h4>
          <ul>
            <li><a {link(BRANCHES)}>Branches</a></li>
            <li><a href="blog.html">Blog</a></li>
            <li><a href="properties.html">Properties</a></li>
            <li><a href="about.html#contact">Contact Us</a></li>
          </ul>
        </div>
      </div>
      <div class="foot-cols2" style="margin-top:20px">
        <div></div>
        <div class="news">
          <h4>To know the latest news and updates, enter your email so that we can contact you</h4>
          <form class="subscribe" onsubmit="return false">
            <input type="email" placeholder="Enter Email Address" aria-label="Email address" autocomplete="email" inputmode="email" />
            <button type="submit">Subscribe</button>
          </form>
          <div class="contact-row">Contact Us :
            <div class="socials">
              {SOCIAL_LINKS}
            </div>
          </div>
        </div>
      </div>
      <div class="checker"></div>
    </div>
  </div>
  <div class="copy">Copyright &copy; 2026 CBZ Holdings. All Rights Reserved. &nbsp;A Member of the Deposit Protection Scheme.</div>
</footer>"""


CASE_STUDY_URL = "https://nkosi-portfolio-repo.vercel.app/cbz-case-study.html"

CASE_STUDY_LINK = f"""<a class="case-study" href="{CASE_STUDY_URL}" target="_blank" rel="noopener" aria-label="Read the UX case study for this redesign (opens in a new tab)">
  <small>Concept redesign</small>UX case study<b aria-hidden="true">&#8599;</b>
</a>"""


def document(title, header_html, body, mobile_nav_html, script_html="", extra_css=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
<title>{title}</title>
<link rel="icon" type="image/png" href="{LOGO_MARK}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>{load_asset("site.css")}{load_asset("mobile.css")}{load_asset("case-study.css")}{extra_css}</style>
</head>
<body>
{header_html}
{body}
{FOOTER}
{CASE_STUDY_LINK}
{mobile_nav_html}
{script("nav.js")}{script_html}
</body>
</html>"""
