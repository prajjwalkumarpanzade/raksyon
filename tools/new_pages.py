"""Write the pages the blueprint's sitemap adds: Solutions (hub + three roles), Trial, Book a demo, Docs,
Other approaches, Resources and Glossary. Flat .html files (GitHub Pages serves /solutions for solutions.html);
_redirects maps the blueprint's clean paths. Chrome (header, menu, footer) is filled in by build_chrome.py.
usage (from the site root): python3 tools/new_pages.py && python3 tools/build_chrome.py <pages>"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from kit_parts import *
from pages_more import trial, demo, docs, alternatives, resources, glossary

H = 'index.html'

# ─────────────────────────── Solutions hub ───────────────────────────
def solutions():
    c = [('Home', H), ('Solutions', 'solutions.html')]
    roles = [
        ('solutions-security-teams.html', 'Security teams', 'shield', True, 'What did our AI tools touch, and can we stop the worst of it?',
         evc('deny', 'Blocked', '10:42:07', 'Claude Code tried to read <code>~/.ssh/id_ed25519</code>', [], cls='evc-s'), 'For security teams'),
        ('solutions-engineering.html', 'Engineering leaders', 'code', False, 'Can we keep AI tools fast and still pass security?',
         evc('ok', 'Running', 'server down', 'AI tools keep working. The hook writes one line and exits.', [], cls='evc-s'), 'For engineering leaders'),
        ('solutions-audit-evidence.html', 'Audit evidence', 'report', False, 'Can we prove how we control AI tools?',
         evc('hold', 'Recorded', '10:41:30', 'Read <code>~/payments-api/.env</code> · fingerprint <code>3f9a1c2e</code>', [], cls='evc-s'), 'For audit evidence'),
    ]
    cards = ''.join(
        '<a class="kc role rv" href="%s">%s<span class="label">%s</span><p class="q">%s</p>%s<span class="go">%s%s</span></a>' % (h, ib(k, red), lab, q, ev, go, ARROW)
        for h, lab, k, red, q, ev, go in roles)
    rows = [('01', 'solutions-engineering.html', 'Developers bring their own AI subscriptions', 'Personal Claude Code, Cursor or Antigravity accounts on laptops with no device management.', 'Engineering'),
            ('02', 'solutions-security-teams.html', 'Your repos sit next to production secrets', '.env files, cloud credentials and SSH keys, right where agents read and run code.', 'Security teams'),
            ('03', 'solutions-audit-evidence.html', 'You need evidence for an audit or a customer review', 'Someone asks what your AI tools can access, and what they actually did.', 'Audit evidence')]
    rows_html = ''.join('<li class="rv"><a href="%s"><span class="n">%s</span><span><b>%s</b><span class="d">%s</span></span><span class="to">%s%s</span></a></li>' % (h, n, b, d, to, ARROW) for n, h, b, d, to in rows)
    body = ('<span id="main"></span>\n<header class="page-hero" id="top">\n  <div class="bg" aria-hidden="true"><div class="grid-bg"></div></div>\n'
            '  <div class="wrap split">\n    <div>\n      ' + crumbs_nav(c) + '\n'
            '      <span class="label hero-label">Solutions</span>\n'
            '      <h1 class="display"><span class="line"><span>One product.</span></span> <span class="line"><span class="thin">Three people who need it.</span></span></h1>\n'
            '      <p class="hero-sub">Pick the question you’re trying to answer. R-Secure records what your developers’ AI coding tools touch, stops the critical reads, and keeps the evidence on your own servers.</p>\n'
            '      <div class="hero-actions"><a class="btn btn-primary" href="#roles">Choose your role' + ARROW + '</a><a class="btn btn-ghost" href="demo.html">Book a demo</a></div>\n'
            '    </div>\n    <div class="vis">' + dashboard() + '</div>\n  </div>\n</header>\n\n<main>\n'
            '<section class="sec" id="roles" aria-labelledby="roles-h">\n  <div class="wrap">\n'
            '    <div class="sec-head"><div><span class="label">Choose your role</span><h2 class="title" id="roles-h">R-Secure answers a different question <em>for each of you.</em></h2></div>'
            '<p class="lede">Same product, same records. Each page shows the part that matters to you, and the limit you should know about.</p></div>\n'
            '    <div class="cards">' + cards + '</div>\n  </div>\n</section>\n\n'
            '<section class="sec flush" aria-labelledby="sit-h">\n  <div class="wrap">\n'
            '    <div class="sec-head"><div><span class="label">Situations</span><h2 class="title" id="sit-h">Three situations R-Secure <em>is built for.</em></h2></div></div>\n'
            '    <ul class="rows">' + rows_html + '</ul>\n  </div>\n</section>\n</main>\n\n'
            + band('Not sure which fits?', 'Talk to an engineer.', 'A 30-minute walkthrough of R-Secure on real agent activity, with the RAKSYON team.', ('Book a demo', 'demo.html'), ('Start a trial', 'trial.html'), label='Book a demo'))
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "R-Secure Solutions", "url": SITE + 'solutions.html',
          "hasPart": [{"@type": "WebPage", "name": n, "url": SITE + h} for h, n in [('solutions-security-teams.html', 'R-Secure for security teams'), ('solutions-engineering.html', 'R-Secure for engineering leaders'), ('solutions-audit-evidence.html', 'R-Secure for audit evidence')]]}
    return (head('solutions', 'R-Secure Solutions: For Security, Engineering and Audit Teams | RAKSYON',
                 'How security teams, engineering leaders and auditors use R-Secure to see, stop and prove what AI coding tools touch.', c, ld) + body + foot())

# ─────────────────────────── Role pages (one template, three content sets) ───────────────────────────
def role(stem, crumb, label, h1a, h1b, sub, ctas, visual, situation, wrong, wrong_vis, caps, get, asset, limit, others, band_args, title, desc, extra=''):
    c = [('Home', H), ('Solutions', 'solutions.html'), (crumb, stem + '.html')]
    capcards = ''.join('<article class="kc rv">%s<h3>%s</h3><p>%s</p>%s</article>' % (ib(k, red), h, p, ev) for k, red, h, p, ev in caps)
    others_html = '<div class="others"><span class="label">Also read</span>' + ''.join('<a href="%s">%s%s</a>' % (h, n, ARROW) for n, h in others) + '</div>'
    body = ('<span id="main"></span>\n<header class="page-hero" id="top">\n  <div class="bg" aria-hidden="true"><div class="grid-bg"></div></div>\n'
            '  <div class="wrap split">\n    <div>\n      ' + crumbs_nav(c) + '\n'
            '      <span class="label hero-label">' + label + '</span>\n'
            '      <h1 class="display"><span class="line"><span>' + h1a + '</span></span> <span class="line"><span class="thin">' + h1b + '</span></span></h1>\n'
            '      <p class="hero-sub">' + sub + '</p>\n'
            '      <div class="hero-actions"><a class="btn btn-primary" href="' + ctas[0][1] + '">' + ctas[0][0] + ARROW + '</a><a class="btn btn-ghost" href="' + ctas[1][1] + '">' + ctas[1][0] + '</a></div>\n'
            '    </div>\n    <div class="vis">' + visual + '</div>\n  </div>\n</header>\n\n<main>\n'
            '<section class="sec" aria-labelledby="sit-h">\n  <div class="wrap stmt">\n'
            '    <div><span class="label">The situation</span><h2 class="title" id="sit-h">' + situation[0] + '</h2></div>\n'
            '    <div><p class="lede">' + situation[1] + '</p></div>\n  </div>\n</section>\n\n'
            '<section class="sec tint" aria-labelledby="wrong-h">\n  <div class="wrap stmt flip">\n'
            '    <div><span class="label">What goes wrong</span><h2 class="title" id="wrong-h">' + wrong[0] + '</h2><p class="lede" style="margin-top:16px">' + wrong[1] + '</p></div>\n'
            '    <div class="rv">' + wrong_vis + '</div>\n  </div>\n</section>\n\n'
            '<section class="sec" aria-labelledby="does-h">\n  <div class="wrap">\n'
            '    <div class="sec-head"><div><span class="label">What R-Secure does</span><h2 class="title" id="does-h">' + caps_title(stem) + '</h2></div>'
            '<p class="lede">' + caps_lede(stem) + '</p></div>\n'
            '    <div class="cards">' + capcards + '</div>\n' + extra + '  </div>\n</section>\n\n'
            '<section class="sec flush" aria-labelledby="get-h">\n  <div class="wrap stmt">\n'
            '    <div><span class="label">What you get</span><h2 class="title" id="get-h">' + get[0] + '</h2><p class="lede" style="margin-top:16px">' + get[1] + '</p></div>\n'
            '    <div>' + asset + '</div>\n  </div>\n'
            '  <div class="wrap"><div class="limit">' + icon('alert', 18) + '<p style="margin:0"><b>The honest limit.</b> ' + limit + '</p></div>' + others_html + '</div>\n</section>\n</main>\n\n'
            + band(*band_args[:3], primary=band_args[3], secondary=band_args[4], label=band_args[5]))
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": SITE + stem + '.html', "about": {"@type": "SoftwareApplication", "name": "R-Secure"}}
    return head(stem, title, desc, c, ld) + body + foot()

def caps_title(stem):
    return {'solutions-security-teams': 'Visibility and a brake, <em>without new infrastructure.</em>',
            'solutions-engineering': 'Security that stays <em>out of the developer’s way.</em>',
            'solutions-audit-evidence': 'Every action on the record. <em>No secret in it.</em>'}[stem]
def caps_lede(stem):
    return {'solutions-security-teams': 'One small agent per developer machine, reporting to a server you host. No MDM, no VPN, no proxy.',
            'solutions-engineering': 'Nothing is rerouted and nothing waits on a server. Developers keep their tools, their accounts and their speed.',
            'solutions-audit-evidence': 'Every action an AI tool takes lands in a log on your own server, with a plain-English dashboard and a daily report.'}[stem]

def asset_card(href, k, label, h, p, go):
    return '<a class="kc" href="%s">%s<span class="label">%s</span><h3 style="margin-top:10px">%s</h3><p>%s</p><span class="go">%s%s</span></a>' % (href, ib(k), label, h, p, go, ARROW)

def security_teams():
    lead = evc('deny', 'Blocked', '10:42:07', 'Claude Code tried to read <code>~/.ssh/id_ed25519</code>',
               [('Rule', 'KEY-001 · private key'), ('Severity', 'Critical'), ('Machine', 'dev-laptop-14')], cls='lead', stop='Stopped before the read', note='Example event')
    backs = [evc('hold', 'Indirect', '10:41:52', 'A script started by Claude Code read <code>~/.aws/credentials</code>', [], cls='back'),
             evc('hold', 'Recorded', '10:41:30', 'Claude Code read <code>~/payments-api/.env</code>', [], cls='back')]
    wrong_vis = session()
    caps = [('eye', False, 'Capture every action', 'Native hooks in Claude Code, Cursor and Google Antigravity record file reads, edits, searches, shell commands and MCP tool calls, each with its session and project.',
             evc('ok', 'Logged', '10:41:12', 'Cursor edited <code>src/billing/invoice.ts</code>', [], cls='evc-s')),
            ('chip', False, 'See what the agent starts', 'On Linux, the kernel watcher sees scripts and subprocesses the agent starts, and files touched outside the hook path. These events are marked indirect.',
             evc('hold', 'Indirect', '10:41:52', '<code>python sync.py</code> read <code>~/.aws/credentials</code>', [], cls='evc-s')),
            ('stop', True, 'Stop critical reads', 'Every event is checked by the Rule Engine, with advanced filters and identification. For critical matches, the hook stops the read before the AI tool sees the file.',
             evc('deny', 'Blocked', '10:42:07', 'Read of <code>~/.ssh/id_ed25519</code> stopped', [], cls='evc-s'))]
    extra = ('    <div class="sec-head" style="margin:96px 0 0"><div><span class="label">How it works</span><h2 class="title">Every AI action passes <em>a checkpoint.</em></h2></div></div>\n'
             '    ' + checkpoint() + '\n')
    return role('solutions-security-teams', 'Security teams', 'For security teams',
        'Know what your developers’ AI tools touched.', 'Stop what they shouldn’t.',
        'Visibility and a brake for Claude Code, Cursor and Google Antigravity on laptops you don’t manage. Self-hosted, no MDM, and secret values are never stored.',
        [('Book a demo', 'demo.html'), ('See how R-Secure works', 'r-secure.html')],
        evstack(lead, backs, 'Example R-Secure events'),
        ('Developers use AI tools on personal accounts. <em>You have no admin console.</em>',
         'Company code and credentials pass through AI tools your security team can’t see into. There’s no MDM on the laptops and no VPN in front of the traffic, so nobody can say what those tools read or ran last week.'),
        ('AI agents open secrets <em>on their own.</em>',
         'To finish a task, an agent opens files nobody asked it to open, and the scripts it starts read files too. A key can end up in a prompt, and no log shows it happened.'),
        wrong_vis, caps,
        ('A record of every AI action, <em>and the worst ones stopped.</em>', 'Every file, secret and command each AI tool touched, in one dashboard on a server you run. Critical reads are stopped; everything else is recorded and flagged for your team.'),
        asset_card('security.html', 'lock', 'Forward this', 'Security &amp; data handling', 'What R-Secure records, where it keeps it, and the one small thing it sends out. Written for your reviewer.', 'Read the security page'),
        'The kernel watcher runs on Linux only. On macOS and Windows, R-Secure sees what the native hooks in Claude Code, Cursor and Google Antigravity report.',
        [('For engineering leaders', 'solutions-engineering.html'), ('For audit evidence', 'solutions-audit-evidence.html'), ('Security &amp; data handling', 'security.html')],
        ('See what your AI tools touch.', 'On your own infrastructure.', 'A 30-minute walkthrough with the RAKSYON team, with the AI tools your developers already use.', ('Book a demo', 'demo.html'), ('What leaves your network', 'security.html'), 'Book a demo'),
        'R-Secure for Security Teams: See and Stop What AI Tools Touch',
        'Visibility and a brake for Claude Code, Cursor and Antigravity on unmanaged laptops. Self-hosted, no MDM, secrets never stored.', extra)

def engineering():
    lead = ('<div class="evc ok lead"><div class="evc-top"><span class="tag ok">Running</span><time>10:44:18</time></div>'
            '<p class="evc-ln">R-Secure server unreachable. <span style="color:var(--muted)">Claude Code keeps working.</span></p>'
            '<dl class="evc-meta"><div><dt>Hook</dt><dd>Wrote one line, exited</dd></div><div><dt>Developer</dt><dd>Not interrupted</dd></div><div><dt>Agent</dt><dd>Under 5 MB</dd></div></dl>'
            '<span class="evc-note">Example event</span></div>')
    backs = [evc('ok', 'Logged', '10:43:51', 'Cursor edited <code>src/billing/invoice.ts</code>', [], cls='back'),
             evc('ok', 'Logged', '10:43:20', 'Claude Code ran <code>npm test</code>', [], cls='back')]
    wrong_vis = ('<div class="evc">' '<div class="evc-top"><span class="tag hold">The usual trade</span><span class="src">without R-Secure</span></div>'
                 '<ul class="reassure" style="margin-top:16px">'
                 '<li>' + icon('stop', 18) + '<span><b>Ban the tools</b> and the work moves to personal laptops and accounts.</span></li>'
                 '<li>' + icon('globe', 18) + '<span><b>Route traffic through a proxy</b> and every developer waits on it.</span></li>'
                 '<li>' + icon('box', 18) + '<span><b>Roll out an endpoint suite</b> on machines you don’t manage.</span></li></ul></div>')
    caps = [('straight', False, 'No proxy, no VPN', 'Traffic isn’t rerouted. R-Secure doesn’t sit between your AI tools and their model providers, so developers keep working exactly as before.',
             evc('ok', 'Logged', '10:43:20', 'Claude Code ran <code>npm test</code>', [], cls='evc-s')),
            ('box', False, 'One file, under 5 MB', 'A single-file agent on Linux (Ubuntu), macOS or Windows. It sets up the AI tool hooks itself. No MDM and no endpoint suite.',
             evc('ok', 'Online', 'dev-laptop-14', 'Agent connected · hooks set for Claude Code and Cursor', [], cls='evc-s')),
            ('user', False, 'Personal subscriptions work', 'The hooks run on the developer’s machine, so it doesn’t matter whose account the AI tool is signed in to.',
             evc('ok', 'Logged', '10:41:12', 'Cursor (personal account) edited <code>src/app.ts</code>', [], cls='evc-s'))]
    return role('solutions-engineering', 'Engineering', 'For engineering leaders',
        'Keep AI tools fast.', 'Pass the security review.',
        'No proxy, no VPN, an agent under 5 MB. If R-Secure is down, AI tools keep working. Try it on your own machines.',
        [('Start a trial', 'trial.html'), ('Read the quickstart', 'docs.html#quickstart')],
        evstack(lead, backs, 'Example R-Secure events'),
        ('Security wants to restrict AI tools. <em>Developers will route around it.</em>',
         'Your developers already work with Claude Code, Cursor and Antigravity, often on their own accounts. A control that slows them down won’t last a sprint.'),
        ('The usual fixes <em>cost speed.</em>', 'Blocking the tools, forcing a proxy or rolling out an endpoint suite each trade developer time for control. R-Secure is built so you don’t have to make that trade.'),
        wrong_vis, caps,
        ('AI tools at full speed, <em>and a record security accepts.</em>', 'Setup is three steps on your own infrastructure: install the server, add developer machines, watch activity arrive. Events appear in the dashboard within seconds.'),
        asset_card('docs.html#quickstart', 'terminal', 'Forward this', 'The quickstart', 'Requirements, the three setup steps and what each AI tool reports. Everything an evaluator needs before a trial.', 'Read the docs'),
        'Native hooks cover three AI tools today: Claude Code, Cursor and Google Antigravity. Other AI tools get partial coverage through the Linux kernel watcher.',
        [('For security teams', 'solutions-security-teams.html'), ('For audit evidence', 'solutions-audit-evidence.html'), ('Security &amp; data handling', 'security.html')],
        ('Start with a trial', 'on your own machines.', 'Same setup as a full rollout. Nothing to sign up for in a cloud.', ('Start a trial', 'trial.html'), ('Book a demo', 'demo.html'), 'Start a trial'),
        'R-Secure for Engineering Leaders: Secure AI Tools Without Slowing Developers',
        'No proxy, no VPN, an agent under 5 MB. If R-Secure is down, AI tools keep working. Start a trial on your own machines.')

def daily_report():
    return ('<figure class="report" aria-label="Example daily report">'
            '<div class="report-hd"><b>Daily report · payments-org</b><span>21 Dec 2026</span></div>'
            '<h4>Indirect events · 1</h4><ul><li><span class="tag hold">Indirect</span><span><code>python sync.py</code> read <code>~/.aws/credentials</code> · kernel watcher</span></li></ul>'
            '<h4>Blocked · 1</h4><ul><li><span class="tag deny">Blocked</span><span>Claude Code tried to read <code>~/.ssh/id_ed25519</code> · KEY-001</span></li></ul>'
            '<h4>Secret reads flagged · 1</h4><ul><li><span class="tag hold">Recorded</span><span>Claude Code read <code>~/payments-api/.env</code> · fingerprint <code>3f9a1c2e</code></span></li></ul>'
            '<div class="tot"><span><b>212</b> actions</span><span><b>3</b> touched a secret</span><span><b>0</b> secret values stored</span></div>'
            '<figcaption class="evc-note">Example data. Reports are written in HTML and Markdown.</figcaption></figure>')

def audit():
    lead = evc('hold', 'Recorded', '10:41:30', 'Claude Code read <code>~/payments-api/.env</code>',
               [('Rule', 'SEC-001'), ('Fingerprint', '3f9a1c2e'), ('Value', 'Not stored')], cls='lead', note='Example event')
    backs = [evc('deny', 'Blocked', '10:42:07', 'Claude Code tried to read <code>~/.ssh/id_ed25519</code>', [], cls='back'),
             evc('ok', 'Logged', '10:41:12', 'Cursor edited <code>src/billing/invoice.ts</code>', [], cls='back')]
    wrong_vis = ('<div class="evc"><div class="evc-top"><span class="tag hold">The question</span><span class="src">from a questionnaire</span></div>'
                 '<p class="evc-ln hang">“Which AI coding tools can access your source code and credentials, and how do you monitor what they do?”</p>'
                 '<div class="stop" style="color:var(--muted)">' + icon('report', 16) + 'Without a log: a policy document and a guess.</div></div>')
    caps = [('report', False, 'An audit log on your server', 'Every event, each with its session and project, in a log on your own R-Secure server. Records are deleted after 90 days by default.',
             evc('ok', 'Logged', '10:41:12', 'Cursor edited <code>src/billing/invoice.ts</code> · session s412', [], cls='evc-s')),
            ('timeline', False, 'A daily report', 'A plain-English dashboard and a daily report in HTML and Markdown. Indirect events lead the report, so the unusual reads come first.',
             evc('hold', 'Indirect', 'report', 'Leads today’s report: a script read <code>~/.aws/credentials</code>', [], cls='evc-s')),
            ('hash', True, 'Secrets never stored', 'When a key or password turns up, only the rule name and an 8-character fingerprint are kept, so you can see which secret was exposed without keeping it.',
             evc('hold', 'Recorded', '10:41:30', 'SEC-001 · fingerprint <code>3f9a1c2e</code> · value not stored', [], cls='evc-s'))]
    return role('solutions-audit-evidence', 'Audit evidence', 'For audit evidence',
        'Evidence of how you control', 'AI coding tools.',
        'A 90-day audit log and a daily report of every AI tool action, kept on your servers. Records, not promises.',
        [('Request the security pack', 'contact.html'), ('See what gets recorded', 'security.html#records')],
        evstack(lead, backs, 'Example R-Secure events'),
        ('Someone asks what your AI tools <em>can access, and what they did.</em>',
         'An auditor, or a customer’s security questionnaire, wants to know how you control AI coding tools. The honest answer needs records, not a policy.'),
        ('Without a log, <em>the answer is a guess.</em>', 'AI coding tools don’t keep a record your auditor can read. Without one, you can describe your policy, but you can’t show what happened.'),
        wrong_vis, caps,
        ('Records you can hand over, <em>kept inside your network.</em>', 'Pull the activity for a period, read the daily reports, and show which secrets were touched by fingerprint, all from a server you run.'),
        daily_report(),
        'R-Secure gives you records. It isn’t a certification, and it doesn’t make you compliant on its own.',
        [('For security teams', 'solutions-security-teams.html'), ('For engineering leaders', 'solutions-engineering.html'), ('Security &amp; data handling', 'security.html')],
        ('Hand your auditor records,', 'not promises.', 'Ask for the security pack: architecture, data handling and answers for your questionnaire.', ('Request the security pack', 'contact.html'), ('Book a demo', 'demo.html'), 'Security review'),
        'R-Secure for Audits: Evidence of AI Coding Tool Control',
        'A 90-day audit log and daily reports of every AI tool action, kept on your servers. Records, not promises.')

PAGES = {
    'solutions.html': solutions, 'solutions-security-teams.html': security_teams, 'solutions-engineering.html': engineering,
    'solutions-audit-evidence.html': audit, 'trial.html': trial, 'demo.html': demo, 'docs.html': docs,
    'compare-alternatives.html': alternatives, 'resources.html': resources, 'glossary.html': glossary,
}
if __name__ == '__main__':
    only = sys.argv[1:]
    for name, fn in PAGES.items():
        if only and name not in only: continue
        open(name, 'w', encoding='utf-8').write(fn())
        print('wrote', name)
