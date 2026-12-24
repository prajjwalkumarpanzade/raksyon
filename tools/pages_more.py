"""Trial, Book a demo, Docs, Other approaches, Resources and Glossary (see new_pages.py)."""
from kit_parts import *

H = 'index.html'

def hero(stem, crumbs, label, h1a, h1b, sub, right='', actions='', short=False, extra_left=''):
    cls = 'page-hero short' if short else 'page-hero'
    if right:
        return ('<span id="main"></span>\n<header class="%s" id="top">\n  <div class="bg" aria-hidden="true"><div class="grid-bg"></div></div>\n'
                '  <div class="wrap split">\n    <div>\n      %s\n      <span class="label hero-label">%s</span>\n'
                '      <h1 class="display"><span class="line"><span>%s</span></span> <span class="line"><span class="thin">%s</span></span></h1>\n'
                '      <p class="hero-sub">%s</p>\n%s%s    </div>\n    <div class="vis">%s</div>\n  </div>\n</header>\n\n') % (cls, crumbs_nav(crumbs), label, h1a, h1b, sub, actions, extra_left, right)
    return ('<span id="main"></span>\n<header class="%s" id="top">\n  <div class="bg" aria-hidden="true"><div class="grid-bg"></div></div>\n'
            '  <div class="wrap">\n      %s\n      <span class="label hero-label">%s</span>\n'
            '      <h1 class="display"><span class="line"><span>%s</span></span> <span class="line"><span class="thin">%s</span></span></h1>\n'
            '      <p class="hero-sub">%s</p>\n%s%s  </div>\n</header>\n\n') % (cls, crumbs_nav(crumbs), label, h1a, h1b, sub, actions, extra_left)

def actions(*btns):
    out = '      <div class="hero-actions">'
    for i, (n, h) in enumerate(btns):
        out += '<a class="btn %s" href="%s">%s%s</a>' % ('btn-primary' if i == 0 else 'btn-ghost', h, n, ARROW if i == 0 else '')
    return out + '</div>\n'

def chips(name, opts, kind='checkbox', checked=None, label_id=None):
    return '<div class="chips small" role="%s" aria-labelledby="%s">%s</div>' % ('group' if kind == 'checkbox' else 'radiogroup', label_id,
        ''.join('<label><input type="%s" name="%s" value="%s"%s><span>%s</span></label>' % (kind, name, v, ' checked' if v == checked else '', n) for v, n in opts))

def select(id_, name, opts, need):
    return ('<span class="sel"><select id="%s" name="%s" required data-need="%s"><option value="">Choose one</option>%s</select>%s</span>'
            % (id_, name, need, ''.join('<option>%s</option>' % o for o in opts), CARET))

TOOLS = [('Claude Code', 'Claude Code'), ('Cursor', 'Cursor'), ('Google Antigravity', 'Google Antigravity'), ('Other', 'Other')]

def form_shell(kind, title, sub, fields, submit, small, done_title, done_text, done_next):
    return ('<div class="fm" id="request">\n  <h2>%s</h2><p class="sub">%s</p>\n'
            '  <form data-rk="%s" action="https://formsubmit.co/sales@raksyon.tech" method="POST" novalidate>\n'
            '    <input type="hidden" name="_subject" value="%s request from raksyon.tech">\n'
            '    <input type="hidden" name="_next" value="https://raksyon.tech/thanks.html">\n'
            '    <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">\n%s'
            '    <p class="err-line" role="alert"></p>\n'
            '    <div class="row"><small>%s</small><button class="btn btn-primary" type="submit"><span>%s</span>%s</button></div>\n'
            '  </form>\n'
            '  <div class="done" aria-live="polite"><p class="ok">%s%s</p><p>%s</p>%s</div>\n</div>') % (
            title, sub, kind, kind.capitalize(), fields, small, submit, ARROW, icon('check', 22), done_title, done_text, done_next)

def field(label, inner, full=False, opt=False, id_=None):
    lab = ('<label for="%s">%s%s</label>' % (id_, label, ' <span class="opt">(optional)</span>' if opt else '')) if id_ else ('<span class="flabel" id="%s-l">%s%s</span>' % (label.split()[0].lower(), label, ' <span class="opt">(optional)</span>' if opt else ''))
    return '    <div class="field%s">%s%s<span class="msg"></span></div>\n' % (' full' if full else '', lab, inner)

# ─────────────────────────── Trial ───────────────────────────
def trial():
    c = [('Home', H), ('Pricing', 'pricing.html'), ('Start a trial', 'trial.html')]
    fields = (field('Work email', '<input id="t-email" name="email" type="email" autocomplete="email" placeholder="you@company.com" required data-need="Enter your work email.">', id_='t-email')
              + field('Company', '<input id="t-co" name="company" autocomplete="organization" placeholder="Company name" required data-need="Enter your company name.">', id_='t-co')
              + field('Developers', select('t-devs', 'developers', ['1–10', '11–50', '51–200', '201–500', 'More than 500'], 'Choose how many developers.'), id_='t-devs')
              + field('Server OS', select('t-os', 'server_os', ['Linux', 'macOS', 'Windows', 'Not decided yet'], 'Choose where the server will run.'), id_='t-os')
              + '    <div class="field full"><span class="flabel" id="tools-l">AI tools your team uses <span class="opt">(optional)</span></span>' + chips('tools', TOOLS, label_id='tools-l') + '</div>\n'
              + field('Anything we should know?', '<textarea id="t-msg" name="message" placeholder="Repos, timelines, or the question on your mind."></textarea>', full=True, opt=True, id_='t-msg'))
    fm = form_shell('trial', 'Request a trial', 'Same setup as a full rollout, on your own machines.', fields, 'Request a trial',
                    'We send your license key and install link by email. No mailing lists unless you ask.',
                    'Request received.', 'We’ll email your license key and install link to <b data-echo="email"></b>.',
                    '<p><a class="more" style="margin-top:20px" href="docs.html#quickstart">Read the quickstart while you wait' + ARROW + '</a></p>')
    reassure = ('      <ul class="reassure">'
                '<li>' + icon('check', 18) + '<span><b>AI tools keep working</b> if your R-Secure server is down.</span></li>'
                '<li>' + icon('check', 18) + '<span><b>Your activity data never leaves your network.</b> The only outbound call is a license check with counts.</span></li>'
                '<li>' + icon('check', 18) + '<span><b>No MDM, no VPN, no proxy.</b> One small agent per developer machine.</span></li></ul>\n')
    steps = [('License key by email', 'We reply to your work email with a license key and the install link.', ''),
             ('Install the server', 'Run the R-Secure server on any machine in your network. The dashboard is ready immediately.', ''),
             ('Add developer machines', 'Create a token for each machine. The developer runs the single-file agent, and it sets up the AI tool hooks itself.', 'Events arrive within seconds'),
             ('Optional setup call', 'Twenty minutes with a RAKSYON engineer, if you’d like a hand with the first machines.', 'Your choice')]
    steps_html = ''.join('<li class="rv"><b>%s</b><p>%s</p>%s</li>' % (b, p, ('<small>%s</small>' % s) if s else '') for b, p, s in steps)
    req = [('Server', 'Any machine in your network, running the R-Secure server with your license key.'),
           ('Developer machines', 'Linux (Ubuntu), macOS or Windows. The agent is a single file under 5 MB.'),
           ('Kernel watcher', 'Linux only. It sees scripts the agent starts and files touched outside the hook path.'),
           ('AI tools', 'Claude Code, Cursor and Google Antigravity through native hooks. Other AI tools: partial coverage through the Linux kernel watcher.'),
           ('Network', 'No VPN, no proxy and no MDM. One outbound license check to RAKSYON.')]
    body = (hero('trial', c, 'Start a trial', 'Try R-Secure', 'on your own machines.', 'Same setup as a full rollout. Nothing to sign up for in a cloud.', right=fm, extra_left=reassure)
            + '<main>\n<section class="sec" aria-labelledby="next-h">\n  <div class="wrap">\n'
            '    <div class="sec-head"><div><span class="label">What happens next</span><h2 class="title" id="next-h">From request to first events, <em>on your infrastructure.</em></h2></div></div>\n'
            '    <ol class="steps">' + steps_html + '</ol>\n  </div>\n</section>\n\n'
            '<section class="sec flush" aria-labelledby="req-h">\n  <div class="wrap stmt">\n'
            '    <div><span class="label">Before you start</span><h2 class="title" id="req-h">What you need <em>to run it.</em></h2>'
            '<a class="more" href="docs.html#requirements">Full requirements' + ARROW + '</a></div>\n'
            '    <dl class="deflist">' + ''.join('<dt>%s</dt><dd>%s</dd>' % kv for kv in req) + '</dl>\n  </div>\n</section>\n</main>\n\n'
            + band('Rather see it first?', 'Book a 30-minute walkthrough.', 'A RAKSYON engineer shows R-Secure on real agent activity, and answers your data-handling questions.', ('Book a demo', 'demo.html'), ('Read the FAQ', 'faq.html'), label='Book a demo'))
    return head('trial', 'Start an R-Secure Trial: Self-Hosted on Your Own Machines | RAKSYON',
                'Request a license key and install R-Secure on your own server. Same setup as a full rollout, nothing to sign up for in a cloud.', c) + body + foot()

# ─────────────────────────── Book a demo ───────────────────────────
def demo():
    c = [('Home', H), ('Pricing', 'pricing.html'), ('Book a demo', 'demo.html')]
    fields = (field('Name', '<input id="d-name" name="name" autocomplete="name" placeholder="Your name" required data-need="Enter your name.">', id_='d-name')
              + field('Work email', '<input id="d-email" name="email" type="email" autocomplete="email" placeholder="you@company.com" required data-need="Enter your work email.">', id_='d-email')
              + field('Company', '<input id="d-co" name="company" autocomplete="organization" placeholder="Company name" required data-need="Enter your company name.">', full=True, id_='d-co')
              + '    <div class="field full"><span class="flabel" id="size-l">Engineering team size</span>' + chips('team_size', [('1-10', '1–10'), ('11-50', '11–50'), ('51-200', '51–200'), ('200+', '200+')], kind='radio', checked='11-50', label_id='size-l') + '</div>\n'
              + '    <div class="field full"><span class="flabel" id="dtools-l">AI tools your team uses <span class="opt">(optional)</span></span>' + chips('tools', TOOLS, label_id='dtools-l') + '</div>\n'
              + field('Anything you’d like us to cover?', '<textarea id="d-msg" name="message" placeholder="Data handling, rollout, a tool you use, your security questionnaire…"></textarea>', full=True, opt=True, id_='d-msg'))
    fm = form_shell('demo', 'Request a walkthrough', 'Thirty minutes, on real agent activity.', fields, 'Request a demo',
                    'We reply by email with a few times that work. No mailing lists unless you ask.',
                    'Request received.', 'We’ll reply to <b data-echo="email"></b> with times for your walkthrough.',
                    '<p><a class="more" style="margin-top:20px" href="security.html">Read how data is handled while you wait' + ARROW + '</a></p>')
    cover = ('      <ul class="reassure" aria-label="What we’ll cover">'
             '<li><span class="tag ok">Logged</span><span><b>What your AI tools touch.</b> Every read, edit, command and MCP call, live.</span></li>'
             '<li><span class="tag deny">Blocked</span><span><b>What R-Secure blocks.</b> A critical read stopped before the AI tool sees the file.</span></li>'
             '<li><span class="tag hold">Outbound</span><span><b>What leaves your network.</b> One license check with counts. Nothing else.</span></li>'
             '<li><span class="tag">Rollout</span><span><b>How rollout works.</b> Server, developer machines, first events.</span></li></ul>\n')
    reads = [('security.html', 'lock', 'Security &amp; data handling', 'What R-Secure records, where it keeps it, and the one thing it sends out.'),
             ('r-secure.html', 'shield', 'How R-Secure works', 'Capture, the kernel watcher, the Rule Engine and the audit log.'),
             ('faq.html', 'help', 'FAQ', 'Questions teams ask before they deploy, answered in a line or two.')]
    cards = ''.join('<a class="kc rv" href="%s">%s<h3>%s</h3><p>%s</p><span class="go">Read%s</span></a>' % (h, ib(k), n, d, ARROW) for h, k, n, d in reads)
    body = (hero('demo', c, 'Book a demo', 'See R-Secure', 'on real agent activity.', '30 minutes with a RAKSYON engineer. Bring your questions about data handling.', right=fm, extra_left=cover)
            + '<main>\n<section class="sec" aria-labelledby="read-h">\n  <div class="wrap">\n'
            '    <div class="sec-head"><div><span class="label">Prefer to read first?</span><h2 class="title" id="read-h">Three pages that answer <em>most first calls.</em></h2></div></div>\n'
            '    <div class="cards">' + cards + '</div>\n  </div>\n</section>\n</main>\n\n'
            + band('Want to try it yourself?', 'Start a trial on your own machines.', 'Same setup as a full rollout. Nothing to sign up for in a cloud.', ('Start a trial', 'trial.html'), ('See pricing', 'pricing.html'), label='Start a trial'))
    return head('demo', 'Book an R-Secure Demo | RAKSYON', 'A 30-minute walkthrough of R-Secure on real AI agent activity, with a RAKSYON engineer.', c) + body + foot()

# ─────────────────────────── Docs ───────────────────────────
def docs():
    c = [('Home', H), ('Docs', 'docs.html')]
    toc = [('overview', 'Overview'), ('quickstart', 'Quickstart'), ('requirements', 'Requirements'), ('tools', 'Supported AI tools'),
           ('recorded', 'What’s recorded'), ('rules', 'Rule Engine'), ('configuration', 'Configuration'), ('troubleshooting', 'Troubleshooting'), ('help', 'Get help')]
    toc_html = ('<nav class="toc" aria-label="On this page"><span class="label">On this page</span><ol>'
                + ''.join('<li><a href="#%s">%s</a></li>' % kv for kv in toc) + '</ol></nav>')
    toc_m = ('<div class="toc-m"><div class="field"><label class="vh" for="otp">On this page</label><span class="sel"><select id="otp">'
             + ''.join('<option value="%s">%s</option>' % kv for kv in toc) + '</select>' + CARET + '</span></div></div>')
    note = lambda k, html_: '<div class="note-box">%s<p style="margin:0">%s</p></div>' % (icon(k, 18), html_)
    sec = lambda id_, h, inner: '<section id="%s" aria-labelledby="%s-h"><h2 id="%s-h">%s</h2>%s</section>\n' % (id_, id_, id_, h, inner)
    steps = ('<ol class="steps" style="--n:3">'
             '<li><b>Install the server</b><p>Run the R-Secure server on any machine in your network with your license key. The dashboard is ready immediately.</p></li>'
             '<li><b>Add developer machines</b><p>Create a token for each developer machine. The developer runs the single-file agent, and it sets up the AI tool hooks itself.</p></li>'
             '<li><b>Watch activity arrive</b><p>Events appear in the dashboard within seconds. There’s no RAKSYON cloud to sign up for.</p></li></ol>')
    req = ('<div class="tbl-wrap"><table class="tbl"><thead><tr><th scope="col">Component</th><th scope="col">Requirement</th></tr></thead><tbody>'
           '<tr><th scope="row">R-Secure server</th><td>Any machine in your network, running the R-Secure server with your license key.</td></tr>'
           '<tr><th scope="row">Server sizing</th><td><span class="tbd">Not published yet</span> Ask for sizing guidance when you request a trial.</td></tr>'
           '<tr><th scope="row">Developer machines</th><td>Linux (Ubuntu), macOS or Windows.</td></tr>'
           '<tr><th scope="row">Agent</th><td>A single file under 5 MB. It sets up the AI tool hooks itself.</td></tr>'
           '<tr><th scope="row">Kernel watcher</th><td>Linux only. Built on bpftrace.</td></tr>'
           '<tr><th scope="row">Network</th><td>Developer machines report to your R-Secure server inside your network. No VPN, proxy or MDM. One outbound license check to RAKSYON.</td></tr>'
           '</tbody></table></div>')
    tools = ('<div class="tbl-wrap"><table class="tbl"><thead><tr><th scope="col">AI tool</th><th scope="col">How it’s captured</th><th scope="col">Critical reads</th></tr></thead><tbody>'
             '<tr><th scope="row">Claude Code</th><td>Native hook</td><td><b>Stopped</b> before the tool sees the file</td></tr>'
             '<tr><th scope="row">Cursor</th><td>Native hook</td><td><b>Stopped</b> before the tool sees the file</td></tr>'
             '<tr><th scope="row">Google Antigravity</th><td>Native hook</td><td><b>Stopped</b> before the tool sees the file</td></tr>'
             '<tr><th scope="row">Other AI tools</th><td>Partial: Linux kernel watcher</td><td>Recorded and flagged as indirect</td></tr>'
             '</tbody></table></div>')
    recorded = ('<div class="tbl-wrap"><table class="tbl"><thead><tr><th scope="col">Data</th><th scope="col">What happens</th></tr></thead><tbody>'
                '<tr><th scope="row">File reads, edits and searches</th><td>Recorded, each with its session and project</td></tr>'
                '<tr><th scope="row">Shell commands and MCP tool calls</th><td>Recorded, with any secret in them redacted first</td></tr>'
                '<tr><th scope="row">Prompt text</th><td>Optional. Off unless you turn prompt logging on</td></tr>'
                '<tr><th scope="row">File contents</th><td>Scanned in memory on the developer’s machine, then thrown away</td></tr>'
                '<tr><th scope="row">Secret values</th><td><b>Never stored.</b> Only the rule name and an 8-character fingerprint</td></tr>'
                '</tbody></table></div>')
    rules = ('<p>Every event is checked by the Rule Engine, with advanced filters and identification covering secrets in files such as <code>.env</code>, cloud credentials, private keys, destructive commands, privilege escalation, and more.</p>'
             '<div class="tbl-wrap"><table class="tbl"><thead><tr><th scope="col">Match</th><th scope="col">What happens</th></tr></thead><tbody>'
             '<tr><th scope="row">Critical</th><td>The hook stops the read or the command before it happens, so the AI tool never sees the file.</td></tr>'
             '<tr><th scope="row">Everything else</th><td>Recorded and flagged for your team in the dashboard and the daily report.</td></tr>'
             '</tbody></table></div>'
             '<h3>Example matches</h3><div class="tbl-wrap"><table class="tbl"><thead><tr><th scope="col">Rule</th><th scope="col">Event</th><th scope="col">Outcome</th></tr></thead><tbody>'
             '<tr><th scope="row"><code>KEY-001</code></th><td>Claude Code tried to read <code>~/.ssh/id_ed25519</code></td><td><span class="tag deny">Blocked</span></td></tr>'
             '<tr><th scope="row"><code>SEC-001</code></th><td>Claude Code read <code>~/payments-api/.env</code></td><td><span class="tag hold">Recorded</span></td></tr>'
             '</tbody></table></div>'
             + note('info', '<b>Where the rules live.</b> Today the rules live in a config file on your R-Secure server. Editing rules in the dashboard is on the roadmap and isn’t available yet.'))
    config = ('<div class="tbl-wrap"><table class="tbl"><thead><tr><th scope="col">Setting</th><th scope="col">What it does</th><th scope="col">Default</th></tr></thead><tbody>'
              '<tr><th scope="row">Retention</th><td>Older events are deleted from your server automatically. Saved daily reports aren’t affected.</td><td>90 days</td></tr>'
              '<tr><th scope="row">Prompt logging</th><td>Record what developers asked, or turn it off for the whole organization.</td><td>Off</td></tr>'
              '<tr><th scope="row">Machine tokens</th><td>Every developer machine has its own access token. Revoke one and that machine stops sending events.</td><td>Per machine</td></tr>'
              '</tbody></table></div>')
    trouble = ('<div class="acc">'
               '<details><summary>Our R-Secure server is down. Are developers blocked?</summary><div class="a"><p>No. AI tools keep working normally. The hooks write one line and exit, and R-Secure never stands between a developer and their tools.</p></div></details>'
               '<details><summary>A machine stopped sending events.</summary><div class="a"><p>Check whether its machine token was revoked: a machine with a revoked token stops sending events. Create a new token for it in the dashboard.</p></div></details>'
               '<details><summary>Some events are marked indirect. What does that mean?</summary><div class="a"><p>The kernel watcher saw them, not the AI tool’s hook: a script or subprocess the agent started read a file, or a file was touched outside the hook path. Indirect events lead the daily report. Linux only.</p></div></details>'
               '<details><summary>A developer uses an AI tool R-Secure doesn’t hook into.</summary><div class="a"><p>On Linux, the kernel watcher still sees file access no matter which program made it, so those reads are recorded and flagged. Native hooks for more AI coding tools are on the roadmap.</p></div></details>'
               '</div>')
    help_ = ('<p>Email <a href="mailto:support@raksyon.tech"><code>support@raksyon.tech</code></a> or use the <a href="contact.html">contact form</a>. Include your R-Secure version and the platform: Linux, macOS or Windows.</p>'
             '<p>Found a security issue? Follow the <a href="security.html#disclosure">disclosure policy</a> or email <a href="mailto:security@raksyon.tech"><code>security@raksyon.tech</code></a>.</p>')
    overview = ('<p>R-Secure is self-hosted security for AI coding tools. A small agent on each developer machine hooks into the AI tools and reports every action to an R-Secure server you run. '
                'The server checks events with the Rule Engine, keeps them in an audit log and shows them in a dashboard and a daily report.</p>'
                '<dl class="deflist" style="margin-top:24px"><dt>On the developer machine</dt><dd>The single-file agent, the AI tool hooks and, on Linux, the kernel watcher.</dd>'
                '<dt>On your server</dt><dd>The R-Secure server: Rule Engine, audit log, dashboard and daily report.</dd>'
                '<dt>Outbound</dt><dd>One license check to RAKSYON: the number of agents, the number of events and the server version. Never file names, commands, prompts or code.</dd></dl>')
    content = (sec('overview', 'Overview', overview)
               + sec('quickstart', 'Quickstart', '<p>Three steps, all on your infrastructure. You need a license key: <a href="trial.html">request a trial</a> and we send it by email with the install link.</p>' + steps
                     + note('info', '<b>Install commands</b> aren’t published on this page yet. They come with your license key and install link.'))
               + sec('requirements', 'Requirements', req)
               + sec('tools', 'Supported AI tools', '<p>Native hooks record file reads, edits, searches, shell commands and MCP tool calls. The kernel watcher gives partial coverage of other AI tools on Linux.</p>' + tools)
               + sec('recorded', 'What’s recorded', recorded + '<p>Records live in a log database on your R-Secure server. <a href="security.html">Full data-handling details</a>.</p>')
               + sec('rules', 'Rule Engine', rules)
               + sec('configuration', 'Configuration', config)
               + sec('troubleshooting', 'Troubleshooting', trouble)
               + sec('help', 'Get help', help_))
    body = (hero('docs', c, 'Docs', 'R-Secure', 'documentation.', 'Install, configure and verify R-Secure on your own infrastructure. Everything here is something R-Secure does today.', short=True,
                 actions=actions(('Request a trial', 'trial.html'), ('Book a demo', 'demo.html')))
            + '<main>\n<section class="sec flush" style="padding-top:56px">\n  <div class="wrap docs">\n    ' + toc_html + '\n    <article class="doc">' + toc_m + '\n' + content + '    </article>\n  </div>\n</section>\n</main>\n\n'
            + band('Ready to install?', 'Start with a trial.', 'We send your license key and install link by email.', ('Start a trial', 'trial.html'), ('Book a demo', 'demo.html'), label='Start a trial'))
    ld = {"@context": "https://schema.org", "@type": "TechArticle", "headline": "R-Secure documentation", "url": SITE + 'docs.html',
          "about": {"@type": "SoftwareApplication", "name": "R-Secure"}, "publisher": {"@type": "Organization", "name": "RAKSYON", "url": SITE}}
    return head('docs', 'R-Secure Docs: Install, Requirements and Rules | RAKSYON',
                'Install R-Secure in three steps on your own server. Requirements, supported AI tools, what’s recorded, the Rule Engine and configuration.', c, ld) + body + foot()

# ─────────────────────────── Other approaches ───────────────────────────
def alternatives():
    c = [('Home', H), ('Compare', 'compare.html'), ('Other approaches', 'compare-alternatives.html')]
    layers = [('repo', 'Repository', 'Secret scanners'), ('globe', 'Network', 'AI gateways'), ('laptop', 'Device', 'Endpoint security (EDR)'), ('shield', 'AI tool session', 'In-session hooks · R-Secure')]
    lv = ('<figure class="lv" aria-label="Four layers where AI coding tools can be secured">'
          + ''.join('<div class="lv-r%s rv" style="--i:%d">%s<span><b>%s</b><small>%s</small></span></div>' % (' us' if i == 3 else '', i, ib(k, i == 3), n, a) for i, (k, n, a) in enumerate(layers))
          + '<figcaption>Each approach watches one layer. An AI agent’s action starts in the innermost one.</figcaption></figure>')
    steps = [('Step 1', 'The agent decides to read <code>~/.env</code>', 'Inside the AI tool session'),
             ('Step 2', 'The file is opened', 'On the device'),
             ('Step 3', 'Its contents go into a prompt', 'Over the network'),
             ('Step 4', 'A key ends up in a commit', 'In the repository')]
    Y, Pp, N = 'y', 'p', 'n'
    rows = [('In-session hooks', 'R-Secure', True, [(Y, '<b>Sees it, can stop it</b> before the tool sees the file'), (Y, 'Sees it. Scripts the agent starts: kernel watcher, Linux'), (N, 'Doesn’t govern model traffic. A stopped read never gets here'), (N, 'Doesn’t scan repositories')]),
            ('Endpoint security', 'EDR', False, [(N, 'Doesn’t see the AI tool’s session'), (Pp, 'Sees a process open a file, usually without the AI context'), (Pp, 'Sees connections, usually not prompt contents'), (N, 'Doesn’t scan repositories')]),
            ('AI gateway', 'Proxy for model traffic', False, [(N, 'Not in the session'), (N, 'Not on the device'), (Pp, 'Sees the prompt, if the traffic is routed through it'), (N, 'Doesn’t scan repositories')]),
            ('Secret scanner', 'Code and history', False, [(N, 'Not in the session'), (N, 'Not on the device'), (N, 'Not in the traffic'), (Y, '<b>Catches the key</b> in code or history')])]
    path = ('<div class="amap-path">' + '<div class="st"><span class="code">One secret’s path</span><b>An agent reads a key</b></div>'
            + ''.join('<div class="st" data-c="%d"><span class="code">%s</span><b>%s</b><small>%s</small></div>' % (i, s, b, sm) for i, (s, b, sm) in enumerate(steps))
            + '<span class="track" aria-hidden="true"><i></i></span></div>')
    body_rows = ''.join('<div class="amap-row%s"><div>%s<small>%s</small></div>%s</div>' % (' us' if us else '', n, sub,
                        ''.join('<div data-c="%d"><span class="sl">%s · %s</span><span class="cell %s"><i aria-hidden="true"></i><span><span class="vh">%s: </span>%s</span></span></div>'
                                % (i, steps[i][0], steps[i][1].replace('<code>', '').replace('</code>', ''), k, {'y': 'Yes', 'p': 'Partly', 'n': 'No'}[k], t) for i, (k, t) in enumerate(cells)))
                        for n, sub, us, cells in rows)
    amap = ('<div class="amap" role="group" aria-label="What each approach sees along one secret’s path">' + path + body_rows
            + '<div class="amap-legend"><span class="cell y"><i></i>Sees it</span><span class="cell p"><i></i>Partly, or depends on setup</span><span class="cell n"><i></i>Doesn’t see it</span><span>What each approach typically sees. Products vary.</span></div></div>')
    cards = [('shield', True, 'In-session hooks · R-Secure', 'Each action inside the AI tool: file reads, edits, searches, commands and MCP tool calls, with the tool, session and project.', 'Model traffic, and secrets already in your repositories. Native hooks cover three AI tools today.', 'Your concern is what AI coding tools read and run on developer machines.'),
             ('laptop', False, 'Endpoint security (EDR)', 'Processes, file access and network connections on the device, with strong malware detection.', 'Which AI tool, session or prompt caused an action; an agent’s read looks like any other program’s.', 'Your concern is malware and compromised machines, on devices you manage.'),
             ('globe', False, 'AI gateways', 'Prompts and responses that pass through it, where you can apply policy to model traffic.', 'Local file reads and commands that never leave the machine, and AI tools that aren’t routed through it.', 'You control which AI tools and accounts developers use, and route all their traffic.'),
             ('repo', False, 'Secret scanners', 'Secrets that reach code, commits and history, often before they’re pushed.', 'A secret an agent reads but never commits, such as a <code>.env</code> file read into a prompt.', 'Your concern is secrets landing in source code.')]
    card_html = ''.join('<article class="kc rv">%s<h3>%s</h3><dl class="deflist"><dt>What it sees</dt><dd>%s</dd><dt>What it misses</dt><dd>%s</dd><dt>Enough on its own when</dt><dd>%s</dd></dl></article>'
                        % (ib(k, red), n, s, m, w) for k, red, n, s, m, w in cards)
    together = ('<div class="together">'
                '<div class="rv">' + ib('shield', True) + '<b>R-Secure sees the read.</b><p>In the AI tool session, before the file is open, with the tool and session named.</p></div>'
                '<div class="rv">' + ib('repo') + '<b>Your scanner catches what reaches code.</b><p>In commits and history, before a key is pushed.</p></div>'
                '<div class="rv">' + ib('globe') + '<b>Your gateway governs the prompt.</b><p>On the network, for the traffic routed through it.</p></div></div>')
    body = (hero('compare-alternatives', c, 'Other approaches', 'Four ways to secure AI coding tools,', 'and where each one sees.',
                 'Gateways, secret scanners, endpoint security and in-session hooks each watch a different layer. Here’s what each one sees when an AI agent reads a secret, and when it’s enough on its own.',
                 right=lv, actions=actions(('Book a demo', 'demo.html'), ('All comparisons', 'compare.html')))
            + '<main>\n<section class="sec" aria-labelledby="map-h">\n  <div class="wrap">\n'
            '    <div class="sec-head"><div><span class="label">The map</span><h2 class="title" id="map-h">Follow one secret. <em>See who sees it.</em></h2></div>'
            '<p class="lede">An agent reads a key on the way to finishing a task. Four steps, four layers. No vendor names: this is about approaches.</p></div>\n    ' + amap + '\n  </div>\n</section>\n\n'
            '<section class="sec flush" aria-labelledby="each-h">\n  <div class="wrap">\n'
            '    <div class="sec-head"><div><span class="label">Each approach</span><h2 class="title" id="each-h">What it sees, what it misses, <em>when it’s enough.</em></h2></div></div>\n'
            '    <div class="cards two">' + card_html + '</div>\n  </div>\n</section>\n\n'
            '<section class="sec" aria-labelledby="tog-h">\n  <div class="wrap">\n'
            '    <div class="sec-head"><div><span class="label">Use them together</span><h2 class="title" id="tog-h">R-Secure is a layer, <em>not a replacement.</em></h2></div>'
            '<p class="lede">Most teams already run one or two of these. R-Secure adds the layer they can’t see: the AI tool session itself.</p></div>\n    ' + together + '\n  </div>\n</section>\n</main>\n\n'
            + band('See what your', 'current stack misses.', 'A 30-minute walkthrough of R-Secure on real agent activity, with the RAKSYON team.', ('Book a demo', 'demo.html'), ('Read the glossary', 'glossary.html'), label='Book a demo'))
    return head('compare-alternatives', 'AI Coding Tool Security: Gateways, Scanners, EDR or R-Secure? | RAKSYON',
                'Gateways, secret scanners, endpoint security and in-session hooks each see a different layer. What each sees when an AI agent reads a secret.', c) + body + foot()

# ─────────────────────────── Resources ───────────────────────────
def resources():
    c = [('Home', H), ('Resources', 'resources.html')]
    items = [('glossary.html', 'az', True, 'Glossary', 'AI coding tool security in plain English: hooks, MCP, indirect access, fingerprints and more.', 'Read the glossary'),
             ('faq.html', 'help', False, 'FAQ', 'Questions teams ask before they deploy, with short answers and links to the detail.', 'Read the FAQ'),
             ('docs.html', 'terminal', False, 'Docs', 'Requirements, the three setup steps, supported AI tools, the Rule Engine and configuration.', 'Read the docs'),
             ('security.html', 'lock', False, 'Security &amp; data handling', 'What R-Secure records, where it keeps it, and the one thing it sends out.', 'Read the security page'),
             ('compare.html', 'scale', False, 'Comparisons', 'R-Secure next to other tools, from each vendor’s public pages, dated.', 'Compare'),
             ('compare-alternatives.html', 'layers', False, 'Other approaches', 'Gateways, secret scanners, endpoint security and in-session hooks: where each one sees.', 'See the map'),
             ('changelog.html', 'timeline', False, 'Timeline &amp; updates', 'What ships in R-Secure today, and what’s in development.', 'See the timeline'),
             ('assets/raksyon-r-secure-overview.pdf', 'download', False, 'Product overview (PDF)', 'A short PDF to forward to your team or your reviewer.', 'Download the PDF')]
    cards = ''.join('<a class="kc rv" href="%s">%s<h3>%s</h3><p>%s</p><span class="go">%s%s</span></a>' % (h, ib(k, red), n, d, go, ARROW) for h, k, red, n, d, go in items)
    preview = ('<div class="evstack" role="group" aria-label="A glossary entry">'
               '<div class="evc back"><div class="evc-top"><span class="tag">Term</span><span class="src">K</span></div><p class="evc-ln">Kernel watcher</p></div>'
               '<div class="evc back"><div class="evc-top"><span class="tag">Term</span><span class="src">F</span></div><p class="evc-ln">Fingerprint (secret)</p></div>'
               '<div class="evc lead"><div class="evc-top"><span class="tag hold">Term</span><span class="src">Glossary · I</span></div>'
               '<p class="evc-ln">Indirect access</p><p style="margin:10px 0 0;color:var(--muted)">A file read or command done not by the AI tool itself but by a script or program the agent started.</p>'
               '<dl class="evc-meta"><div style="grid-column:1/-1"><dt>Example</dt><dd>The agent runs <code>python sync.py</code>, and that script reads <code>~/.aws/credentials</code>.</dd></div></dl></div></div>')
    body = (hero('resources', c, 'Resources', 'Learn how AI coding tools', 'touch your secrets.',
                 'Definitions, answers, setup docs and comparisons, written to be checked against the product. Start with the glossary.', right=preview,
                 actions=actions(('Read the glossary', 'glossary.html'), ('Read the FAQ', 'faq.html')))
            + '<main>\n<section class="sec" aria-labelledby="all-h">\n  <div class="wrap">\n'
            '    <div class="sec-head"><div><span class="label">Everything in one place</span><h2 class="title" id="all-h">References for buyers, <em>reviewers and developers.</em></h2></div></div>\n'
            '    <div class="cards four">' + cards + '</div>\n  </div>\n</section>\n</main>\n\n'
            + band('Still have a question?', 'Ask the people who build it.', 'A 30-minute walkthrough, or a message to the RAKSYON team. A person reads every one.', ('Book a demo', 'demo.html'), ('Contact us', 'contact.html'), label='Book a demo'))
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "RAKSYON resources", "url": SITE + 'resources.html'}
    return head('resources', 'Resources: AI Coding Tool Security Guides and Glossary | RAKSYON',
                'The AI coding tool security glossary, FAQ, R-Secure docs, comparisons and the product overview, in one place.', c, ld) + body + foot()

# ─────────────────────────── Glossary ───────────────────────────
TERMS = [
 ('ai-coding-agent', 'AI coding agent', 'An AI tool that writes and changes code by taking actions on its own: reading files, editing them, running shell commands and calling tools, often several steps in a row from one request. Claude Code, Cursor and Google Antigravity can all work this way.',
  'Asked to fix a failing test, the agent opens config files, edits code and runs the test suite.', 'R-Secure records every one of those actions.', 'r-secure.html'),
 ('agent-hook', 'Agent hook', 'A setting in an AI coding tool that runs your own program at set points, such as just before the tool reads a file or runs a command. Because it runs before the action, a hook can record it and, if needed, stop it.',
  'A hook sees the agent is about to read <code>~/.ssh/id_ed25519</code> and stops it.', 'R-Secure uses native hooks in Claude Code, Cursor and Google Antigravity.', 'r-secure.html'),
 ('audit-log', 'Audit log', 'A time-ordered record of what was done, by what, and when, kept so it can be reviewed later and handed to an auditor or a customer. For AI coding tools, that means every read, edit, command and tool call, with the session it belongs to.',
  'Every action one Claude Code session took last Tuesday, in order.', 'R-Secure keeps it on your own server, 90 days by default, with a daily report.', 'solutions-audit-evidence.html'),
 ('cloud-credentials', 'Cloud credentials', 'Keys and tokens that grant access to a cloud account, such as the files in <code>~/.aws</code>, <code>~/.config/gcloud</code> or <code>~/.azure</code>. With them, a program can create, read or delete resources in that account.',
  'A script the agent started reads <code>~/.aws/credentials</code>.', 'The Rule Engine flags cloud credential reads; on Linux the kernel watcher catches reads by scripts.', 'security.html'),
 ('destructive-command', 'Destructive command', 'A command that deletes or overwrites data, or changes a system in a way that’s hard to undo, such as <code>rm -rf</code>, a force push or dropping a database table. AI agents run shell commands to finish tasks, so these can happen by mistake.',
  'An agent cleaning up a build folder runs <code>rm -rf</code> one level too high.', 'The Rule Engine checks every command; critical matches are stopped before they run.', 'r-secure.html'),
 ('env-file', '.env file', 'A plain-text file that holds environment variables for an application, often including API keys, database passwords and connection strings. It usually sits next to the code, so an AI agent working in the project can open it without being asked to.',
  '<code>~/payments-api/.env</code>', 'Reads are recorded with a fingerprint. The value itself is never stored.', 'security.html'),
 ('fingerprint', 'Fingerprint (secret)', 'A short value derived from a secret that lets you tell secrets apart and spot the same one again, without keeping the secret itself. It answers “which key was exposed?” without creating another copy of it.',
  '<code>3f9a1c2e</code>', 'When a secret turns up, R-Secure keeps only the rule name and an 8-character fingerprint.', 'security.html'),
 ('indirect-access', 'Indirect access', 'A file read or command done not by the AI tool itself but by a script or program the agent started. The AI tool’s own hooks and logs usually don’t report it, because the tool didn’t do it directly.',
  'The agent runs <code>python sync.py</code>, and that script reads <code>~/.aws/credentials</code>.', 'On Linux, the kernel watcher records these and marks them indirect.', 'r-secure.html'),
 ('kernel-watcher', 'Kernel watcher', 'A component that watches file and process activity at the operating-system level instead of inside one application, so it sees what any program does, including scripts an AI agent starts.',
  'It sees <code>node</code>, started by an agent, open a <code>.env</code> file.', 'R-Secure’s kernel watcher is built on bpftrace and runs on Linux only.', 'r-secure.html'),
 ('mcp', 'MCP (Model Context Protocol)', 'An open standard, introduced by Anthropic in November 2024, for connecting AI applications to outside tools and data. An MCP server offers tools, such as a database query or a ticket search, that an AI agent can call.',
  'An agent uses an MCP server to read an issue from your tracker.', 'R-Secure records MCP tool calls alongside file reads and commands.', 'r-secure.html'),
 ('mcp-tool-call', 'MCP tool call', 'One request from an AI agent to a tool offered by an MCP server, with its inputs, such as a query or a file path. Tool calls can reach systems beyond the developer’s machine, so they belong in the record like any file read.',
  'The agent calls a database tool with a SQL query.', 'Recorded, with any secret in it redacted first.', 'security.html'),
 ('personal-ai-subscription', 'Personal AI subscription', 'An AI tool plan paid for and signed in to by an individual developer rather than the company. The company gets no admin console, usage log or policy control for it.',
  'A developer’s own Claude or Cursor account, used on company repositories.', 'Covered the same as company accounts, because capture happens on the developer’s machine.', 'solutions-engineering.html'),
 ('private-key', 'Private key', 'The secret half of a key pair, used for SSH logins, signing or encryption, such as <code>~/.ssh/id_ed25519</code>. Anyone holding it can act as its owner, so tools that don’t need it should never read it.',
  'An agent reads an SSH key while trying to fix a deploy script.', 'A critical match: the read is stopped before the AI tool sees the file.', 'solutions-security-teams.html'),
 ('privilege-escalation', 'Privilege escalation', 'Gaining more access than a user or program started with, such as running a command with <code>sudo</code> or reading files that belong to another account. For AI agents, it means a task quietly running with more rights than it needs.',
  'An agent runs <code>sudo</code> to install a package it decided it needed.', 'The Rule Engine checks every command for privilege escalation.', 'r-secure.html'),
 ('prompt-logging', 'Prompt logging', 'Keeping the text developers type into an AI tool alongside the actions that followed. It explains why an agent did something, but prompts can hold sensitive material, so teams want a choice.',
  'The record shows “fix the invoice test” above the reads and edits it led to.', 'Optional in R-Secure, turned on or off for the whole organization.', 'security.html'),
 ('secret-sprawl', 'Secret sprawl', 'Credentials spread across many places: <code>.env</code> files, config files, shell history, scripts and developers’ home folders. The more places a secret lives, the more places an AI agent can come across it.',
  'The same database password sits in three repositories and two laptops.', 'The Rule Engine flags secret reads wherever they happen, by fingerprint.', 'security.html'),
 ('self-hosted', 'Self-hosted', 'Software you run on machines you control, on your premises or in your own cloud account, instead of the vendor’s cloud. The data it collects stays with you.',
  'The R-Secure server on a machine inside your network.', 'Every R-Secure plan is self-hosted. Only a license check with counts goes to RAKSYON.', 'security.html'),
 ('shadow-ai', 'Shadow AI', 'AI tools used for work without the security team knowing about or approving them, often through personal accounts. The tools may be fine; the problem is that nobody can see what they touch.',
  'A developer uses a personal Cursor subscription on company code.', 'Hooks run on the machine, so whose account is signed in doesn’t matter.', 'solutions-security-teams.html'),
]

def glossary():
    c = [('Home', H), ('Resources', 'resources.html'), ('Glossary', 'glossary.html')]
    def letter(name):
        n = name.lstrip('.').upper()
        return 'E' if name.startswith('.env') else n[0]
    groups = {}
    for t in TERMS: groups.setdefault(letter(t[1]), []).append(t)
    az = ''.join(('<a href="#l-%s">%s</a>' % (L.lower(), L)) if L in groups else ('<span aria-hidden="true">%s</span>' % L) for L in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ')
    bar = ('<nav class="az" aria-label="Jump to a letter">' + az
           + '<div class="find"><label class="vh" for="gq">Filter terms</label><input id="gq" type="search" placeholder="Filter terms" autocomplete="off"></div></nav>')
    sections = ''
    for L in sorted(groups):
        terms = ''.join('<article class="term" id="%s"><h2>%s</h2><p>%s</p><p class="ex"><span class="code">Example</span><span>%s</span></p>'
                        '<p>%s</p><a class="go" href="%s">See it in R-Secure%s</a></article>' % (i, n, d, ex, rs, href, ARROW) for i, n, d, ex, rs, href in groups[L])
        sections += '<div class="letter" id="l-%s"><span class="l" aria-hidden="true">%s</span><div>%s</div></div>' % (L.lower(), L, terms)
    ld = {"@context": "https://schema.org", "@type": "DefinedTermSet", "name": "AI coding tool security glossary", "url": SITE + 'glossary.html',
          "hasDefinedTerm": [{"@type": "DefinedTerm", "name": n.replace('<code>', '').replace('</code>', ''), "description": __import__('re').sub('<[^>]+>', '', d), "url": SITE + 'glossary.html#' + i} for i, n, d, *_ in TERMS]}
    body = (hero('glossary', c, 'Glossary', 'AI coding tool security', 'glossary.',
                 'The terms buyers, reviewers and developers run into, in plain English. Each one has an example and a link to where R-Secure handles it.', short=True)
            + '<main>\n<section class="sec flush" style="padding-top:8px">\n  <div class="wrap">\n    ' + bar + '\n    ' + sections
            + '\n    <p class="empty" id="gEmpty" hidden>No term matches that. Try a shorter word, or <a href="contact.html">ask us</a> to add it.</p>\n  </div>\n</section>\n</main>\n\n'
            + band('See these terms in action.', 'On real agent activity.', 'A 30-minute walkthrough of R-Secure with the RAKSYON team.', ('Book a demo', 'demo.html'), ('How R-Secure works', 'r-secure.html'), label='Book a demo'))
    return head('glossary', 'AI Coding Tool Security Glossary: Hooks, MCP and More | RAKSYON',
                'Plain-English definitions for AI coding tool security: agent hooks, MCP, indirect access, kernel watchers, fingerprints, shadow AI and more.', c, ld) + body + foot()
