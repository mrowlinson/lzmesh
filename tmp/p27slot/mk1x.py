#!/usr/bin/env python3
"""p27-slot independent slot1x-ever pin-sweep probe builder (v2 memo-exact).

Independent of memo's spanfrag sim: built from base port sources with
minimal env-gated trim knobs at the i5_span store sites. port/ untouched
(copies only).

Rule (slot1x-ever, memo-exact): skip a SPAN store (array t, slot s,
value i) iff triple (t,s,i) was stored by a SPAN site before in this
encode. t = PHYSICAL array: 0=small (h3), 1=big (h1+h2 SHARE history,
one slot). Seen-set resets at each lzmesh_encode entry (CLI
grow-and-retry calls encode up to 3x per process; without reset retries
would diverge). v1 split h1/h2 histories (narrower rule, 12 DIV); v2
matches spanfrag seenSlot[(t,s)] exactly.

Knobs (env):
  LZMESH_P27X_SLOT1X=1   skip repeat-(t,s,i) SPAN stores at all 3 sites
  LZMESH_P27X_S1XH3=1    same, h3-small site only (history still shared)
  LZMESH_P27X_S1XH2=1    same, h2-big site only (history still shared)
  LZMESH_P27X_S1XH1=1    same, h1-big site only (history still shared)
  LZMESH_P27X_RECORD=1   record-only: count would-skip, store everything
                         (bytes IDENT to base by construction; base-path
                         prize directly comparable to spanfrag.tsv)
  LZMESH_P27X_COUNT=1    emit "P27SLOT skipped=N attempted=M encodes=K"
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
ENC_CP = os.path.join(HERE, "enc_1x.c")
BASE_CLI = os.path.join(HERE, "slot1x_base_cli")
SLOT_CLI = os.path.join(HERE, "slot1x_cli")


def rep1(src, old, new, tag):
    n = src.count(old)
    assert n == 1, f"{tag}: anchor x{n}, want 1"
    return src.replace(old, new, 1)


def spanof(src, start_anchor, end_anchor, tag):
    a = src.index(start_anchor)
    b = src.index(end_anchor, a + len(start_anchor))
    return a, b, src[a:b]


P27X_PREAMBLE = """#include <stdlib.h>
/* P27X-SLOT1X v2 (memo-exact): per-PHYSICAL-(array,slot) ever-held-value
 * skip knobs (slot-lane owned). t: 0=small(h3), 1=big(h2+h1 shared).
 * Key: t<<53|s<<32|v (s<=2^21, v 32b). */
static int p27x_1x = 0;
static int p27x_1xh3 = 0;
static int p27x_1xh2 = 0;
static int p27x_1xh1 = 0;
static int p27x_record = 0;
static int p27x_count = 0;
#define P27X_CAP (1u << 21)
static uint64_t *p27x_keys = NULL;
static unsigned char *p27x_used = NULL;
static unsigned long p27x_skip = 0ul;
static unsigned long p27x_att = 0ul;
static unsigned long p27x_enc = 0ul;
__attribute__((constructor)) static void p27x_open(void) {
    const char *a = getenv("LZMESH_P27X_SLOT1X");
    const char *b = getenv("LZMESH_P27X_S1XH3");
    const char *c = getenv("LZMESH_P27X_S1XH2");
    const char *d = getenv("LZMESH_P27X_S1XH1");
    const char *e = getenv("LZMESH_P27X_RECORD");
    const char *f = getenv("LZMESH_P27X_COUNT");
    p27x_1x = (a != NULL && *a != '\\0' && atoi(a) != 0);
    p27x_1xh3 = (b != NULL && *b != '\\0' && atoi(b) != 0);
    p27x_1xh2 = (c != NULL && *c != '\\0' && atoi(c) != 0);
    p27x_1xh1 = (d != NULL && *d != '\\0' && atoi(d) != 0);
    p27x_record = (e != NULL && *e != '\\0' && atoi(e) != 0);
    p27x_count = (f != NULL && *f != '\\0' && atoi(f) != 0);
    p27x_keys = (uint64_t *)calloc(P27X_CAP, sizeof *p27x_keys);
    p27x_used = (unsigned char *)calloc(P27X_CAP, 1u);
}
__attribute__((destructor)) static void p27x_close(void) {
    if (p27x_count)
        fprintf(stderr, "P27SLOT skipped=%lu attempted=%lu encodes=%lu\\n",
                p27x_skip, p27x_att, p27x_enc);
    free(p27x_keys);
    free(p27x_used);
}
static void p27x_reset(void) {
    if (p27x_used != NULL)
        memset(p27x_used, 0, (size_t)P27X_CAP);
    p27x_skip = 0ul;
    p27x_att = 0ul;
    p27x_enc++;
}
static uint64_t p27x_hash64(uint64_t k) {
    k ^= k >> 33;
    k *= (uint64_t)0xff51afd7ed558ccdULL;
    k ^= k >> 33;
    k *= (uint64_t)0xc4ceb9fe1a85ec53ULL;
    k ^= k >> 33;
    return k;
}
/* 1 iff triple seen before (caller skips store); else records, 0. */
static int p27x_seen(unsigned t, uint32_t s, uint32_t v) {
    uint64_t k = ((uint64_t)t << 53) | ((uint64_t)s << 32) | (uint64_t)v;
    size_t m = (size_t)(p27x_hash64(k ^
                        (uint64_t)0x9e3779b97f4a7c15ULL) & (P27X_CAP - 1u));
    size_t n = 0u;
    if (p27x_keys == NULL || p27x_used == NULL)
        return 0;
    for (;;) {
        if (!p27x_used[m]) {
            p27x_used[m] = 1u;
            p27x_keys[m] = k;
            return 0;
        }
        if (p27x_keys[m] == k)
            return 1;
        m = (m + 1u) & (P27X_CAP - 1u);
        if (++n > (size_t)P27X_CAP)
            return 0;
    }
}
"""

P27X_ANY = ("(p27x_1x || p27x_1xh3 || p27x_1xh2 || p27x_1xh1 || "
            "p27x_record)")


def gate(site_expr, slot_expr, tbl, knob):
    sad = "(p27x_1x || p27x_1x%s)" % knob
    return ("""if (%s) {
                int p27x_dup = p27x_seen(%su, %s, (uint32_t)i);
                if (%s) p27x_att++;
                if (%s && p27x_dup && !p27x_record) { p27x_skip++; }
                else {
                    %s;
                    if (%s && p27x_dup) p27x_skip++;
                }
            } else %s;""" % (P27X_ANY, tbl, slot_expr, sad, sad, site_expr,
                             sad, site_expr))


def main():
    enc = open(ENC_SRC).read()

    # 1. Globals + set + ctor/dtor after stdlib include.
    enc = rep1(enc, "#include <stdlib.h>", P27X_PREAMBLE, "1x-globals")

    # 2. Reset at each encode entry (CLI grow-and-retry determinism).
    enc = rep1(
        enc,
        "    (void)scratch; /* RAW fallback is scratch-free; NULL==explicit identical. */",
        "    (void)scratch; /* RAW fallback is scratch-free; NULL==explicit identical. */\n"
        "    p27x_reset(); /* P27X: per-encode ever-held reset */",
        "1x-reset",
    )

    # 3. Gate the three SPAN store sites (scope to i5_span fn).
    #    h2+h1 share big-array history (tbl 1); h3 owns small (tbl 0).
    a, b, ssp = spanof(enc, "static void lzmesh_i5_span",
                       "/* I5 flood (L9)", "sspan")
    ssp = rep1(ssp, "            small[s] = (uint32_t)i;",
               gate("small[s] = (uint32_t)i;", "s", "0", "h3"), "span-s3")
    ssp = rep1(ssp, "            big[s] = (uint32_t)i;",
               gate("big[s] = (uint32_t)i;", "s", "1", "h2"), "span-s2")
    ssp = rep1(ssp, "                big[s1] = (uint32_t)i;",
               gate("big[s1] = (uint32_t)i;", "s1", "1", "h1"), "span-s1")
    enc = enc[:a] + ssp + enc[b:]

    open(ENC_CP, "w").write(enc)

    cc = os.environ.get("CC", "cc")
    base_cmd = [cc, "-O2", "-std=c11", "-Wall", "-Wextra", "-I", INC, "-o",
                BASE_CLI, ENC_SRC, DEC_SRC, CLI_SRC]
    print("CC slot1x_base_cli", flush=True)
    p = subprocess.run(base_cmd, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE)
    if p.returncode != 0:
        sys.exit("BASE BUILD FAIL:\n" + p.stderr.decode()[-3000:])
    if p.stderr:
        print("base warnings:\n" + p.stderr.decode()[-1000:], flush=True)
    diet_cmd = [cc, "-O2", "-std=c11", "-Wall", "-Wextra", "-I", INC, "-o",
                SLOT_CLI, ENC_CP, DEC_SRC, CLI_SRC]
    print("CC slot1x_cli", flush=True)
    p = subprocess.run(diet_cmd, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE)
    if p.returncode != 0:
        sys.exit("SLOT1X BUILD FAIL:\n" + p.stderr.decode()[-3000:])
    if p.stderr:
        print("slot1x warnings:\n" + p.stderr.decode()[-1000:], flush=True)
    print("BUILT slot1x_base_cli + slot1x_cli", flush=True)


if __name__ == "__main__":
    sys.exit(main())
