(function(){
  var views=[].slice.call(document.querySelectorAll('.view'));
  var links=[].slice.call(document.querySelectorAll('nav a'));
  function route(){
    var id=decodeURIComponent((location.hash||'').slice(1));
    var el=id?document.getElementById(id):null;
    var view=el?(el.classList.contains('view')?el:el.closest('.view')):null;
    if(!view){view=views[0];el=null;}
    views.forEach(function(v){v.classList.toggle('on',v===view)});
    links.forEach(function(a){a.removeAttribute('aria-current');if(a.getAttribute('href')==='#'+(id||'tong-quan'))a.setAttribute('aria-current','page');});
    requestAnimationFrame(function(){
      if(el&&!el.classList.contains('view')){el.scrollIntoView({block:'start',behavior:'instant'});}
      else{window.scrollTo({top:0,behavior:'instant'});}
    });
  }
  window.addEventListener('hashchange',route);
  route();
})();
