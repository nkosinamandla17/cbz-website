from ..components import band, listgrid, phero, wide_photo
from ..images import IMG
from ..links import AGRO_APPLICATION
from ..page import Page

BODY = phero("Agro-Business",
  "We help you<br>achieve your goals",
  "CBZ Agro-Yield supports maize and soya farmers with contract farming, inputs, crop insurance and agronomy support. #StrengtheningPartnerships",
  "Apply Now",AGRO_APPLICATION,IMG['agro_yield'],"Two farmers with a laptop in a green field") + \
  listgrid("Farming, financed &amp; supported","From registration to harvest.",[
    ("sprout","Contract Farming","Seasonal contracts for maize and soya. Farmers with irrigation are prioritised."),
    ("handshake","Input Partners","Inputs come from suppliers vetted by CBZ Agro-Yield."),
    ("shield-check","Agro Insurance","Cover for crops, livestock, farm buildings and equipment."),
    ("building-2","Corporate Application","For companies registered with AGRITEX that can show access to land."),
    ("user","Individual Application","New farmers register with AGRITEX first, then sign up with CBZ Agro-Yield."),
    ("circle-help","AgroYield FAQs","Help with statements, loan clearance and contracting."),
  ]) + \
  wide_photo("A partner in every field","Working with farmers across Zimbabwe.",IMG['tractor'],"A tractor working a field") + \
  band("Grow with #StrengtheningPartnerships","Apply to CBZ Agro-Yield. You will need a CBZ Bank account, with any past season loans cleared.","Apply Now",AGRO_APPLICATION)

PAGE = Page("agro.html","Agro-Business — CBZ Holdings","Agro",BODY)
