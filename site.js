/* RAKSYON shared behaviour: nav state, menu, reveals, clocks, copy, scramble, count-up. */
(function(){
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  /* Nav and footer are written into every page at build time (build.py), so crawlers see the links without running JavaScript. */

  /* nav state */
  var nav = document.getElementById('nav');
  function onScroll(){ if (nav) nav.classList.toggle('scrolled', window.scrollY > 24); }
  window.addEventListener('scroll', onScroll, {passive: true}); onScroll();

  /* menu */
  var root = document.documentElement, burger = document.getElementById('burger'), menu = document.getElementById('menu');
  function setMenu(open){
    if (!burger) return;
    root.classList.toggle('menu-open', open);
    burger.setAttribute('aria-expanded', open); burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    menu.setAttribute('aria-hidden', !open); document.body.style.overflow = open ? 'hidden' : '';
  }
  if (burger){
    burger.addEventListener('click', function(){ setMenu(!root.classList.contains('menu-open')); });
    menu.addEventListener('click', function(e){ if (e.target.closest('a')) setMenu(false); });
    document.addEventListener('keydown', function(e){ if (e.key === 'Escape') setMenu(false); });
    window.addEventListener('resize', function(){ if (window.innerWidth > 1100) setMenu(false); });
  }

  /* reveals (transform only, content always visible) */
  var revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduce){
    var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } }); }, {threshold: .12});
    revealEls.forEach(function(el){ io.observe(el); });
  } else revealEls.forEach(function(el){ el.classList.add('in'); });

  /* clocks */
  function pad(n){ return (n < 10 ? '0' : '') + n; }
  function tick(){
    var d = new Date();
    document.querySelectorAll('[data-clock]').forEach(function(el){
      var k = el.getAttribute('data-clock');
      if (k === 'local') el.textContent = pad(d.getHours()) + ':' + pad(d.getMinutes()) + ':' + pad(d.getSeconds());
      else if (k === 'local-hm') el.textContent = pad(d.getHours()) + ':' + pad(d.getMinutes());
      else if (k === 'utc') el.textContent = pad(d.getUTCHours()) + ':' + pad(d.getUTCMinutes()) + ':' + pad(d.getUTCSeconds());
    });
  }
  tick(); setInterval(tick, 1000);

  /* toast */
  var toastEl;
  function toast(msg){
    if (!toastEl){ toastEl = document.createElement('div'); toastEl.className = 'toast'; toastEl.setAttribute('role', 'status'); document.body.appendChild(toastEl); }
    toastEl.textContent = msg; toastEl.classList.add('show');
    clearTimeout(toastEl._t); toastEl._t = setTimeout(function(){ toastEl.classList.remove('show'); }, 1800);
  }

  /* copy buttons: data-copy="text" */
  document.addEventListener('click', function(e){
    var b = e.target.closest('[data-copy]'); if (!b) return;
    var text = b.getAttribute('data-copy');
    function fallback(){ toast('Select and copy: ' + text); }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(function(){ toast('Copied ' + text); }, fallback); else fallback();
  });

  /* scramble: decode text in place */
  var GLYPHS = 'ABCDEFGHJKLMNPQRSTUVWXYZ0123456789/<>-_';
  function scramble(el, text){
    if (reduce){ el.textContent = text; return; }
    var start = performance.now(), dur = 520, from = el.textContent;
    cancelAnimationFrame(el._sr);
    (function frame(now){
      var p = Math.min(1, (now - start) / dur), out = '';
      for (var i = 0; i < text.length; i++){
        if (text[i] === ' ' || i / text.length < p) out += text[i];
        else out += GLYPHS[(Math.random() * GLYPHS.length) | 0];
      }
      el.textContent = out;
      if (p < 1) el._sr = requestAnimationFrame(frame); else el.textContent = text;
    })(start);
  }

  /* count-up: data-count="7" */
  function countUp(el){
    var to = +el.getAttribute('data-count'), padTo = (el.getAttribute('data-pad') || '').length, start = performance.now(), dur = 1400;
    function fmt(v){ var s = String(v); while (s.length < padTo) s = '0' + s; return s; }
    if (reduce){ el.textContent = fmt(to); return; }
    (function f(now){ var p = Math.min(1, (now - start) / dur), e = 1 - Math.pow(1 - p, 3); el.textContent = fmt(Math.round(to * e)); if (p < 1) requestAnimationFrame(f); })(start);
  }
  document.querySelectorAll('[data-count]').forEach(countUp);

  /* run a callback only while an element is on screen */
  function whileVisible(el, start, stop){
    if (!('IntersectionObserver' in window)){ start(); return; }
    new IntersectionObserver(function(es){ es.forEach(function(e){ e.isIntersecting ? start() : stop(); }); }, {threshold: 0}).observe(el);
  }

  window.GH = {reduce: reduce, scramble: scramble, toast: toast, pad: pad, whileVisible: whileVisible, countUp: countUp};
})();
