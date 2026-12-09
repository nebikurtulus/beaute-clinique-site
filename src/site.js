(function(){
  var d=document;
  // reveal on scroll
  var els=d.querySelectorAll('[data-r]');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{rootMargin:'0px 0px -8% 0px',threshold:.08});
    els.forEach(function(el){io.observe(el);});
  }else{els.forEach(function(el){el.classList.add('in');});}
  // sticky WhatsApp bar: show after the hero button scrolls away, hide at the final CTA
  var bar=d.querySelector('.bar'),hero=d.querySelector('.hero .btn'),end=d.querySelector('.end');
  if(bar&&hero&&'IntersectionObserver' in window){
    var past=false,atEnd=false,upd=function(){bar.classList.toggle('on',past&&!atEnd);};
    new IntersectionObserver(function(es){past=!es[0].isIntersecting&&es[0].boundingClientRect.top<0;upd();}).observe(hero);
    new IntersectionObserver(function(es){atEnd=es[0].isIntersecting;upd();},{threshold:.35}).observe(end);
  }
  // language suggestion (no redirect)
  try{
    var bc=window.BC,l=(navigator.language||'').slice(0,2).toLowerCase(),s=d.getElementById('sug');
    if(bc&&s&&bc.sug[l]&&bc.k!==l&&!sessionStorage.getItem('bc-sug')){
      var a=d.createElement('a');a.href=bc.sug[l][1];a.textContent=bc.sug[l][0];a.lang=l;
      var b=d.createElement('button');b.type='button';b.setAttribute('aria-label','× '+(l==='en'?'Close':'Cerrar'));b.textContent='×';
      b.onclick=function(){s.hidden=true;try{sessionStorage.setItem('bc-sug','1');}catch(e){}};
      s.appendChild(a);s.appendChild(b);s.hidden=false;
    }
  }catch(e){}
})();
