"""Rule: a search result or a shared link shows a real title, a description and a picture.
Writes one consistent Open Graph + Twitter block into every page, pointing at that page's own
1200×630 preview image in assets/og/ (rendered from the page's headline).
usage (from the site root): python3 tools/meta.py"""
import re, html, json, os

TITLES = {   # ≤ 60 characters so search results don't cut them off
    'index.html': 'R-Secure by RAKSYON: Self-Hosted AI Coding Security',
    'security.html': 'R-Secure Security: What Leaves Your Network | RAKSYON',
    'faq.html': 'R-Secure FAQ: Security for AI Coding Tools | RAKSYON',
    'compare.html': 'Compare R-Secure with AI Agent Security Tools | RAKSYON',
    'compare-sentience.html': 'R-Secure vs. Sentience: AI Coding Security | RAKSYON',
    'compare-nexovern.html': 'R-Secure vs. Nexovern: AI Agent Security | RAKSYON',
    'solutions.html': 'R-Secure Solutions: Security, Engineering, Audit | RAKSYON',
    'solutions-security-teams.html': 'AI Coding Tool Monitoring for Security Teams | RAKSYON',
    'solutions-engineering.html': 'R-Secure for Engineering Leaders: Fast, Secure AI Tools',
    'solutions-audit-evidence.html': 'R-Secure for Audits: Evidence of AI Coding Tool Control',
    'trial.html': 'Start an R-Secure Trial on Your Own Machines | RAKSYON',
    'demo.html': 'Book an R-Secure Demo | RAKSYON',
    'docs.html': 'R-Secure Docs: Install, Requirements, Rules | RAKSYON',
    'compare-alternatives.html': 'AI Gateways, Scanners, EDR or R-Secure? | RAKSYON',
    'resources.html': 'AI Coding Tool Security Resources | RAKSYON',
    'glossary.html': 'AI Coding Tool Security Glossary | RAKSYON',
}
DESCRIPTIONS = {   # 120–160 characters
    'about.html': 'Build fearlessly. We secure the rest. RAKSYON’s vision, its three values, and how the team behind R-Secure builds security for AI coding tools.',
    'solutions.html': 'How security teams, engineering leaders and auditors use R-Secure to see, stop and prove what AI coding tools like Claude Code and Cursor touch.',
    'solutions-audit-evidence.html': 'A 90-day audit log and a daily report of every AI coding tool action, kept on your own servers. Records you can hand to an auditor, not promises.',
    'solutions-engineering.html': 'No proxy, no VPN, an agent under 5 MB. If R-Secure is down, AI tools keep working. Start a trial on your own machines, same setup as a full rollout.',
    'demo.html': 'A 30-minute walkthrough of R-Secure on real AI agent activity, with a RAKSYON engineer. Bring your questions about data handling and rollout.',
    'resources.html': 'The AI coding tool security glossary, FAQ, R-Secure docs, comparisons and product overview, in one place for buyers, reviewers and developers.',
    'contact.html': 'Book an R-Secure demo, start a trial, ask about security and data handling, get support or reach the press team. A person reads every message.',
}
HEADLINES = {p['stem'] + '.html': p['h1'] for p in json.load(open(os.path.join(os.path.dirname(__file__), 'og-headlines.json'), encoding='utf-8'))}
SKIP = {'googlea92d2de8a11e756c.html', 'privacy.html', 'trust.html', 'use-cases.html'}   # verification file and redirect stubs

def attr(v): return html.escape(v, quote=True)

def run(path):
    t = open(path, encoding='utf-8').read()
    if path in TITLES: t = re.sub(r'<title>.*?</title>', '<title>%s</title>' % html.escape(TITLES[path], quote=False), t, count=1)
    if path in DESCRIPTIONS: t = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % attr(DESCRIPTIONS[path]), t, count=1)
    title = html.unescape(re.search(r'<title>(.*?)</title>', t).group(1))
    desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', t).group(1))
    canon = re.search(r'<link rel="canonical" href="([^"]+)">', t)
    url = canon.group(1) if canon else 'https://raksyon.tech/' + path
    stem = path[:-5]
    img = 'https://raksyon.tech/assets/og/%s.jpg' % (stem if os.path.exists('assets/og/%s.jpg' % stem) else 'default')
    lines = HEADLINES.get(path, ['Let agents build.', 'Secrets stay inside.'])
    alt = 'RAKSYON R-Secure: ' + ' '.join(lines)
    # drop the old social tags, then write one clean block after the canonical/description
    t = re.sub(r'[ \t]*<meta (?:property|name)="(?:og|twitter):[^"]*" content="[^"]*">\n?', '', t)
    block = '\n'.join([
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="RAKSYON">',
        '<meta property="og:locale" content="en_US">',
        '<meta property="og:title" content="%s">' % attr(title),
        '<meta property="og:description" content="%s">' % attr(desc),
        '<meta property="og:url" content="%s">' % attr(url),
        '<meta property="og:image" content="%s">' % img,
        '<meta property="og:image:type" content="image/jpeg">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="%s">' % attr(alt),
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="twitter:title" content="%s">' % attr(title),
        '<meta name="twitter:description" content="%s">' % attr(desc),
        '<meta name="twitter:image" content="%s">' % img,
        '<meta name="twitter:image:alt" content="%s">' % attr(alt),
    ])
    anchor = canon.group(0) if canon else re.search(r'<meta name="description" content="[^"]*">', t).group(0)
    t = t.replace(anchor, anchor + '\n' + block, 1)
    open(path, 'w', encoding='utf-8').write(t)
    print('%-24s %2d chars title · %3d chars description · %s' % (path, len(title), len(desc), img.rsplit('/', 1)[1]))

if __name__ == '__main__':
    for f in sorted(p for p in os.listdir('.') if p.endswith('.html') and p not in SKIP): run(f)
