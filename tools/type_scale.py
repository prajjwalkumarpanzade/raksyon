"""Collapse every font size on the site onto the five-step type scale defined in site.css:
   --fs-1 13px · --fs-2 15px · --fs-3 17px · --fs-4 clamp(26px,2.6vw,34px) · --fs-5 clamp(40px,4.4vw,60px)
Each existing size is measured at a 1440 px viewport and mapped to the nearest step by these bands:
   < 13.6 → 1 · < 16.5 → 2 · < 24 → 3 · < 45 → 4 · otherwise 5.
Covers <style> blocks, style="" attributes, .css files and canvas font strings in scripts.
usage (from the site root): python3 tools/type_scale.py FILES..."""
import re, sys

STEPS = {1: 13, 2: 15, 3: 17, 4: 34, 5: 60}   # px at 1440 wide (used for canvas, which can't read CSS variables)
VW = 14.4
SIZE = r'(?:\d*\.?\d+(?:px|rem)|clamp\([^()]*\)|calc\([^()]*\))'

def px(v, parent=16.0):
    v = v.strip()
    if v.startswith('var(--fs-'): return None
    m = re.fullmatch(r'(\d*\.?\d+)px', v)
    if m: return float(m.group(1))
    m = re.fullmatch(r'(\d*\.?\d+)rem', v)
    if m: return float(m.group(1)) * 16
    m = re.fullmatch(r'(\d*\.?\d+)em', v)
    if m: return float(m.group(1)) * parent
    m = re.fullmatch(r'clamp\(\s*([\d.]+)px\s*,\s*([\d.]+)vw\s*,\s*([\d.]+)px\s*\)', v)
    if m:
        lo, vw, hi = map(float, m.groups())
        return min(hi, max(lo, vw * VW))
    return None

def step(p):
    return 1 if p < 13.6 else 2 if p < 16.5 else 3 if p < 24 else 4 if p < 45 else 5

unmapped = []
def tok(v, ctx=''):
    p = px(v)
    if p is None:
        if not v.strip().startswith('var(--fs-'): unmapped.append((ctx, v))
        return v
    return 'var(--fs-%d)' % step(p)

def css_fix(css, where):
    # font-size: X
    css = re.sub(r'(font-size:\s*)([^;{}"]+?)(\s*(?:!important)?\s*[;}"])', lambda m: m.group(1) + tok(m.group(2), where) + m.group(3), css)
    # font shorthand: the first length/clamp before the family is the size
    def short(m):
        return m.group(1) + tok(m.group(2), where) + (m.group(3) or '') + m.group(4)
    css = re.sub(r'(\bfont:\s*(?:(?:italic|normal|oblique|bold|\d{3})\s+)*)(' + SIZE + r')(/[^\s;{}]+)?(\s+[^;{}]+)', short, css)
    return css

def canvas_fix(js):
    def f(m):
        p = float(m.group(2)); return m.group(1) + str(STEPS[step(p)]) + 'px'
    return re.sub(r"""(\.font\s*=\s*['"][^'"]*?)(\d*\.?\d+)px""", f, js)

def run(path):
    t = open(path, encoding='utf-8').read()
    if path.endswith('.css'):
        if path.endswith('site.css'):   # keep the scale definitions themselves literal
            i = t.find('/* type scale */'); j = t.find('\n', t.find('--fs-5', i))
            t = css_fix(t[:i], path) + t[i:j] + css_fix(t[j:], path)
        else:
            t = css_fix(t, path)
    else:
        t = re.sub(r'<style>(.*?)</style>', lambda m: '<style>' + css_fix(m.group(1), path) + '</style>', t, flags=re.S)
        t = re.sub(r'(\sstyle=")([^"]*)(")', lambda m: m.group(1) + css_fix(m.group(2) + ';', path)[:-1] + m.group(3), t)
        t = re.sub(r'<script>(.*?)</script>', lambda m: '<script>' + canvas_fix(m.group(1)) + '</script>', t, flags=re.S)
    open(path, 'w', encoding='utf-8').write(t)

if __name__ == '__main__':
    for p in sys.argv[1:]: run(p)
    for u in unmapped: print('UNMAPPED', u)
    print('done', len(sys.argv) - 1, 'files')
