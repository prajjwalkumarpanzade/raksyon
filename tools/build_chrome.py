"""Write the shared header, mobile sheet, mobile CTA bar and footer into every page,
and swap the head to the dark design system (fonts, theme colour, js class).
Run from the site root:  python3 build_chrome.py page.html [page.html ...]
Idempotent: chrome blocks are fenced with <!-- chrome:* --> markers."""
import re, sys

ARROW = '<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" stroke="currentColor" stroke-width="1.6" fill="none"/></svg>'
CARET = '<svg width="10" height="10" viewBox="0 0 10 10" aria-hidden="true"><path d="M2 4l3 3 3-3" stroke="currentColor" stroke-width="1.5" fill="none"/></svg>'
MOON = '<svg class="i-moon" width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M14.5 11.2A6.5 6.5 0 016.8 3.5a6.5 6.5 0 107.7 7.7z" stroke="currentColor" stroke-width="1.5" fill="none" stroke-linejoin="round"/></svg>'
SUN = '<svg class="i-sun" width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><circle cx="9" cy="9" r="3.2" stroke="currentColor" stroke-width="1.5" fill="none"/><path d="M9 1.5v2M9 14.5v2M1.5 9h2M14.5 9h2M3.7 3.7l1.4 1.4M12.9 12.9l1.4 1.4M3.7 14.3l1.4-1.4M12.9 5.1l1.4-1.4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>'
# Runs in <head> before paint: js class, then the saved theme (or ?theme=light|dark). Dark is the default.
THEME_INIT = "<script>(function(d){d.classList.add('js');var t=null;try{t=localStorage.getItem('rk-theme')}catch(e){}var q=/[?&]theme=(light|dark)/.exec(location.search);if(q)t=q[1];if(t==='light'){d.setAttribute('data-theme','light');var m=document.querySelector('meta[name=theme-color]');if(m)m.content='#FFFFFF'}})(document.documentElement)</script>"
DIAMOND = '<svg width="{s}" height="{s}" viewBox="0 0 18 18" aria-hidden="true"><rect x="3" y="3" width="12" height="12" transform="rotate(45 9 9)" fill="#E5484D"/></svg>'
IC = {
 'shield': '<path d="M8 1.5l5.5 2v4.2c0 3.2-2.3 5.6-5.5 6.8-3.2-1.2-5.5-3.6-5.5-6.8V3.5z" stroke="currentColor" stroke-width="1.3" fill="none" stroke-linejoin="round"/>',
 'lock': '<rect x="3" y="7" width="10" height="7" rx="1.5" stroke="currentColor" stroke-width="1.3" fill="none"/><path d="M5.5 7V5a2.5 2.5 0 015 0v2" stroke="currentColor" stroke-width="1.3" fill="none"/>',
 'clock': '<circle cx="8" cy="8" r="6.2" stroke="currentColor" stroke-width="1.3" fill="none"/><path d="M8 4.5V8l2.4 1.6" stroke="currentColor" stroke-width="1.3" fill="none" stroke-linecap="round"/>',
 'doc': '<path d="M4 1.8h5.2L12.5 5v9.2H4z" stroke="currentColor" stroke-width="1.3" fill="none" stroke-linejoin="round"/><path d="M9 2v3.3h3.3M6 8.5h4.5M6 11h4.5" stroke="currentColor" stroke-width="1.3" fill="none"/>',
 'info': '<circle cx="8" cy="8" r="6.2" stroke="currentColor" stroke-width="1.3" fill="none"/><path d="M8 7.2V11M8 5v.2" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>',
 'user': '<circle cx="8" cy="5.5" r="2.7" stroke="currentColor" stroke-width="1.3" fill="none"/><path d="M2.8 14c.6-2.8 2.7-4.2 5.2-4.2s4.6 1.4 5.2 4.2" stroke="currentColor" stroke-width="1.3" fill="none"/>',
 'mail': '<rect x="1.8" y="3.2" width="12.4" height="9.6" rx="1.5" stroke="currentColor" stroke-width="1.3" fill="none"/><path d="M2.5 4.2L8 8.6l5.5-4.4" stroke="currentColor" stroke-width="1.3" fill="none"/>',
 'grid': '<rect x="2" y="2" width="5" height="5" rx="1" stroke="currentColor" stroke-width="1.3" fill="none"/><rect x="9" y="2" width="5" height="5" rx="1" stroke="currentColor" stroke-width="1.3" fill="none"/><rect x="2" y="9" width="5" height="5" rx="1" stroke="currentColor" stroke-width="1.3" fill="none"/><rect x="9" y="9" width="5" height="5" rx="1" stroke="currentColor" stroke-width="1.3" fill="none"/>',
 'code': '<path d="M5.5 4.5L2 8l3.5 3.5M10.5 4.5L14 8l-3.5 3.5" stroke="currentColor" stroke-width="1.3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
 'check': '<path d="M4 1.8h8v12.4H4z" stroke="currentColor" stroke-width="1.3" fill="none" stroke-linejoin="round"/><path d="M6 8.2l1.6 1.6L10.5 6.6" stroke="currentColor" stroke-width="1.3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
 'scale': '<path d="M8 2v12M4 14h8M3 4h10" stroke="currentColor" stroke-width="1.3" fill="none" stroke-linecap="round"/><path d="M3 4L1.5 8.5h3zM13 4l-1.5 4.5h3z" stroke="currentColor" stroke-width="1.2" fill="none" stroke-linejoin="round"/>',
 'layers': '<path d="M8 2l6 3-6 3-6-3z" stroke="currentColor" stroke-width="1.3" fill="none" stroke-linejoin="round"/><path d="M2 8l6 3 6-3M2 11l6 3 6-3" stroke="currentColor" stroke-width="1.3" fill="none" stroke-linejoin="round"/>',
 'book': '<path d="M2 3.2c2-.8 4-.8 6 .6 2-1.4 4-1.4 6-.6v9.6c-2-.8-4-.8-6 .6-2-1.4-4-1.4-6-.6z" stroke="currentColor" stroke-width="1.3" fill="none" stroke-linejoin="round"/><path d="M8 3.8v9.6" stroke="currentColor" stroke-width="1.3"/>',
 'az': '<path d="M2.5 12.5L5 4l2.5 8.5M3.3 10h3.4M9.5 5h4l-4 7.5h4" stroke="currentColor" stroke-width="1.3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
 'help': '<circle cx="8" cy="8" r="6.2" stroke="currentColor" stroke-width="1.3" fill="none"/><path d="M6.2 6.3a1.9 1.9 0 113 1.5c-.7.4-1.2.8-1.2 1.6M8 11.4v.2" stroke="currentColor" stroke-width="1.3" fill="none" stroke-linecap="round"/>',
 'terminal': '<rect x="1.8" y="2.8" width="12.4" height="10.4" rx="1.5" stroke="currentColor" stroke-width="1.3" fill="none"/><path d="M4.5 6.5L6.5 8l-2 1.5M8 10h3.5" stroke="currentColor" stroke-width="1.3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
}
def ic(k): return '<svg class="ic" width="16" height="16" viewBox="0 0 16 16" aria-hidden="true">' + IC[k] + '</svg>'

# Seven groups, as in the sitemap: Product, Solutions, Pricing, Docs, Compare, Resources, Company.
# Header: five dropdowns plus Pricing and Docs as plain links (Trial and Book a demo are the header buttons).
PRODUCT = [('r-secure.html', 'R-Secure', 'See, stop and prove what AI tools touch', 'shield'),
           ('security.html', 'Security &amp; data handling', 'What leaves your network: nothing', 'lock'),
           ('changelog.html', 'Timeline &amp; updates', 'What ships today, and what’s in development', 'clock'),
           ('assets/raksyon-r-secure-overview.pdf', 'Product overview', 'A PDF to forward to your team', 'doc')]
SOLUTIONS = [('solutions.html', 'Overview', 'One product, three people who need it', 'grid'),
             ('solutions-security-teams.html', 'For security teams', 'See and stop what AI tools touch', 'shield'),
             ('solutions-engineering.html', 'For engineering leaders', 'Fast AI tools that pass the review', 'code'),
             ('solutions-audit-evidence.html', 'For audit evidence', 'Records you can hand to an auditor', 'check')]
COMPARE = [('compare.html', 'Overview', 'How we stack up, and what to ask', 'scale'),
           ('compare-sentience.html', 'R-Secure vs. Sentience', 'Checked 28 Nov 2026', 'doc'),
           ('compare-nexovern.html', 'R-Secure vs. Nexovern', 'Nexovern claims as of 6 Nov 2026', 'doc'),
           ('compare-alternatives.html', 'Other approaches', 'Gateways, scanners, EDR or R-Secure', 'layers')]
RESOURCES = [('resources.html', 'Overview', 'Guides, references and downloads', 'book'),
             ('glossary.html', 'Glossary', 'AI coding tool security, defined', 'az'),
             ('faq.html', 'FAQ', 'Questions teams ask before they deploy', 'help')]
COMPANY = [('about.html', 'About', 'Vision, values and how we build', 'info'),
           ('careers.html', 'Careers', 'Join the watch', 'user'),
           ('contact.html', 'Contact', 'Sales, security review, support', 'mail'),
           ('privacy-policy.html', 'Privacy policy', 'What this website collects', 'lock')]
PRICING = [('pricing.html', 'Pricing', '', ''), ('trial.html', 'Start a trial', '', ''), ('demo.html', 'Book a demo', '', '')]
DOCS = [('docs.html', 'Docs', '', ''), ('docs.html#quickstart', 'Quickstart', '', ''), ('docs.html#requirements', 'Requirements', '', '')]
DEMO = 'demo.html'
TRIAL = 'trial.html'
MBAR_PAGES = {'r-secure.html', 'pricing.html', 'security.html', 'changelog.html', 'solutions.html', 'solutions-security-teams.html',
              'solutions-engineering.html', 'solutions-audit-evidence.html', 'compare.html', 'compare-alternatives.html', 'docs.html'}

def cur(href, page): return ' aria-current="page"' if href == page else ''

def header(page):
    def dd(i, label, items):
        on = any(h == page for h, *_ in items)
        lis = ''.join('<li><a href="%s"%s>%s<span><b>%s</b><span>%s</span></span></a></li>' % (h, cur(h, page), ic(k), n, d) for h, n, d, k in items)
        return ('<li><button class="top%s" type="button" aria-expanded="false" aria-controls="dd-%s">%s%s</button>'
                '<div class="dd" id="dd-%s"><ul>%s</ul></div></li>') % (' current' if on else '', i, label, CARET, i, lis)
    link = lambda h, n, also=(): '<li><a class="top%s" href="%s"%s>%s</a></li>' % (' current' if page in also else '', h, cur(h, page), n)
    nav = (dd('product', 'Product', PRODUCT) + dd('solutions', 'Solutions', SOLUTIONS) + link('pricing.html', 'Pricing', ('trial.html', 'demo.html'))
           + link('docs.html', 'Docs') + dd('compare', 'Compare', COMPARE) + dd('resources', 'Resources', RESOURCES) + dd('company', 'Company', COMPANY))
    def grp(title, items, open_=False):
        on = any(h == page for h, *_ in items)
        links = ''.join('<a href="%s"%s>%s</a>' % (h, cur(h, page), n) for h, n, *_ in items)
        return '<details class="grp"%s><summary>%s%s</summary><div>%s</div></details>' % (' open' if (open_ or on) else '', title, CARET, links)
    return ('<!-- chrome:header -->\n<a class="skip" href="#main">Skip to content</a>\n'
            '<header class="hdr">\n  <div class="wrap">\n'
            '    <a class="brand" href="index.html" aria-label="RAKSYON home">' + DIAMOND.format(s=18) + 'RAKSYON</a>\n'
            '    <nav aria-label="Primary"><ul class="hnav">' + nav + '</ul></nav>\n'
            '    <button class="theme-btn" id="themeBtn" type="button" aria-label="Switch to light theme" aria-pressed="false">' + MOON + SUN + '</button>\n'
            '    <div class="hdr-cta"><a class="btn btn-ghost" href="' + TRIAL + '">Start a trial</a><a class="btn btn-primary" href="' + DEMO + '">Book a demo</a></div>\n'
            '    <button class="burger" id="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="sheet"><svg class="i-open" width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M3 6h14M3 10h14M3 14h14" stroke="currentColor" stroke-width="1.6"/></svg><svg class="i-close" width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 5l10 10M15 5L5 15" stroke="currentColor" stroke-width="1.6"/></svg></button>\n'
            '  </div>\n</header>\n'
            '<div class="sheet" id="sheet">'
            + grp('Product', PRODUCT[:3], True) + grp('Solutions', SOLUTIONS) + grp('Pricing', PRICING[:1] + [('trial.html', 'Start a trial')])
            + '<a class="solo" href="docs.html"%s>Docs</a>' % cur('docs.html', page)
            + grp('Compare', COMPARE) + grp('Resources', RESOURCES) + grp('Company', COMPANY) +
            '<div class="btns"><a class="btn btn-primary" href="' + DEMO + '">Book a demo</a><a class="btn btn-ghost" href="' + TRIAL + '">Start a trial</a></div></div>\n'
            '<!-- /chrome:header -->')

def mbar(page):
    if page not in MBAR_PAGES: return ''
    return '<!-- chrome:mbar --><div class="mbar"><a class="btn btn-primary" href="' + DEMO + '">Book a demo</a></div><!-- /chrome:mbar -->\n'

def footer(page):
    col = lambda title, items: '<div><span class="label">%s</span><ul>%s</ul></div>' % (title, ''.join('<li><a href="%s"%s>%s</a></li>' % (h, cur(h, page), n) for h, n, *_ in items))
    short = lambda items, names: [(h, nm) for (h, *_), nm in zip(items, names)]
    return ('<!-- chrome:footer -->\n<footer class="ftr">\n  <div class="wrap">\n'
            '    <div class="ftop"><div><a class="brand" href="index.html" aria-label="RAKSYON home">' + DIAMOND.format(s=16) + 'RAKSYON</a>'
            '<p>R-Secure: self-hosted security for AI coding tools. Let agents build. Secrets stay inside.</p></div>'
            '<div class="fvalues"><span>Vigilance</span><span>Precision</span><span>Resilience</span></div></div>\n'
            '    <div class="fgrid">\n      '
            + col('Product', short(PRODUCT, ['R-Secure', 'Security', 'Timeline &amp; updates', 'Product overview (PDF)']))
            + col('Solutions', short(SOLUTIONS, ['Overview', 'Security teams', 'Engineering', 'Audit evidence']))
            + col('Pricing', short(PRICING, ['Pricing', 'Start a trial', 'Book a demo']))
            + col('Docs', short(DOCS, ['Docs', 'Quickstart', 'Requirements']))
            + col('Compare', short(COMPARE, ['Overview', 'vs. Sentience', 'vs. Nexovern', 'Other approaches']))
            + col('Resources', short(RESOURCES, ['Overview', 'Glossary', 'FAQ']))
            + col('Company', short(COMPANY, ['About', 'Careers', 'Contact', 'Privacy policy']))
            + '\n    </div>\n    <div class="fbase"><span>© 2026 RAKSYON · Built by RAKSYON · Build fearlessly. We secure the rest.</span>'
            '<span class="ftrust"><a href="security.html#disclosure">Report a vulnerability</a><a href=".well-known/security.txt">security.txt</a><a href="mailto:security@raksyon.tech">security@raksyon.tech</a></span></div>\n  </div>\n</footer>\n<!-- /chrome:footer -->')

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap">')

def fence(t, name, block, fallback):
    pat = re.compile(r'<!-- chrome:%s -->.*?<!-- /chrome:%s -->' % (name, name), re.S)
    if pat.search(t): return pat.sub(lambda m: block, t, count=1)
    return fallback(t, block)

def run(path):
    t = open(path, encoding='utf-8').read()
    page = path.split('/')[-1]
    # head: fonts, theme colour, js class
    t = re.sub(r'(<link rel="preconnect"[^>]*>\s*)*<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2\?[^"]*">', lambda m: FONTS, t, count=1)
    t = re.sub(r'<meta name="theme-color" content="[^"]*">', '<meta name="theme-color" content="#0B0F14">', t)
    t = re.sub(r"<script>(?:document\.documentElement\.classList\.add\('js'\)|\(function\(d\)\{d\.classList\.add\('js'\).*?)</script>\n?", '', t)
    t = t.replace('</head>', THEME_INIT + '\n</head>', 1)
    # header: replace old nav + menu (or an existing fenced block)
    def hdr_fallback(t, block):
        t2, n = re.subn(r'<nav class="nav" id="nav".*?</nav>\s*<div class="menu" id="menu".*?</div>(?=\s*\n)', lambda m: block, t, count=1, flags=re.S)
        if n: return t2
        t2, n = re.subn(r'<a class="skip".*?</a>\s*<header class="hdr">.*?</header>\s*<div class="sheet" id="sheet">.*?</div>\s*</div>', lambda m: block, t, count=1, flags=re.S)
        assert n, 'no header found in ' + path
        return t2
    t = fence(t, 'header', header(page), hdr_fallback)
    # footer
    def ftr_fallback(t, block):
        t2, n = re.subn(r'<footer.*?</footer>', lambda m: block, t, count=1, flags=re.S)
        assert n, 'no footer in ' + path
        return t2
    t = fence(t, 'footer', footer(page), ftr_fallback)
    # mobile CTA bar right before the footer
    t = re.sub(r'<!-- chrome:mbar -->.*?<!-- /chrome:mbar -->\n?', '', t, flags=re.S)
    t = t.replace('<!-- chrome:footer -->', mbar(page) + '<!-- chrome:footer -->', 1)
    # main landmark target for the skip link
    if 'id="main"' not in t:
        if '<header class="page-hero' in t:  # the hero sits before <main>: skip to the hero
            t = t.replace('<header class="page-hero', '<span id="main"></span>\n<header class="page-hero', 1)
        else:
            t = re.sub(r'<main(?![^>]*\bid=)', '<main id="main"', t, count=1)
    open(path, 'w', encoding='utf-8').write(t)
    print('chrome ok', page)

if __name__ == '__main__':
    for p in sys.argv[1:]: run(p)
