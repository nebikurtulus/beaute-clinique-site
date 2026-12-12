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
  // language menu: close on outside click or Escape
  var lm=d.querySelector('.lang');
  if(lm){
    d.addEventListener('click',function(ev){if(lm.open&&!lm.contains(ev.target))lm.open=false;});
    d.addEventListener('keydown',function(ev){if(ev.key==='Escape'&&lm.open){lm.open=false;lm.querySelector('summary').focus();}});
  }
})();
