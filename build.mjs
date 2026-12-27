// Production build: `npm install` once, then `npm run build`. Output: dist/ (upload its contents to the web root).
// Edit the source files, never dist/. The build stops with an error if an SEO or AI-search check fails.
import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { gzipSync } from 'node:zlib';
import esbuild from 'esbuild';
import { minify } from 'html-minifier-terser';

const OUT = 'dist', SITE = 'https://raksyon.tech/';
// Only these go live; docs, tools and build files stay private.
const COPY = ['assets', '.well-known', 'robots.txt', 'sitemap.xml', 'llms.txt', 'CNAME', '.nojekyll', '_headers', '_redirects'];
const SKIP = new Set(['assets/raksyon-logo.png']); // large original, not used by any page
const read = f => fs.readFileSync(f, 'utf8');
const write = (f, s) => { fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, s); };
const walk = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(e => e.isDirectory() ? walk(d + '/' + e.name) : [d + '/' + e.name]);
const squeeze = (code, loader) => esbuild.transformSync(code, { loader, minify: true, charset: 'utf8', legalComments: 'none' }).code.trim();
const errors = [], fail = (p, m) => errors.push(`${p}: ${m}`);

fs.rmSync(OUT, { recursive: true, force: true });
const pages = fs.readdirSync('.').filter(f => f.endsWith('.html'));
const version = {};
for (const f of [...fs.readdirSync('.').filter(f => /\.(js|css)$/.test(f)), ...COPY.flatMap(c => fs.statSync(c).isDirectory() ? walk(c) : [c])]) {
  if (SKIP.has(f)) continue;
  if (/\.(js|css)$/.test(f)) {
    const code = squeeze(read(f), path.extname(f).slice(1));
    version[f] = createHash('sha256').update(code).digest('hex').slice(0, 8);
    write(`${OUT}/${f}`, code);
  } else { fs.mkdirSync(path.dirname(`${OUT}/${f}`), { recursive: true }); fs.copyFileSync(f, `${OUT}/${f}`); }
}

const LD = /(<script type="application\/ld\+json"[^>]*>)([\s\S]*?)(<\/script>)/g;
for (const p of pages) {
  if (/^google[0-9a-f]+\.html$/.test(p)) { fs.copyFileSync(p, `${OUT}/${p}`); continue; } // Google verification file: byte for byte
  let s = read(p).replace(LD, (_, a, json, z) => a + JSON.stringify(JSON.parse(json)).replace(/</g, '\\u003c') + z);
  // ?v=hash makes browsers fetch a file again only when it has changed
  s = s.replace(/((?:src|href)=")([\w./-]+\.(?:js|css))(")/g, (m, a, f, z) => version[f] ? `${a}${f}?v=${version[f]}${z}` : m);
  s = await minify(s, {
    collapseWhitespace: true, conservativeCollapse: true, removeComments: true,
    minifyCSS: (css, type) => type ? css : squeeze(css, 'css'),
    minifyJS: (js, inline) => inline ? js : squeeze(js, 'js'),
  });
  write(`${OUT}/${p}`, s);
}

// ---- checks, run on the finished files ----
const attr = (s, re) => (s.match(re) || [])[1];
const text = s => s.replace(/<(script|style)[\s\S]*?<\/\1>|<!--[\s\S]*?-->/g, ' ').replace(/<[^>]+>/g, ' ').replace(/&nbsp;|\s+/g, ' ').replace(/\s+/g, ' ').trim();
const locs = [...read('sitemap.xml').matchAll(/<loc>(.*?)<\/loc>/g)].map(m => m[1]);
const seen = { title: {}, description: {} }, ids = {}, html = {};
for (const p of pages) { html[p] = read(`${OUT}/${p}`); ids[p] = new Set([...html[p].matchAll(/\sid="([^"]+)"/g)].map(m => m[1])); }
let indexed = 0;
for (const p of pages) {
  const s = html[p];
  if (/^google/.test(p)) continue;
  if (text(read(p)) !== text(s)) fail(p, 'visible text changed during minifying');
  for (const m of s.matchAll(LD)) { const d = JSON.parse(m[2]); if (!d['@context'] || !(d['@type'] || d['@graph'])) fail(p, 'structured data without a type'); }
  for (const m of s.replace(/(<script[^>]*>)[\s\S]*?<\/script>/g, '$1').matchAll(/\s(?:href|src)="([^"]+)"/g)) {
    if (/^([a-z]+:|\/\/)/i.test(m[1])) continue;
    const [file, hash] = m[1].split('#'), target = file.split('?')[0].replace(/^\//, '') || (file ? 'index.html' : p);
    if (!fs.existsSync(`${OUT}/${target}`)) fail(p, `broken link ${m[1]}`);
    else if (hash && ids[target] && !ids[target].has(hash) && !read(p).includes(`'${hash}'`)) fail(p, `missing anchor ${m[1]}`);
  }
  const url = SITE + (p === 'index.html' ? '' : p), noindex = /name="robots" content="[^"]*noindex/.test(s);
  if (noindex || /http-equiv="refresh"/.test(s)) { if (locs.includes(url)) fail(p, 'hidden page is in the sitemap'); continue; }
  indexed++;
  if (!locs.includes(url)) fail(p, 'missing from the sitemap');
  if (attr(s, /rel="canonical" href="([^"]+)"/) !== url) fail(p, 'wrong canonical address');
  if ((s.match(/<h1[\s>]/g) || []).length !== 1) fail(p, 'needs exactly one h1');
  if (!/<html[^>]+lang=/.test(s)) fail(p, 'no page language');
  for (const [k, v] of [['title', attr(s, /<title>([^<]+)/)], ['description', attr(s, /name="description" content="([^"]+)"/)]]) {
    if (!v) fail(p, `no ${k}`); else if (seen[k][v]) fail(p, `same ${k} as ${seen[k][v]}`); else seen[k][v] = p;
  }
  const og = attr(s, /property="og:image" content="([^"]+)"/);
  if (!og || !fs.existsSync(OUT + '/' + og.replace(SITE, ''))) fail(p, 'share image missing');
  if (!/application\/ld\+json/.test(s)) fail(p, 'no structured data');
  // Most AI crawlers do not run JavaScript, so the content must be in the HTML itself.
  if (text(s.slice(s.indexOf('<h1'), s.indexOf('<footer'))).split(' ').length < 100) fail(p, 'too little text without JavaScript');
}
if (locs.length !== indexed) fail('sitemap.xml', `${locs.length} addresses for ${indexed} public pages`);
if (/^Disallow:\s*\S/m.test(read('robots.txt'))) fail('robots.txt', 'blocks crawlers');
for (const m of read('llms.txt').matchAll(/\]\(([^)]+)\)/g)) if (!locs.includes(m[1])) fail('llms.txt', `not a public page: ${m[1]}`);

if (errors.length) { console.error('BUILD FAILED\n' + errors.join('\n')); process.exit(1); }
const size = (dir, gz) => Object.keys(version).concat(pages).reduce((n, f) => { const b = fs.readFileSync(path.join(dir, f)); return n + (gz ? gzipSync(b).length : b.length); }, 0);
const kb = n => Math.round(n / 1024) + ' KB';
console.log(`Built ${pages.length} pages, ${indexed} public. All SEO and AI-search checks passed.`);
console.log(`HTML, CSS and JS: ${kb(size('.'))} -> ${kb(size(OUT))} (compressed: ${kb(size('.', 1))} -> ${kb(size(OUT, 1))})`);
