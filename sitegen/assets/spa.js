(function(){
  var pages=Array.prototype.slice.call(document.querySelectorAll('.page'));
  var ids=pages.map(function(p){return p.getAttribute('data-page');});
  var file2id={'index.html':'home','banking.html':'banking','insurance.html':'insurance','investments.html':'investments','agro.html':'agro','properties.html':'properties','blog.html':'blog','about.html':'about'};
  var anchorPage={'contact':'about'};

  function show(id, anchor){
    if(ids.indexOf(id)<0){id='home';}
    pages.forEach(function(p){p.classList.toggle('active', p.getAttribute('data-page')===id);});
    document.querySelectorAll('.menu a, .tabbar a, .sheet a').forEach(function(a){
      var on=a.getAttribute('data-page')===id;
      a.classList.toggle('active', on);
      if(on) a.setAttribute('aria-current','page'); else a.removeAttribute('aria-current');
    });
    if(anchor){var el=document.getElementById(anchor); if(el){el.scrollIntoView({behavior:'smooth'}); return;}}
    window.scrollTo({top:0,behavior:'auto'});
  }

  function route(hashOrHref){
    var h=(hashOrHref||'').trim();
    if(!h || h==='#') return null;
    if(h.charAt(0)==='#') h=h.slice(1);
    // page.html#anchor links
    var m=/^[\w-]+\.html#([\w-]+)$/.exec(h); if(m) h=m[1];
    // page.html links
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
    if(r){e.preventDefault(); history.pushState(null,'', '#'+(r.anchor||r.id)); show(r.id, r.anchor);}
    else if(href==='#'){e.preventDefault();}
  });

  window.addEventListener('popstate', function(){var r=route(location.hash); show(r?r.id:'home', r?r.anchor:null);});

  // initial
  var r=route(location.hash);
  show(r?r.id:'home', r?r.anchor:null);
})();
