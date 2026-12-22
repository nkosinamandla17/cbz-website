(function(){
  var sheet=document.getElementById('menu-sheet');
  document.getElementById('menu-open').addEventListener('click', function(){sheet.showModal();});
  // close on the button, on any link, or on a tap outside the panel
  sheet.addEventListener('click', function(e){
    if(e.target===sheet || e.target.closest('a, #menu-close')) sheet.close();
  });
  // the sheet belongs to small screens only
  window.matchMedia('(min-width:1001px)').addEventListener('change', function(m){if(m.matches && sheet.open) sheet.close();});
})();
