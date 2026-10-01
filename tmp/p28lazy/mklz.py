#!/usr/bin/env python3
"""p28-lazy independent LAZYPRE slot1x-ever pin-sweep probe builder.

Independent of memo's lzfrag sim: built from base port sources with
minimal env-gated trim knobs at the LAZYPRE direct store sites. port/
untouched (copies only).

Rule (LAZYPRE slot1x-ever, memo-exact vs lzfrag CLS=2): skip a
LAZYPRE store (array t, slot s, value v) iff triple (t,s,v) was
stored by a LAZYPRE site before in this encode. LAZYPRE = the
lzmesh_i5_direct call at the lazy-pre position (pos call-site,
cs-lazypre in mkp25 terms); the 3 direct sub-sites (h3-small 3B,
h2-big 5B, h1-big 7B) share one physical-slot history, matching
lzfrag seenSlot[(t,s)] exactly. Seen-set resets at each
lzmesh_encode entry (CLI grow-and-retry determinism).

Knobs (env):
  LZMESH_P28Z_LZ=1     skip repeat-(t,s,v) LAZYPRE stores at all 3 sites
  LZMESH_P28Z_LZH3=1   same, h3-small site only (history still shared)
  LZMESH_P28Z_LZH2=1   same, h2-big site only (history still shared)
  LZMESH_P28Z_LZH1=1   same, h1-big site only (history still shared)
  LZMESH_P28Z_LOCAL=1  modifier: history keyed per sub-site (narrower)
  LZMESH_P28Z_RECORD=1 record-only: count would-skip, store everything
                       (bytes IDENT to base by construction; base-path
                       prize directly comparable to lz-gate.tsv)
  LZMESH_P28Z_COUNT=1  emit "P28LZ skipped=N attempted=M encodes=K"
                       to stderr at exit (stdout bytes unaffected)
Knob-off must be byte-identical to base build (neutrality gate).
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
ENC_SRC = os.path.join(WT, "port", "src", "lzmesh_enc.c")
DEC_SRC = os.path.join(WT, "port", "src", "lzmesh_dec.c")
CLI_SRC = os.path.join(WT, "port", "src", "port_cli.c")
INC = os.path.join(WT, "port", "include")
ENC_CP = os.path.join(HERE, "enc_lz.c")
BASE_CLI = os.path.join(HERE, "lz_base_cli")
LZ_CLI = os.path.join(HERE, "lz_cli")


def rep1(src, old, new, tag):
    n = src.count(old)
    assert n == 1, f"{tag}: anchor x{n}, want 1"
    return src.replace(old, new, 1)


def spanof(src, start_anchor, end_anchor, tag):
    a = src.index(start_anchor)
    b = src.index(end_anchor, a + len(start_anchor))
    return a, b, src[a:b]


P28Z_PREAMBLE = """#include <stdlib.h>
/* P28Z-LAZYPRE slot1x: per-PHYSICAL-(array,slot) ever-held-value
 * skip knobs (lazy-lane owned). LAZYPRE = i5_direct at the lazy-pre
 * (pos) call site only (p28z_pre context flag). t: 0=small(h3),
 * 1=big(h2+h1 shared). Key: site<<61|t<<53|s<<32|v (site folded
 * only under LOCAL; s<=2^21, v 32b). */
static int p28z_lz = 0;
static int p28z_lzh3 = 0;
static int p28z_lzh2 = 0;
static int p28z_lzh1 = 0;
static int p28z_local = 0;
static int p28z_record = 0;
static int p28z_count = 0;
static unsigned p28z_pre = 0u;
#define P28Z_CAP (1u << 21)
static uint64_t *p28z_keys = NULL;
static unsigned char *p28z_used = NULL;
static unsigned long p28z_skip = 0ul;
static unsigned long p28z_att = 0ul;
static unsigned long p28z_enc = 0ul;
__attribute__((constructor)) static void p28z_open(void) {
    const char *a = getenv("LZMESH_P28Z_LZ");
    const char *b = getenv("LZMESH_P28Z_LZH3");
    const char *c = getenv("LZMESH_P28Z_LZH2");
    const char *d = getenv("LZMESH_P28Z_LZH1");
    const char *e = getenv("LZMESH_P28Z_LOCAL");
    const char *f = getenv("LZMESH_P28Z_RECORD");
    const char *g = getenv("LZMESH_P28Z_COUNT");
    p28z_lz = (a != NULL && *a != '\\0' && atoi(a) != 0);
    p28z_lzh3 = (b != NULL && *b != '\\0' && atoi(b) != 0);
    p28z_lzh2 = (c != NULL && *c != '\\0' && atoi(c) != 0);
    p28z_lzh1 = (d != NULL && *d != '\\0' && atoi(d) != 0);
    p28z_local = (e != NULL && *e != '\\0' && atoi(e) != 0);
    p28z_record = (f != NULL && *f != '\\0' && atoi(f) != 0);
    p28z_count = (g != NULL && *g != '\\0' && atoi(g) != 0);
    p28z_keys = (uint64_t *)calloc(P28Z_CAP, sizeof *p28z_keys);
    p28z_used = (unsigned char *)calloc(P28Z_CAP, 1u);
}
__attribute__((destructor)) static void p28z_close(void) {
    if (p28z_count)
        fprintf(stderr, "P28LZ skipped=%lu attempted=%lu encodes=%lu\\n",
                p28z_skip, p28z_att, p28z_enc);
    free(p28z_keys);
    free(p28z_used);
}
static void p28z_reset(void) {
    if (p28z_used != NULL)
        memset(p28z_used, 0, (size_t)P28Z_CAP);
    p28z_skip = 0ul;
    p28z_att = 0ul;
    p28z_enc++;
}
static uint64_t p28z_hash64(uint64_t k) {
    k ^= k >> 33;
    k *= (uint64_t)0xff51afd7ed558ccdULL;
    k ^= k >> 33;
    k *= (uint64_t)0xc4ceb9fe1a85ec53ULL;
    k ^= k >> 33;
    return k;
}
/* 1 iff triple seen before (caller skips store); else records, 0. */
static int p28z_seen(unsigned t, uint32_t s, uint32_t v, unsigned site) {
    uint64_t k = ((uint64_t)t << 53) | ((uint64_t)s << 32) | (uint64_t)v;
    size_t m;
    size_t n = 0u;
    if (p28z_local)
        k |= (uint64_t)(site & 3u) << 61;
    m = (size_t)(p28z_hash64(k ^
                 (uint64_t)0x9e3779b97f4a7c15ULL) & (P28Z_CAP - 1u));
    if (p28z_keys == NULL || p28z_used == NULL)
        return 0;
    for (;;) {
        if (!p28z_used[m]) {
            p28z_used[m] = 1u;
            p28z_keys[m] = k;
            return 0;
        }
        if (p28z_keys[m] == k)
            return 1;
        m = (m + 1u) & (P28Z_CAP - 1u);
        if (++n > (size_t)P28Z_CAP)
            return 0;
    }
}
"""

P28Z_ANY = ("(p28z_lz || p28z_lzh3 || p28z_lzh2 || p28z_lzh1 || "
            "p28z_record)")


def gate(site_expr, slot_expr, tbl, site, knob):
    sad = "(p28z_lz || p28z_lz%s)" % knob
    return ("""if (%s && p28z_pre) {
                int p28z_dup = p28z_seen(%su, %s, (uint32_t)pos, %su);
                if (%s) p28z_att++;
                if (%s && p28z_dup && !p28z_record) { p28z_skip++; }
                else {
                    %s;
                    if (%s && p28z_dup) p28z_skip++;
                }
            } else %s;""" % (P28Z_ANY, tbl, slot_expr, site, sad, sad,
                             site_expr, sad, site_expr))


def main():
    enc = open(ENC_SRC).read()

    # 1. Globals + set + ctor/dtor after stdlib include.
    enc = rep1(enc, "#include <stdlib.h>", P28Z_PREAMBLE, "lz-globals")

    # 2. Reset at each encode entry (CLI grow-and-retry determinism).
    enc = rep1(
        enc,
        "    (void)scratch; /* RAW fallback is scratch-free; NULL==explicit identical. */",
        "    (void)scratch; /* RAW fallback is scratch-free; NULL==explicit identical. */\n"
        "    p28z_reset(); /* P28Z: per-encode ever-held reset */",
        "lz-reset",
    )

    # 3. Flag the LAZYPRE call site (pos direct; if-arm braces keep else).
    enc = rep1(
        enc,
        ("                lzmesh_i5_direct(big, small, src, size, pos, hb, 0u,\n"
         "                                     &i5md, i5m, i5ts);"),
        ("                { p28z_pre = 1u; lzmesh_i5_direct(big, small, src, size, pos, hb, 0u,\n"
         "                                     &i5md, i5m, i5ts); p28z_pre = 0u; }"),
        "lz-presite",
    )

    # 4. Gate the three direct store sites (scope to i5_direct fn).
    a, b, dsp = spanof(enc, "static void lzmesh_i5_direct",
                       "/* YF fwd decl", "lzdir")
    dsp = rep1(dsp, "        small[s3] = (uint32_t)pos;",
               gate("small[s3] = (uint32_t)pos;", "s3", "0", "0", "h3"),
               "lz-s3")
    dsp = rep1(dsp, "        big[s] = (uint32_t)pos;",
               gate("big[s] = (uint32_t)pos;", "s", "1", "1", "h2"),
               "lz-s2")
    dsp = rep1(dsp, "        big[s1] = (uint32_t)pos;",
               gate("big[s1] = (uint32_t)pos;", "s1", "1", "2", "h1"),
               "lz-s1")
    enc = enc[:a] + dsp + enc[b:]

    open(ENC_CP, "w").write(enc)

    cc = os.environ.get("CC", "cc")
    base_cmd = [cc, "-O2", "-std=c11", "-Wall", "-Wextra", "-I", INC, "-o",
                BASE_CLI, ENC_SRC, DEC_SRC, CLI_SRC]
    print("CC lz_base_cli", flush=True)
    p = subprocess.run(base_cmd, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE)
    if p.returncode != 0:
        sys.exit("BASE BUILD FAIL:\n" + p.stderr.decode()[-3000:])
    if p.stderr:
        print("base warnings:\n" + p.stderr.decode()[-1000:], flush=True)
    diet_cmd = [cc, "-O2", "-std=c11", "-Wall", "-Wextra", "-I", INC, "-o",
                LZ_CLI, ENC_CP, DEC_SRC, CLI_SRC]
    print("CC lz_cli", flush=True)
    p = subprocess.run(diet_cmd, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE)
    if p.returncode != 0:
        sys.exit("LZ BUILD FAIL:\n" + p.stderr.decode()[-3000:])
    if p.stderr:
        print("lz warnings:\n" + p.stderr.decode()[-1000:], flush=True)
    print("BUILT lz_base_cli + lz_cli", flush=True)


if __name__ == "__main__":
    main()
