#!/usr/bin/env python3
"""mk_buildcensus.py: per-encode call counts for build-pipeline stages.

Usage: mk_buildcensus.py <portdir> <outdir>
Counts entries of u37_parse/u37_build/h3_multi/h3_probe/h3_split/g1_build/s3_ord*.
Dumps BUILD line via destructor to stderr.
"""
import sys

portdir, outdir = sys.argv[1], sys.argv[2]
src = open(f"{portdir}/src/lzmesh_enc.c").read()

prelude = r'''
/* BUILD census prelude (bed-only, never merged). */
#include <stdio.h>
static unsigned long bc_parse, bc_build, bc_multi, bc_probe, bc_split, bc_g1, bc_s3;
__attribute__((destructor)) static void bc_dump(void){
    fprintf(stderr,"BUILD parse=%lu build=%lu multi=%lu probe=%lu split=%lu g1=%lu s3=%lu\n",
        bc_parse,bc_build,bc_multi,bc_probe,bc_split,bc_g1,bc_s3);
}
'''

hooks = [
    ("static size_t lzmesh_u37_parse(const uint8_t *src, size_t size,", "bc_parse++;"),
    ("static size_t lzmesh_u37_build(const uint8_t *src, size_t size,", "bc_build++;", 2),
    ("static size_t lzmesh_h3_multi(const uint8_t *src, size_t size,", "bc_multi++;", 1),
    ("static int lzmesh_h3_probe(const uint8_t *src,", "bc_probe++;", 1),
]
for sig, stmt, want in [(h[0], h[1], h[2] if len(h) > 2 else 1) for h in hooks]:
    assert src.count(sig) == want, sig
    i = src.rindex(sig) if want > 1 else src.index(sig)
    j = src.index("{", i)
    src = src[:j+1] + "\n    " + stmt + src[j+1:]

# h3_split / g1_build / s3 ord: locate definitions by prefix scan
import re
for name, stmt in [("lzmesh_h3_split", "bc_split++;"),
                   ("lzmesh_g1_build", "bc_g1++;")]:
    pats = [m for m in re.finditer(r"^.*\b" + name + r"\(.*$", src, re.M)]
    defs = [m for m in pats if "lzmesh_h3_split(" in m.group(0) or "lzmesh_g1_build(" in m.group(0)]
    # definition = the match followed by '{' before ';'
    done = False
    for m in re.finditer(r"\b" + name + r"\(", src):
        k = src.index("(", m.start())
        # find line end region: check if this opens a body
        seg = src[m.start():m.start()+400]
        nl = seg.find("\n")
        # definition lines have no '=' or 'return' before '(' on the same line start
        linestart = src.rfind("\n", 0, m.start()) + 1
        line = src[linestart:m.start()]
        if "=" in line or "return" in line or "if" in line or "sizeof" in line:
            continue
        # candidate: find matching close paren then '{'
        depth = 0
        p = m.start()
        while True:
            if src[p] == "(":
                depth += 1
            elif src[p] == ")":
                depth -= 1
                if depth == 0:
                    break
            p += 1
        q = p + 1
        while src[q] in " \t\n":
            q += 1
        if src[q] == "{":
            src = src[:q+1] + "\n    " + stmt + src[q+1:]
            done = True
            break
    assert done, name

# s3 ord: find s3_ord-ish definition (name contains s3 and ord)
found = False
for m in re.finditer(r"\blzmesh_s3_huff_ord\(", src):
    linestart = src.rfind("\n", 0, m.start()) + 1
    line = src[linestart:m.start()]
    if "=" in line or "return" in line or "if" in line or "sizeof" in line:
        continue
    depth = 0
    p = m.start()
    while True:
        if src[p] == "(":
            depth += 1
        elif src[p] == ")":
            depth -= 1
            if depth == 0:
                break
        p += 1
    q = p + 1
    while src[q] in " \t\n":
        q += 1
    if src[q] == "{":
        src = src[:q+1] + "\n    bc_s3++;" + src[q+1:]
        found = True
        break
print("s3 hooked" if found else "s3 NOT FOUND (ok if s3_ord is macro/inline-leg)")

lines = src.split("\n")
ins = 0
for i, ln in enumerate(lines):
    if ln.startswith("#include"):
        ins = i + 1
lines.insert(ins, prelude)
open(f"{outdir}/lzmesh_enc_build.c", "w").write("\n".join(lines))
print("instrumented build pipeline entries")
