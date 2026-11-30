(()=>{'use strict';
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
if(!reduce&&'IntersectionObserver'in window){
  // Observe individual elements, not the whole tall section; play only when visible.
  const observer=new IntersectionObserver(entries=>entries.forEach(e=>{
    if(e.isIntersecting){
      e.target.classList.add('site-revealed');
      observer.unobserve(e.target);
    }
  }),{threshold:.12,rootMargin:'0px 0px -24px 0px'});
  $('[data-reveal]').forEach(el=>{
    el.classList.add('site-reveal-ready');
    observer.observe(el);
  });
  const heroPhoto=$('.hero-image');
  if(heroPhoto){
    heroPhoto.classList.add('motion-photo-ready');
    const photoObserver=new IntersectionObserver(entries=>entries.forEach(e=>{
      if(e.isIntersecting){e.target.classList.add('motion-photo-visible');photoObserver.unobserve(e.target)}
    }),{threshold:.15});
    photoObserver.observe(heroPhoto);
  }
}
$$('.image img').forEach(img=>{const fail=()=>img.classList.add('failed');img.addEventListener('error',fail,{once:true});if(img.complete&&!img.naturalWidth)fail()});
const menu=$('#menu'), mobile=$('#mobile-menu');if(menu&&mobile){const close=()=>{menu.setAttribute('aria-expanded','false');mobile.hidden=true};menu.addEventListener('click',()=>{const on=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(on));mobile.hidden=!on});mobile.querySelectorAll('a').forEach(a=>a.addEventListener('click',close));document.addEventListener('keydown',e=>{if(e.key==='Escape')close()})}
const label=$('#color-label');$$('[data-color]').forEach(b=>b.addEventListener('click',()=>{$$('[data-color]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));if(label)label.textContent=b.dataset.color+' · indicatieve kleur'}));
const quote=$('#quote');if(quote){const select=quote.querySelector('select[name="service"]'),requested=new URLSearchParams(location.search).get('dienst'),out=$('#form-status'),submit=quote.querySelector('[type="submit"]');if(select&&requested&&[...select.options].some(o=>o.value===requested))select.value=requested;quote.addEventListener('submit',e=>{e.preventDefault();out.hidden=false;out.textContent='Bedankt. Dit is een websiteconcept; uw aanvraag is niet verstuurd of opgeslagen.'});if(submit)submit.disabled=false}
})();
