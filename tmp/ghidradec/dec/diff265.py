import re, sys
# usage: diff265.py <dec-dir> ; normalizes 27.0 decode vs 26.5 pal listings, unified diff
D = sys.argv[1]
def load(path, func, base):
    rows = []
    f = False
    for line in open(path, errors='replace'):
        if line.startswith('FUNC '):
            f = (line.split()[1] == func)
            continue
        if f and line.startswith('I '):
            p = line.split(None, 3)
            a = int(p[1], 16)
            body = p[3] if len(p) > 3 else ''
            # normalize absolute code addrs to func-relative offsets
            def sub(m):
                t = int(m.group(0), 16)
                return f"<+{t-base}>" if 0 <= t - base < 0x10000 else m.group(0)
            body = re.sub(r'\b[0-9a-f]{7,}\b', sub, body)
            rows.append(f"+{a-base:5d} {p[2]} {body.strip()}")
        elif f and line.startswith('FUNC '):
            break
    return rows
a = load(f"{D}/12-list27.txt", '_msh_decode_buffer', 0x25d29ffac)
b = load(f"{D}/12-list265.txt", '_pal_decode_buffer', 0x1ac50)
import difflib
n = 0
for ln in difflib.unified_diff(b, a, 'pal265', 'msh27', lineterm='', n=2):
    print(ln)
    n += 1
    if n > 120:
        print('... TRUNCATED')
        break
print(f"counts pal={len(b)} msh={len(a)}")
