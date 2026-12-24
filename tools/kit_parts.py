"""Shared building blocks for the pages written by tools/new_pages.py: page head, icons and
repeated components (event card, dashboard, checkpoint diagram, session timeline, closing band).
Copy comes only from the blueprint and from facts already published on the site."""
import json, html

SITE = 'https://raksyon.tech/'
ARROW = '<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" stroke="currentColor" stroke-width="1.6" fill="none"/></svg>'
CARET = '<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5l3 3 3-3" stroke="currentColor" stroke-width="1.5" fill="none"/></svg>'
DIAMOND = '<svg width="12" height="12" viewBox="0 0 18 18" aria-hidden="true"><rect x="3" y="3" width="12" height="12" transform="rotate(45 9 9)" fill="currentColor"/></svg>'

P = {
 'eye': '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 'stop': '<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/>',
 'shield': '<path d="M12 3l8 3v6c0 4.6-3.3 8-8 9.5C7.3 20 4 16.6 4 12V6z"/>',
 'terminal': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9l3 3-3 3M12 15h5"/>',
 'chip': '<rect x="6" y="6" width="12" height="12" rx="1.5"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
 'server': '<rect x="3" y="4" width="18" height="7" rx="1.5"/><rect x="3" y="13" width="18" height="7" rx="1.5"/><path d="M7 7.5h.01M7 16.5h.01"/>',
 'report': '<path d="M6 2.5h8l4 4v15H6z"/><path d="M14 2.5v4h4M9 12h6M9 16h6"/>',
 'hash': '<path d="M4 9h16M4 15h16M10 3L8 21M16 3l-2 18"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'straight': '<path d="M3 12h17"/><path d="M14 6l6 6-6 6"/>',
 'box': '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M12 12l8-4.5M12 12v9M12 12L4 7.5"/>',
 'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4.2-6 8-6s7 2 8 6"/>',
 'key': '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3M15 8l2 2"/>',
 'lock': '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 018 0v4"/>',
 'layers': '<path d="M12 3l9 4.5-9 4.5-9-4.5z"/><path d="M3 12l9 4.5 9-4.5M3 16.5L12 21l9-4.5"/>',
 'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3z"/>',
 'repo': '<circle cx="6" cy="6" r="2.5"/><circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="8" r="2.5"/><path d="M6 8.5v7M18 10.5c0 3.5-3.5 4.5-9.5 5.5"/>',
 'laptop': '<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M2 19h20"/>',
 'book': '<path d="M4 4.5c3-1 6-1 8 1 2-2 5-2 8-1v15c-3-1-6-1-8 1-2-2-5-2-8-1z"/><path d="M12 5.5v15"/>',
 'az': '<path d="M3 19L7.5 5 12 19M4.7 14h5.6M14 7h6l-6 12h6"/>',
 'help': '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 114 2c-1 .6-1.5 1.1-1.5 2.2M12 17v.01"/>',
 'scale': '<path d="M12 3v18M7 21h10M4 7h16"/><path d="M4 7l-2.5 6h5zM20 7l-2.5 6h5z"/>',
 'calendar': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 'download': '<path d="M12 3v12M7 10l5 5 5-5M5 21h14"/>',
 'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 'info': '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.01"/>',
 'alert': '<path d="M12 3.5l9.5 17h-19z"/><path d="M12 10v5M12 17.8v.01"/>',
 'clockwise': '<path d="M20 12a8 8 0 11-2.3-5.7M20 4v5h-5"/>',
 'chat': '<path d="M4 5h16v11H9l-5 4z"/>',
 'timeline': '<path d="M4 6h16M4 12h10M4 18h13"/><circle cx="20" cy="12" r="1.5"/>',
 'code': '<path d="M8.5 7L3.5 12l5 5M15.5 7l5 5-5 5"/>',
}
def icon(k, s=20, cls=''):
    return '<svg%s width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (' class="%s"' % cls if cls else '', s, s, P[k])
def ib(k, red=False): return '<span class="ib%s">%s</span>' % (' red' if red else '', icon(k))
def e(s): return html.escape(s, quote=True)

def head(stem, title, desc, crumbs, extra_ld=None, body_page=None):
    url = SITE + stem + '.html'
    items = [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + (h if h != 'index.html' else '')} for i, (n, h) in enumerate(crumbs)]
    ld = '<script type="application/ld+json">%s</script>' % json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}, ensure_ascii=False)
    if extra_ld: ld += '\n<script type="application/ld+json">%s</script>' % json.dumps(extra_ld, ensure_ascii=False)
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            '<title>%s</title>\n<meta name="description" content="%s">\n<link rel="canonical" href="%s">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap">\n'
            '<link rel="stylesheet" href="site.css">\n<link rel="stylesheet" href="assets/css/kit.css">\n'
            '<meta name="theme-color" content="#0B0F14">\n'
            '<link rel="icon" href="assets/favicon-32.png" sizes="32x32" type="image/png">\n<link rel="icon" href="assets/icon-192.png" sizes="192x192" type="image/png">\n'
            '<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">\n%s\n'
            '<!-- Analytics (cookieless). Create the site in Plausible, then uncomment:\n'
            '<script defer data-domain="raksyon.tech" src="https://plausible.io/js/script.tagged-events.js"></script>\n'
            '<script>window.plausible = window.plausible || function(){ (window.plausible.q = window.plausible.q || []).push(arguments) }</script>\n-->\n'
            '</head>\n<body data-page="%s">\n'
            '<a class="skip" href="#main">Skip to content</a><header class="hdr"></header><div class="sheet" id="sheet"></div></div>\n'
            ) % (e(title), e(desc), url, ld, body_page or stem)

def foot(scripts=('kit',)):
    s = '<footer></footer>\n<script src="site.js"></script>\n<script src="forms.js" defer></script>\n'
    if 'kit' in scripts: s += '<script src="assets/js/kit.js" defer></script>\n'
    return s + '</body>\n</html>\n'

def crumbs_nav(items):
    out = []
    for i, (n, h) in enumerate(items):
        if i == len(items) - 1: out.append('<span aria-current="page">%s</span>' % n)
        else: out.append('<a href="%s">%s</a><span aria-hidden="true">›</span>' % (h, n))
    return '<nav class="crumbs" aria-label="Breadcrumb">%s</nav>' % ''.join(out)

def band(h2a, h2b, p, primary, secondary=None, label=None, tagline=True):
    """The closing band: centred, under the vertical light line."""
    btns = '<a class="btn btn-primary" href="%s">%s%s</a>' % (primary[1], primary[0], ARROW)
    if secondary: btns += '<a class="btn btn-ghost" href="%s">%s</a>' % (secondary[1], secondary[0])
    return ('<section class="band" aria-labelledby="band-h">\n  <div class="wrap inner">\n'
            + ('    <span class="label">%s</span>\n' % label if label else '')
            + '    <h2 id="band-h">%s <span>%s</span></h2>\n    <div class="side">\n      <p>%s</p>\n      <div class="row">%s</div>\n    </div>\n'
            % (h2a, h2b, p, btns)
            + ('    <p class="tagline">Build fearlessly. We secure the rest.</p>\n' if tagline else '')
            + '  </div>\n</section>\n')

def evc(kind, tag, when, line_html, meta, cls='', note=None, stop=None):
    m = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % kv for kv in meta)
    return ('<div class="evc %s %s"><div class="evc-top"><span class="tag %s">%s</span><time>%s</time></div>'
            '<p class="evc-ln">%s</p>%s%s%s</div>') % (kind, cls, kind if kind in ('ok', 'deny', 'hold') else 'hold', tag, when, line_html,
            ('<div class="stop">%s%s</div>' % (icon('stop', 16), stop)) if stop else '',
            ('<dl class="evc-meta">%s</dl>' % m) if meta else '', ('<span class="evc-note">%s</span>' % note) if note else '')

def evstack(lead, backs, label):
    return '<div class="evstack" role="group" aria-label="%s">%s%s</div>' % (e(label), ''.join(backs), lead)

# ── example dashboard ──
HOURS = [6, 3, 2, 2, 3, 8, 22, 48, 86, 112, 124, 108, 72, 96, 118, 126, 110, 84, 52, 30, 18, 12, 8, 6]   # sums to 1,256
BLOCKED_AT = [10, 15]
def dashboard(title='R-Secure dashboard', org='payments-org'):
    W, H, top = 240.0, 100.0, 130.0
    pts = [(i * W / 23, H - v / top * 92) for i, v in enumerate(HOURS)]
    line = 'M' + ' L'.join('%.1f %.1f' % p for p in pts)
    area = line + ' L240 100 L0 100 Z'
    grid = ''.join('<line class="gl" x1="0" x2="240" y1="%d" y2="%d"/>' % (y, y) for y in (25, 50, 75))
    marks = ''.join('<span class="mk" style="left:%.2f%%;top:%.2f%%"><span class="vh">Blocked at %02d:00</span></span>' % (pts[h][0] / W * 100, pts[h][1], h) for h in BLOCKED_AT)
    events = [["deny", "Blocked", "Claude Code tried to read ~/.ssh/id_ed25519", "Stopped before the read · KEY-001"],
              ["hold", "Indirect", "A script started by Claude Code read ~/.aws/credentials", "Kernel watcher · Linux"],
              ["hold", "Recorded", "Claude Code read ~/payments-api/.env", "Fingerprint 3f9a1c2e · value not stored"]]
    total = sum(HOURS)
    return ('<figure class="dash" aria-label="Example R-Secure dashboard with example data">\n'
            '  <div class="dash-hd"><span class="t"><span class="dot pulse" aria-hidden="true"></span>%s<span class="org"> · %s</span></span><span class="pill">Last 24 hours</span></div>\n'
            '  <div class="kpis">\n'
            '    <div class="kpi"><span>Actions</span><b data-to="%d">%s</b><small>Recorded in 24 hours</small></div>\n'
            '    <div class="kpi hold"><span>Secrets flagged</span><b data-to="7">7</b><small>Fingerprints only</small></div>\n'
            '    <div class="kpi deny"><span>Blocked</span><b data-to="2">2</b><small>Before the read</small></div>\n'
            '  </div>\n'
            '  <div class="chart"><div class="chart-hd"><b>Actions per hour</b><span class="lg"><span><i></i>Actions</span><span><i class="r"></i>Blocked</span></span></div>'
            '<div class="plot"><svg viewBox="0 0 240 100" preserveAspectRatio="none" aria-hidden="true">%s<path class="area" d="%s"/><path class="ln" d="%s"/></svg>%s<span class="cover" aria-hidden="true"></span></div>'
            '<div class="ax" aria-hidden="true"><span>00:00</span><span>06:00</span><span>12:00</span><span>18:00</span><span>23:00</span></div></div>\n'
            '  <div class="tools" aria-label="Actions by AI tool">'
            '<div class="r"><b>Claude Code</b><span class="bar"><i style="--v:.58"></i></span><em>58%%</em></div>'
            '<div class="r"><b>Cursor</b><span class="bar"><i style="--v:.29"></i></span><em>29%%</em></div>'
            '<div class="r"><b>Google Antigravity</b><span class="bar"><i style="--v:.13"></i></span><em>13%%</em></div></div>\n'
            '  <figcaption class="dash-ft"><span>Example data</span><span>Your dashboard runs on your own server</span></figcaption>\n'
            '  <div class="dash-toast" role="status" data-events="%s"><span class="tag deny">Blocked</span><p>Claude Code tried to read ~/.ssh/id_ed25519<small>Stopped before the read · KEY-001</small></p></div>\n'
            '</figure>') % (title, org, total, '{:,}'.format(total), grid, area, line, marks, e(json.dumps(events)))

# ── checkpoint diagram ──
def checkpoint(caption=True):
    run = '<span class="run" aria-hidden="true"><i></i></span>'
    return ('<figure class="cp-wrap">\n'
            '  <figcaption class="vh">How R-Secure works: a developer gives an AI coding tool a task. Every action the tool takes passes the R-Secure hook on the developer’s machine. '
            'Normal actions run and are recorded; critical reads are stopped before they happen. Events, with secrets redacted, go to the R-Secure server on your premises, which feeds the dashboard and daily report.</figcaption>\n'
            '  <div class="cp" aria-hidden="true">\n'
            '    <div class="cp-n dev"><span class="code">Developer</span><b>Gives the agent a task</b><p>“Fix the failing invoice test.”</p></div>\n'
            '    <i class="cx x1">' + run + '</i>\n'
            '    <div class="cp-n tool"><span class="code">AI coding tool</span><b>Claude Code · Cursor · Antigravity</b><p>Reads, edits, runs commands, calls MCP tools</p></div>\n'
            '    <i class="cx x2">' + run + '</i>\n'
            '    <div class="cp-n hook"><span class="code">' + DIAMOND + 'R-Secure hook</span><b>Checks every action</b><p>On the developer’s machine. Files scanned in memory, secrets thrown away.</p></div>\n'
            '    <i class="fk"><span class="s"></span><span class="v"></span><span class="a"></span><span class="b"></span>'
            '<span class="up"><span class="s"></span><span class="v"></span><span class="a"></span></span><span class="dn"><span class="s"></span><span class="v"></span><span class="b"></span></span></i>\n'
            '    <div class="cp-out"><div class="cp-n ok"><span class="tag ok">Logged</span><b>Action runs normally</b><p>Recorded with its session and project</p></div>'
            '<div class="cp-n deny"><span class="tag deny">Blocked</span><b>Critical read stopped</b><p>Before the AI tool sees the file</p></div></div>\n'
            '    <i class="cy">' + run + '<span class="lab">Events · secrets redacted</span></i>\n'
            '    <div class="cp-n srv"><span class="code">R-Secure server · your premises</span><b>Rule Engine + audit log</b><p>Self-hosted. Kept 90 days by default.</p></div>\n'
            '    <i class="cx x3">' + run + '</i>\n'
            '    <div class="cp-n dash"><span class="code">Your team</span><b>Dashboard + daily report</b><p>Plain English, in HTML and Markdown</p></div>\n'
            '  </div>\n'
            + ('  <p class="cp-cap"><span class="tag">Outbound</span>One license check to RAKSYON: the number of agents, the number of events and the server version. Nothing else.</p>\n' if caption else '')
            + '</figure>')

# ── session timeline ──
def session(note='Example session from the R-Secure product demo.'):
    flags = [["09:02", ".env"], ["23:13", "SSH key"], ["33:55", "AWS keys"]]
    return ('<div class="sess">\n'
            '  <div class="sess-hd"><p><b>Example: one Claude Code session, 41 minutes, 212 actions.</b> Three of them touched a secret.</p>\n'
            '  <div class="legend" aria-hidden="true"><span><i style="background:rgba(var(--fg-rgb),.2)"></i>Read</span><span><i style="background:rgba(var(--fg-rgb),.48)"></i>Command</span>'
            '<span><i style="background:rgba(var(--fg-rgb),.78)"></i>Edit</span><span><i style="background:var(--text)"></i>MCP call</span><span><i style="background:var(--deny)"></i>Touched a secret</span></div></div>\n'
            '  <div class="ticks" role="img" aria-label="Example timeline of 212 AI tool actions across 41 minutes. Three touched a secret: a .env file read at 9 minutes, an SSH key read blocked at 23 minutes, and AWS keys read by a script at 34 minutes." data-flags="%s"></div>\n'
            '  <div class="ticks-axis" aria-hidden="true"><span>00:00</span><span>10:00</span><span>20:00</span><span>30:00</span><span>41:12</span></div>\n'
            '  <p class="note">%s</p>\n'
            '</div>') % (e(json.dumps(flags)), note)
