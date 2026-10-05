import re, sys
path = sys.argv[1]
txt = open(path).read().splitlines()
i = next(i for i,l in enumerate(txt) if re.match(r'^_lzmesh_u37_parse:(\s|;|$)', l))
end = next(j for j in range(i+1, len(txt)) if txt[j].startswith('\t.cfi_endproc'))
body = txt[i+1:end]
nlab = sum(1 for l in body if re.match(r'^LBB', l))
m = re.search(r'sub\tsp, sp, #(\d+)', '\n'.join(body[:40]))
print('%s: blocks=%d frame=%s totallines=%d' % (path, nlab, m.group(1) if m else '?', len(txt)))
