"""Rule: no hard line where a fade ends. Rewrites every two-stop fade (colour → transparent, or
transparent → colour → transparent) into an eased fade with a smooth "scrim" curve, in CSS,
style="" attributes, SVG <linearGradient> stops and canvas gradients.
Hard-stop patterns (two-tone lines, hatching, 1px grid lines) are left alone on purpose.
usage: python3 tools/ease_gradients.py [--list] FILES..."""
import re, sys

# Eased alpha curve (ease-in-out "scrim"): position 0..1 → remaining opacity 1..0
CURVE = [(0, 1), (.19, .738), (.34, .541), (.47, .382), (.565, .278), (.65, .194), (.73, .126),
         (.802, .075), (.861, .042), (.91, .021), (.952, .008), (.982, .002), (1, 0)]

def find_gradients(s):
    out = []
    for m in re.finditer(r'(?:repeating-)?(?:linear|radial|conic)-gradient\(', s):
        i = m.end(); depth = 1
        while depth and i < len(s):
            depth += {'(': 1, ')': -1}.get(s[i], 0); i += 1
        out.append((m.start(), i, s[m.start():i]))
    return out

def split_args(body):
    parts, depth, cur = [], 0, ''
    for ch in body:
        if ch == '(': depth += 1
        if ch == ')': depth -= 1
        if ch == ',' and depth == 0: parts.append(cur.strip()); cur = ''
        else: cur += ch
    parts.append(cur.strip()); return parts

def colour_with_alpha(c, a):
    """Express colour c at opacity a (0..1)."""
    c = c.strip()
    a = round(a, 3)
    m = re.fullmatch(r'rgba\((var\(--[\w-]+\)|[\d\s,]+?),\s*([\d.]+)\)', c)
    if m:
        base = float(m.group(2)); return 'rgba(%s,%s)' % (m.group(1), round(base * a, 3))
    m = re.fullmatch(r'var\(--([\w-]+)\)', c)
    if m: return 'rgba(var(--%s-rgb),%s)' % (RGBVAR.get(m.group(1), m.group(1)), a) if m.group(1) in RGBVAR else 'color-mix(in srgb,%s %s%%,transparent)' % (c, round(a * 100, 1))
    if c in ('#000', '#000000', 'black'): return 'rgba(0,0,0,%s)' % a
    return 'color-mix(in srgb,%s %s%%,transparent)' % (c, round(a * 100, 1))

# token → its rgb-channel variable (all defined in site.css for both themes)
RGBVAR = {'surface': 'surface', 'ground': 'bg', 'bg': 'bg', 'text': 'fg', 'ink': 'fg', 'ok': 'ok', 'live': 'ok',
          'warn': 'warn', 'hold': 'warn', 'deny': 'deny', 'focus': 'focus', 'signal': 'focus', 'brand': 'brand', 'steel': 'slate', 'subtle': 'slate'}

def stop(part):
    m = re.fullmatch(r'(.+?)(?:\s+(-?[\d.]+%|0))?(?:\s+([\d.]+%))?', part)
    return m.group(1), (float(m.group(2).rstrip('%')) if m.group(2) and m.group(2) != '0' else (0.0 if m.group(2) == '0' else None))

def is_clear(c): return c.strip() in ('transparent',) or bool(re.fullmatch(r'rgba\(.*,\s*0\)', c.strip()))

def eased(colour, p0, p1, reverse=False):
    pts = []
    for t, a in CURVE:
        pos = p0 + (p1 - p0) * t
        pts.append('%s %s%%' % (colour_with_alpha(colour, a if not reverse else CURVE[-1 - CURVE.index((t, a))][1]), round(pos, 2)))
    return pts

def ease(g):
    head = g[:g.index('(') + 1]; body = g[len(head):-1]
    args = split_args(body)
    first_is_dir = not re.match(r'^(transparent|#|rgba?\(|var\(|color-mix|hsla?\()', args[0])
    pre = [args[0]] if first_is_dir else []
    raw = args[1:] if first_is_dir else args
    if any(re.search(r'\d(?:px|em)\b', a) for a in raw): return None          # 1px grid lines: hard-stop pattern
    if any(len(re.findall(r'\d+(?:\.\d+)?%', a)) > 1 for a in raw): return None
    stops = [stop(a) for a in raw]
    pos = [p for _, p in stops if p is not None]
    if len(pos) != len(set(pos)): return None                                    # two stops at one position: hard stop
    # a hand-made multi-stop fade of one colour (solid → … → clear): replace with the eased curve
    if len(stops) > 3 and is_clear(stops[-1][0]) and not is_clear(stops[0][0]):
        return head + ', '.join(pre + eased(stops[0][0], stops[0][1] or 0.0, stops[-1][1] if stops[-1][1] is not None else 100.0)) + ')'
    if len(stops) == 2:
        (c0, p0), (c1, p1) = stops
        p0 = 0.0 if p0 is None else p0; p1 = 100.0 if p1 is None else p1
        if is_clear(c1) and not is_clear(c0):      # colour → clear
            return head + ', '.join(pre + eased(c0, p0, p1)) + ')'
        if is_clear(c0) and not is_clear(c1):      # clear → colour
            pts = eased(c1, p1, p0)                # build from the solid end back to the clear end
            return head + ', '.join(pre + list(reversed(pts))) + ')'
    if len(stops) == 3 and is_clear(stops[0][0]) and is_clear(stops[2][0]) and not is_clear(stops[1][0]):
        c = stops[1][0]; mid = stops[1][1] if stops[1][1] is not None else 50.0
        left = list(reversed(eased(c, mid, 0.0))); right = eased(c, mid, 100.0)[1:]
        return head + ', '.join(pre + left + right) + ')'
    return None

def is_fade(g):
    return any(is_clear(stop(a)[0]) for a in split_args(g[g.index('(') + 1:-1]))

def process(s, listing, where):
    out, last = [], 0
    for a, b, g in find_gradients(s):
        new = ease(g) if is_fade(g) else None
        if listing: print('  %s | %s%s' % (where, g[:150], '  → eased' if new else ('  (hard-stop pattern, kept)' if is_fade(g) else '')))
        out.append(s[last:a]); out.append(new or g); last = b
    out.append(s[last:]); return ''.join(out)

def svg_stops(t, listing, where):
    # <linearGradient> with two stops, one at opacity 0 → add eased intermediate stops
    def lg(m):
        block = m.group(0)
        st = re.findall(r'<stop[^>]*/>', block)
        if len(st) != 2: return block
        def attr(s, k, d=None):
            x = re.search(k + r'="([^"]*)"', s); return x.group(1) if x else d
        o0, o1 = float(attr(st[0], 'stop-opacity', '1')), float(attr(st[1], 'stop-opacity', '1'))
        if not ({o0, o1} & {0.0}) or o0 == o1: return block
        solid, clear = (st[1], st[0]) if o0 == 0 else (st[0], st[1])
        style = attr(solid, 'style'); colour = attr(solid, 'stop-color')
        colour_attr = ('style="%s"' % style) if style else ('stop-color="%s"' % colour)
        top = max(o0, o1)
        stops = []
        for t_, a in CURVE:
            off = t_ if o1 == 0 else 1 - t_
            stops.append('<stop offset="%s" %s stop-opacity="%s"/>' % (round(off, 3), colour_attr, round(top * a, 3)))
        if o0 == 0: stops = list(reversed(stops))
        if listing: print('  %s | svg gradient %s → eased' % (where, re.search(r'id="([^"]+)"', block).group(1)))
        return re.sub(r'(<linearGradient[^>]*>).*(</linearGradient>)', lambda mm: mm.group(1) + ''.join(stops) + mm.group(2), block, flags=re.S)
    return re.sub(r'<linearGradient\b.*?</linearGradient>', lg, t, flags=re.S)

def run(path, listing):
    t = open(path, encoding='utf-8').read()
    if path.endswith('.css'):
        t = process(t, listing, path)
    else:
        t = re.sub(r'<style>(.*?)</style>', lambda m: '<style>' + process(m.group(1), listing, path) + '</style>', t, flags=re.S)
        t = re.sub(r'(\sstyle=")([^"]*)(")', lambda m: m.group(1) + process(m.group(2), listing, path) + m.group(3), t)
        t = svg_stops(t, listing, path)
    if not listing: open(path, 'w', encoding='utf-8').write(t)

if __name__ == '__main__':
    args = sys.argv[1:]; listing = '--list' in args
    for p in [a for a in args if a != '--list']: run(p, listing)
