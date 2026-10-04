#!/usr/bin/env python3
"""mk_dup.py — duplicate-call PMU variants (R20 Q1).

Generates enc_dup_split.c / enc_dup_hemit.c / enc_dup_probe.c from
enc_tip.c. Each variant calls the target leaf TWICE with identical args
(2nd return discarded); recon EXACT gates idempotence (same bytes =>
same downstream => PMU delta is pure leaf marginal modulo 2nd-call
warmth, a lower bound). Measure-only; never ships.
Known: dup_split leaks 1 h3b malloc/call (noted, ~100KB/500reps).
Usage: mk_dup.py <enc_tip.c> <outdir>
"""
import sys

SRC, OUT = sys.argv[1], sys.argv[2]
s = open(SRC).read()

SPLIT = [
    ("        h3n = lzmesh_h3_split(toks, h3nr, h3tr, size, level, &h3b, f1,\n                             &yftwin0);",
     "        { h3n = lzmesh_h3_split(toks, h3nr, h3tr, size, level, &h3b, f1, &yftwin0); lzmesh_h3_split(toks, h3nr, h3tr, size, level, &h3b, f1, &yftwin0); }"),
    ("                            p0n2 = lzmesh_h3_split(toks, h3nr, h3tr,\n                                                 size, level, &p0b2,\n                                                 2, NULL);",
     "                            { p0n2 = lzmesh_h3_split(toks, h3nr, h3tr, size, level, &p0b2, 2, NULL); lzmesh_h3_split(toks, h3nr, h3tr, size, level, &p0b2, 2, NULL); }"),
    ("                    h3n2 = lzmesh_h3_split(toks, h3nr, h3tr, size,\n                                           level, &h3b2,\n                                           (level == 9\n                                            && lzmesh_yf_l9cut_on()) ? 2 : 1, NULL);",
     "                    { h3n2 = lzmesh_h3_split(toks, h3nr, h3tr, size, level, &h3b2, ((level == 9 && lzmesh_yf_l9cut_on()) ? 2 : 1), NULL); lzmesh_h3_split(toks, h3nr, h3tr, size, level, &h3b2, ((level == 9 && lzmesh_yf_l9cut_on()) ? 2 : 1), NULL); }"),
    ("                h3n = lzmesh_h3_split(toks, h3nr, h3tr, size, level,\n                                      &h3b, 1, NULL);",
     "                { h3n = lzmesh_h3_split(toks, h3nr, h3tr, size, level, &h3b, 1, NULL); lzmesh_h3_split(toks, h3nr, h3tr, size, level, &h3b, 1, NULL); }"),
]

HEMIT = [
    ("    { size_t hw = p16_huf_emit(dst, dst_capacity, lit, li, tok, ti,\n                               len, eni, dsym, di, toks, start, end,\n                               litc, tokc, lenc, distc, ds, &ctx);",
     "    { size_t hw = p16_huf_emit(dst, dst_capacity, lit, li, tok, ti, len, eni, dsym, di, toks, start, end, litc, tokc, lenc, distc, ds, &ctx); p16_huf_emit(dst, dst_capacity, lit, li, tok, ti, len, eni, dsym, di, toks, start, end, litc, tokc, lenc, distc, ds, &ctx);"),
    ("                    size_t hw = p16_huf_emit(dst + s, need - s,\n                                             lit, (size_t)litc,\n                                             tok, (size_t)tokc,\n                                             len, (size_t)lenc,\n                                             dsym, (size_t)distc,\n                                             toks, blks[i].start,\n                                             blks[i].end, litc,\n                                             tokc, lenc, distc,\n                                             ds, &p16c);",
     "                    size_t hw = p16_huf_emit(dst + s, need - s, lit, (size_t)litc, tok, (size_t)tokc, len, (size_t)lenc, dsym, (size_t)distc, toks, blks[i].start, blks[i].end, litc, tokc, lenc, distc, ds, &p16c);\n                    p16_huf_emit(dst + s, need - s, lit, (size_t)litc, tok, (size_t)tokc, len, (size_t)lenc, dsym, (size_t)distc, toks, blks[i].start, blks[i].end, litc, tokc, lenc, distc, ds, &p16c);"),
]

PROBE = [
    ("        int is_comp = lzmesh_h3_probe(src, toks, blks[i].start,\n                                      blks[i].end, blks[i].term_run,\n                                      blks[i].off, blks[i].bs, is_first,\n                                      lit, tok, len, dsym, bufcap, &fo,\n                                      &bo, &modes, &tokc, &lenc, &litc,\n                                      &distc, laneb, idx, &idxsz, &sok,\n                                      bitc1);",
     "        { int is_comp = lzmesh_h3_probe(src, toks, blks[i].start, blks[i].end, blks[i].term_run, blks[i].off, blks[i].bs, is_first, lit, tok, len, dsym, bufcap, &fo, &bo, &modes, &tokc, &lenc, &litc, &distc, laneb, idx, &idxsz, &sok, bitc1); lzmesh_h3_probe(src, toks, blks[i].start, blks[i].end, blks[i].term_run, blks[i].off, blks[i].bs, is_first, lit, tok, len, dsym, bufcap, &fo, &bo, &modes, &tokc, &lenc, &litc, &distc, laneb, idx, &idxsz, &sok, bitc1); }"),
    ("                is_comp = lzmesh_h3_probe(src, toks, blks[i].start,\n                                          blks[i].end, blks[i].term_run,\n                                          blks[i].off, blks[i].bs,\n                                          is_first, lit, tok, len, dsym,\n                                          bufcap, &fo, &bo, &modes,\n                                          &tokc, &lenc, &litc, &distc,\n                                          laneb, idx, &idxsz, &sok,\n                                          NULL);",
     "                { is_comp = lzmesh_h3_probe(src, toks, blks[i].start, blks[i].end, blks[i].term_run, blks[i].off, blks[i].bs, is_first, lit, tok, len, dsym, bufcap, &fo, &bo, &modes, &tokc, &lenc, &litc, &distc, laneb, idx, &idxsz, &sok, NULL); lzmesh_h3_probe(src, toks, blks[i].start, blks[i].end, blks[i].term_run, blks[i].off, blks[i].bs, is_first, lit, tok, len, dsym, bufcap, &fo, &bo, &modes, &tokc, &lenc, &litc, &distc, laneb, idx, &idxsz, &sok, NULL); }"),
]

# NOTE: P1 patch declares is_comp inside braces; later code uses is_comp.
# Fix: declare outside. P1 replacement must keep is_comp visible.
PROBE_FIXED = [
    ("        int is_comp = lzmesh_h3_probe(src, toks, blks[i].start,",
     "        int is_comp = lzmesh_h3_probe(src, toks, blks[i].start,"),
]
# Simpler: for P1, append 2nd call AFTER the full statement instead.
P1_STMT = ("        int is_comp = lzmesh_h3_probe(src, toks, blks[i].start,\n                                      blks[i].end, blks[i].term_run,\n                                      blks[i].off, blks[i].bs, is_first,\n                                      lit, tok, len, dsym, bufcap, &fo,\n                                      &bo, &modes, &tokc, &lenc, &litc,\n                                      &distc, laneb, idx, &idxsz, &sok,\n                                      bitc1);",
           "        int is_comp = lzmesh_h3_probe(src, toks, blks[i].start, blks[i].end, blks[i].term_run, blks[i].off, blks[i].bs, is_first, lit, tok, len, dsym, bufcap, &fo, &bo, &modes, &tokc, &lenc, &litc, &distc, laneb, idx, &idxsz, &sok, bitc1);\n        lzmesh_h3_probe(src, toks, blks[i].start, blks[i].end, blks[i].term_run, blks[i].off, blks[i].bs, is_first, lit, tok, len, dsym, bufcap, &fo, &bo, &modes, &tokc, &lenc, &litc, &distc, laneb, idx, &idxsz, &sok, bitc1);")

VARIANTS = {
    "enc_dup_split.c": SPLIT,
    "enc_dup_hemit.c": HEMIT,
    "enc_dup_probe.c": [P1_STMT, PROBE[1]],
}

for name, patches in VARIANTS.items():
    t = s
    for k, (anc, add) in enumerate(patches):
        n = t.count(anc)
        assert n == 1, "%s patch %d count=%d" % (name, k, n)
        t = t.replace(anc, add, 1)
    open(OUT + "/" + name, "w").write(t)
    print("dup %s OK (%d sites)" % (name, len(patches)))
