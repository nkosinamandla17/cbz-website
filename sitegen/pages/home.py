from ..components import band, button, photo
from ..icons import icon
from ..images import IMG
from ..links import OPEN_ACCOUNT
from ..page import Page


def feature(icon_name,title,text):
    return f'      <div class="feat"><span class="ic">{icon(icon_name)}</span><h4>{title}</h4><p>{text}</p></div>\n'


def service(img,alt,title,text):
    return f'    <div class="rcard">{photo(img, alt, "art")}<h3>{title}</h3><p>{text}</p></div>\n'


def reason(icon_name,text):
    return f'        <div class="fitem"><span class="n">{icon(icon_name)}</span> {text}</div>\n'


FEATURES = (
    feature("qr-code","Pay by phone with CBZ Pay","Scan a QR code or dial *230# to pay from your linked Visa account.")
  + feature("smartphone","CBZ Touch mobile banking","Balances, transfers, bill payments and school fees from your phone.")
  + feature("banknote","Cardless withdrawals","Use a One Time Password at a CBZ ATM or agent. No card needed.")
  + feature("monitor","Internet Banking","Statements, internal and external transfers, and utility payments online.")
)

SERVICES = (
    service(IMG['cheque'],"Signing a cheque","Business and personal accounts","Current, Savings, SmartCash, SimpleSaver, CashPlus and Corporate accounts, with access through CBZ Touch and internet banking.")
  + service(IMG['savings'],"Customer using a phone at a desk","Start small with SimpleSaver","Open with a copy of your ID and a deposit of at least US$2. No maintenance fee and no minimum salary.")
  + service(IMG['mobile_banking'],"Customer banking on a tablet","Your accounts on CBZ Touch","Check balances, request mini statements, and block or unblock your debit card online.")
  + service(IMG['send_money'],"Customer receiving money on a phone","Send money with CBZ Remit","Send and receive USD and ZAR within Zimbabwe, whether or not you hold a CBZ account.")
)

REASONS = (
    reason("map-pin","40 branches nationwide")
  + reason("smartphone","CBZ Touch app")
  + reason("credit-card","VISA Gold Card")
  + reason("shield-check","Insurance and life cover")
  + reason("trending-up","Investments with Datvest")
)

BODY = f"""<section class="wrap" style="padding-top:8px">
  <div class="hero">
    <div>
      <h1>A Modern Bank For<br>A Modern Zimbabwe</h1>
      <p class="lead">CBZ Holdings brings banking, insurance, investments, agro-business and property services together in one group. Your partner for success.</p>
      {button("Explore More","banking.html")}
      <div class="partners">
        <span class="b">CBZ Bank</span><span>CBZ Life</span><span class="b">Datvest</span><span>CBZ Capital</span><span class="b">Red Sphere Finance</span>
      </div>
    </div>
    {photo(IMG['family'], "A smiling family outdoors", "hero-photo")}
  </div>
</section>

<section class="wrap">
  <div class="panel">
    <div class="panel-head">
      <div class="l"><h2>Banking that works wherever you are</h2></div>
      <div class="r"><p>Manage your accounts, pay bills and send money from your phone or computer, or visit any CBZ branch or agent.</p>
        {button("Explore Banking","banking.html","btn-dark")}</div>
    </div>
    <div class="features4">
{FEATURES}    </div>
  </div>
</section>

<section class="wrap">
  <div class="sec-head"><h2>Everyday banking services in one place</h2></div>
  <div class="rail">
{SERVICES}  </div>
</section>

<section class="wrap">
  <div class="dist">
    <div>
      <h2>A financial group <span class="toggle">Since 1980 <span class="sw"></span></span><br>you can <span class="red">bank</span> <span class="navy">on</span></h2>
      <p class="sub">CBZ began as a bank in 1980, and CBZ Holdings has operated since 2005. Today it is a diversified, listed financial services group covering banking, insurance, investments, microfinance, agro-business and property.</p>
      <div class="flist">
{REASONS}      </div>
    </div>
    {photo(IMG['piggy_bank'], "A mother and daughter saving coins in a piggy bank", "side")}
  </div>
</section>
""" + band("Ready to bank on a seasoned partner?","Open an account online, or call our contact centre Toll-Free on 460/1. Together, we accomplish more.","Open Account",OPEN_ACCOUNT)

PAGE = Page("index.html","CBZ Holdings — Your Partner For Success","Home",BODY)
