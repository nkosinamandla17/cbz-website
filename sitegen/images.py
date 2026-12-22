"""Photography used across the site, sourced from www.cbz.co.zw and stored in images/."""


def _img(name):
    return f"images/{name}"


LOGO_MARK = _img("cbz-mark.png")

IMG = {
  'family':           _img('family.jpg'),
  'woman_phone':      _img('woman-phone.jpg'),
  'insurance':        _img('insurance.jpg'),
  'agro_yield':       _img('agro-yield.jpg'),
  'home_exterior':    _img('home-exterior.jpg'),
  'datvest':          _img('datvest.jpg'),
  'cbz_reception':    _img('cbz-reception.jpg'),
  'cheque':           _img('cheque.jpg'),
  'savings':          _img('savings.jpg'),
  'piggy_bank':       _img('piggy-bank.jpg'),
  'mobile_banking':   _img('mobile-banking.jpg'),
  'internet_banking': _img('internet-banking.jpg'),
  'send_money':       _img('send-money.jpg'),
  'tractor':          _img('tractor.jpg'),
  'houses':           _img('houses.jpg'),
  'wheat_field':      _img('wheat-field.jpg'),
  'personal_effects': _img('personal-effects.jpg'),
  'markets':          _img('markets.jpg'),
  'charts':           _img('charts.jpg'),
  'advisor':          _img('advisor.jpg'),
}
