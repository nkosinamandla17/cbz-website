from ..components import band, button, listgrid, phero
from ..icons import icon
from ..images import IMG
from ..links import CBZ_TOUCH, OPEN_ACCOUNT
from ..page import Page

BODY = phero("Banking",
  "Banking built<br>around your life",
  "From everyday accounts to loans, cards and digital banking. CBZ Bank is a registered commercial bank and the flagship of the CBZ group.",
  "Open Account",OPEN_ACCOUNT,IMG['woman_phone'],"Customer banking on a mobile phone") + \
  listgrid("Accounts for every stage","Personal and business accounts, with online applications.",[
    ("credit-card","Current Account","No minimum balance, a cheque book, an ATM card for the CBZ and Zimswitch networks, and access to overdrafts and loans."),
    ("piggy-bank","Savings Account","Deposit and withdraw when it suits you and earn tiered interest, paid half-yearly."),
    ("smartphone","SmartCash Account","Open in about five minutes with your ID at any CBZ branch or agent. No minimum balance."),
    ("house","CashPlus Accounts","Goal-based saving: Individual, Housing, Business, Junior and Teen accounts."),
    ("plane","Diaspora Account","For Zimbabweans living abroad. Apply online with your ID and proof of residence."),
    ("building-2","Corporate Account","Internet banking, point of sale, credit facilities and interest on your balance."),
  ]) + \
  listgrid("Loans &amp; borrowing","Finance for individuals, groups and businesses.",[
    ("banknote","Salary-Based Loan","For personal needs, repaid monthly by salary deduction over up to 24 months."),
    ("briefcase","SME Loan","Working capital and capital expenditure, repaid monthly over up to 12 months."),
    ("package","Order Finance","Working capital to fulfil an order, repaid in a single payment."),
    ("landmark","Commercial Mortgages","Buy, build or improve commercial and industrial property."),
    ("users","Group Loan","Working capital and capital expenditure for groups who borrow together."),
    ("file-text","Letter of Credit","The bank undertakes to pay your supplier once the agreed documents are presented."),
  ]) + \
f"""<section class="wrap">
  <div class="panel">
    <div class="panel-head">
      <div class="l"><h2>Digital banking &amp; card services</h2></div>
      <div class="r"><p>CBZ Touch, Internet Banking, the VISA Gold Card, agency banking, SMS alerts and e-statements.</p>
      {button("Get CBZ Touch",CBZ_TOUCH,"btn-dark")}</div>
    </div>
    <div class="features4">
      <div class="feat"><span class="ic">{icon("smartphone")}</span><h4>CBZ Touch Mobile Banking</h4><p>Bank from anywhere, at any time.</p></div>
      <div class="feat"><span class="ic">{icon("credit-card")}</span><h4>VISA Gold Card</h4><p>A pre-funded debit card for local and international use.</p></div>
      <div class="feat"><span class="ic">{icon("qr-code")}</span><h4>CBZ Pay</h4><p>Pay by QR code or *230#, without a physical card.</p></div>
      <div class="feat"><span class="ic">{icon("message-circle")}</span><h4>CBZ Smart Key</h4><p>A phone keyboard for airtime and transfers without leaving your social apps.</p></div>
    </div>
  </div>
</section>""" + \
  band("Open your CBZ account online today","Have your ID and proof of residence ready, and start banking with a partner you can trust.","Start Now",OPEN_ACCOUNT)

PAGE = Page("banking.html","Banking — CBZ Holdings","Banking",BODY)
