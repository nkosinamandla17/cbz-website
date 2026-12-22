from ..components import band, listgrid, phero
from ..images import IMG
from ..page import Page

BODY = phero("Insurance",
  "Worry not.<br>We've got you covered.",
  "CBZ Insurance covers your home, vehicle, business and farm. CBZ Life looks after life cover, education and retirement savings.",
  "Get a Quote","about.html#contact",IMG['insurance'],"A relaxed customer at a desk") + \
  listgrid("General insurance","Short-term cover from CBZ Insurance, licensed by the Insurance and Pensions Commission (IPEC).",[
    ("car","Motor Vehicle Insurance","Cover for damage to your vehicle, third-party property and injury, and passenger liability."),
    ("building-2","Commercial Property Cover","Buildings and contents, business interruption, theft and loss of profits."),
    ("house","Home &amp; Contents","Your home, household contents and portable personal effects."),
    ("anchor","Marine Cargo &amp; Hull","Vessels, and goods in transit by road, rail or air."),
    ("heart-pulse","Health &amp; Accident","Compensation for accidental death, disability and related medical expenses."),
    ("sprout","Agro Insurance","Crops, livestock, farm buildings, plant and equipment."),
  ]) + \
  listgrid("Life &amp; pensions","Long-term cover and savings from CBZ Life, established in 2010.",[
    ("users","Group Life Assurance","Pays 2 to 3 times annual salary to the family of an employee who dies in service."),
    ("graduation-cap","Guaranteed Education Plan","Save from US$10 a month. If a parent dies after six months of contributions, CBZ Life takes over the payments."),
    ("piggy-bank","Individual Pension Plan","Top up your employer and NSSA pension, from $20 a month."),
    ("shield-check","Credit Life Cover","For lenders: settles the outstanding loan if a borrower dies or is disabled."),
    ("trending-up","Smoothed Bonus Guaranteed Fund","A pooled fund for pension schemes that smooths returns from year to year."),
    ("umbrella","Comfortsure","A renewable funeral policy with optional grocery, school fees and tombstone benefits."),
  ]) + \
  band("Not sure which cover you need?","CBZ Risk Advisory Services reviews insurance portfolios and advises on claims, estate planning and employee benefits.","Talk to an Advisor","about.html#contact")

PAGE = Page("insurance.html","Insurance — CBZ Holdings","Insurance",BODY)
