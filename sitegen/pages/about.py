from ..components import band, link, listgrid, phero, stats
from ..icons import icon
from ..images import IMG
from ..links import CALL, OPEN_ACCOUNT, WHATSAPP
from ..page import Page

BODY = phero("About Us",
  "Bank on a<br>seasoned partner",
  "CBZ was established in 1980 and has grown into a diversified, listed financial services group: banking, insurance, investments, microfinance, agro-business and property.",
  "Contact Us","#contact",IMG['cbz_reception'],"CBZ Holdings staff at a reception desk") + \
  stats([("1980","Established"),("40","Branches nationwide"),("ZWG56.8bn","Total assets, 30 September 2026"),("ZWG42.7bn","Customer deposits, 30 September 2026")]) + \
  listgrid("Our group companies","One group, a complete range of financial services.",[
    ("landmark","CBZ Bank","Personal, corporate and merchant banking, treasury and trade finance."),
    ("shield-check","CBZ Insurance","Short-term insurance for individuals, businesses and farms."),
    ("heart-pulse","CBZ Life","Life assurance, education and retirement savings."),
    ("trending-up","Datvest","Asset management for pension funds, companies and individuals."),
    ("briefcase","CBZ Capital","Structuring, capital raising and strategic partnerships."),
    ("wallet","Red Sphere Finance","Microfinance for SMEs, civil servants and smallholder farmers."),
    ("clipboard-check","CBZ Risk Advisory Services","Insurance reviews, risk management, claims and estate planning."),
    ("sprout","CBZ Agro-Yield","Contract farming and support for maize and soya farmers."),
    ("building-2","CBZ Properties","Property development, sales, management and valuations."),
  ]) + \
f"""<section class="wrap" id="contact">
  <div class="cgrid">
    <div>
      <div class="sec-head" style="margin-bottom:22px"><h2>Get in touch</h2></div>
      <div class="cbox"><h4>Contact Centre</h4><p>Call <a href="{CALL}"><b>+263 8677 004050</b></a> &middot; Toll-Free <b>460/1</b><br>WhatsApp <a {link(WHATSAPP)}><b>+263 774 460 460</b></a><br>Email <a href="mailto:contactcentre@cbz.co.zw"><b>contactcentre@cbz.co.zw</b></a></p></div>
      <div class="cbox"><h4>CBZ Head Office</h4><p>5 Campbell Road, Pomona, Borrowdale, Harare, Zimbabwe<br>Phone: +263 (242) 748050-75, 780880-4, 798915, 756233-5</p></div>
      <div class="cbox"><h4>CBZ Bank Headquarters</h4><p>3rd Floor, Union House, 60 Kwame Nkrumah, Harare<br>P.O. Box 3313, Harare</p></div>
    </div>
    <form class="cform" onsubmit="return false">
      <h3>Write to us</h3><p>Send us a message and our team will get back to you.</p>
      <label for="c-name">Full name</label><input id="c-name" type="text" autocomplete="name" placeholder="First and last name" />
      <label for="c-email">Email address</label><input id="c-email" type="email" autocomplete="email" inputmode="email" placeholder="you@example.com" />
      <label for="c-phone">Phone</label><input id="c-phone" type="tel" autocomplete="tel" inputmode="tel" placeholder="+263 ..." />
      <label for="c-msg">Your message</label><textarea id="c-msg" rows="4" placeholder="How can we help?"></textarea>
      <div style="margin-top:22px"><button type="submit" class="btn btn-red">Send Message <span class="ico">{icon("arrow-up-right")}</span></button></div>
    </form>
  </div>
</section>""" + \
  band("Together, we accomplish more","Open an account online, get a quote, or visit your nearest branch.","Open Account",OPEN_ACCOUNT)

PAGE = Page("about.html","About &amp; Contact — CBZ Holdings","About",BODY)
