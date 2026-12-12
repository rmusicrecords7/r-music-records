(function(){
  if(!('IntersectionObserver' in window))return;
  if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  var sel='main .section-head,.service-card,.process-card,.review-card,.price-row,.service-info-card,.service-step,.related-card,.ab-player,.quote-band blockquote,.blog-card,.about-photo,.about-stats li,.price-panel,.faq-list details';
  var els=[].slice.call(document.querySelectorAll(sel)).filter(function(el){return el.getBoundingClientRect().top>window.innerHeight*0.9;});
  if(!els.length)return;
  document.documentElement.classList.add('rm-motion');
  var io=new IntersectionObserver(function(entries){entries.forEach(function(en){if(en.isIntersecting){var t=en.target;t.classList.add('in');io.unobserve(t);setTimeout(function(){t.classList.remove('rv','in');t.style.transitionDelay='';},1300);}});},{rootMargin:'0px 0px -8% 0px',threshold:0.08});
  els.forEach(function(el){
    var sibs=el.parentNode?[].slice.call(el.parentNode.children):[];var i=Math.min(sibs.indexOf(el),5);
    el.classList.add('rv');if(i>0)el.style.transitionDelay=(i*70)+'ms';io.observe(el);
  });
  setTimeout(function(){els.forEach(function(el){el.classList.add('in');});},6000);
})();
