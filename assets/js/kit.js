/* RAKSYON page kit behaviour: session timeline, checkpoint diagram, example dashboard, request forms,
   docs contents, glossary filter, approach map and the example daily report.
   Every loop runs only while its element is on screen, and nothing loops under reduced motion. */
(function(){
  'use strict';
  var GH = window.GH || {};
  var reduce = !!GH.reduce || window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function onScreen(el, start, stop, opts){
    if (!('IntersectionObserver' in window)){ start(); return; }
    new IntersectionObserver(function(es){ es.forEach(function(e){ e.isIntersecting ? start() : (stop && stop()); }); }, opts || {threshold: 0}).observe(el);
  }
  function once(el, fn, margin){
    if (!('IntersectionObserver' in window) || reduce){ fn(); return; }
    var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting){ fn(); io.disconnect(); } }); }, {rootMargin: margin || '0px 0px -12% 0px'});
    io.observe(el);
    setTimeout(fn, 4000);   // fail-safe: everything shows, even if the observer never fires
  }
  function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }

  /* ── session timeline: 212 actions, three touched a secret (example session from the product demo) ── */
  document.querySelectorAll('.sess').forEach(function(sess){
    var box = sess.querySelector('.ticks'); if (!box) return;
    var N = 212, seed = 7, html = '', hits = {46: 0, 119: 1, 174: 2};
    var flags = JSON.parse(box.getAttribute('data-flags') || '[]');
    function rnd(){ seed = (seed * 9301 + 49297) % 233280; return seed / 233280; }
    for (var j = 0; j < N; j++){
      var r = rnd(), cls = j in hits ? 't-hit' : r < .42 ? 't-read' : r < .74 ? 't-exec' : r < .93 ? 't-write' : 't-mcp';
      html += '<i class="' + cls + '" style="--d:' + Math.round(j * 4) + 'ms"></i>';
    }
    Object.keys(hits).forEach(function(k){
      var f = flags[hits[k]]; if (!f) return;
      var x = (+k + .5) / N * 100;
      html += '<span class="flag' + (x > 78 ? ' end' : '') + '" style="left:' + x.toFixed(2) + '%;--d:' + Math.round(300 + x * 16) + 'ms">' + esc(f[0]) + '<span class="x"> · ' + esc(f[1]) + '</span></span>';
    });
    box.innerHTML = html + '<span class="head" aria-hidden="true"></span>';
    once(sess, function(){ sess.classList.add('in'); });
  });

  /* ── checkpoint diagram: plays while visible ── */
  document.querySelectorAll('.cp').forEach(function(cp){
    if (reduce) return;
    onScreen(cp, function(){ cp.classList.add('play'); cp.classList.remove('paused'); }, function(){ cp.classList.add('paused'); });
  });

  /* ── example dashboard: numbers count up once, the floating event changes every few seconds ── */
  document.querySelectorAll('.dash').forEach(function(d){
    var nums = d.querySelectorAll('[data-to]');
    function fmt(v){ return Math.round(v).toLocaleString('en-US'); }
    once(d, function(){
      nums.forEach(function(el){
        var to = +el.getAttribute('data-to');
        if (reduce){ el.textContent = fmt(to); return; }
        var t0 = performance.now(), dur = 900;
        (function f(now){ var p = Math.max(0, Math.min(1, (now - t0) / dur)), e = 1 - Math.pow(1 - p, 3); el.textContent = fmt(to * e); if (p < 1) requestAnimationFrame(f); })(t0);
      });
    }, '0px');
    var toast = d.querySelector('.dash-toast'), evs = [];
    try { evs = JSON.parse(toast && toast.getAttribute('data-events') || '[]'); } catch (e) {}
    if (!toast || evs.length < 2 || reduce) return;
    var i = 0, timer = null;
    function swap(){
      toast.classList.add('out');
      setTimeout(function(){
        i = (i + 1) % evs.length; var ev = evs[i];
        toast.querySelector('.tag').className = 'tag ' + ev[0];
        toast.querySelector('.tag').textContent = ev[1];
        toast.querySelector('p').innerHTML = esc(ev[2]) + '<small>' + esc(ev[3]) + '</small>';
        toast.classList.remove('out');
      }, 420);
    }
    onScreen(d, function(){ if (!timer) timer = setInterval(swap, 4200); }, function(){ clearInterval(timer); timer = null; });
  });

  /* ── example daily report: lines arrive in order ── */
  document.querySelectorAll('.report').forEach(function(r){
    r.querySelectorAll('li').forEach(function(li, k){ li.style.transitionDelay = (k * 70) + 'ms'; });
    once(r, function(){ r.classList.add('in'); });
  });

  /* ── approach map: one secret's path, step by step ── */
  document.querySelectorAll('.amap').forEach(function(m){
    var track = m.querySelector('.track i'), s = 0, timer = null;
    function set(n){ s = n; m.setAttribute('data-s', String(n)); if (track) track.style.setProperty('--s', n); }
    set(0);
    if (reduce) return;
    onScreen(m, function(){ if (!timer) timer = setInterval(function(){ set((s + 1) % 4); }, 1800); }, function(){ clearInterval(timer); timer = null; });
    m.querySelectorAll('.amap-path .st').forEach(function(st, k){
      st.addEventListener('mouseenter', function(){ clearInterval(timer); timer = null; set(k); });
    });
  });

  /* ── docs: highlight the section in view; on phones a select jumps between sections ── */
  var toc = document.querySelector('.toc');
  if (toc){
    var links = Array.prototype.slice.call(toc.querySelectorAll('a')), map = {};
    links.forEach(function(a){ map[a.getAttribute('href').slice(1)] = a; });
    var sel = document.getElementById('otp');
    if ('IntersectionObserver' in window){
      var io = new IntersectionObserver(function(es){
        es.forEach(function(e){
          if (!e.isIntersecting) return;
          links.forEach(function(a){ a.removeAttribute('aria-current'); });
          var a = map[e.target.id]; if (a) a.setAttribute('aria-current', 'true');
          if (sel) sel.value = e.target.id;
        });
      }, {rootMargin: '-20% 0px -70% 0px'});
      Object.keys(map).forEach(function(id){ var s = document.getElementById(id); if (s) io.observe(s); });
    }
    if (sel) sel.addEventListener('change', function(){ var t = document.getElementById(sel.value); if (t){ t.scrollIntoView({behavior: reduce ? 'auto' : 'smooth'}); history.replaceState(null, '', '#' + sel.value); } });
  }

  /* ── glossary: filter terms as you type ── */
  var gq = document.getElementById('gq');
  if (gq){
    var terms = Array.prototype.slice.call(document.querySelectorAll('.term')), empty = document.getElementById('gEmpty');
    gq.addEventListener('input', function(){
      var q = gq.value.trim().toLowerCase(), shown = 0;
      terms.forEach(function(t){ var hit = !q || t.textContent.toLowerCase().indexOf(q) >= 0; t.hidden = !hit; if (hit) shown++; });
      document.querySelectorAll('.letter').forEach(function(l){ l.hidden = !l.querySelector('.term:not([hidden])'); });
      if (empty) empty.hidden = shown > 0;
    });
  }

  /* ── request forms: validated here, delivered by forms.js (RK.send) ── */
  document.querySelectorAll('form[data-rk]').forEach(function(form){
    var box = form.closest('.fm'), errLine = form.querySelector('.err-line'), btn = form.querySelector('button[type="submit"]');
    var kind = form.getAttribute('data-rk');
    function setErr(field, text){
      var f = field.closest('.field'); if (!f) return;
      f.classList.toggle('err', !!text);
      var m = f.querySelector('.msg'); if (m) m.textContent = text || '';
      field.setAttribute('aria-invalid', text ? 'true' : 'false');
    }
    form.addEventListener('submit', function(e){
      e.preventDefault();
      if (form.querySelector('[name="_honey"]').value) return;
      var first = null;
      form.querySelectorAll('[required]').forEach(function(f){
        var v = (f.value || '').trim(), msg = '';
        if (!v) msg = f.getAttribute('data-need') || 'Please fill this in.';
        else if (f.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) msg = 'Enter a work email, like you@company.com.';
        setErr(f, msg); if (msg && !first) first = f;
      });
      if (first){ first.focus(); return; }
      var data = {}, fd = new FormData(form);
      fd.forEach(function(v, k){ if (k.charAt(0) === '_' && k !== '_subject') return; data[k] = data[k] ? data[k] + ', ' + v : v; });
      data.topic = kind; data._subject = form.querySelector('[name="_subject"]').value;
      if (errLine) errLine.textContent = '';
      form.classList.add('busy'); btn.disabled = true;
      var label = btn.querySelector('span') || btn, was = label.textContent; label.textContent = 'Sending…';
      if (!window.RK || !RK.send){ form.submit(); return; }
      RK.send(data).then(function(){
        var who = box.querySelector('[data-echo="email"]'); if (who) who.textContent = data.email;
        box.classList.add('sent');
        var done = box.querySelector('.done'); if (done){ done.setAttribute('tabindex', '-1'); done.focus(); }
        if (RK.track) RK.track('Demo request', {page: location.pathname});
      }).catch(function(){
        if (errLine) errLine.innerHTML = 'That didn’t send. Please try again, or email <a href="mailto:sales@raksyon.tech">sales@raksyon.tech</a>.';
      }).then(function(){ form.classList.remove('busy'); btn.disabled = false; label.textContent = was; });
    });
    form.querySelectorAll('[required]').forEach(function(f){ f.addEventListener('input', function(){ if (f.closest('.field').classList.contains('err')) setErr(f, ''); }); });
  });
})();
