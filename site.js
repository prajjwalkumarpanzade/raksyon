/* RAKSYON shared behaviour: header (dropdowns, compact, hide on scroll down on phones),
   mobile sheet, mobile "Book a demo" bar, scroll reveals, clocks, copy, scramble, count-up.
   Motion follows the dark first version: 400 ms rises, 90 ms stagger, nothing over 500 ms. */
(function(){
  'use strict';
  var mq = window.matchMedia('(prefers-reduced-motion: reduce)');
  var reduce = mq.matches;
  var root = document.documentElement;
  root.classList.add('js');

  /* ── theme switch: dark (default) and light; remembered on this device ── */
  var themeBtn = document.getElementById('themeBtn'), themeMeta = document.querySelector('meta[name="theme-color"]');
  function currentTheme(){ return root.getAttribute('data-theme') === 'light' ? 'light' : 'dark'; }
  function syncThemeBtn(){
    if (!themeBtn) return;
    var light = currentTheme() === 'light';
    themeBtn.setAttribute('aria-pressed', String(light));
    themeBtn.setAttribute('aria-label', light ? 'Switch to dark theme' : 'Switch to light theme');
    themeBtn.title = themeBtn.getAttribute('aria-label');
  }
  function setTheme(theme){
    if (!reduce){ root.classList.add('theme-anim'); clearTimeout(setTheme._t); setTheme._t = setTimeout(function(){ root.classList.remove('theme-anim'); }, 260); }
    if (theme === 'light') root.setAttribute('data-theme', 'light'); else root.removeAttribute('data-theme');
    if (themeMeta) themeMeta.content = theme === 'light' ? '#FFFFFF' : '#080D16';
    try { localStorage.setItem('rk-theme', theme); } catch (e) {}
    syncThemeBtn();
    document.dispatchEvent(new CustomEvent('rk:theme', {detail: {theme: theme}}));
    if (window.RK && window.RK.track) window.RK.track('Theme', {theme: theme});
  }
  if (themeBtn) themeBtn.addEventListener('click', function(){ setTheme(currentTheme() === 'light' ? 'dark' : 'light'); });
  syncThemeBtn();

  /* ── header: compact after 80 px; on phones hide on scroll down, show on scroll up ── */
  var hdr = document.querySelector('.hdr'), lastY = window.scrollY;
  function onScroll(){
    if (!hdr) return;
    var y = window.scrollY;
    hdr.classList.toggle('compact', y > 80);
    if (window.innerWidth < 768 && !root.classList.contains('menu-open')) hdr.classList.toggle('away', y > lastY && y > 160);
    else hdr.classList.remove('away');
    lastY = y;
  }
  window.addEventListener('scroll', onScroll, {passive: true}); onScroll();

  /* ── dropdowns: 120 ms hover delay, instant on click / Enter, close on Escape, outside click, focus out ── */
  var tops = Array.prototype.slice.call(document.querySelectorAll('.hnav button.top'));
  function panel(b){ return document.getElementById(b.getAttribute('aria-controls')); }
  function setOpen(b, open){ b.setAttribute('aria-expanded', String(open)); panel(b).classList.toggle('open', open); }
  function closeAll(except){ tops.forEach(function(b){ if (b !== except) setOpen(b, false); }); }
  var hoverable = window.matchMedia('(hover: hover) and (pointer: fine)');
  tops.forEach(function(b){
    var li = b.parentNode, t = null;
    b.addEventListener('click', function(){ var o = b.getAttribute('aria-expanded') === 'true'; closeAll(b); setOpen(b, !o); });
    li.addEventListener('mouseenter', function(){ if (!hoverable.matches) return; clearTimeout(t); t = setTimeout(function(){ closeAll(b); setOpen(b, true); }, 120); });
    li.addEventListener('mouseleave', function(){ if (!hoverable.matches) return; clearTimeout(t); t = setTimeout(function(){ setOpen(b, false); }, 120); });
    li.addEventListener('focusout', function(e){ if (!li.contains(e.relatedTarget)) setOpen(b, false); });
  });
  document.addEventListener('click', function(e){ if (!e.target.closest('.hnav')) closeAll(); });
  document.addEventListener('keydown', function(e){
    if (e.key !== 'Escape') return;
    var o = document.querySelector('.hnav button.top[aria-expanded="true"]'); closeAll(); if (o) o.focus();
    if (root.classList.contains('menu-open')){ setSheet(false); if (burger) burger.focus(); }
  });

  /* ── mobile sheet ── */
  var burger = document.getElementById('burger'), sheet = document.getElementById('sheet');
  function setSheet(open){
    if (!burger || !sheet) return;
    root.classList.toggle('menu-open', open);
    burger.setAttribute('aria-expanded', String(open)); burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    sheet.classList.toggle('open', open); document.body.style.overflow = open ? 'hidden' : '';
    if (open && hdr) hdr.classList.remove('away');
  }
  if (burger && sheet){
    burger.addEventListener('click', function(){ setSheet(!root.classList.contains('menu-open')); });
    sheet.addEventListener('click', function(e){ if (e.target.closest('a')) setSheet(false); });
    window.addEventListener('resize', function(){ if (window.innerWidth >= 1024) setSheet(false); });
  }

  /* ── mobile "Book a demo" bar: appears once the page hero has scrolled away ── */
  var mbar = document.querySelector('.mbar'), hero = document.querySelector('.page-hero, .hero');
  if (mbar && hero && 'IntersectionObserver' in window){
    document.body.classList.add('has-mbar');
    new IntersectionObserver(function(es){ es.forEach(function(e){ mbar.classList.toggle('show', !e.isIntersecting); }); }).observe(hero);
  }

  /* ── reveals: fade + rise once; everything shows after 2.5 s regardless ── */
  var revealEls = document.querySelectorAll('.reveal, .rv');
  function show(el){ el.classList.add('in'); }
  if ('IntersectionObserver' in window && !reduce){
    var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting){ show(e.target); io.unobserve(e.target); } }); }, {rootMargin: '0px 0px -8% 0px'});
    revealEls.forEach(function(el){ io.observe(el); });
  } else revealEls.forEach(show);
  setTimeout(function(){ revealEls.forEach(show); }, 2500);

  /* ── line-led labels and the closing band's light line draw in once they're on screen ── */
  var lined = Array.prototype.slice.call(document.querySelectorAll('.hero-label, .eyebrow, .sec-head .label, .label.lead, .band:not(.sec), .cta'));
  document.querySelectorAll('.label').forEach(function(el){ var n = el.nextElementSibling; if (n && n.matches('h1, h2, .title') && lined.indexOf(el) < 0) lined.push(el); });
  function lineIn(el){ el.classList.add('ll-in'); }
  lined.forEach(function(el){ el.classList.add('ll'); });
  if ('IntersectionObserver' in window && !reduce){
    var lio = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting){ lineIn(e.target); lio.unobserve(e.target); } }); }, {rootMargin: '0px 0px -6% 0px'});
    lined.forEach(function(el){ lio.observe(el); });
  } else lined.forEach(lineIn);
  setTimeout(function(){ lined.forEach(lineIn); }, 2500);

  /* ── clocks ── */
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
  if (document.querySelector('[data-clock]')){ tick(); setInterval(tick, 1000); }

  /* ── toast ── */
  var toastEl;
  function toast(msg){
    if (!toastEl){ toastEl = document.createElement('div'); toastEl.className = 'toast'; toastEl.setAttribute('role', 'status'); document.body.appendChild(toastEl); }
    toastEl.textContent = msg; toastEl.classList.add('show');
    clearTimeout(toastEl._t); toastEl._t = setTimeout(function(){ toastEl.classList.remove('show'); }, 1800);
  }

  /* ── copy buttons: data-copy="text" ── */
  document.addEventListener('click', function(e){
    var b = e.target.closest('[data-copy]'); if (!b) return;
    var text = b.getAttribute('data-copy');
    function fallback(){ toast('Select and copy: ' + text); }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(function(){ toast('Copied ' + text); }, fallback); else fallback();
  });

  /* ── scramble: decode text in place (400 ms) ── */
  var GLYPHS = 'ABCDEFGHJKLMNPQRSTUVWXYZ0123456789/<>-_';
  function scramble(el, text){
    if (reduce){ el.textContent = text; return; }
    var start = performance.now(), dur = 400;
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

  /* ── count-up: data-count="7" (500 ms) ── */
  function countUp(el){
    var to = +el.getAttribute('data-count'), padTo = (el.getAttribute('data-pad') || '').length, start = performance.now(), dur = 500;
    function fmt(v){ var s = String(v); while (s.length < padTo) s = '0' + s; return s; }
    if (reduce){ el.textContent = fmt(to); return; }
    (function f(now){ var p = Math.min(1, (now - start) / dur), e = 1 - Math.pow(1 - p, 3); el.textContent = fmt(Math.round(to * e)); if (p < 1) requestAnimationFrame(f); })(start);
  }
  document.querySelectorAll('[data-count]').forEach(countUp);

  /* ── run a callback only while an element is on screen ── */
  function whileVisible(el, start, stop){
    if (!('IntersectionObserver' in window)){ start(); return; }
    new IntersectionObserver(function(es){ es.forEach(function(e){ e.isIntersecting ? start() : stop(); }); }, {threshold: 0}).observe(el);
  }

  /* ── middle truncation for file names and addresses: keep the end (name, version, extension, domain);
     anything that isn't a path or an address truncates at the end as usual ──
     midSplit('read ~/projects/payments-api/config/.env.production') → ['read ~/projects/payments-api/config/', '.env.production'] */
  function midSplit(text){
    var at = text.lastIndexOf('@'), slash = text.lastIndexOf('/'), cut;
    if (at > 0 && at > slash) cut = at;                            // an email: keep "@domain"
    else if (slash >= 0) cut = slash + 1 + Math.max(0, text.length - slash - 1 - 24);   // a path: keep the file name (up to 24 characters)
    else return [text, ''];                                        // not a file name: ordinary end truncation
    return [text.slice(0, cut), text.slice(cut)];
  }
  function midHTML(text){
    var p = midSplit(text), e = function(s){ return s.replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); };
    return '<span class="mid" title="' + e(text) + '"><span class="mid-a">' + e(p[0]) + '</span><span class="mid-b"><bdi>' + e(p[1]) + '</bdi></span></span>';
  }
  document.querySelectorAll('[data-mid]').forEach(function(el){ el.innerHTML = midHTML(el.textContent.trim()); });

  /* ── hanging quote marks: a paragraph that opens with a quote mark gets a negative indent equal to the
     mark's own width in its own font, so every line starts on the same edge ── */
  function hangQuotes(){
    var cv = document.createElement('canvas').getContext('2d');
    document.querySelectorAll('main p, main li, main blockquote, main figcaption, main dd').forEach(function(el){
      var txt = el.textContent.replace(/^\s+/, '');
      if (!/^[\u201C\u2018"'\u00AB]/.test(txt)) return;
      var s = getComputedStyle(el);
      if (s.textAlign === 'center') return;               // centred text has no shared edge to protect
      cv.font = s.fontStyle + ' ' + s.fontWeight + ' ' + s.fontSize + ' ' + s.fontFamily;
      el.classList.add('hang');
      el.style.setProperty('--hang', (-cv.measureText(txt.charAt(0)).width).toFixed(2) + 'px');
    });
  }
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(hangQuotes); else hangQuotes();

  /* ── cards catch the light: the pointer position drives a soft highlight, and linked cards tilt up to 2.5° ── */
  if (hoverable.matches){
    document.querySelectorAll('.card, .kc, .pillar, .principle, .item, .corners.hoverable').forEach(function(el){
      if (el.closest('label')) return;
      el.classList.add('lit');
      if (reduce) return;
      var box = null, raf = 0, ev = null;
      el.addEventListener('pointerenter', function(){ box = el.getBoundingClientRect(); });
      el.addEventListener('pointermove', function(e){
        ev = e; if (raf) return;
        raf = requestAnimationFrame(function(){
          raf = 0; if (!box) return;
          var x = (ev.clientX - box.left) / box.width, y = (ev.clientY - box.top) / box.height;
          el.style.setProperty('--mx', (x * 100).toFixed(1) + '%'); el.style.setProperty('--my', (y * 100).toFixed(1) + '%');
          el.style.setProperty('--rx', ((.5 - y) * 5).toFixed(2) + 'deg'); el.style.setProperty('--ry', ((x - .5) * 5).toFixed(2) + 'deg');
        });
      });
      el.addEventListener('pointerleave', function(){ box = null; });
    });
  }

  window.GH = {reduce: reduce, scramble: scramble, toast: toast, pad: pad, whileVisible: whileVisible, countUp: countUp, midSplit: midSplit, midHTML: midHTML};
})();
