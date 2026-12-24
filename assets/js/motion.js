/* Scroll entrances for Pricing, Docs and Compare. Unlike the shared .reveal, nothing here plays on a timer:
   each block waits until it is scrolled to. Content is only hidden once this script is running, so it stays
   readable without JavaScript, under reduced motion and in print. Styles: assets/css/motion.css */
(function(){
  if (!('IntersectionObserver' in window) || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var els = document.querySelectorAll('main .reveal, main .sec-head > *, .pr-foot, .qa, .ov tr, .ov-note, .doc > section > *, .doc > section .tbl tbody tr, .band .inner > *');
  var STEP = 90, MAX = 4;
  function on(el, i){
    el.style.setProperty('--d', Math.min(i, MAX) * STEP + 'ms');
    el.classList.add('mo-on');
    setTimeout(function(){ el.classList.remove('mo', 'mo-on'); el.style.removeProperty('--d'); }, 1500);
  }
  var io = new IntersectionObserver(function(es){
    var i = 0;
    es.forEach(function(e){ if (e.isIntersecting){ io.unobserve(e.target); on(e.target, i++); } });
    /* a fast scroll can jump over a block: anything already above the screen is simply shown */
    if (i) document.querySelectorAll('.mo:not(.mo-on)').forEach(function(el){ if (el.getBoundingClientRect().bottom < 0){ io.unobserve(el); el.classList.remove('mo'); } });
  }, {rootMargin: '0px 0px -8% 0px'});
  els.forEach(function(el){ el.classList.remove('reveal', 'in'); el.classList.add('mo'); io.observe(el); });
})();
