"""Make page styles theme-aware: turn literal slate-theme colours into design-token variables,
so the same CSS renders in dark (default) and light ([data-theme="light"]).
Touches <style> blocks, style="" attributes, SVG colour attributes and the given .css files.
The :root token block of site.css is skipped (it defines the literals).
usage (from the site root): python3 tools/theme_vars.py *.html assets/css/action-demo.css site.css"""
import re, sys

HEX = {
    '0B0F14': 'var(--ground)', '0E131A': 'var(--band-bg)', '111821': 'var(--surface)', '18212D': 'var(--raised)',
    '1C2533': 'var(--line)', '243042': 'var(--border)', '33415A': 'var(--border-strong)',
    'E7ECF3': 'var(--text)', 'A3B0C2': 'var(--muted)', '8593A8': 'var(--subtle)', 'C4CEDB': 'var(--nav)',
    'E5484D': 'var(--brand)', '3DD68C': 'var(--ok)', 'F5B848': 'var(--warn)', 'FF6B6B': 'var(--deny)', '6CB4FF': 'var(--focus)',
    '5E6B80': 'var(--ink-4)',
}
RGB = {
    '231,236,243': '--fg-rgb', '133,147,168': '--slate-rgb', '11,15,20': '--bg-rgb', '17,24,33': '--surface-rgb',
    '163,176,194': '--muted-rgb', '61,214,140': '--ok-rgb', '245,184,72': '--warn-rgb', '255,107,107': '--deny-rgb',
    '108,180,255': '--focus-rgb', '229,72,77': '--brand-rgb',
}

def css_fix(css):
    def rgba(m):
        nums = re.sub(r'\s', '', m.group(1)); a = m.group(2)
        if nums in RGB: return 'rgba(var(%s),%s)' % (RGB[nums], a)
        if nums == '0,0,0': return 'rgba(var(--shadow-rgb),calc(%s * var(--shadow-k)))' % a
        return m.group(0)
    css = re.sub(r'rgba\(\s*(\d+\s*,\s*\d+\s*,\s*\d+)\s*,\s*([\d.]+)\s*\)', rgba, css)
    def hexc(m):
        h = m.group(1).upper()
        return HEX.get(h, m.group(0))
    css = re.sub(r'#([0-9A-Fa-f]{6})\b', hexc, css)
    return css

SVG_TAGS = r'(?:svg|path|rect|circle|ellipse|line|polyline|polygon|g|text|stop)'
def svg_attrs(html):
    def tag(m):
        t = m.group(0); styles = []
        def attr(a):
            prop, val = a.group(1), a.group(2).upper()
            if val in HEX and val != 'E5484D':   # the brand diamond keeps its red in both themes
                styles.append('%s:%s' % (prop, HEX[val])); return ''
            return a.group(0)
        t2 = re.sub(r'\s(fill|stroke|stop-color)="#([0-9A-Fa-f]{6})"', attr, t)
        if not styles: return t
        if ' style="' in t2: return t2.replace(' style="', ' style="' + ';'.join(styles) + ';', 1)
        return re.sub(r'(/?>)$', ' style="%s"\\1' % ';'.join(styles), t2)
    return re.sub(r'<' + SVG_TAGS + r'\b[^<>]*>', tag, html)

def run(path):
    t = open(path, encoding='utf-8').read()
    if path.endswith('.css'):
        if path.endswith('site.css'):
            i = t.find(':root{'); j = t.find('}', i) + 1
            t = t[:j] + css_fix(t[j:])
        else:
            t = css_fix(t)
    else:
        t = re.sub(r'<style>(.*?)</style>', lambda m: '<style>' + css_fix(m.group(1)) + '</style>', t, flags=re.S)
        t = re.sub(r'(\sstyle=")([^"]*)(")', lambda m: m.group(1) + css_fix(m.group(2)) + m.group(3), t)
        t = svg_attrs(t)
    open(path, 'w', encoding='utf-8').write(t)
    print('themed', path)

if __name__ == '__main__':
    for p in sys.argv[1:]: run(p)
