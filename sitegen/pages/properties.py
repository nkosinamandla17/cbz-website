from ..components import band, listgrid, phero, wide_photo
from ..images import IMG
from ..links import PROPERTY_LISTINGS
from ..page import Page

BODY = phero("Properties",
  "Considering selling<br>or leasing property?",
  "CBZ Properties develops, manages, values and sells residential and business property.",
  "View Listings",PROPERTY_LISTINGS,IMG['home_exterior'],"A white family home with a porch") + \
  listgrid("Residential stands","Serviced low-density stands from CBZ Bank's housing projects. Contact us for availability.",[
    ("map-pin","Gateway City, Mutare","Stands of 1,531 to 3,846 m&sup2;, 7 km south-east of the Mutare CBD. Fully serviced and ready for title."),
    ("map-pin","Mtausi Park, Gweru","Serviced stands averaging 2,000 m&sup2;, 6 km from Midlands State University."),
    ("key-round","Mortgage Finance","Private, employer-assisted, commercial and diaspora mortgages through CBZ Bank."),
  ]) + \
  wide_photo("Property, professionally managed","From first viewing to transfer and registration.",IMG['houses'],"A row of modern houses") + \
  listgrid("Full property services","Everything from development to valuation, under one roof.",[
    ("hard-hat","Property Development","Residential and business projects, from site selection to completion."),
    ("handshake","Management &amp; Sales","Sales, tenant search, lease management, rent collection and maintenance."),
    ("chart-column","Asset Management","Strategies to get the most value from property holdings."),
    ("wrench","Facilities Management","Day-to-day management of buildings, guided by an asset plan."),
    ("ruler","Valuations &amp; Research","Valuations of land, fixed and movable assets, and plant and machinery."),
    ("clipboard-check","Project Management","Facility planning, cost management and development management."),
  ]) + \
  band("Considering selling or leasing your property?","Our team can guide you from the first viewing through to final registration.","Contact Us","about.html#contact")

PAGE = Page("properties.html","Properties — CBZ Holdings","Properties",BODY)
