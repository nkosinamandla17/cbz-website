from ..components import band, listgrid, phero, stats
from ..images import IMG
from ..page import Page

BODY = phero("Investments",
  "Diversify your<br>investment portfolio",
  "Datvest, the group's asset manager, offers money market investments, unit trusts, equities and the Datvest Modified Consumer Staples Exchange Traded Fund.",
  "Start Investing","about.html#contact",IMG['datvest'],"An investment professional at a desk") + \
  stats([("1990","Datvest's beginnings"),("3","CBZ unit trust funds"),("14&ndash;90","Day money market terms"),("SECZ","Registered asset manager")]) + \
  listgrid("Datvest: asset management","For pension funds, companies and individual investors.",[
    ("circle-dollar-sign","Money Market","Short-term investments over 14, 30, 60 or 90 days."),
    ("chart-pie","Unit Trusts","General Equity, Specialist Equity and High Income funds."),
    ("chart-column","Consumer Staples ETF","The Datvest Modified Consumer Staples Exchange Traded Fund."),
    ("trending-up","Equities Portfolio","A managed selection of listed blue-chip shares."),
    ("landmark","Fund Management","Pension fund portfolios managed to an agreed policy and benchmark."),
    ("layers","Alternative Investments","Advice on real estate and private equity exposure."),
  ]) + \
  listgrid("CBZ Capital: advisory","Structuring and participating in strategic transactions for clients.",[
    ("briefcase","Structuring","Transactions across debt, mezzanine and equity."),
    ("circle-dollar-sign","Capital Raising","Financing arranged for your organisation."),
    ("handshake","Strategic Partnerships","Working alongside clients as a partner and advisor."),
  ]) + \
  listgrid("CBZ Bank: corporate services","Treasury, trade and custody services from CBZ Bank.",[
    ("arrow-left-right","Money Markets &amp; Foreign Exchange","Money market investments and foreign exchange dealing through Treasury."),
    ("receipt","Invoice Discounting","Draw cash against confirmed invoices over 30, 60 or 90 days."),
    ("vault","Custodial Services","Safekeeping, settlement and income collection for investors."),
  ]) + \
  band("Ready to diversify your portfolio?","Speak to our team about an investment approach that matches your goals.","Contact Us","about.html#contact")

PAGE = Page("investments.html","Investments — CBZ Holdings","Investments",BODY)
