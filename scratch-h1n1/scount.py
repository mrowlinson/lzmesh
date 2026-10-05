import re, sys
fn, path = sys.argv[1], sys.argv[2]
txt = open(path).read().splitlines()
labs = [i for i,l in enumerate(txt) if re.match(r'^_?'+fn+r':(\s|;|$)', l)]
assert len(labs)==1, (fn, len(labs))
i = labs[0]
end = next(j for j in range(i+1, len(txt)) if txt[j].startswith('\t.cfi_endproc'))
body = txt[i+1:end]
ins = [l for l in body if l.startswith('\t') and not l.startswith('\t.cfi') and not l.startswith('\t.p2align')]
def c(pat): return sum(1 for l in ins if re.match(pat, l))
print('%s %s: lines=%d ld=%d st=%d cbr=%d bl=%d mov=%d' % (path, fn, len(ins),
  c(r'\tld[abrpu]'), c(r'\tst[lrpu]'), c(r'\tb\.|\t[ct]b[nz]'), c(r'\tbl(\s|$)'), c(r'\tmov')))
