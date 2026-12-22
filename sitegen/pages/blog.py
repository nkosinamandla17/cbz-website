from ..components import band, phero, post
from ..images import IMG
from ..links import BLOG, CBZ, NEWS
from ..page import Page

POSTS = (
    post("Group News","CBZ Holdings Q3 2026 trading update","Profit after tax reached ZWG1.12 billion for the nine months to 30 September 2026, with total income up 8.7% year-on-year.","15 November 2026",IMG['markets'],f"{CBZ}/cbz-holdings-limited-q3-2026-trading-update/")
  + post("Group News","Grievances and complaint handling procedure","How stakeholders can raise a complaint with CBZ, and how it is handled.","11 September 2026",IMG['advisor'],f"{CBZ}/cbz-stakeholder-grievances-and-complaint-handling-procedure/")
  + post("Investor Relations","CBZ Integrated Annual Report 2025","The integrated annual report for the year ended 31 December 2025.","23 June 2026",IMG['charts'],f"{CBZ}/cbz-integrated-annual-report-2025/")
  + post("Agriculture Matters","Weathering the Winter","Tips and techniques for successful wheat farming, from choosing a variety to insuring the crop.","19 May 2023",IMG['wheat_field'],f"{CBZ}/weathering-the-winter/")
  + post("Money Matters","Sending and receiving money internationally, what are your options?","The need to move money across borders keeps growing. A look at the choices available.","7 July 2022",IMG['send_money'],f"{CBZ}/sending-and-receiving-money-internationally-what-are-your-options/")
  + post("Insurance Matters","Personal Possessions Insurance, is it really worth considering?","What personal effects cover does, and how it differs from home insurance.","8 June 2022",IMG['personal_effects'],f"{CBZ}/personal-possessions-insurance-is-it-really-worth-considering/")
)

BODY = phero("Blog",
  "Insights to help<br>you get ahead",
  "News, guides and commentary across money, investments, agriculture and insurance from the CBZ team.",
  "Visit the CBZ Blog",BLOG,IMG['internet_banking'],"A person using online banking on a laptop") + \
f"""<section class="wrap">
  <div class="sec-head"><h2>Latest articles</h2><p>Group news, Agriculture Matters, Money Matters and Insurance Matters</p></div>
  <div class="bloggrid">
{POSTS}  </div>
</section>""" + \
  band("Keep up with CBZ","Trading updates, notices and community news from across the group.","Read CBZ News",NEWS)

PAGE = Page("blog.html","Blog — CBZ Holdings","Blog",BODY)
