#!/usr/bin/env python3
# mkcount22.py: build p22count (instrumented COPY of enc.c) that logs one N2
# row per L9 n2-evaluation: hhave r0have sbm n2have n2win + lens/dists.
# Run with LZMESH_P22_N2T=-1 (gate off) so ALL n2evals log. Counts-only,
# deterministic; threshold design input (Air byte-gate validates T).
import subprocess, sys, os

ROOT = os.path.dirname(os.path.abspath(__file__)) + "/../.."
SRC = ROOT + "/port/src/lzmesh_enc.c"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/p22fix/count-enc.c"

ANCHOR = """                if (lzmesh_u37_rep_best(src, size, pos + 2u, recent, 1u,
                                        &n2len, &n2dist, level,
                                        lzmesh_u8_relax_on() ? 1 : 0)
                    && lzmesh_j3_p2_win(clen, cdist, n2len)) {"""
REPL = """                int p22n2h = lzmesh_u37_rep_best(src, size, pos + 2u, recent, 1u,
                                        &n2len, &n2dist, level,
                                        lzmesh_u8_relax_on() ? 1 : 0);
                int p22n2w = p22n2h && lzmesh_j3_p2_win(clen, cdist, n2len);
                {
                    int64_t p22m = hhave ? ((int64_t)4 * ((int64_t)hlen - (int64_t)clen) - ((int64_t)lzmesh_u3_sb_of(hdist) - (int64_t)lzmesh_u3_sb_of(cdist)) - 4) : -999999;
                    fprintf(stderr, "N2 h=%d r=%d m=%lld have=%d win=%d cl=%u cd=%u hl=%u hd=%u\\n", hhave, r0have, (long long)p22m, p22n2h, p22n2w, clen, cdist, hlen, hdist);
                }
                if (p22n2w) {"""

txt = open(SRC).read()
assert txt.count(ANCHOR) == 1, "anchor count=%d" % txt.count(ANCHOR)
open(OUT, "w").write(txt.replace(ANCHOR, REPL))
print("COUNT-SRC-OK", OUT)
