"""Move page-level <style> blocks from the old warm-black HUD theme to the dark slate system.
Only the inline page styles are touched; markup and copy are left exactly as they are."""
import re, sys

SWAPS = [
    (r'rgba\(\s*160\s*,\s*190\s*,\s*215\s*,', 'rgba(133,147,168,'),   # steel lines → slate
    (r'rgba\(\s*243\s*,\s*241\s*,\s*236\s*,', 'rgba(231,236,243,'),   # warm white → slate white
    (r'rgba\(\s*200\s*,\s*214\s*,\s*226\s*,', 'rgba(163,176,194,'),
    (r'rgba\(\s*143\s*,\s*207\s*,\s*159\s*,', 'rgba(61,214,140,'),    # old ok
    (r'rgba\(\s*233\s*,\s*196\s*,\s*111\s*,', 'rgba(245,184,72,'),    # old hold
    (r'rgba\(\s*255\s*,\s*122\s*,\s*99\s*,', 'rgba(255,107,107,'),    # old deny
    (r'rgba\(\s*62\s*,\s*224\s*,\s*161\s*,', 'rgba(61,214,140,'),
    (r'rgba\(\s*86\s*,\s*199\s*,\s*236\s*,', 'rgba(108,180,255,'),
    (r'rgba\(\s*5\s*,\s*5\s*,\s*5\s*,', 'rgba(11,15,20,'),
    (r'rgba\(\s*8\s*,\s*11\s*,\s*14\s*,', 'rgba(17,24,33,'),
    (r'rgba\(\s*14\s*,\s*14\s*,\s*13\s*,', 'rgba(17,24,33,'),
    (r'#0d1013\b', '#111821'), (r'#07090b\b', '#0E131A'), (r'#0b0b0a\b', '#111821'), (r'#050505\b', '#0B0F14'),
    (r'#121417\b', '#18212D'), (r'#0a0a0a\b', '#0B0F14'),
    (r'#9fb4c6\b', '#8593A8'), (r'#3ee0a1\b', '#3DD68C'), (r'#f3f1ec\b', '#E7ECF3'), (r'#e6edf2\b', '#E7ECF3'),
    (r'#ff0000\b', '#E5484D'), (r'#ff7a63\b', '#FF6B6B'), (r'#e9c46f\b', '#F5B848'), (r'#8fcf9f\b', '#3DD68C'),
    (r'#56c7ec\b', '#6CB4FF'),
    # headings: Chakra Petch 500 → Inter 600; light 300 "thin" lines → muted 600
    (r'font:\s*500(\s[^;]*var\(--f-head\))', r'font:600\1'),
    (r'font:\s*300(\s[^;]*var\(--f-head\))', r'font:600\1'),
    (r'font-weight:\s*300', 'font-weight:600'),
    # glows read as HUD decoration; the slate system uses none
    (r'box-shadow:\s*0 0 (8|10|12|14|16)px var\(--(live|signal)\)', 'box-shadow:none'),
    # motion: old 0.8–1.2 s entrances → the 400 ms system duration
    (r'(\b(?:rise|fade|lineUp|drop))\s+(?:\.8|\.9|1|1\.05|1\.1|1\.2)s', r'\1 .4s'),
]
# per-page copies of shared components: the design system owns these now
DROP = [r'^\s*\.tag(\.(ok|hold|deny))?\s*\{[^}]*\}\s*$']

def restyle(css):
    for a, b in SWAPS: css = re.sub(a, b, css, flags=re.I)
    lines = [l for l in css.split('\n') if not any(re.match(p, l) for p in DROP)]
    return '\n'.join(lines)

def run(path):
    t = open(path, encoding='utf-8').read()
    n = 0
    def sub(m):
        nonlocal n; n += 1
        return '<style>' + restyle(m.group(1)) + '</style>'
    t = re.sub(r'<style>(.*?)</style>', sub, t, flags=re.S)
    open(path, 'w', encoding='utf-8').write(t)
    print('restyled', path, n, 'style block(s)')

if __name__ == '__main__':
    for p in sys.argv[1:]: run(p)
