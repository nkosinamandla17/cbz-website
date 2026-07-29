# -*- coding: utf-8 -*-
import os
OUT = os.path.dirname(os.path.abspath(__file__))

CSS = r"""
  :root{
    --bg:#EEEBE5;--panel:#ffffff;--ink:#151515;--ink-2:#2a2a2a;--muted:#8d8a84;
    --line:#e2ddd4;--red:#E4002B;--red-2:#c40025;--navy:#0B2A5B;--navy-2:#173d7a;
    --card:#141414;--radius:30px;
    /* spacing scale — 4px base, used for every margin/padding/gap so rhythm stays consistent
       tier 1 (4-12): text grouped inside one component
       tier 2 (16-24): between siblings in the same grid/list (cards, list items)
       tier 3 (32-40): between a heading and its content block
       tier 4 (48-64): between distinct sections */
    --sp-1:4px;--sp-2:8px;--sp-3:12px;--sp-4:16px;--sp-5:20px;--sp-6:24px;--sp-7:28px;
    --sp-8:32px;--sp-9:36px;--sp-10:40px;--sp-12:48px;--sp-14:56px;--sp-16:64px;--sp-20:80px;
  }
  *{box-sizing:border-box;margin:0;padding:0}
  html{scroll-behavior:smooth}
  body{font-family:'Inter',system-ui,sans-serif;background:var(--bg);color:var(--ink);-webkit-font-smoothing:antialiased;line-height:1.5}
  h1,h2,h3,h4,.display{font-family:'Space Grotesk',sans-serif;letter-spacing:-.02em;color:var(--ink)}
  a{text-decoration:none;color:inherit}
  .wrap{max-width:1200px;margin:0 auto;padding-left:var(--sp-7);padding-right:var(--sp-7)}
  .red{color:var(--red)}.navy{color:var(--navy)}
  /* buttons */
  .btn{display:inline-flex;align-items:center;gap:14px;font-family:'Space Grotesk',sans-serif;font-weight:600;font-size:15px;padding:8px 8px 8px 24px;border-radius:40px;border:none;cursor:pointer;transition:transform .15s ease,box-shadow .15s ease}
  .btn:hover{transform:translateY(-2px)}
  .btn .ico{width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:#fff;color:#141414;font-size:15px;flex:none}
  .btn-red{background:var(--red);color:#fff;box-shadow:0 10px 24px rgba(228,0,43,.28)}
  .btn-dark{background:var(--card);color:#fff}
  .btn-dark .ico{background:var(--red);color:#fff}
  .btn-ghost{background:#fff;border:1px solid #d4cfc4;color:var(--ink)}
  .btn-ghost .ico{background:var(--red);color:#fff}
  /* header */
  header{position:sticky;top:0;z-index:50;background:rgba(238,235,229,.82);backdrop-filter:blur(10px)}
  .nav{display:flex;align-items:center;justify-content:space-between;height:78px;gap:16px}
  .brand{display:flex;align-items:center;gap:12px;font-family:'Space Grotesk';font-weight:700;font-size:20px}
  .logo-mark{width:38px;height:38px;border-radius:50%;background:var(--red);display:grid;place-items:center;color:#fff;font-weight:700;font-size:13px;font-family:'Space Grotesk';letter-spacing:.02em;box-shadow:0 6px 16px rgba(228,0,43,.3)}
  .menu{display:flex;gap:var(--sp-6);align-items:center;font-size:15px;font-weight:500}
  .menu a{color:#3a3a3a;position:relative;white-space:nowrap}
  .menu a.active{color:var(--red)}
  .menu a.active::before{content:"•";position:absolute;left:-12px;color:var(--red)}
  .menu a:hover{color:var(--ink)}
  .nav-right{display:flex;align-items:center;gap:var(--sp-4)}
  .search{width:38px;height:38px;border-radius:50%;background:#fff;display:grid;place-items:center;color:#333}
  .signin{border:1px solid #cfcabf;border-radius:40px;padding:10px 20px;font-weight:600;font-size:14px;font-family:'Space Grotesk';background:#fff;transition:.15s;white-space:nowrap}
  .signin:hover{border-color:var(--red);color:var(--red)}
  /* hero (home) */
  .hero{display:grid;grid-template-columns:1.05fr .95fr;gap:var(--sp-6);align-items:center;padding:var(--sp-10) 0 var(--sp-8)}
  .hero h1{font-size:58px;line-height:1.03;font-weight:700}
  .hero p.lead{color:#5f5c56;max-width:430px;margin:var(--sp-6) 0 var(--sp-8);font-size:15px;line-height:1.7}
  .partners{display:flex;align-items:center;gap:var(--sp-8);margin-top:var(--sp-12);flex-wrap:wrap}
  .partners span{font-family:'Space Grotesk';font-weight:600;color:#9c988f;font-size:16px}
  .partners span.b{color:#4a4741;font-weight:700}
  .hero-visual{position:relative;height:440px}
  .bank-card{position:absolute;top:70px;left:90px;width:270px;height:170px;border-radius:20px;background:linear-gradient(150deg,#1d1d1d,#000);color:#fff;transform:rotate(20deg);box-shadow:0 30px 60px rgba(0,0,0,.35);padding:18px 20px;z-index:3}
  .bank-card .nm{font-family:'Space Grotesk';font-size:13px;color:#d9d9d9}
  .bank-card .num{position:absolute;bottom:44px;left:20px;font-family:'Space Grotesk';font-size:15px;letter-spacing:2px}
  .bank-card .exp{position:absolute;bottom:24px;left:20px;font-size:11px;color:#bdbdbd;letter-spacing:1px}
  .bank-card .chip{position:absolute;bottom:22px;right:20px;width:26px;height:20px;border-radius:4px;background:linear-gradient(135deg,#e8b84b,#b9862a)}
  .confetti{position:absolute;inset:0;z-index:1}
  .confetti i{position:absolute;width:16px;height:16px;border-radius:4px;display:block}
  .lime-tab{position:absolute;right:70px;top:120px;width:74px;height:70px;border-radius:16px;background:var(--red);z-index:0}
  /* page hero (interior) — same rhythm as .hero so home and interior pages feel like one system */
  .phero{display:grid;grid-template-columns:1.1fr .9fr;gap:var(--sp-6);align-items:center;padding:var(--sp-10) 0 var(--sp-8)}
  .phero .kick{display:inline-block;background:#fff;border:1px solid var(--line);border-radius:40px;padding:7px 16px;font-family:'Space Grotesk';font-weight:600;font-size:13px;color:var(--red);margin-bottom:var(--sp-4)}
  .phero h1{font-size:50px;line-height:1.05;font-weight:700}
  .phero p{color:#5f5c56;max-width:460px;margin:var(--sp-6) 0 var(--sp-8);font-size:15px;line-height:1.7}
  .phero .pv{background:var(--card);border-radius:34px;height:300px;position:relative;overflow:hidden;display:grid;place-items:center}
  .phero .pv .glow{position:absolute;width:200px;height:200px;border-radius:50%;background:var(--red);filter:blur(50px);opacity:.5;top:-40px;right:-30px}
  .phero .pv .glow2{position:absolute;width:180px;height:180px;border-radius:50%;background:var(--navy);filter:blur:60px;filter:blur(60px);opacity:.55;bottom:-40px;left:-20px}
  section{padding:var(--sp-8) 0}
  .sec-head{display:flex;align-items:flex-end;justify-content:space-between;margin-bottom:var(--sp-8);gap:var(--sp-5)}
  .sec-head h2{font-size:38px;line-height:1.12;font-weight:700;max-width:620px}
  .sec-head p{color:#6f6c66;font-size:14px;max-width:360px}
  /* panel */
  .panel{background:var(--panel);border-radius:38px;padding:var(--sp-12) var(--sp-14)}
  .panel-head{display:grid;grid-template-columns:1.1fr 1fr;gap:var(--sp-10);align-items:start}
  .panel-head h2{font-size:38px;line-height:1.12;font-weight:700}
  .panel-head .r p{color:#6f6c66;font-size:14px;line-height:1.7;margin-bottom:var(--sp-6)}
  .features4{display:grid;grid-template-columns:repeat(4,1fr);gap:var(--sp-6);margin-top:var(--sp-10)}
  .feat{border:1px solid var(--line);border-radius:22px;padding:var(--sp-6);min-height:180px;display:flex;flex-direction:column;gap:var(--sp-3);transition:.2s;background:#fff}
  .feat:hover{transform:translateY(-4px);box-shadow:0 18px 40px rgba(0,0,0,.06)}
  .feat .tag{font-family:'Space Grotesk';font-size:12px;color:var(--red);font-weight:600}
  .feat h4{font-size:16px;font-weight:600;line-height:1.35}
  .feat p{font-size:13px;color:#8b8880;line-height:1.6}
  .feat .art{margin-top:auto}
  /* rail */
  .arrows{display:flex;gap:var(--sp-3)}
  .arrows button{width:52px;height:44px;border-radius:40px;border:1px solid #d4cfc4;background:#fff;cursor:pointer;font-size:18px;display:grid;place-items:center;transition:.15s}
  .arrows button.on{background:var(--red);border-color:var(--red);color:#fff;width:64px}
  .arrows button:hover{border-color:var(--red)}
  .rail{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(340px,1fr);gap:var(--sp-6);overflow-x:auto;padding-bottom:var(--sp-2);scroll-snap-type:x mandatory}
  .rail::-webkit-scrollbar{height:0}
  .rcard{background:#fff;border:1px solid var(--line);border-radius:26px;padding:var(--sp-8) var(--sp-7);scroll-snap-align:start;min-height:270px;display:flex;flex-direction:column}
  .rcard h3{text-align:center;font-size:20px;font-weight:600;line-height:1.3}
  .rcard p{text-align:center;color:#8b8880;font-size:13px;line-height:1.7;margin-top:var(--sp-3)}
  .rcard .art{margin-top:auto;display:grid;place-items:center;padding-top:var(--sp-6)}
  /* list panel (services with checks) — same gap as .rail/.features4/.bloggrid/.stats: every card grid on the site shares one gap so the grids read as one family */
  .listgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--sp-6)}
  .lcard{background:#fff;border:1px solid var(--line);border-radius:22px;padding:var(--sp-6);transition:.2s}
  .lcard:hover{transform:translateY(-4px);box-shadow:0 18px 40px rgba(0,0,0,.06);border-color:#e7cdd3}
  .lcard .ic{width:44px;height:44px;border-radius:12px;background:#fbe6ea;color:var(--red);display:grid;place-items:center;font-size:20px;margin-bottom:var(--sp-4)}
  .lcard.alt .ic{background:#e7edf7;color:var(--navy)}
  .lcard h4{font-size:17px;font-weight:600;margin-bottom:var(--sp-2)}
  .lcard p{font-size:13px;color:#7d7a73;line-height:1.65}
  /* band — same padding as .panel: the two dark full-width blocks read as one component family */
  .band{background:var(--card);border-radius:38px;padding:var(--sp-12) var(--sp-14);color:#fff;display:grid;grid-template-columns:1.3fr auto;gap:var(--sp-8);align-items:center;position:relative;overflow:hidden}
  .band h2{color:#fff;font-size:34px;line-height:1.15;max-width:560px}
  .band p{color:#b9b9b9;font-size:14px;margin-top:var(--sp-4);max-width:520px}
  .band .blob{position:absolute;width:220px;height:220px;border-radius:50%;filter:blur(60px);opacity:.5}
  .band .b1{background:var(--red);right:120px;top:-60px}
  .band .b2{background:var(--navy);right:-40px;bottom:-70px}
  /* distinctive */
  .dist{display:grid;grid-template-columns:1fr 1fr;gap:var(--sp-8);align-items:center}
  .dist h2{font-size:40px;line-height:1.18;font-weight:700}
  .toggle{display:inline-flex;align-items:center;gap:9px;background:#fff;border:1px solid var(--line);border-radius:40px;padding:5px 6px 5px 16px;font-size:13px;font-weight:600;font-family:'Space Grotesk';vertical-align:middle;margin-right:6px}
  .toggle .sw{width:34px;height:19px;border-radius:20px;background:var(--red);position:relative}
  .toggle .sw::after{content:"";position:absolute;width:15px;height:15px;border-radius:50%;background:#fff;top:2px;right:2px}
  .dist .sub{color:#6f6c66;font-size:14px;line-height:1.7;margin:var(--sp-6) 0;max-width:440px}
  .flist{display:grid;grid-template-columns:1fr 1fr;gap:var(--sp-4) var(--sp-7);max-width:470px}
  .fitem{display:flex;align-items:center;gap:var(--sp-3);font-weight:600;font-size:15px}
  .fitem .n{width:26px;height:26px;border-radius:50%;background:var(--red);color:#fff;display:grid;place-items:center;font-size:12px;font-family:'Space Grotesk';flex:none}
  .orbit{display:grid;place-items:center}
  /* stats — same gap as every other card grid on the site */
  .stats{display:grid;grid-template-columns:repeat(4,1fr);gap:var(--sp-6)}
  .stat{background:#fff;border:1px solid var(--line);border-radius:22px;padding:var(--sp-7);text-align:center}
  .stat b{font-family:'Space Grotesk';font-size:40px;color:var(--red);display:block}
  .stat span{color:#7d7a73;font-size:13px}
  /* blog */
  .bloggrid{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--sp-6)}
  .post{background:#fff;border:1px solid var(--line);border-radius:24px;overflow:hidden;transition:.2s;display:flex;flex-direction:column}
  .post:hover{transform:translateY(-4px);box-shadow:0 18px 40px rgba(0,0,0,.06)}
  .post .ph{height:150px;position:relative;overflow:hidden}
  .post .ph .cat{position:absolute;left:var(--sp-4);top:var(--sp-4);background:#fff;border-radius:40px;padding:5px 14px;font-family:'Space Grotesk';font-weight:600;font-size:12px;color:var(--red)}
  .post .body{padding:var(--sp-6)}
  .post h3{font-size:18px;font-weight:600;line-height:1.3}
  .post p{color:#8b8880;font-size:13px;line-height:1.6;margin-top:var(--sp-2)}
  .post .meta{margin-top:var(--sp-4);font-size:12px;color:#a8a49b;font-family:'Space Grotesk'}
  /* contact */
  .cgrid{display:grid;grid-template-columns:1fr 1fr;gap:var(--sp-8)}
  .cbox{background:#fff;border:1px solid var(--line);border-radius:22px;padding:var(--sp-6);margin-bottom:var(--sp-4)}
  .cbox h4{font-size:16px;margin-bottom:var(--sp-2)}
  .cbox p{font-size:13px;color:#7d7a73;line-height:1.7}
  .cform{background:var(--card);border-radius:34px;padding:var(--sp-10);color:#fff}
  .cform h3{color:#fff;font-size:24px;margin-bottom:var(--sp-2)}
  .cform p{color:#b0b0b0;font-size:13px;margin-bottom:var(--sp-6)}
  .cform label{display:block;font-size:12px;color:#b0b0b0;margin:var(--sp-4) 0 var(--sp-2);font-family:'Space Grotesk'}
  .cform input,.cform textarea{width:100%;background:#1f1f1f;border:1px solid #2c2c2c;border-radius:14px;padding:var(--sp-3) var(--sp-4);color:#fff;font-family:inherit;font-size:14px;outline:none}
  .cform input:focus,.cform textarea:focus{border-color:var(--red)}
  /* footer */
  footer{position:relative;margin-top:var(--sp-10)}
  .foot-body{background:var(--card);color:#cfcfcf;border-top-left-radius:60px;border-top-right-radius:60px;padding:var(--sp-16) 0 0}
  .foot-grid{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:var(--sp-10)}
  .foot-brand .logo-mark{margin-bottom:var(--sp-5)}
  .foot-brand p{font-size:13px;color:#8f8f8f;line-height:1.8;max-width:230px}
  .foot-col h4{color:#fff;font-size:15px;margin-bottom:var(--sp-5);font-weight:600}
  .foot-col ul{list-style:none;display:grid;gap:var(--sp-3)}
  .foot-col a{color:#9a9a9a;font-size:14px}
  .foot-col a:hover{color:var(--red)}
  .foot-cols2{display:grid;grid-template-columns:1fr 1fr;gap:var(--sp-10)}
  .news h4{color:#fff;font-size:14px;font-weight:500;line-height:1.6;margin-bottom:var(--sp-5);max-width:300px}
  .subscribe{display:flex;background:#1f1f1f;border-radius:40px;padding:6px;max-width:360px}
  .subscribe input{flex:1;background:transparent;border:none;outline:none;color:#fff;padding:0 var(--sp-4);font-size:14px}
  .subscribe button{background:var(--red);color:#fff;border:none;border-radius:40px;padding:var(--sp-3) var(--sp-5);font-weight:600;font-family:'Space Grotesk';cursor:pointer}
  .contact-row{display:flex;align-items:center;gap:var(--sp-4);margin-top:var(--sp-8);font-size:14px;color:#9a9a9a}
  .socials{display:flex;gap:var(--sp-2)}
  .socials a{width:34px;height:34px;border-radius:50%;background:var(--navy);display:grid;place-items:center;color:#fff;font-size:13px}
  .socials a:hover{background:var(--red)}
  .checker{height:26px;margin-top:var(--sp-12);background-image:linear-gradient(45deg,#000 25%,transparent 25%),linear-gradient(-45deg,#000 25%,transparent 25%),linear-gradient(45deg,transparent 75%,#000 75%),linear-gradient(-45deg,transparent 75%,#000 75%);background-size:26px 26px;background-position:0 0,0 13px,13px -13px,-13px 0;background-color:#fff}
  .copy{background:var(--card);text-align:center;color:#8f8f8f;font-size:12px;padding:var(--sp-5) 0 var(--sp-7)}
  .copy a{color:#b7b7b7}
  @media(max-width:1000px){.menu{display:none}.search{display:none}}
  @media(max-width:900px){.hero,.panel-head,.dist,.foot-grid,.phero,.cgrid{grid-template-columns:1fr}.features4,.listgrid,.bloggrid,.stats{grid-template-columns:1fr 1fr}.hero h1{font-size:42px}.phero h1{font-size:36px}.hero-visual{height:320px}.foot-cols2{grid-template-columns:1fr}.band{grid-template-columns:1fr}}
  @media(max-width:560px){.features4,.flist,.listgrid,.bloggrid,.stats{grid-template-columns:1fr}.panel,.band{padding:var(--sp-8) var(--sp-6)}}
"""

SCRIPT = r"""
<script>
(function(){
  var box=document.getElementById('confetti');
  if(box){
    var cols=['#E4002B','#E4002B','#0B2A5B','#141414','#8f5be0','#C9F24D'];
    for(var i=0;i<42;i++){var s=document.createElement('i');
      s.style.top=(90+Math.random()*220)+'px';s.style.left=(70+Math.random()*240)+'px';
      var z=8+Math.random()*14;s.style.width=z+'px';s.style.height=z+'px';
      s.style.background=cols[Math.floor(Math.random()*cols.length)];
      s.style.opacity=(0.5+Math.random()*0.5).toFixed(2);
      s.style.transform='rotate('+(Math.random()*40-20)+'deg)';box.appendChild(s);}
  }
  var ring=document.getElementById('ring');
  if(ring){var cx=150,cy=150,d='';for(var a=0;a<360;a+=13){var r=95+(a%2?8:0);
    var x=cx+Math.cos(a*Math.PI/180)*r,y=cy+Math.sin(a*Math.PI/180)*r*0.82;
    d+='<circle cx="'+x.toFixed(1)+'" cy="'+y.toFixed(1)+'" r="2.4"/>';}ring.innerHTML=d;}
})();
</script>
"""

NAV = [
  ("index.html","Home"),
  ("banking.html","Banking"),
  ("insurance.html","Insurance"),
  ("investments.html","Investments"),
  ("agro.html","Agro"),
  ("properties.html","Properties"),
  ("blog.html","Blog"),
  ("about.html","About"),
]

# ---------- real stock photography (Unsplash, hotlinked, all verified 200) ----------
def _uh(photo_id, w=1200):
    return f"https://images.unsplash.com/photo-{photo_id}?auto=format&fit=crop&w={w}&q=80"

IMG = {
  'bank_facade':    _uh('1541354329998-f4d9a9f9297f'),   # classical bank building facade
  'card_payment':   _uh('1563013544-824ae1b704d3'),      # hand holding card at laptop
  'advisory':       _uh('1454165804606-c3d57bc86b40'),   # two colleagues consulting with laptops
  'stock_chart':    _uh('1611974789855-9c2a0a7236a3'),   # candlestick stock chart on screen
  'corn_field':     _uh('1625246333195-78d9c38ad449'),   # young maize/corn seedlings in soil
  'toy_house_keys': _uh('1560518883-ce09059eeffa'),      # model house with door keys
  'handshake':      _uh('1521791136064-7986c2920216'),   # business handshake
  'high_five':      _uh('1600880292203-757bb62b4baf'),   # colleagues celebrating, high five
  'editorial_desk': _uh('1520333789090-1afc82db536a'),   # person working on laptop and phone
  'house_dusk_tree':_uh('1600585154340-be6161a56a0c', 900), # modern architectural house at dusk
  'villa_pool':     _uh('1580587771525-78b9dba3b914', 900), # modern villa with pool
  'cabin_dusk':     _uh('1568605114967-8130f3a36994', 900), # timber cabin house lit up at dusk
  'suburban_house': _uh('1605276374104-dee2a0ed3cd6', 900), # brick suburban house exterior
  'living_room':    _uh('1600607687939-ce8a6c25118c'),   # modern living room interior
  'vineyard':       _uh('1523741543316-beb7fc7023d8', 900), # green crop rows across hills
  'crop_rows':      _uh('1560493676-04071c5f467b', 900), # aerial rows of a planted field
  'cattle_field':   _uh('1500595046743-cd271d694d30', 900), # cattle grazing at golden hour
  'money_desk':     _uh('1499750310107-5fef28a66643', 900), # laptop, coffee and notebook on desk
  'dashboard':      _uh('1560472354-b33ff0c44a43', 900), # analytics dashboard on screen
}

def header(active):
    links=""
    for href,label in NAV:
        cls=' class="active"' if label==active else ''
        links+=f'      <a href="{href}"{cls}>{label}</a>\n'
    return f"""<header>
  <div class="wrap nav">
    <a href="index.html" class="brand"><span class="logo-mark">CBZ</span> CBZ Holdings</a>
    <nav class="menu">
{links}    </nav>
    <div class="nav-right">
      <span class="search">&#9906;</span>
      <a href="#" class="signin">Internet Banking</a>
    </div>
  </div>
</header>"""

FOOTER = """<footer>
  <div class="foot-body">
    <div class="wrap">
      <div class="foot-grid">
        <div class="foot-brand">
          <div class="logo-mark">CBZ</div>
          <p>Your partner for success. A modern financial group offering advanced banking, insurance and investment services for your convenience.</p>
        </div>
        <div class="foot-col">
          <h4>Quick Access</h4>
          <ul>
            <li><a href="about.html">About Us</a></li>
            <li><a href="banking.html" style="color:var(--red)">Services</a></li>
            <li><a href="about.html">Careers</a></li>
            <li><a href="about.html">Investor Relations</a></li>
          </ul>
        </div>
        <div class="foot-col">
          <h4>&nbsp;</h4>
          <ul>
            <li><a href="about.html">Branches</a></li>
            <li><a href="blog.html">Blog</a></li>
            <li><a href="properties.html">Properties</a></li>
            <li><a href="about.html">Contact Us</a></li>
          </ul>
        </div>
      </div>
      <div class="foot-cols2" style="margin-top:20px">
        <div></div>
        <div class="news">
          <h4>To know the latest news and updates, enter your email so that we can contact you</h4>
          <form class="subscribe" onsubmit="return false">
            <input type="email" placeholder="Enter Email Address" aria-label="email" />
            <button type="submit">Subscribe</button>
          </form>
          <div class="contact-row">Contact Us :
            <div class="socials">
              <a href="#" title="Facebook">f</a><a href="#" title="WhatsApp">w</a>
              <a href="#" title="X">x</a><a href="#" title="Instagram">ig</a><a href="#" title="LinkedIn">in</a>
            </div>
          </div>
        </div>
      </div>
      <div class="checker"></div>
    </div>
  </div>
  <div class="copy">Copyright &copy; 2026 CBZ Holdings. All Rights Reserved. &nbsp;A Member of the Deposit Protection Scheme.</div>
</footer>"""

def page(fname,title,active,body):
    html=f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
{header(active)}
{body}
{FOOTER}
{SCRIPT}
</body>
</html>"""
    with open(os.path.join(OUT,fname),"w",encoding="utf-8") as f:
        f.write(html)
    print("wrote",fname,len(html),"bytes")

# ---------- reusable section builders ----------
def phero(kick,title,text,cta_txt,cta_href,img=None):
    if img:
        visual = f"""<div class="pv" style="background-image:linear-gradient(180deg,rgba(10,10,10,.08),rgba(10,10,10,.6)),url('{img}');background-size:cover;background-position:center"><div class="glow"></div><div class="glow2"></div></div>"""
    else:
        visual = """<div class="pv"><div class="glow"></div><div class="glow2"></div>
      <svg width="220" height="180" viewBox="0 0 220 180">
        <rect x="30" y="46" width="150" height="92" rx="14" fill="#000" stroke="#333"/>
        <rect x="30" y="46" width="150" height="24" rx="14" fill="#E4002B" opacity=".9"/>
        <rect x="46" y="96" width="70" height="8" rx="4" fill="#5a5a5a"/>
        <rect x="46" y="112" width="46" height="8" rx="4" fill="#3a3a3a"/>
        <rect x="150" y="106" width="20" height="16" rx="3" fill="#e8b84b"/>
      </svg>
    </div>"""
    return f"""<section class="wrap">
  <div class="phero">
    <div>
      <span class="kick">{kick}</span>
      <h1>{title}</h1>
      <p>{text}</p>
      <a href="{cta_href}" class="btn btn-red">{cta_txt} <span class="ico">&#8599;</span></a>
    </div>
    {visual}
  </div>
</section>"""

def band(title,text,cta_txt,cta_href):
    return f"""<section class="wrap">
  <div class="band"><div class="blob b1"></div><div class="blob b2"></div>
    <div><h2>{title}</h2><p>{text}</p></div>
    <a href="{cta_href}" class="btn btn-red">{cta_txt} <span class="ico">&#8599;</span></a>
  </div>
</section>"""

def listgrid(kick,heading,intro,items):
    cards=""
    for i,(icon,h,p) in enumerate(items):
        alt=" alt" if i%2 else ""
        cards+=f"""    <div class="lcard{alt}"><div class="ic">{icon}</div><h4>{h}</h4><p>{p}</p></div>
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

print("builders loaded")

# =================== HOME ===================
home_body = """<section class="wrap" style="padding-top:8px">
  <div class="hero">
    <div>
      <h1>A Modern Bank For<br>A Modern Zimbabwe</h1>
      <p class="lead">CBZ Holdings brings banking, insurance and investments together in one seamless experience &mdash; swift, secure transactions at a tap. Your partner for success, wherever you are in the world.</p>
      <a href="banking.html" class="btn btn-red">Explore More <span class="ico">&#8599;</span></a>
      <div class="partners">
        <span class="b">CBZ Bank</span><span>CBZ Life</span><span class="b">Datvest</span><span>CBZ Capital</span><span class="b">RedSphere</span>
      </div>
    </div>
    <div class="hero-visual">
      <div class="hero-photo" style="position:absolute;inset:0;border-radius:34px;overflow:hidden;background-image:linear-gradient(160deg,rgba(20,20,20,.15),rgba(20,20,20,.65)),url('""" + IMG['bank_facade'] + """');background-size:cover;background-position:center"></div>
      <div class="lime-tab"></div>
      <div class="confetti" id="confetti"></div>
      <div class="bank-card"><div class="nm">Megan Lee</div><div class="num">4044 2625 0928 1775</div><div class="exp">10 / 28</div><div class="chip"></div></div>
    </div>
  </div>
</section>

<section class="wrap">
  <div class="panel">
    <div class="panel-head">
      <div class="l"><h2>Everything you need across banking, insurance &amp; investments</h2></div>
      <div class="r"><p>We made every effort to ensure you have access to a comprehensive range of financial services. Our aim is to provide a seamless experience that caters to your needs regardless of your location.</p>
        <a href="about.html" class="btn btn-dark">Explore More <span class="ico">&#8599;</span></a></div>
    </div>
    <div class="features4">
      <div class="feat"><span class="tag">01</span><h4>Simultaneous and fast operation</h4><p>Swift, contactless transactions with a single tap.</p></div>
      <div class="feat"><span class="tag">02</span><h4>Connect all accounts with CBZ Touch</h4><p>One mobile app for every account you hold.</p></div>
      <div class="feat"><span class="tag">03</span><h4>Strong and advanced encryption</h4><p>Bank-grade security protects every login.</p></div>
      <div class="feat"><span class="tag">04</span><h4>Comprehensive electronic banking</h4><p>Internet banking, cards, e-statements and more.</p></div>
    </div>
  </div>
</section>

<section class="wrap">
  <div class="sec-head"><h2>Up-to-date and fast banking services in one place</h2>
    <div class="arrows"><button aria-label="prev">&#8592;</button><button class="on" aria-label="next">&#8594;</button></div></div>
  <div class="rail">
    <div class="rcard"><h3>Business and personal accounts</h3><p>Open any type of account &mdash; Current, Savings, SmartCash or CashPlus. Easy, online and updated with global services.</p><div class="art"><svg width="120" height="90" viewBox="0 0 120 90"><rect x="40" y="8" width="26" height="26" rx="5" fill="#8f5be0"/><rect x="72" y="24" width="26" height="26" rx="5" fill="#C9F24D"/><rect x="56" y="46" width="26" height="26" rx="5" fill="#E4002B"/><rect x="24" y="30" width="26" height="26" rx="5" fill="#0B2A5B"/></svg></div></div>
    <div class="rcard"><h3>Opening an essential bank account</h3><p>Open an account online in a few clicks. Save time and create a fast, safe account for yourself or your loved ones.</p><div class="art"><svg width="150" height="80" viewBox="0 0 150 80"><circle cx="24" cy="40" r="14" fill="none" stroke="#d9d3c6" stroke-width="1.5"/><circle cx="24" cy="34" r="5" fill="#9a958b"/><path d="M14 50a10 8 0 0120 0" fill="#c9c4ba"/><path d="M38 40 H74 M74 40 V22 M74 40 V58" stroke="#d9d3c6" stroke-width="1.5" fill="none"/><circle cx="74" cy="40" r="5" fill="#E4002B"/><rect x="104" y="24" width="34" height="32" rx="6" fill="#C9F24D"/><rect x="110" y="30" width="10" height="10" fill="#141414"/></svg></div></div>
    <div class="rcard"><h3>Digital account information</h3><p>See detailed information on your account without deducting money. Manage and export your statements with ease.</p><div class="art"><svg width="150" height="80" viewBox="0 0 150 80"><rect x="20" y="20" width="60" height="7" rx="3" fill="#8f5be0"/><rect x="20" y="34" width="90" height="7" rx="3" fill="#0B2A5B"/><rect x="20" y="48" width="70" height="7" rx="3" fill="#E4002B"/><rect x="20" y="62" width="100" height="7" rx="3" fill="#c9c4ba"/></svg></div></div>
    <div class="rcard"><h3>Diaspora banking made simple</h3><p>Bank with a seasoned partner from anywhere in the world. Open a Diaspora account and access mortgages and remittances.</p><div class="art"><svg width="130" height="80" viewBox="0 0 130 80"><circle cx="65" cy="40" r="30" fill="none" stroke="#e4ddec"/><path d="M65 10 a30 30 0 010 60 M35 40 h60 M65 10 c-14 8 -14 52 0 60 M65 10 c14 8 14 52 0 60" fill="none" stroke="#d9d3c6" stroke-width="1.3"/><circle cx="88" cy="26" r="5" fill="#E4002B"/><circle cx="44" cy="52" r="4" fill="#0B2A5B"/></svg></div></div>
  </div>
</section>

<section class="wrap">
  <div class="dist">
    <div>
      <h2>What makes CBZ banking <span class="toggle">Since 1980 <span class="sw"></span></span><br>distinctive <span class="red">and</span> <span class="navy">trusted</span>?</h2>
      <p class="sub">As Zimbabwe's largest financial services group, we have shaped services around the needs of every customer &mdash; the answer to all your banking, insurance and investment goals.</p>
      <div class="flist">
        <div class="fitem"><span class="n">1</span> Personalised banking</div>
        <div class="fitem"><span class="n">4</span> Low fees</div>
        <div class="fitem"><span class="n">2</span> Ease of use</div>
        <div class="fitem"><span class="n">5</span> Broad acceptance</div>
        <div class="fitem"><span class="n">3</span> VISA Gold Card</div>
      </div>
    </div>
    <div class="orbit"><svg width="380" height="300" viewBox="0 0 380 300"><g fill="#141414"><g id="ring"></g></g><circle cx="150" cy="150" r="44" fill="#0d0d0d"/><circle cx="140" cy="145" r="7" fill="#E4002B"/><circle cx="160" cy="158" r="6" fill="#0B2A5B"/><circle cx="150" cy="140" r="4" fill="#C9F24D"/><circle cx="300" cy="90" r="7" fill="#E4002B"/><circle cx="330" cy="150" r="6" fill="#0B2A5B"/><circle cx="300" cy="215" r="9" fill="#8f5be0"/><path d="M194 150 L300 90 M194 150 L330 150 M194 150 L300 215" stroke="#cfc9bd" stroke-width="1" stroke-dasharray="3 4"/></svg></div>
  </div>
</section>
""" + band("Ready to bank on a seasoned partner?","Open an account online in minutes, or talk to our contact centre on Toll-Free 460. Together, we accomplish more.","Open Account","about.html")
page("index.html","CBZ Holdings — Your Partner For Success","Home",home_body)

# =================== BANKING ===================
banking_body = phero("Banking",
  "Banking built<br>around your life",
  "From everyday accounts to loans, cards and digital banking &mdash; CBZ Bank gives you fast, secure access to your money anytime, anywhere.",
  "Open Account","about.html",IMG['bank_facade']) + \
  listgrid("Accounts","Accounts for every stage","Personal and business accounts, opened online in minutes.",[
    ("&#128179;","Current Account","Everyday transacting with cheque and card access for individuals and businesses."),
    ("&#128176;","Savings Account","Grow your money safely with competitive interest and easy access."),
    ("&#128241;","SmartCash Account","A mobile-first account designed for the digital generation."),
    ("&#127968;","CashPlus (Housing/Junior/Teen)","Flexible CashPlus range for families, first savers and homeowners."),
    ("&#9992;","Diaspora Account","Bank with home from anywhere in the world, in forex."),
    ("&#127970;","Corporate Account","Tailored banking and cash management for enterprises."),
  ]) + \
  listgrid("Borrowing","Loans &amp; borrowing","Financing for people and businesses, with fast decisions.",[
    ("&#128181;","Salary-Based Loan","Quick personal loans repaid conveniently from your salary."),
    ("&#128188;","SME Loan","Working capital and growth finance for small businesses."),
    ("&#128230;","Order Finance","Fund confirmed orders and contracts to grow your business."),
    ("&#127961;","Commercial Mortgages","Acquire or develop commercial property with flexible terms."),
    ("&#129309;","Group Loan","Affordable micro-lending for organised groups."),
    ("&#128203;","Letter of Credit","Trade with confidence, locally and internationally."),
  ]) + \
"""<section class="wrap">
  <div class="panel">
    <div class="panel-head">
      <div class="l"><h2>Digital banking &amp; card services</h2></div>
      <div class="r"><p>Everything you need to bank on the move &mdash; the CBZ Touch app, Internet Banking, VISA Gold Card, agency banking, SMS alerts and e-statements.</p>
      <a href="#" class="btn btn-dark">Get CBZ Touch <span class="ico">&#8599;</span></a></div>
    </div>
    <div class="features4">
      <div class="feat"><span class="tag">APP</span><h4>CBZ Touch Mobile Banking</h4><p>Bank anywhere, anytime from your phone.</p></div>
      <div class="feat"><span class="tag">CARD</span><h4>VISA Gold Card</h4><p>A pre-funded card for local and international use.</p></div>
      <div class="feat"><span class="tag">WEB</span><h4>Internet Banking</h4><p>Secure, unlimited access to your accounts online.</p></div>
      <div class="feat"><span class="tag">PAY</span><h4>CBZ Pay &amp; Smart Key</h4><p>Fast payments and secure transaction authentication.</p></div>
    </div>
  </div>
</section>""" + \
  band("Open your CBZ account online today","It takes just a few minutes. Save time and start banking with a partner you can trust.","Start Now","about.html")
page("banking.html","Banking — CBZ Holdings","Banking",banking_body)

# =================== INSURANCE ===================
insurance_body = phero("Insurance",
  "Worry not.<br>We've got you covered.",
  "CBZ Insurance and CBZ Life protect what matters most &mdash; your family, home, vehicle, business and future &mdash; with cover you can rely on.",
  "Get a Quote","about.html",IMG['advisory']) + \
  listgrid("Short-term","General insurance","Protect your assets and liabilities with CBZ Insurance.",[
    ("&#128663;","Motor Vehicle Insurance","Comprehensive and third-party cover for your vehicles."),
    ("&#127970;","Commercial Property Cover","Safeguard your business premises and assets."),
    ("&#127969;","Home &amp; Contents","Protect your house and everything inside it."),
    ("&#9875;","Marine Cargo &amp; Hull","Cover for goods and vessels in transit."),
    ("&#9877;","Health &amp; Accident","Support for medical costs and personal accidents."),
    ("&#127806;","Agro Insurance","Protect crops and livestock against the unexpected."),
  ]) + \
  listgrid("CBZ Life","Life &amp; pensions","Plan ahead and secure your family's future.",[
    ("&#128106;","Group Life Assurance","Cover for employees under one convenient plan."),
    ("&#127891;","Guaranteed Education Plan","Secure your children's education, whatever happens."),
    ("&#128176;","Individual Pension Plan","Save today for a comfortable retirement tomorrow."),
    ("&#128737;","Credit Life Cover","Protect your loved ones from outstanding debts."),
    ("&#128200;","Smoothed Bonus Guaranteed Fund","Steady, protected long-term investment growth."),
    ("&#128179;","Comfortsure","Flexible funeral and family protection cover."),
  ]) + \
  band("Not sure which cover you need?","Our risk advisory team helps you review your portfolio and find the right protection.","Talk to an Advisor","about.html")
page("insurance.html","Insurance — CBZ Holdings","Insurance",insurance_body)

# =================== INVESTMENTS ===================
investments_body = phero("Investments",
  "Diversify your<br>investment portfolio",
  "Grow your wealth with Datvest and CBZ Capital &mdash; from money markets and unit trusts to the Datvest Modified Consumer Staples ETF and equities.",
  "Start Investing","about.html",IMG['stock_chart']) + \
  stats([("40+","Years of expertise"),("USD","&amp; ZWL products"),("ETF","Listed on ZSE"),("24/7","Online access")]) + \
  listgrid("Datvest","Fund &amp; asset management","Professional management to make your money work harder.",[
    ("&#128181;","Money Market","Stable, short-term returns with high liquidity."),
    ("&#128202;","Unit Trusts","Pooled investing with diversification built in."),
    ("&#128200;","Consumer Staples ETF","The Datvest Modified Consumer Staples Exchange Traded Fund."),
    ("&#127974;","Fund Management","Bespoke portfolio management for institutions and individuals."),
    ("&#128260;","Alternative Investments","Access to non-traditional asset classes."),
    ("&#128184;","FX &amp; Money Markets","Foreign exchange and money-market solutions."),
  ]) + \
  listgrid("CBZ Capital","Corporate &amp; investment banking","Advisory and capital solutions for ambitious organisations.",[
    ("&#127970;","Equities Portfolio","Build and manage a diversified equities portfolio."),
    ("&#128179;","Invoice Discounting","Unlock cash tied up in your receivables."),
    ("&#128203;","Custodial Services","Safe custody and administration of your assets."),
  ]) + \
  band("Ready to diversify your portfolio?","Speak to Datvest or CBZ Capital and put a strategy in place that matches your goals.","Book a Consultation","about.html")
page("investments.html","Investments — CBZ Holdings","Investments",investments_body)

# =================== AGRO ===================
agro_gallery = f"""<section class="wrap">
  <div class="sec-head"><h2>A partner in every field</h2><p>Supporting the full value chain, from planting to harvest.</p></div>
  <div class="listgrid">
    <div style="border-radius:22px;overflow:hidden;height:200px;background-image:url('{IMG['vineyard']}');background-size:cover;background-position:center"></div>
    <div style="border-radius:22px;overflow:hidden;height:200px;background-image:url('{IMG['crop_rows']}');background-size:cover;background-position:center"></div>
    <div style="border-radius:22px;overflow:hidden;height:200px;background-image:url('{IMG['cattle_field']}');background-size:cover;background-position:center"></div>
  </div>
</section>"""
agro_body = phero("Agro-Business",
  "We help you<br>achieve your goals",
  "CBZ Agro-Yield strengthens partnerships across Zimbabwe's farming value chain &mdash; funding, inputs, insurance and support for a productive harvest.",
  "Join AgroYield","about.html",IMG['corn_field']) + \
  stats([("#1","AgroYield partner"),("100%","Value-chain support"),("Nat'l","Coverage"),("Insured","Crops &amp; inputs")]) + \
  listgrid("Agro-Yield","Farming, financed &amp; supported","From contract to harvest, we back farmers at every step.",[
    ("&#127806;","Contract Farming","Structured finance and inputs for a guaranteed market."),
    ("&#129309;","Partners","A network of input, equipment and offtake partners."),
    ("&#128737;","Agro Insurance","Protect your crops and livestock against loss."),
    ("&#128203;","Corporate Application","Onboarding for corporate and commercial farmers."),
    ("&#128100;","Individual Application","Simple applications for individual farmers."),
    ("&#10067;","AgroYield FAQs","Answers to the questions farmers ask us most."),
  ]) + \
  agro_gallery + \
  band("Grow with #StrengtheningPartnerships","Apply to CBZ Agro-Yield and access the funding, inputs and cover you need for a strong season.","Apply Now","about.html")
page("agro.html","Agro-Business — CBZ Holdings","Agro",agro_body)

# =================== PROPERTIES ===================
properties_body = phero("Properties",
  "Considering selling<br>or leasing property?",
  "CBZ Properties delivers secure, modern residential communities and full property services &mdash; from development and sales to mortgages and valuations.",
  "View Listings","about.html",IMG['toy_house_keys']) + \
f"""<section class="wrap">
  <div class="sec-head"><h2>Upcoming housing projects across Harare</h2>
    <div class="arrows"><button aria-label="prev">&#8592;</button><button class="on" aria-label="next">&#8594;</button></div></div>
  <div class="rail">
    <div class="rcard"><h3>Christopher Mews</h3><p>Modern, well-planned homes in Harare West, close to the CBD growth corridor.</p><div class="art" style="width:100%;height:150px;border-radius:16px;background-image:url('{IMG['house_dusk_tree']}');background-size:cover;background-position:center"></div></div>
    <div class="rcard"><h3>Chishawasha</h3><p>Secure family living in Harare East, designed for growing communities.</p><div class="art" style="width:100%;height:150px;border-radius:16px;background-image:url('{IMG['villa_pool']}');background-size:cover;background-position:center"></div></div>
    <div class="rcard"><h3>Odar</h3><p>Strategically located in Harare South for investors and first-time homeowners.</p><div class="art" style="width:100%;height:150px;border-radius:16px;background-image:url('{IMG['cabin_dusk']}');background-size:cover;background-position:center"></div></div>
    <div class="rcard"><h3>Barrington</h3><p>Thoughtfully designed residential community within a growing corridor.</p><div class="art" style="width:100%;height:150px;border-radius:16px;background-image:url('{IMG['suburban_house']}');background-size:cover;background-position:center"></div></div>
  </div>
</section>""" + \
  listgrid("Services","Full property services","Everything from development to valuation, under one roof.",[
    ("&#127959;","Property Development","End-to-end delivery of residential and commercial projects."),
    ("&#127991;","Property Sales &amp; Leasing","Buy, sell or lease with a trusted property partner."),
    ("&#128209;","Mortgage Finance","Local and diaspora mortgages to own your home."),
    ("&#128736;","Facilities Management","Professional management of your buildings and assets."),
    ("&#128207;","Valuations &amp; Research","Accurate valuations and property market research."),
    ("&#128188;","Project Management","Expert oversight from concept to completion."),
  ]) + \
  band("Considering selling or leasing your property?","List with CBZ Properties and reach serious buyers and tenants across Zimbabwe.","List Your Property","about.html")
page("properties.html","Properties — CBZ Holdings","Properties",properties_body)

# =================== BLOG ===================
def post(cat,color,title,excerpt,meta,img):
    return f"""    <article class="post"><div class="ph" style="background-image:linear-gradient(135deg,{color}cc,#141414d9),url('{img}');background-size:cover;background-position:center"><span class="cat">{cat}</span></div>
      <div class="body"><h3>{title}</h3><p>{excerpt}</p><div class="meta">{meta}</div></div></article>
"""
posts = post("Money Matters","#E4002B","5 habits that build lasting wealth","Small, consistent money habits compound over time. Here is where to start on your journey to financial freedom.","CBZ Blog &middot; 6 min read",IMG['money_desk']) \
+ post("Investment Matters","#0B2A5B","Understanding the Datvest ETF","What an Exchange Traded Fund is, and how the Datvest Consumer Staples ETF can diversify your portfolio.","CBZ Blog &middot; 5 min read",IMG['dashboard']) \
+ post("Agriculture Matters","#2e7d32","Preparing for a productive season","Planning, inputs and insurance &mdash; how AgroYield farmers set themselves up for a strong harvest.","CBZ Blog &middot; 7 min read",IMG['crop_rows']) \
+ post("Insurance Matters","#8f5be0","Do you have the right cover?","A quick guide to reviewing your insurance so your family and assets stay protected.","CBZ Blog &middot; 4 min read",IMG['handshake']) \
+ post("Money Matters","#c40025","Banking safely online","Practical tips to keep your CBZ Touch and Internet Banking secure from fraud.","CBZ Blog &middot; 5 min read",IMG['card_payment']) \
+ post("Investment Matters","#173d7a","Money markets explained","How money-market investing offers stability and liquidity for cautious savers.","CBZ Blog &middot; 6 min read",IMG['stock_chart'])
blog_body = phero("Blog",
  "Insights to help<br>you get ahead",
  "News, guides and expert commentary across money, investments, agriculture and insurance &mdash; from the CBZ team.",
  "Subscribe","#",IMG['editorial_desk']) + \
f"""<section class="wrap">
  <div class="sec-head"><h2>Latest articles</h2><p>Investment Matters &middot; Agriculture Matters &middot; Money Matters &middot; Insurance Matters</p></div>
  <div class="bloggrid">
{posts}  </div>
</section>""" + \
  band("Never miss an update","Subscribe to the CBZ newsletter for the latest news, insights and product updates.","Subscribe","#")
page("blog.html","Blog — CBZ Holdings","Blog",blog_body)

# =================== ABOUT / CONTACT ===================
about_body = phero("About Us",
  "Bank on a<br>seasoned partner",
  "For over four decades, CBZ Holdings has been Zimbabwe's largest integrated financial services group &mdash; banking, insurance, investments, agro-business and property.",
  "Contact Us","#contact",IMG['high_five']) + \
  stats([("1980","Established"),("7","Group companies"),("#1","By assets in Zimbabwe"),("Nat'l","Branch network")]) + \
  listgrid("Group","Our group companies","One group, a complete range of financial services.",[
    ("&#127974;","CBZ Bank","Retail, corporate and investment banking."),
    ("&#128737;","CBZ Life &amp; Insurance","Life assurance, pensions and general insurance."),
    ("&#128200;","Datvest","Asset and fund management specialists."),
    ("&#128188;","CBZ Capital","Corporate finance and investment banking."),
    ("&#127806;","CBZ Agro-Yield","Financing the agricultural value chain."),
    ("&#127959;","CBZ Properties","Property development, sales and management."),
  ]) + \
"""<section class="wrap" id="contact">
  <div class="cgrid">
    <div>
      <div class="sec-head" style="margin-bottom:22px"><h2>Get in touch</h2></div>
      <div class="cbox"><h4>Contact Centre</h4><p>Call <b>+263 8677 004050</b> &middot; Toll-Free <b>460/1</b><br>WhatsApp <b>+263 774 460 460</b></p></div>
      <div class="cbox"><h4>CBZ Head Office</h4><p>5 Campbell Road, Pomona, Borrowdale, Harare, Zimbabwe<br>Phone: +263 (242) 748050-75</p></div>
      <div class="cbox"><h4>CBZ Bank Headquarters</h4><p>3rd Floor, Union House, 60 Kwame Nkrumah, Harare<br>P.O. Box 3313</p></div>
    </div>
    <form class="cform" onsubmit="return false">
      <h3>Write to us</h3><p>Send us a message and our team will get back to you.</p>
      <label>Full name</label><input type="text" placeholder="First and last name" />
      <label>Email address</label><input type="email" placeholder="you@example.com" />
      <label>Phone</label><input type="tel" placeholder="+263 ..." />
      <label>Your message</label><textarea rows="4" placeholder="How can we help?"></textarea>
      <div style="margin-top:22px"><button type="submit" class="btn btn-red">Send Message <span class="ico">&#8599;</span></button></div>
    </form>
  </div>
</section>""" + \
  band("Together, we accomplish more","Open an account, get a quote, or visit your nearest branch. Your partner for success is ready to help.","Open Account","#contact")
page("about.html","About &amp; Contact — CBZ Holdings","About",about_body)

print("ALL PAGES BUILT")

# =================== COMBINED SINGLE-FILE SITE ===================
combined_pages = [
  ("home","Home",home_body),
  ("banking","Banking",banking_body),
  ("insurance","Insurance",insurance_body),
  ("investments","Investments",investments_body),
  ("agro","Agro",agro_body),
  ("properties","Properties",properties_body),
  ("blog","Blog",blog_body),
  ("about","About",about_body),
]

def spa_header():
    links=""
    for pid,label,_ in combined_pages:
        cls=' class="active"' if pid=="home" else ''
        links+=f'      <a href="#{pid}" data-page="{pid}"{cls}>{label}</a>\n'
    return f"""<header>
  <div class="wrap nav">
    <a href="#home" data-page="home" class="brand"><span class="logo-mark">CBZ</span> CBZ Holdings</a>
    <nav class="menu">
{links}    </nav>
    <div class="nav-right">
      <span class="search">&#9906;</span>
      <a href="#banking" data-page="banking" class="signin">Internet Banking</a>
    </div>
  </div>
</header>"""

pages_html=""
for pid,label,body in combined_pages:
    active=" active" if pid=="home" else ""
    pages_html+=f'<main class="page{active}" data-page="{pid}">\n{body}\n</main>\n'

ROUTER = r"""
<script>
(function(){
  var pages=Array.prototype.slice.call(document.querySelectorAll('.page'));
  var ids=pages.map(function(p){return p.getAttribute('data-page');});
  var file2id={'index.html':'home','banking.html':'banking','insurance.html':'insurance','investments.html':'investments','agro.html':'agro','properties.html':'properties','blog.html':'blog','about.html':'about'};
  var anchorPage={'contact':'about'};

  function decorate(){
    // confetti + orbit (only elements on home)
    var box=document.getElementById('confetti');
    if(box && !box.dataset.done){box.dataset.done='1';
      var cols=['#E4002B','#E4002B','#0B2A5B','#141414','#8f5be0','#C9F24D'];
      for(var i=0;i<42;i++){var s=document.createElement('i');
        s.style.top=(90+Math.random()*220)+'px';s.style.left=(70+Math.random()*240)+'px';
        var z=8+Math.random()*14;s.style.width=z+'px';s.style.height=z+'px';
        s.style.background=cols[Math.floor(Math.random()*cols.length)];
        s.style.opacity=(0.5+Math.random()*0.5).toFixed(2);
        s.style.transform='rotate('+(Math.random()*40-20)+'deg)';box.appendChild(s);}}
    var ring=document.getElementById('ring');
    if(ring && !ring.dataset.done){ring.dataset.done='1';
      var cx=150,cy=150,d='';for(var a=0;a<360;a+=13){var r=95+(a%2?8:0);
        var x=cx+Math.cos(a*Math.PI/180)*r,y=cy+Math.sin(a*Math.PI/180)*r*0.82;
        d+='<circle cx="'+x.toFixed(1)+'" cy="'+y.toFixed(1)+'" r="2.4"/>';}ring.innerHTML=d;}
  }

  function show(id, anchor){
    if(ids.indexOf(id)<0){id='home';}
    pages.forEach(function(p){p.classList.toggle('active', p.getAttribute('data-page')===id);});
    document.querySelectorAll('.menu a, .brand').forEach(function(a){
      a.classList.toggle('active', a.getAttribute('data-page')===id && a.classList.contains('active')!==undefined && !a.classList.contains('brand'));
    });
    // clean active on menu links
    document.querySelectorAll('.menu a').forEach(function(a){a.classList.toggle('active', a.getAttribute('data-page')===id);});
    decorate();
    if(anchor){var el=document.getElementById(anchor); if(el){el.scrollIntoView({behavior:'smooth'}); return;}}
    window.scrollTo({top:0,behavior:'auto'});
  }

  function route(hashOrHref){
    var h=(hashOrHref||'').trim();
    if(!h || h==='#') return null;
    if(h.charAt(0)==='#') h=h.slice(1);
    // strip trailing .html links
    var lower=h.toLowerCase();
    if(file2id[lower]) return {id:file2id[lower]};
    if(ids.indexOf(h)>=0) return {id:h};
    if(anchorPage[h]) return {id:anchorPage[h], anchor:h};
    return null;
  }

  document.addEventListener('click', function(e){
    var a=e.target.closest && e.target.closest('a');
    if(!a) return;
    var href=a.getAttribute('href')||'';
    var r=route(href);
    if(r){e.preventDefault(); history.pushState(null,'', '#'+r.id); show(r.id, r.anchor);}
    else if(href==='#'){e.preventDefault();}
  });

  window.addEventListener('popstate', function(){var r=route(location.hash); show(r?r.id:'home', r?r.anchor:null);});

  // initial
  var r=route(location.hash);
  show(r?r.id:'home', r?r.anchor:null);
})();
</script>
"""

combined_html=f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>CBZ Holdings — Your Partner For Success</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>{CSS}
  .page{{display:none}}
  .page.active{{display:block;animation:fade .35s ease}}
  @keyframes fade{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:none}}}}
</style>
</head>
<body>
{spa_header()}
{pages_html}
{FOOTER}
{ROUTER}
</body>
</html>"""

with open(os.path.join(OUT,"cbz-website.html"),"w",encoding="utf-8") as f:
    f.write(combined_html)
print("wrote cbz-website.html",len(combined_html),"bytes")
