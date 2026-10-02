#!/usr/bin/env python3
# mki58.py -- i5-call census copy of port/src/lzmesh_enc.c (r8-memo).
# counts i5_direct/span/flood/skipback calls + iters + hot/cold arms.
# copy-only; port/ untouched. byte-gate: i5-census8 out == port_cli out.
import sys

SRC = "port/src/lzmesh_enc.c"
DST = "tmp/r8memo/enc_i58.c"

HDR = '''
#include <stdio.h>
/* I8 i5-call census (copy-only). */
static unsigned long long I8_DC=0, I8_DFAST=0, I8_DSTOCK=0, I8_DH1=0;
static unsigned long long I8_SC=0, I8_STRC=0, I8_SMAIN=0, I8_STAIL=0, I8_SRUN=0, I8_SH1=0;
static unsigned long long I8_FC=0, I8_FTRC=0, I8_FMAIN=0, I8_FTAIL=0, I8_FH1=0;
static unsigned long long I8_KC=0, I8_KI=0;
void i8_reset(void) {
    I8_DC=0;I8_DFAST=0;I8_DSTOCK=0;I8_DH1=0;
    I8_SC=0;I8_STRC=0;I8_SMAIN=0;I8_STAIL=0;I8_SRUN=0;I8_SH1=0;
    I8_FC=0;I8_FTRC=0;I8_FMAIN=0;I8_FTAIL=0;I8_FH1=0;
    I8_KC=0;I8_KI=0;
}
void i8_dump(const char *label) {
    printf("I8D %s dc=%llu dfast=%llu dstock=%llu dh1=%llu sc=%llu strc=%llu smain=%llu stail=%llu srun=%llu sh1=%llu\\n",label,
        I8_DC,I8_DFAST,I8_DSTOCK,I8_DH1,I8_SC,I8_STRC,I8_SMAIN,I8_STAIL,I8_SRUN,I8_SH1);
    printf("I8D %s fc=%llu ftrc=%llu fmain=%llu ftail=%llu fh1=%llu kc=%llu ki=%llu\\n",label,
        I8_FC,I8_FTRC,I8_FMAIN,I8_FTAIL,I8_FH1,I8_KC,I8_KI);
}
'''

EDITS = []
REPS = []
REPS_ALL = []
def ins(anchor, add, after=True):
    EDITS.append((anchor, add, after))
def rep(anchor, replacement):
    REPS.append((anchor, replacement))
def rep_all(anchor, replacement):
    REPS_ALL.append((anchor, replacement))

ins("#define LZMESH_U1_DS_MAX 0x7fffffffu", HDR + "\n", after=False)

# --- direct: entry + fast/stock + h1 ---
ins("""    (void)le;
    (void)i5m;
    (void)i5ts;""", "\n    I8_DC++;")
ins("""    if (!md->ho_trh && pos + 8u <= size) {""",
    "\n        I8_DFAST++;")
ins("""        if (md->h1) {
            uint32_t s1 =
                lzmesh_u2_h1(lzmesh_u2_load_n(src + pos, 7u), hb);""",
    "\n            I8_DH1++;")
ins("""        return;
    }
    if (pos + 3u <= size) {
        uint32_t s3 = lzmesh_u2_h3(
            (uint32_t)lzmesh_u2_load_n(src + pos, 3u));""",
    "\n        I8_DSTOCK++;")
# stock h1 leg (direct tail): wrap to count fires
rep("""    if (md->h1 && pos + 7u <= size) {
        uint32_t s1 = lzmesh_u2_h1(lzmesh_u2_load_n(src + pos, 7u), hb);""",
    """    if (md->h1 && pos + 7u <= size) {
        I8_DH1++;
        uint32_t s1 = lzmesh_u2_h1(lzmesh_u2_load_n(src + pos, 7u), hb);""")

# --- span: entry + trace + main/tail iters + runskip + h1 ---
ins("""    (void)tdist;""", "\n    I8_SC++;")
ins("""    if (md->ho_trh) {
        for (i = span_lo; i < end; i++) {""",
    "\n            I8_STRC++;")
ins("""        for (i = span_lo; i < gm; i++) {
            uint32_t s, s3;""",
    "\n            I8_SMAIN++;")
ins("""        for (i = gm; i < end; i++) {""", "\n            I8_STAIL++;")
rep_all("""            if (qbr_run && lzmesh_i5_isrun(src, size, i))
                continue;""",
    """            if (qbr_run && lzmesh_i5_isrun(src, size, i))
                { I8_SRUN++; continue; }""")
ins("""            big[s] = (uint32_t)i;
            if (md->h1) {""", "\n                I8_SH1++;")

# --- flood: entry + trace + main/tail iters + h1 ---
ins("""        size_t gm = ins;""", "\n        I8_FC++;", after=False)
ins("""        for (i = fup; i < ins; i++) {""", "\n                I8_FTRC++;")
ins("""        for (i = fup; i < gm; i++) {""", "\n            I8_FMAIN++;")
ins("""        for (i = gm; i < ins; i++) {""", "\n            I8_FTAIL++;")
ins("""            if (md->h1) {
                uint32_t s1 = lzmesh_u2_h1(
                    lzmesh_u2_load_n(src + i, 7u), hb);""",
    "\n                I8_FH1++;")

# --- skipback: entry + iters ---
ins("""                               size_t lo, size_t hi, unsigned hb,
                               const lzmesh_i5_mode *md) {""",
    "\n    I8_KC++;")
ins("""    for (i = lo; i < hi; i++) {""", "\n        I8_KI++;")

def main():
    t = open(SRC).read()
    for anchor, add, after in EDITS:
        n = t.count(anchor)
        if n != 1:
            print("ANCHOR x%d: %r" % (n, anchor[:90]))
            sys.exit(1)
        t = t.replace(anchor, (anchor + add) if after else (add + anchor))
    for anchor, replacement in REPS:
        n = t.count(anchor)
        if n != 1:
            print("REP-ANCHOR x%d: %r" % (n, anchor[:90]))
            sys.exit(1)
        t = t.replace(anchor, replacement)
    for anchor, replacement in REPS_ALL:
        n = t.count(anchor)
        if n < 1:
            print("REPALL-ANCHOR x0: %r" % anchor[:90])
            sys.exit(1)
        t = t.replace(anchor, replacement)
        print("repall x%d" % n)
    open(DST, "w").write(t)
    print("wrote %s (%d edits+%d reps+%d repall) mode=count" % (DST, len(EDITS), len(REPS), len(REPS_ALL)))

if __name__ == "__main__":
    main()
