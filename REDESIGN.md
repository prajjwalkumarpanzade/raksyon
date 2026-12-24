# RAKSYON website rebuild — developer handoff

Branch `p1-revamp`, 21 Dec 2026. Static HTML, CSS and JavaScript, no build step required to view.

**Governing references**
- *RAKSYON Website Revamp Blueprint* (structure, copy, CTAs, SEO, page-by-page changes)
- *RAKSYON Home Redesign* canvas and the dark homepage built from it (visual design, type, motion). This is the "dark mode first version".

**Rule used for conflicts**
- The blueprint wins on structure, copy and CTAs.
- The dark first version wins on look and feel, because you replaced the blueprint's locked palette and typefaces with the dark slate theme and Inter / JetBrains Mono.
- Every conflict is listed in section 7.

---

## 1. Page map

Every page in the current navigation was rebuilt on one shared design system. The copy and the interactive pieces on each page are unchanged except where noted. **The site now has the blueprint's 23 indexable pages in seven groups** (Product, Solutions, Pricing, Docs, Compare, Resources, Company); the pages added on 21 Dec are listed in section 1a.

| Page | File | Sections, in order | Blueprint changes applied in this pass |
|---|---|---|---|
| Home | `index.html` | Hero with live activity console · Works with · The leak nobody logs, with the **212-action session timeline** from the first raksyon.tech · Role router (now links to the three role pages) · See. Stop. Prove. · **Follow one action** (ActionDemo) · **How it works: the checkpoint diagram** · **For teams with no MDM and no VPN** · Proof band · 3 FAQs · Final CTA linking to the demo page | Restored the ActionDemo and the fit check from the deployed site. On phones the role router moves up to directly after the hero. Final CTA uses the blueprint sub-line, adds “Running in three steps” as one line. No pricing block. Customers section kept commented out. |
| R-Secure (product) | `r-secure.html` | Hero with live feed · **Sticky sub-nav** (Overview, How it works, Capabilities, Coverage, Roadmap) · What it is · How it works · Follow one action · Four capabilities · Coverage and specs · **Built light** proof row · Coming to R-Secure · Final CTA | Sub-nav with an active-section highlight. Added “That’s why it can see a file read that no gateway ever sees.” Roadmap reads “Not available yet, and not part of any plan today” and links to Timeline & updates. Final CTA reads “See it on your own agent activity.” with Book a demo. |
| Timeline & updates | `changelog.html` (**new**) | Hero (“What’s new in R-Secure.”) · Timeline: *Available today* (4 capabilities), then *In development* (Warden, Sieve, Rules in the dashboard, More coding environments) · Release notes (empty state, label legend, commented entry template) · Release-notes request form · Final CTA | Blueprint `/changelog`: real releases only, newest first, with Added / Changed / Fixed / Security labels. The CTA is Book a demo. Linked from the Product dropdown, the footer and the R-Secure roadmap. Added to `sitemap.xml`. |
| Use cases | `use-cases.html` | Redirect stub | **Replaced by Solutions.** The page redirects in-page (with `#subscriptions`, `#secrets` and `#evidence` mapped to the matching role page) and in `_redirects` with a 301. |
| Pricing | `pricing.html` | Hero · 2 plans, Starter and Enterprise (Starter emphasised) · On every plan · Setup in three steps · Pricing questions · Final CTA | The price slot reads “Pricing on request” instead of “Contact us”. Final CTA reads “See it running on your own infrastructure.” with Book a demo. |
| Security | `security.html` | Hero · At a glance · Trace a secret (player) · What it keeps · Every connection · Not a security risk · Retention controls · Vulnerability disclosure · Final CTA | Hero sub opens with “Everything your security reviewer will ask, on one page.” Final CTA reads “Want to walk through it with an engineer?” with Book a demo. |
| FAQ | `faq.html` | Hero with search · Topic rail and filter chips · 21 Q&As in 6 groups · Sentience comparison card · Final CTA | Closing CTA is Book a demo, with Contact as the secondary button. |
| About | `about.html` | Hero · Vision · 3 pillars · Values consoles · The log never sleeps · Built by RAKSYON · Final CTA | H1 set to the locked tagline wording, “Build fearlessly. We secure the rest.” (it was in title case). Added the blueprint’s “How we build” line, linking to Security. The final CTA band is the locked motto, with Book a demo and Careers. |
| Careers | `careers.html` | Hero (00 open roles) · Values as the job description · Résumé CTA | Restyled only. |
| Contact | `contact.html` | Hero · 4 intent tiles · Routed form · Direct addresses | Restyled only. The form was already wired in P1. |
| Compare overview | `compare.html` | Hero · One table: R-Secure, Brand X, Brand Y, Other approaches (11 checks, best fit, links) · Questions to ask any vendor · Final CTA | The only compare page in the header, menu and footer. It names no competitor. Brand X is `compare-sentience.html`, Brand Y is `compare-nexovern.html`; keep the table in step with those pages. |
| vs. Sentience | `compare-sentience.html` | Unchanged structure | Restyled only. Linked from the FAQ. |
| vs. Nexovern | `compare-nexovern.html` | Unchanged structure | Now linked from Compare and the sitemap. **Confirm the “Our measurements” block with engineering before launch** (see section 8). |
| Website privacy policy | `privacy-policy.html` | Policy text | Restyled only. Still needs a lawyer’s review. |
| Thanks | `thanks.html` | Confirmation and next reads | Restyled only (noindex). |
| 404 | `404.html` | Message and links | Added a Security link. |
| Redirect stubs | `privacy.html`, `trust.html` | Redirect to `security.html` | Unchanged. |

Removed from the site root: `index-dark.html` (it is now `index.html`) and `index-light.html` (the light experiment). Both remain in git history. The images in `assets/home/` were only used by the light page and are now unreferenced.

### 1a. Pages added from the sitemap (21 Dec 2026, second pass)

Flat `.html` files, so they work on GitHub Pages today (`/solutions` serves `solutions.html`). The blueprint's nested paths (`/solutions/security-teams`, `/compare/alternatives`, `/resources/glossary`, `/legal/privacy`) are mapped in `_redirects` for the Cloudflare move. The pages are generated by `tools/new_pages.py` and `tools/pages_more.py` from shared parts in `tools/kit_parts.py`; rebuild them with `sh tools/rebuild_new.sh`. Styles are in `assets/css/kit.css`, behaviour in `assets/js/kit.js`.

| Page | File | Sections | Hero visual |
|---|---|---|---|
| Solutions | `solutions.html` | Hero · 3 role cards, each with an event chip · 3 situations (from Use cases) · Closing band | Example dashboard: actions, secrets flagged, blocked, actions-per-hour chart, actions by AI tool, a floating event that changes every 4 s |
| For security teams | `solutions-security-teams.html` | Hero · The situation · What goes wrong (212-action session timeline) · What R-Secure does (3 capabilities) · How it works (checkpoint diagram) · What you get + forwardable Security page · Honest limit · Also read · Closing band | A stack of example events, the lead one blocked |
| For engineering leaders | `solutions-engineering.html` | Same template | Example event: server down, AI tool keeps working |
| For audit evidence | `solutions-audit-evidence.html` | Same template, with an example daily report as the asset | Example recorded `.env` read with fingerprint |
| Trial (removed) | `trial.html` | Redirects to `demo.html` | The Trial plan and every trial link were removed. Book a demo is the only call to action and always goes to `demo.html`. |
| Book a demo | `demo.html` | Hero with what we’ll cover and the request form · Prefer to read first (3 cards) · Closing band | The form: name, work email, company, team size, AI tools, note |
| Docs | `docs.html` | Sticky contents (a select on phones) · Overview · Quickstart · Requirements · Supported AI tools · What’s recorded · Rule Engine · Configuration · Troubleshooting · Get help | — |
| Other approaches | `compare-alternatives.html` | Hero · The map (one secret’s path, four approaches) · Each approach (sees / misses / enough when) · Use them together · Closing band | Four layers, R-Secure innermost |
| Resources | `resources.html` | Hero · 8 resource cards · Closing band | A glossary entry |
| Glossary | `glossary.html` | A–Z jump bar with a filter · 18 terms in letter groups, each with an example and a link · Closing band | — (DefinedTermSet schema) |

**Header and footer:** Product ▾ · Solutions ▾ · Pricing · Docs · Compare · Resources ▾ · Company ▾, then Book a demo (→ `demo.html`). The mobile menu groups the same seven as accordions, Product open. The footer has a brand row, then one column per group, then Report a vulnerability · security.txt · security@.

**From the first raksyon.tech:** line-led labels on every page (mono caps after a 28 px rule that draws in), the 212-action session timeline with three red ticks, and the centred closing call to action under a vertical light line (every page's closing band, and the homepage's email pill).

**From your reference images, honest version only:** the dashboard panel and the checkpoint diagram show only what R-Secure does today and are labelled “Example data”. Not copied: security or risk scores, PII or credit-card detection, Slack/Teams alerts, GDPR or ISO badges.

---

## 2. Shared components and navigation

All of these live in `site.css` and `site.js`. The ActionDemo has its own stylesheet, `assets/css/action-demo.css`, and its behaviour is in `tester.js`.

| Component | Class / file | Notes |
|---|---|---|
| Header | `.hdr` | Sticky. 72 px tall, shrinking to 56 px after 80 px of scroll. Contains: wordmark · **Product ▾** · **Solutions ▾** · Pricing · Docs · **Compare** · **Resources ▾** · **Company ▾** · theme switch · Book a demo (red, `demo.html`). |
| Dropdowns | `.hnav .dd` | Open on hover after 120 ms, and instantly on click or Enter. Close on Escape (focus returns to the trigger), on an outside click, or when focus leaves. Each item has a 16 px icon, a name and one line of description. Triggers carry `aria-expanded`; the panel is a plain list of links. |
| Mobile sheet | `.sheet` | Below 1024 px. Full-screen, the seven groups as `<details>` accordions (Product open). Book a demo is pinned at the bottom. The burger icon switches to a close icon; Escape closes the sheet. |
| Mobile CTA bar | `.mbar` | Below 768 px, on R-Secure, Use cases, Pricing, Security and Timeline. It appears once the hero leaves the screen. Below 768 px the header also hides on scroll down and shows on scroll up. |
| Page hero | `.page-hero` | Red mono eyebrow (`.hero-label`), H1 (`.display`, second line muted via `.thin`), sub, status list, actions. A faint grid background, with no scanline. |
| Section header | `.sec-head` | Eyebrow (`.label`) and H2 (`.title`, with an `em` muted half) on the left; lead text on the right. |
| Card | `.corners` | Surface fill, 1 px border, 10 px radius. With `.hoverable`, the border and fill lighten on hover. These replace the old HUD corner brackets. |
| EventChip | `.tag.ok / .hold / .deny` (and `.chip` on Home) | Status word in a 1 px status-colour border. Colour is never the only signal. |
| Status list | `.status` | Dot, bold key, value. A green dot means live or true today. |
| CTA band | `section.band` | Centred, under a vertical light line that draws down when it scrolls into view (from the first raksyon.tech). Mono label, H2 with a muted second line, sub, two buttons, the tagline. On Home, `section.sec.band` is a tinted content section instead (the styles are scoped with `:not(.sec)`). |
| ActionDemo | `.tester` | Five agent actions. Each shows what was captured, which rule matched, the outcome, and what is kept versus never stored. Used on Home and R-Secure. |
| Timeline | `.tl` (changelog.html) | A spine with stage nodes: solid for shipping, dashed for in development. |
| Sub-nav | `.subnav` (r-secure.html) | Sticky under the compact header. Highlights the active section. Scrolls horizontally on phones. |
| Footer | `.ftr` | Brand row with values; six columns (Product with Compare, Solutions, Pricing, Docs, Resources, Company); trust links in the base row; “© 2026 RAKSYON · Built by RAKSYON · Build fearlessly. We secure the rest.” |
| Forms | Home demo, Contact, Timeline | Sent through FormSubmit by `forms.js` (`RK.send`). Each form has a honeypot, a no-JavaScript fallback to `/thanks.html`, and an error message with an email fallback. Success is shown only after a real send. |

**Updating the shared chrome:** the header, sheet, mobile bar and footer are written into each page by `tools/build_chrome.py`, between `<!-- chrome:* -->` markers. Edit the script, then run it from the site root over all pages. It is safe to run more than once.

**Design tokens** (`site.css :root`):

| Group | Values |
|---|---|
| Background layers | ground `#080D16`, band `#0B121E`, surface `#0F1827`, raised `#162236` |
| Lines and borders | line `#18243A`, border `#21304A`, strong `#33476A` |
| Text | text `#E7ECF3`, muted `#A3B0C2`, subtle `#8593A8`, nav `#C4CEDB` |
| Action and brand | action `#D7263D` (hover `#BE1F34`), brand `#E5484D`, focus `#79AFEB` |
| Status | ok `#4EC491`, warn `#EAB358`, deny `#EE585A` (brand hue) |
| Fonts | Inter 400–700 (Google Fonts), JetBrains Mono 400–500 (self-hosted, slashed zeros) |
| Type scale | 13 / 15 / 17 / clamp(26–34) / clamp(40–60) px |
| Layout and shape | 1200 px container with 24 px gutters; button radius 6 px, card radius 10 px |

The old token names (`--bg`, `--ink`, `--f-head` and so on) are kept as aliases, so page-level styles pick up the new theme without changes.

---

## 2a. Light mode

Every page has a light version of the same design: the same components, layout and motion, on light slate surfaces.

- **Switching:** a sun/moon button in the header (next to the menu button on phones) switches themes. The choice is remembered on that device (`localStorage` key `rk-theme`).
- **Default and preview:** dark stays the default. Add `?theme=light` or `?theme=dark` to any URL to preview or share a theme.
- **No flash:** a small script in each page’s `<head>` applies the saved theme before the page paints, and also updates the browser `theme-color`.
- **How it works:** `[data-theme="light"]` on `<html>` swaps the design tokens. Every colour in page styles, inline styles and SVG icons now reads from a token: hex values (`var(--surface)`) or RGB channels for tints (`rgba(var(--fg-rgb),.12)`). The About page’s animated canvases read their colours from the same tokens and redraw on the `rk:theme` event.
- **To follow the visitor’s device setting instead of defaulting to dark:** in the head script in `tools/build_chrome.py`, treat `matchMedia('(prefers-color-scheme: light)')` as the fallback when nothing is saved.

| Token | Dark | Light |
|---|---|---|
| ground / band / surface / raised | `#080D16` / `#0B121E` / `#0F1827` / `#162236` | `#FFFFFF` / `#F5F7FA` / `#FFFFFF` / `#EEF2F6` |
| line / border / strong | `#18243A` / `#21304A` / `#33476A` | `#E6EAF0` / `#D7DDE5` / `#B8C1CE` |
| text / muted / subtle | `#E7ECF3` / `#A3B0C2` / `#8593A8` | `#0F1722` / `#3D4A5C` / `#5A6779` |
| brand (red text) / action (button) | `#E5484D` / `#D7263D` | `#C8202F` / `#D7263D` |
| ok / warn / deny / focus | `#4EC491` / `#EAB358` / `#EE585A` / `#79AFEB` | `#00774C` / `#905C16` / `#C8202F` / `#2065C5` |

**Light contrast on white** (all pass WCAG AA for body text; tinted bands lose a little, and every pair stays at 4.6:1 or better):

| Token | Ratio |
|---|---|
| text | 18:1 |
| muted | 9:1 |
| subtle | 5.8:1 |
| brand/error red | 5.7:1 |
| ok | 5.6:1 |
| warn | 5.6:1 |
| info | 5.6:1 |
| faint labels | 5.3:1 |

In dark mode the faint labels are 5.1:1 on cards and 4.7:1 on raised rows. Status colours are 4.8:1 or better everywhere.

**Motion:** the theme switch is a 200 ms colour cross-fade. It is off under reduced motion.

---

## 2b. Polish rules (21 Dec 2026)

Each rule applies to every page, in both themes. Each was checked in the browser at 1440, 390 and 320 px wide.

| # | Rule | What the site does now | How it's held in place |
|---|---|---|---|
| 1 | Fewer lines | Sections are separated by background or space. Full-width rules between sections are gone. Lines remain only inside content (lists, tables) at container width. The first FAQ question and the first “no MDM” item line up with their section labels. | `site.css` (`.page-hero`, `section.tint`, `.band`, `.rule`), Home page styles |
| 2 | Meta tags and preview image | Every page has a title of 60 characters or fewer, a description of 120–160 characters (thanks and 404 excepted), one canonical, a full Open Graph and Twitter block, and its own 1200×630 preview image rendered from its headline (`assets/og/*.jpg`). | `tools/meta.py`, `tools/gen_og.js`, `tools/og-headlines.json` |
| 3 | Motion at 24 fps or better | Every animation moves only `transform` or `opacity`. Progress bars use `scaleX`, live dots a scaled ring, the header shrinks by translating, and the signal sweep translates. The live feeds are layout-contained. The longest main-thread task while scrolling is 20 ms, against a 41.7 ms budget. Two tiny SVG dash animations remain paint-only. | Chrome performance traces |
| 4 | One gray temperature | Every gray is cool slate, including shadows, which use a navy-tinted black. A rendered check finds no warm or neutral grays. | Tokens in `site.css` |
| 5 | Button text never wraps | `white-space:nowrap` on buttons, nav items, sub-nav links, chips and arrow links. Rows of buttons wrap as whole buttons instead. | Base styles |
| 6 | Eased gradients | Every fade (hero masks, feed fades, glows, the signal sweep, the About canvas, the SVG glint) uses a 13-stop eased curve. Hard-stop patterns such as grid lines and hatching stay hard on purpose. | `tools/ease_gradients.py` |
| 7 | Truncate file names in the middle | Paths and addresses keep their end: `read ~/.ssh/… id_ed25519`, `sales@… raksyon.tech`. Anything that isn't a file name truncates at the end. The full text is in the tooltip. | `GH.midHTML()` in `site.js`, `data-mid` |
| 8 | Slashed zeros in codes | All code text uses slashed zeros. The code font is now self-hosted, because the hosted builds drop the slashed-zero feature: the official JetBrains Mono 2.242, Latin subset, 30 KB per weight, licence in `assets/fonts/OFL.txt`. | `tools/mono_zero.py` |
| 9 | Overlapping things fade as one | No two separately fading elements overlap on any page. The About statement lights its words by text colour, and the icon hover fades a single part. | Rendered overlap check |
| 10 | Highlights stick out past the text | Dropdown icons line up with the menu label above them. The first sub-nav label lines up with the page content. The highlight extends past the text. | `.dd{left:-8px}`, `.subnav .wrap` |
| 11 | Status colours match the palette | Derived from the brand red in OKLCH. Error is the brand hue (`#EE585A` dark, `#C8202F` light). Success, warning and info sit in the same lightness and chroma band. All meet AA contrast on every surface. | Tokens |
| 12 | Five font sizes | 12 · 13 · 15 · 24–32 · 38–58 px (`--fs-1`…`--fs-5`); 14 and 16 px replace 13 and 15 on phones, tablets and touch screens. No page renders a sixth size. | `tools/type_scale.py` |
| 13 | Focus ring always on | No `outline:none` anywhere. Fields show the 2 px focus ring, and the FAQ search field carries the ring itself. Keyboard tab-through checked on every page. | Base styles |
| 14 | Nothing scrolls sideways | Long links, emails and codes wrap anywhere. Nothing overflows at 320 px. | Base styles |
| 15 | No flashing image swaps | The site has no raster image swaps. Theme icons are inline SVG. | n/a |
| 16 | No thin fonts on small text | No weight below 400. Light theme uses normal font smoothing, so small text doesn't thin out. | Base styles |
| 17 | Urgency in words | Every red signal carries a word (Blocked, Critical, Stopped before the read). Nothing on the site is red without text. | Rendered check |
| 18 | svh, no jumping | No section uses viewport-height units, so nothing jumps when the phone's address bar hides. The mobile menu is pinned with `inset`. | Source check |
| 19 | Tinted shadows | Shadows carry the slate tint in dark mode and a navy tint in light mode. No neutral-black shadow sits on a coloured surface. | Tokens |
| 20 | Hanging quote marks | A paragraph that opens with a quote mark hangs the mark outside the text edge, measured in its own font. | `hangQuotes()` in `site.js` |

---

## 3. Motion specification

Motion is inherited from the dark first version and adjusted to the blueprint: transform and opacity only, nothing over 500 ms, stagger capped at 5 items.

**Motion tokens**

| Token | Value | Used for |
|---|---|---|
| `--t-micro` | 150 ms | Hover colour, button arrow (3 px), link states |
| `--t-short` | 200 ms | Dropdown open, header shrink, sheet fade, mobile bar |
| `--t-med` | 400 ms | Hero entrance, scroll reveals |
| `--t-long` | 500 ms | Timeline spine draw, count-ups |
| `--stagger` | 90 ms | Hero items (eyebrow → H1 → sub → status → buttons) |
| `--ease` | `cubic-bezier(.2,.7,.2,1)` | Everything |

**Animations**

| Animation | Trigger | What moves | Reduced motion |
|---|---|---|---|
| Hero entrance | Page load | Each item rises 12 px and fades in over 400 ms, 90 ms apart | Static |
| Scroll reveal (`.rv`, `.reveal`) | Element enters the viewport, once | Rises 12 px and fades in over 400 ms; content shows after 2.5 s regardless | Static, visible |
| Live activity console (Home) | On screen and tab visible | A new event slides in every 2.6 s (500 ms); counters tick; a blocked row shows “Stopped before the read” after 350 ms | Paused on the first frame |
| Live feed (R-Secure) | On screen | As on the deployed site | Static |
| ActionDemo | Click, arrow keys, or auto-advance | The three stages light up in sequence | Shown complete |
| Timeline spine | Enters the viewport, once | The line draws top to bottom (scaleY, 500 ms); the shipping node pulses once | Line shown, no pulse |
| Live dots | Always | 2 s soft pulse on “Live” indicators only | Off |
| Dropdown | Hover after 120 ms, or click | Fades and drops 4 px over 200 ms | Instant |
| Header | Scrolling | 72 → 56 px by translating (200 ms), no layout change; on phones, slides away on scroll down and back on scroll up | Instant |
| Count-up | Load | Careers “00” counts up over 500 ms | Final value |
| Theme switch | Sun/moon button | Colours cross-fade over 200 ms | Instant |

Page-specific interactive pieces keep their existing behaviour: the About values consoles (radar, grid, fault injector) and 24/7 dial, the Security trace player, the FAQ filter and search, and the comparison charts. Their colours now come from the new theme.

---

## 4. Responsive behaviour

**Breakpoints**

| Width | Changes |
|---|---|
| 1024 px | Desktop header switches to burger and sheet; two-column sections stack; footer drops to 2 columns |
| 768 px | Mobile CTA bar appears; header hides on scroll down |
| 560 px | Hero buttons go full width; tables tighten; footer drops to 1 column |

Every page was checked at 1440 and 390 px wide, in both themes, with no horizontal overflow and no script errors.

**Page notes**

| Page | Phone behaviour |
|---|---|
| Home | The role router comes straight after the hero (CSS `order`). Session stats stack. The ActionDemo becomes a list followed by its panel. The architecture diagram stacks with arrows turned downward. |
| R-Secure | The sub-nav becomes a horizontal scroll strip. Capabilities and coverage stack. The tables keep their own horizontal scroll. |
| Timeline | The spine moves to a 44 px gutter; items go to one column. |
| Pricing | Plans stack (Starter is the second card). |
| Contact | Intent tiles become a 2×2 grid; the form follows. |
| FAQ | The topic rail collapses; the filter chips wrap. |

---

## 5. Accessibility

- Skip link on every page.
- Visible focus ring (2 px `#6CB4FF`).
- Keyboard-operable dropdowns, sheet and ActionDemo.
- `aria-expanded` on menu triggers; `aria-current` on the current page and on the sub-nav.
- Labelled form fields, with errors announced through `aria-live`.
- 44 px touch targets for buttons.
- Status chips always carry a word.
- Full `prefers-reduced-motion` support.

---

## 6. SEO

- Titles, descriptions, canonicals and JSON-LD are kept on every existing page.
- `changelog.html` has a WebPage and BreadcrumbList schema, a canonical, and an entry in `sitemap.xml`. Every `lastmod` is set to 2026-12-21.
- Home stays indexable (the redesign’s noindex was removed). Thanks and 404 stay noindex.

---

## 7. Conflicts between the blueprint and the dark first version

| # | Topic | Blueprint says | Dark first version / your direction | What was built |
|---|---|---|---|---|
| 1 | Typefaces and palette | Locked: Chakra Petch, Familjen Grotesk, IBM Plex Mono on `#050505` / `#F3F1EC` / `#FC2523` | You asked to replace the fonts and theme colours for enterprise UI/UX rules | Dark slate with Inter + JetBrains Mono. **The blueprint’s design-system section needs updating to match.** |
| 2 | Corner radius | 2 px buttons, 4 px cards, sharp corners | 6 px buttons, 10 px cards | Dark first version |
| 3 | Reveal timing | Fade 12 px upward, 400 ms ease-out | 14 px, 700 ms | Blueprint (12 px / 400 ms) |
| 4 | Home sections | Keep the ActionDemo and the “no MDM / no VPN” fit check | Both were dropped | Blueprint: both restored |
| 5 | Home final CTA | Book a demo; “Running in three steps” as one line | Book a demo form only | Blueprint |
| 6 | Header navigation | Product, Solutions, Pricing, Resources (with Docs and Compare inside), Company | Your sitemap image: seven groups | Your sitemap: Docs and Compare are top-level, Pricing and Docs are plain links, five dropdowns |
| 7 | Mobile sheet | Accordions | Flat list | Blueprint: accordions, Product open, buttons at the bottom |
| 12 | Clean URLs | `/solutions/security-teams` and other nested paths | Flat files on GitHub Pages | Flat files (`solutions-security-teams.html`); the nested paths 301 to them in `_redirects` once on Cloudflare |
| 13 | `/demo` | Embedded scheduler after 4 fields | No booking tool exists | A request form; we reply by email with times. Add the embed when a tool is chosen |
| 8 | R-Secure final CTA | “See it on your own agent activity.” | Motto band | Blueprint |
| 9 | Pricing final CTA | “See it running on your own infrastructure.” | Motto band | Blueprint |
| 10 | Security final CTA | “Want to walk through it with an engineer?” | “Keep secrets inside. See it on your network.” | Blueprint |
| 11 | About H1 | Locked tagline “Build fearlessly. We secure the rest.” | Title case | Locked wording |

---

## 8. Content gaps (nothing was invented)

**Facts still to confirm, so nothing was written for them:**
- **Current R-Secure version and release date.** The Timeline page shows an empty release-notes state and a commented entry template until a real release is dated.
- **Dates for the in-development items** (Warden, Sieve, rules in the dashboard, more environments). None are shown.
- **Response times** for demos, security reviews and support. No promise appears anywhere.
- **Prices.** The plans show “Pricing on request”.
- **Benchmark against Nexovern.** The “See the benchmark” links and the Nexovern page stay hidden. You said you will share the real data.
- **About company facts:** founding year, city, legal entity name.
- **How we build R-Secure:** code review, dependency pinning, signed releases, encryption in transit, offline licensing. Not added to Security until confirmed.
- **Codex support wording.** The four new FAQ questions in the blueprint were not added, because their answers are unconfirmed.

**Assets the blueprint references that don’t exist:**
- Security pack PDF and its form
- Downloadable architecture diagram (PNG or PDF)
- Sample daily report (HTML)
- Example console (`/console`, formerly `app.html`)
- Booking tool embed (Cal.com or HubSpot Meetings) for `/demo`

**Gaps on the new pages (written honestly, flagged here):**
- **Docs:** install commands, server sizing (CPU, memory, disk, ports) and the full rules reference aren’t published. The page says so; the rules section shows the categories from the FAQ and two example IDs (`KEY-001`, `SEC-001`) already on the site. No rule counts.
- **Docs version badge:** left out until the current version is confirmed.
- **Example console** (`/console`): not deployed, so “Open the example console” is replaced by “See how R-Secure works” on the security-teams page.
- **Benchmark summary** for the engineering page: not linked until the Nexovern measurements are confirmed; the page forwards the quickstart instead.
- **Security pack:** “Request the security pack” goes to the Contact form (Security review tile). A PDF pack would replace it.
- **License key wording** (“We send your license key and install link by email”) comes from the blueprint. Confirm it matches what happens after a demo.
- **Glossary:** general definitions written for this site, with each “in R-Secure” line taken only from published facts. Have engineering read the R-Secure lines once.
- **Thanks page:** no `?type=` variants yet; the forms show their own confirmation in place and use `thanks.html` only without JavaScript.

**Your actions:**
- Confirm FormSubmit’s activation email in the sales@ inbox.
- Confirm that someone owns the “send me release notes” requests.
- Get a lawyer to review the privacy policy.
- Move hosting to Cloudflare (`_headers` and `_redirects` are ready).
- Submit the sitemap and verify Bing.
- Create the Plausible site and uncomment the tag.

---

## Cinema layer (23 December 2026)

Photography, light and hover response live in `assets/css/cinema.css`, loaded last in every page's `<head>`.

- **Scenes (`.cine`):** heroes, closing bands and the home numbers strip. They keep the dark tokens in both themes, so photos keep their depth and text contrast does not depend on the theme.
- **Change a photo:** edit the `<img>` in that block's `.cine-bg`. `--pos` sets the crop and `--pos-m` an optional phone crop. Files are `assets/photo/<name>-1920.webp` and `-960.webp`.
- **Credits:** `credits.html` lists every photo. Five are CC BY and must stay credited while they are in use.
- **Motion:** a 2.4 s camera settle on load, scroll parallax, photo reveals, card tilt and a light pass on primary buttons. These are longer than the 500 ms cap used elsewhere. All are off under `prefers-reduced-motion`.

## Motion on Pricing, Docs and Compare

`assets/css/motion.css` and `assets/js/motion.js` give these three pages an animated hero panel (`.mv`) and entrances that wait until each block is scrolled to. Load the stylesheet after `cinema.css` and the script right after `site.js`. The marks in the Compare hero panel are copied from the table below it: change both together. Reduced motion shows the finished state.
