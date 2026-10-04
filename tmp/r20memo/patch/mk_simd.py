#!/usr/bin/env python3
"""mk_simd.py v2 — enc_tip.c -> enc_simd.c (R20 SIMD exactness census).

i5_span + i5_flood probes: arm-trip split + per-leg intra-window (d=1..4)
same-slot collisions (SIMD batch-4 order hazard) in the h1 mains +
C1-restore fires. Read-only; recon gates EXACT. ins-distance gate =>
upper bound (rare cross-pass +1..+4 aliasing, bounded by pass count).
Usage: mk_simd.py <enc_tip.c> <enc_simd.c>
"""
import sys

SRC, DST = sys.argv[1], sys.argv[2]
s = open(SRC).read()

GLOBALS = r'''
/* R20-SIMD v2 (memo SIMD exactness census; read-only, bytes-neutral). */
static unsigned long long r20_s_calls, r20_s_trh, r20_s_run, r20_s_hot, r20_s_h1;
static unsigned long long r20_s_trht, r20_s_runm, r20_s_runt;
static unsigned long long r20_s_h1m, r20_s_noh1m, r20_s_e5, r20_s_e3;
static unsigned long long r20_s_col[3][4];
static unsigned long long r20_f_calls, r20_f_trh, r20_f_h1;
static unsigned long long r20_f_trht, r20_f_h1m, r20_f_noh1m, r20_f_e5, r20_f_e3;
static unsigned long long r20_f_c1;
static unsigned long long r20_f_col[3][4];
static uint32_t r20_s_ring[3][4];
static size_t r20_s_rins[3][4];
static unsigned r20_s_rp[3];
static uint32_t r20_f_ring[3][4];
static size_t r20_f_rins[3][4];
static unsigned r20_f_rp[3];
static __attribute__((destructor)) void r20_sreport(void) {
    int l, d;
    fprintf(stderr, "R20SIMD calls=%llu trh=%llu run=%llu hot=%llu h1=%llu\n",
        r20_s_calls, r20_s_trh, r20_s_run, r20_s_hot, r20_s_h1);
    fprintf(stderr, "R20SIMD trht=%llu runm=%llu runt=%llu h1m=%llu noh1m=%llu e5=%llu e3=%llu\n",
        r20_s_trht, r20_s_runm, r20_s_runt, r20_s_h1m, r20_s_noh1m, r20_s_e5, r20_s_e3);
    for (l = 0; l < 3; l++)
        for (d = 0; d < 4; d++)
            fprintf(stderr, "R20SIMD scol%d_d%d=%llu\n", l, d + 1, r20_s_col[l][d]);
    fprintf(stderr, "R20SIMD fcalls=%llu ftrh=%llu fh1=%llu\n", r20_f_calls, r20_f_trh, r20_f_h1);
    fprintf(stderr, "R20SIMD ftrht=%llu fh1m=%llu fnoh1m=%llu fe5=%llu fe3=%llu fc1=%llu\n",
        r20_f_trht, r20_f_h1m, r20_f_noh1m, r20_f_e5, r20_f_e3, r20_f_c1);
    for (l = 0; l < 3; l++)
        for (d = 0; d < 4; d++)
            fprintf(stderr, "R20SIMD fcol%d_d%d=%llu\n", l, d + 1, r20_f_col[l][d]);
}
static void r20_s_obs(int leg, uint32_t slot, size_t ins) {
    int k;
    for (k = 0; k < 4; k++) {
        size_t pi = r20_s_rins[leg][k];
        if (r20_s_ring[leg][k] == slot && ins > pi && ins - pi <= 4u)
            r20_s_col[leg][ins - pi - 1u]++;
    }
    r20_s_ring[leg][r20_s_rp[leg]] = slot;
    r20_s_rins[leg][r20_s_rp[leg]] = ins;
    r20_s_rp[leg] = (r20_s_rp[leg] + 1u) & 3u;
}
static void r20_f_obs(int leg, uint32_t slot, size_t ins) {
    int k;
    for (k = 0; k < 4; k++) {
        size_t pi = r20_f_rins[leg][k];
        if (r20_f_ring[leg][k] == slot && ins > pi && ins - pi <= 4u)
            r20_f_col[leg][ins - pi - 1u]++;
    }
    r20_f_ring[leg][r20_f_rp[leg]] = slot;
    r20_f_rins[leg][r20_f_rp[leg]] = ins;
    r20_f_rp[leg] = (r20_f_rp[leg] + 1u) & 3u;
}
'''

s = s.replace("#define LZMESH_U2_EMPTY 0xFFFFFFFFu\n",
              "#define LZMESH_U2_EMPTY 0xFFFFFFFFu\n" + GLOBALS, 1)

P = []
# S1 entry class
P.append(("    int qbr_run = ((md->run) & 2) ? 1 : 0;\n",
          "    int qbr_run = ((md->run) & 2) ? 1 : 0;\n"
          "    r20_s_calls++; if (md->ho_trh) r20_s_trh++;\n"
          "    else if (qbr_run) r20_s_run++; else r20_s_hot++;\n"
          "    if (md->h1) r20_s_h1++;\n"))
# S2 trh loop
P.append(("        for (i = span_lo; i < end; i++) {\n"
          "            if (qbr_run && lzmesh_i5_isrun(src, size, i))",
          "        for (i = span_lo; i < end; i++) {\n"
          "            r20_s_trht++;\n"
          "            if (qbr_run && lzmesh_i5_isrun(src, size, i))"))
# S3 run main
P.append(("        for (i = span_lo; i < gm; i++) {\n",
          "        for (i = span_lo; i < gm; i++) {\n            r20_s_runm++;\n"))
# S4 run tail
P.append(("        for (i = gm; i < end; i++) {\n",
          "        for (i = gm; i < end; i++) {\n            r20_s_runt++;\n"))
# S5 h1 main stores
P.append(("                s = lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb);\n"
          "                big[s] = (uint32_t)i;\n"
          "            }\n"
          "        } else {\n"
          "            for (; i < e7; i++) {\n"
          "                uint64_t w8 = lzmesh_wl_ld64(src + i);",
          "                s = lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb);\n"
          "                big[s] = (uint32_t)i;\n"
          "                r20_s_h1m++;\n"
          "                r20_s_obs(0, lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb), i);\n"
          "                r20_s_obs(1, lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb), i);\n"
          "                r20_s_obs(2, lzmesh_u2_h3((uint32_t)(w8 & 0xFFFFFFu)), i);\n"
          "            }\n"
          "        } else {\n"
          "            for (; i < e7; i++) {\n"
          "                uint64_t w8 = lzmesh_wl_ld64(src + i);"))
# S6 noh1 main
P.append(("                s = lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb);\n"
          "                big[s] = (uint32_t)i;\n"
          "            }\n"
          "        }\n"
          "        for (; i < e5; i++) {",
          "                s = lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb);\n"
          "                big[s] = (uint32_t)i;\n"
          "                r20_s_noh1m++;\n"
          "                r20_s_obs(1, lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb), i);\n"
          "                r20_s_obs(2, lzmesh_u2_h3((uint32_t)(w8 & 0xFFFFFFu)), i);\n"
          "            }\n"
          "        }\n"
          "        for (; i < e5; i++) {"))
# S7/S8 span tails
P.append(("        for (; i < e5; i++) {\n",
          "        for (; i < e5; i++) {\n            r20_s_e5++;\n"))
P.append(("        for (; i < e3; i++) {\n",
          "        for (; i < e3; i++) {\n            r20_s_e3++;\n"))
# F0 flood entry: anchor on flood signature end + first body lines
P.append(("                              const unsigned char *i5ts) {\n"
          "    /* P23-MIRROR V5c: i5m/i5ts vestigial (rule-only params). */",
          "                              const unsigned char *i5ts) {\n"
          "    r20_f_calls++; if (md->ho_trh) r20_f_trh++; if (md->h1) r20_f_h1++;\n"
          "    /* P23-MIRROR V5c: i5m/i5ts vestigial (rule-only params). */"))
# F1 flood trh loop
P.append(("        for (i = fup; i < ins; i++) {\n",
          "        for (i = fup; i < ins; i++) {\n            r20_f_trht++;\n"))
# F2 flood h1 main
P.append(("                s = lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb);\n"
          "                big[s] = (uint32_t)i;\n"
          "            }\n"
          "        } else {\n"
          "            for (; i < e7; i++) {\n"
          "                uint64_t w8 = lzmesh_wl_ld64(src + i);\n"
          "                uint32_t s = lzmesh_u2_h3(",
          "                s = lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb);\n"
          "                big[s] = (uint32_t)i;\n"
          "                r20_f_h1m++;\n"
          "                r20_f_obs(0, lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb), i);\n"
          "                r20_f_obs(1, lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb), i);\n"
          "                r20_f_obs(2, lzmesh_u2_h3((uint32_t)(w8 & 0xFFFFFFu)), i);\n"
          "            }\n"
          "        } else {\n"
          "            for (; i < e7; i++) {\n"
          "                uint64_t w8 = lzmesh_wl_ld64(src + i);\n"
          "                uint32_t s = lzmesh_u2_h3("))
# F3 flood noh1 main
P.append(("                s = lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb);\n"
          "                big[s] = (uint32_t)i;\n"
          "            }\n"
          "        }\n"
          "        for (; i < e5; i++) {\n"
          "            uint32_t s = lzmesh_u2_h3(",
          "                s = lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb);\n"
          "                big[s] = (uint32_t)i;\n"
          "                r20_f_noh1m++;\n"
          "                r20_f_obs(1, lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb), i);\n"
          "                r20_f_obs(2, lzmesh_u2_h3((uint32_t)(w8 & 0xFFFFFFu)), i);\n"
          "            }\n"
          "        }\n"
          "        for (; i < e5; i++) {\n"
          "            uint32_t s = lzmesh_u2_h3("))
# F4/F5 flood tails (12-space indent)
P.append(("        for (; i < e5; i++) {\n            uint32_t s = lzmesh_u2_h3(",
          "        for (; i < e5; i++) {\n            r20_f_e5++;\n            uint32_t s = lzmesh_u2_h3("))
P.append(("        for (; i < e3; i++) {\n            uint32_t s = lzmesh_u2_h3(",
          "        for (; i < e3; i++) {\n            r20_f_e3++;\n            uint32_t s = lzmesh_u2_h3("))
# F6 C1 restores
P.append(("        if (c1_r3)\n            small[c1_s3] = 0u;\n"
          "        if (c1_r2)\n            big[c1_s2] = 0u;\n"
          "        if (c1_r1)\n            big[c1_s1] = 0u;",
          "        if (c1_r3) { small[c1_s3] = 0u; r20_f_c1++; }\n"
          "        if (c1_r2) { big[c1_s2] = 0u; r20_f_c1++; }\n"
          "        if (c1_r1) { big[c1_s1] = 0u; r20_f_c1++; }"))

# span/flood bodies are textually identical: scope by function region.
# P[0..7] = span (head), P[8..14] = flood (tail).
FSPLIT = "static size_t lzmesh_i5_flood(uint32_t *big, uint32_t *small,"
assert s.count(FSPLIT) == 1
fi = s.index(FSPLIT)
head, tail = s[:fi], s[fi:]
for k, (anc, add) in enumerate(P):
    scope = head if k < 8 else tail
    n = scope.count(anc)
    assert n == 1, "patch %d count=%d: %r" % (k, n, anc[:70])
    if k < 8:
        head = head.replace(anc, add, 1)
    else:
        tail = tail.replace(anc, add, 1)
s = head + tail
open(DST, "w").write(s)
print("simd v2 patched OK (%d sites)" % len(P))
