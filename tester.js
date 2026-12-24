/* ── follow one action (shared with r-secure.html) ── */
(function(){
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var acts = document.getElementById('acts'); if (!acts) return;
  function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  var ACTS = [
    {name:'Read a source file', tool:'Claude Code', cmd:'read src/billing/invoice.ts', via:'Claude Code hook', viaS:'native', rule:'No rule matched', ruleS:'checked by the Rule Engine', cls:'ok', verdict:'Logged',
     keep:'<span class="k">tool</span>     claude-code\n<span class="k">action</span>   read\n<span class="k">path</span>     src/billing/invoice.ts\n<span class="k">session</span>  s412 · billing-web', never:'File contents. Only the action and the path are recorded.', note:'Ordinary work is recorded and left alone. Developers keep working exactly as before.'},
    {name:'Edit a file', tool:'Cursor', cmd:'edit src/billing/invoice.ts  +18 −4', via:'Cursor hook', viaS:'native', rule:'No rule matched', ruleS:'checked by the Rule Engine', cls:'ok', verdict:'Logged',
     keep:'<span class="k">tool</span>     cursor\n<span class="k">action</span>   edit\n<span class="k">path</span>     src/billing/invoice.ts\n<span class="k">change</span>   +18 −4', never:'Your code. The record names the file and the size of the change, not its contents.', note:'Every edit is on the record, so you can see what an agent changed and when.'},
    {name:'Read a .env file', tool:'Claude Code', cmd:'read ~/payments-api/.env', via:'Claude Code hook', viaS:'scanned in memory on the laptop', rule:'SEC-001 · SEC-008', ruleS:'environment file · Stripe secret key', cls:'hold', verdict:'Critical · recorded',
     keep:'<span class="k">path</span>        ~/payments-api/.env\n<span class="k">rules</span>       SEC-001, SEC-008\n<span class="k">fingerprint</span> 3f9a1c2e\n<span class="k">severity</span>    critical', never:'The Stripe key itself. It was scanned in memory on the laptop and thrown away; only an 8-character fingerprint is kept.', note:'Your team sees which secret was exposed, and where, without the secret ever being stored.'},
    {name:'Read an SSH key', tool:'Google Antigravity', cmd:'read ~/.ssh/id_ed25519', via:'Antigravity hook', viaS:'native', rule:'KEY-001', ruleS:'private key · critical', cls:'deny', verdict:'Blocked',
     keep:'<span class="k">path</span>     ~/.ssh/id_ed25519\n<span class="k">rule</span>     KEY-001\n<span class="k">outcome</span>  blocked before the read\n<span class="k">machine</span>  priya-mbp', never:'The key. The hook stopped the read, so the AI tool never saw the file.', note:'For critical matches, the hook stops the read before it happens.'},
    {name:'A script reads AWS keys', tool:'Claude Code → python', cmd:'python scripts/sync.py  →  ~/.aws/credentials', via:'Kernel watcher', viaS:'Linux · bpftrace', rule:'CLD-001', ruleS:'cloud credentials', cls:'hold', verdict:'Indirect · flagged',
     keep:'<span class="k">process</span>  python scripts/sync.py\n<span class="k">parent</span>   claude-code\n<span class="k">path</span>     ~/.aws/credentials\n<span class="k">rule</span>     CLD-001 · indirect', never:'The credentials. The read is recorded with its rule and fingerprint only.', note:'The hook never saw this read. The kernel watcher did, and indirect events lead the daily report.'}
  ];
  var tester = document.getElementById('tester'), panel = document.getElementById('panel'), stages = document.getElementById('stages'), body = document.getElementById('pBody');
  var TAG = acts.getAttribute('data-tag') || 'vt';
  if (!acts.children.length) acts.innerHTML = ACTS.map(function(a, i){
    return '<button class="act" type="button" role="tab" id="act-' + i + '" aria-controls="panel" aria-selected="' + (i === 0) + '" tabindex="' + (i === 0 ? 0 : -1) + '"><span class="n">0' + (i + 1) + '</span><b>' + esc(a.name) + '</b><span class="' + TAG + ' ' + a.cls + '">' + esc(a.verdict.split(' · ')[0]) + '</span><small>' + esc(a.tool) + '</small><i class="bar"></i></button>';
  }).join('');
  var tabs = [].slice.call(acts.querySelectorAll('.act')), cur = 0, auto = !reduce, timer = 0;
  function set(id, html){ document.getElementById(id).innerHTML = html; }
  function fill(a){
    set('pTool', esc(a.tool)); set('pCmd', esc(a.cmd));
    set('sVia', esc(a.via) + '<small>' + esc(a.viaS) + '</small>');
    set('sRule', esc(a.rule) + '<small>' + esc(a.ruleS) + '</small>');
    set('sVerdict', '<span class="' + TAG + ' ' + a.cls + '">' + esc(a.verdict) + '</span>');
    document.getElementById('sOut').className = 'stage verdict ' + a.cls;
    set('kKeep', a.keep); set('kNever', esc(a.never)); set('pNote', esc(a.note));
  }
  function show(i, user){
    cur = i;
    tabs.forEach(function(b, k){ b.setAttribute('aria-selected', k === i); b.tabIndex = k === i ? 0 : -1; });
    panel.setAttribute('aria-labelledby', 'act-' + i);
    if (reduce){ fill(ACTS[i]); stages.classList.add('run'); }
    else {
      stages.classList.remove('run'); body.style.opacity = '.25';
      setTimeout(function(){ fill(ACTS[i]); body.style.opacity = ''; void stages.offsetWidth; stages.classList.add('run'); }, 200);
    }
    tester.classList.remove('auto'); void tester.offsetWidth; if (auto) tester.classList.add('auto');
    if (user) setAuto(false);
  }
  function next(){ show((cur + 1) % ACTS.length); }
  function setAuto(on){ auto = on; tester.classList.toggle('auto', on); clearInterval(timer); timer = on ? setInterval(next, 5200) : 0; }
  tabs.forEach(function(b, i){
    b.addEventListener('click', function(){ show(i, true); });
    b.addEventListener('keydown', function(e){
      var d = e.key === 'ArrowDown' || e.key === 'ArrowRight' ? 1 : e.key === 'ArrowUp' || e.key === 'ArrowLeft' ? -1 : 0;
      if (d){ e.preventDefault(); var k = (i + d + ACTS.length) % ACTS.length; show(k, true); tabs[k].focus(); }
    });
  });
  if (!document.getElementById('pCmd').textContent) fill(ACTS[0]);
  show(0);
  if (reduce) return;
  if ('IntersectionObserver' in window){
    new IntersectionObserver(function(es){ es.forEach(function(e){ clearInterval(timer); if (e.isIntersecting && auto) timer = setInterval(next, 5200); }); }, {threshold: 0}).observe(tester);
  } else setAuto(true);
})();
