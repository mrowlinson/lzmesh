import re, sys
def chunks(path):
    labs = []  # (name, startline)
    lines = open(path).read().splitlines(keepends=True)
    for i, ln in enumerate(lines):
        m = re.match(r'^(_[A-Za-z0-9_\.$]+):', ln)
        if m: labs.append((m.group(1), i))
    out = {}
    for k, (nm, st) in enumerate(labs):
        en = labs[k+1][1] if k+1 < len(labs) else len(lines)
        out[nm] = ''.join(lines[st:en])
    return out
a = chunks(sys.argv[1]); b = chunks(sys.argv[2])
only_a = [k for k in a if k not in b]; only_b = [k for k in b if k not in a]
common = [k for k in a if k in b]
diff = [k for k in common if a[k] != b[k]]
print("chunks_a=%d chunks_b=%d common=%d differ=%d only_a=%d only_b=%d" % (len(a), len(b), len(common), len(diff), len(only_a), len(only_b)))
print("only_a:", only_a[:10]); print("only_b:", only_b[:10])
# how many differ ONLY by bl-target swaps?
blonly = 0; cascade = []
for k in diff:
    la = a[k].splitlines(); lb = b[k].splitlines()
    import difflib
    nd = 0; blo = True
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, la, lb).get_opcodes():
        if tag == 'equal': continue
        seg = la[i1:i2] + lb[j1:j2]
        if all(re.match(r'^\s*bl\s', x) for x in seg): nd += 1
        else: blo = False; break
    if blo: blonly += 1
    else: cascade.append(k)
print("blonly=%d cascade=%d" % (blonly, len(cascade)))
print("cascade_sample:", cascade[:15])
