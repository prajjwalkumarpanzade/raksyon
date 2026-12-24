"""Rule: slashed zeros in codes. Every CSS rule that sets the monospace (code) font also turns on
slashed zeros, merged with any font-variant-numeric value already there (e.g. tabular-nums).
usage (from the site root): python3 tools/mono_zero.py FILES..."""
import re, sys

MONO = re.compile(r'var\(--(?:f-)?mono\)|JetBrains Mono')

def fix_block(m):
    sel, body = m.group(1), m.group(2)
    if not MONO.search(body) or 'slashed-zero' in body or ':root' in sel or 'data-theme' in sel: return m.group(0)
    if re.search(r'--[\w-]+\s*:', body) and not re.search(r'(?<![\w-])font(?:-family)?\s*:', body): return m.group(0)   # token definitions only
    if re.search(r'font-variant-numeric:', body):
        body = re.sub(r'font-variant-numeric:\s*([^;}]+)', lambda x: 'font-variant-numeric:' + (x.group(1).strip() + ' slashed-zero' if x.group(1).strip() != 'normal' else 'slashed-zero'), body)
    else:
        body = body.rstrip().rstrip(';') + ';font-variant-numeric:slashed-zero'
    return sel + '{' + body + '}'

def css_fix(css): return re.sub(r'([^{}]+)\{([^{}]*)\}', fix_block, css)

def run(path):
    t = open(path, encoding='utf-8').read()
    if path.endswith('.css'): t = css_fix(t)
    else:
        t = re.sub(r'<style>(.*?)</style>', lambda m: '<style>' + css_fix(m.group(1)) + '</style>', t, flags=re.S)
        t = re.sub(r'(\sstyle=")([^"]*)(")', lambda m: m.group(1) + (m.group(2).rstrip(';') + ';font-variant-numeric:slashed-zero' if MONO.search(m.group(2)) and 'slashed-zero' not in m.group(2) else m.group(2)) + m.group(3), t)
    open(path, 'w', encoding='utf-8').write(t)

if __name__ == '__main__':
    for p in sys.argv[1:]: run(p)
    print('done', len(sys.argv) - 1)
