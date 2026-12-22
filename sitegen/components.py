"""Reusable HTML section builders."""
from .icons import icon


def link(href):
    """href attribute; links to other sites open in a new tab."""
    new_tab = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
    return f'href="{href}"{new_tab}'


def button(text, href, style="btn-red"):
    return f'<a {link(href)} class="btn {style}">{text} <span class="ico">{icon("arrow-up-right")}</span></a>'


def photo(src, alt, cls=""):
    return f'<img class="photo {cls}" src="{src}" alt="{alt}" />'


def phero(kick,title,text,cta_txt,cta_href,img,alt):
    return f"""<section class="wrap">
  <div class="phero">
    <div>
      <span class="kick">{kick}</span>
      <h1>{title}</h1>
      <p>{text}</p>
      {button(cta_txt, cta_href)}
    </div>
    {photo(img, alt, "pv")}
  </div>
</section>"""


def band(title,text,cta_txt,cta_href):
    return f"""<section class="wrap">
  <div class="band"><div class="blob b1"></div><div class="blob b2"></div>
    <div><h2>{title}</h2><p>{text}</p></div>
    {button(cta_txt, cta_href)}
  </div>
</section>"""


def listgrid(heading,intro,items):
    cards=""
    for i,(icon_name,h,p) in enumerate(items):
        alt=" alt" if i%2 else ""
        cards+=f"""    <div class="lcard{alt}"><div class="ic">{icon(icon_name)}</div><h4>{h}</h4><p>{p}</p></div>
"""
    return f"""<section class="wrap">
  <div class="sec-head"><h2>{heading}</h2><p>{intro}</p></div>
  <div class="listgrid">
{cards}  </div>
</section>"""


def stats(items):
    s=""
    for b,l in items:
        s+=f'    <div class="stat"><b>{b}</b><span>{l}</span></div>\n'
    return f'<section class="wrap"><div class="stats">\n{s}</div></section>'


def wide_photo(heading,intro,src,alt):
    return f"""<section class="wrap">
  <div class="sec-head"><h2>{heading}</h2><p>{intro}</p></div>
  {photo(src, alt, "wide")}
</section>"""


def post(cat,title,excerpt,meta,img,href):
    return f"""    <a class="post" {link(href)}><div class="ph"><img src="{img}" alt="" /><span class="cat">{cat}</span></div>
      <div class="body"><h3>{title}</h3><p>{excerpt}</p><div class="meta">{meta}</div></div></a>
"""
