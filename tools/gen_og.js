// Render one 1200×630 link-preview image per page, in the site's dark design, from each page's own headline.
// usage: node gen_og.js og-pages.json outDir
const { chromium } = require('playwright');
const fs = require('fs');
const F = __dirname + '/node_modules';
const font = (p) => 'data:font/woff2;base64,' + fs.readFileSync(p).toString('base64');
const INTER = font(F + '/@fontsource-variable/inter/files/inter-latin-wght-normal.woff2');
const MONO = font(F + '/@fontsource/jetbrains-mono/files/jetbrains-mono-latin-500-normal.woff2');
// eased alpha curve, same as the site's gradients
const CURVE = [[0,1],[.19,.738],[.34,.541],[.47,.382],[.565,.278],[.65,.194],[.73,.126],[.802,.075],[.861,.042],[.91,.021],[.952,.008],[.982,.002],[1,0]];
const eased = (rgb, a, from, to) => CURVE.map(([t, k]) => `rgba(${rgb},${(a * k).toFixed(4)}) ${(from + (to - from) * t).toFixed(2)}%`).join(',');
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const tpl = (p) => `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Inter;font-weight:100 900;src:url(${INTER}) format('woff2')}
@font-face{font-family:JBM;font-weight:500;src:url(${MONO}) format('woff2')}
*{box-sizing:border-box;margin:0}
html,body{width:1200px;height:630px;overflow:hidden;background:#0B0F14;font-family:Inter;color:#E7ECF3;-webkit-font-smoothing:antialiased}
.glow{position:absolute;inset:0;background:radial-gradient(ellipse 60% 75% at 92% 18%,${eased('229,72,77', .16, 0, 100)})}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(133,147,168,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(133,147,168,.07) 1px,transparent 1px);background-size:56px 56px;
  -webkit-mask-image:radial-gradient(ellipse 70% 90% at 85% 30%,${eased('0,0,0', 1, 10, 75)})}
.dia{position:absolute;right:-90px;top:150px;width:330px;height:330px;transform:rotate(45deg);border:1.5px solid rgba(229,72,77,.32)}
.dia::after{content:"";position:absolute;inset:44px;border:1.5px solid rgba(229,72,77,.16)}
.in{position:absolute;inset:0;padding:64px 72px;display:flex;flex-direction:column}
.brand{display:flex;align-items:center;gap:14px;font-weight:700;font-size:26px;letter-spacing:.08em}
.eb{margin-top:auto;font-weight:600;font-size:20px;letter-spacing:.06em;text-transform:uppercase;color:#E5484D}
h1{margin-top:20px;font-weight:600;letter-spacing:-.025em;line-height:1.06;font-size:76px;max-width:1000px}
h1 span{display:block;white-space:nowrap}
h1 span+span{color:#A3B0C2}
.foot{margin-top:48px;display:flex;align-items:center;gap:28px;font-size:20px;color:#A3B0C2}
.foot i{display:inline-block;width:9px;height:9px;border-radius:50%;background:#4EC491;margin-right:10px;vertical-align:2px}
.url{margin-left:auto;font-family:JBM;font-size:19px;color:#8593A8;font-variant-numeric:slashed-zero}
</style></head><body>
<div class="glow"></div><div class="grid"></div><div class="dia"></div>
<div class="in">
  <div class="brand"><svg width="22" height="22" viewBox="0 0 18 18"><rect x="3" y="3" width="12" height="12" transform="rotate(45 9 9)" fill="#E5484D"/></svg>RAKSYON</div>
  <div class="eb">${esc(p.eyebrow)}</div>
  <h1>${p.h1.map(l => `<span>${esc(l)}</span>`).join('')}</h1>
  <div class="foot"><span><i></i>Self-hosted</span><span><i></i>Secrets never stored</span><span><i></i>Claude Code · Cursor · Antigravity</span><span class="url">raksyon.tech</span></div>
</div>
<script>
  // shrink the headline until every line fits
  const h = document.querySelector('h1'); let s = 76;
  while ([...h.children].some(c => c.scrollWidth > 1000) && s > 44) { s -= 2; h.style.fontSize = s + 'px'; }
</script></body></html>`;
(async () => {
  const [json, out] = process.argv.slice(2); fs.mkdirSync(out, {recursive: true});
  const pages = JSON.parse(fs.readFileSync(json, 'utf8'));
  const b = await chromium.launch(); const pg = await (await b.newContext({viewport: {width: 1200, height: 630}})).newPage();
  for (const p of pages) {
    await pg.setContent(tpl(p), {waitUntil: 'load'}); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(100);
    const fit = await pg.evaluate(() => getComputedStyle(document.querySelector('h1')).fontSize);
    await pg.screenshot({path: `${out}/${p.stem}.png`});
    console.log(p.stem, fit);
  }
  await b.close();
})();
