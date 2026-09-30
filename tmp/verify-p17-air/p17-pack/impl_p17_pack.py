#!/usr/bin/env python3
"""P17-pack implement S-ESC (step 1; then impl2 SPLITSKIP, impl3 SBSTASH).
Usage: impl_p17_pack.py <lzmesh_enc.c>. Asserts anchors. Base 38c21888."""
import sys
EDITS = [
    ("        if ((f1mid && (level == 5 || level == 9)\n"
     "                && toks[i].mlen <= 3u)\n"
     "            || (l1mid && level == 1)) {",
     "        int litcut = 0;\n"
     "        if ((f1mid && (level == 5 || level == 9)\n"
     "                && toks[i].mlen <= 3u)\n"
     "            || (l1mid && level == 1)) {", 1),
    ("                toks[i].litrun -= (uint32_t)(cutpos - pos);",
     "                toks[i].litrun -= (uint32_t)(cutpos - pos);\n"
     "                litcut = 1;", 1),
    ("        esci = lzmesh_h3_tok_esc(toks[i].litrun, toks[i].mlen, nwi);\n"
     "        costi = 1u + esci + toks[i].litrun + (nwi ? 5u : 0u);",
     "        /* P17-PACK S-ESC: esc[i]/cost[i] reuse for uncut toks\n"
     "         * (tok_esc pure, args identical iff litrun unmutated;\n"
     "         * sole mutation is the arms cut above; bed cuts=0). */\n"
     "        if (!litcut) {\n"
     "            esci = esc[i];\n"
     "            costi = cost[i];\n"
     "        } else {\n"
     "            esci = lzmesh_h3_tok_esc(toks[i].litrun, toks[i].mlen, nwi);\n"
     "            costi = 1u + esci + toks[i].litrun + (nwi ? 5u : 0u);\n"
     "        }", 1),
]
def main():
    path = sys.argv[1]
    src = open(path).read()
    for anchor, repl, want in EDITS:
        n = src.count(anchor)
        if n != want:
            print(f"ANCHOR-FAIL want={want} got={n}: {anchor[:70]!r}")
            sys.exit(1)
        src = src.replace(anchor, repl)
    open(path, "w").write(src)
    print(f"IMPL-PATCHED {path} edits={len(EDITS)}")
main()
