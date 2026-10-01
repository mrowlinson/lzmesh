#!/usr/bin/env python3
# mkdec.py -- generate tmp/r2memo/dec_census.c (counter-instrumented COPY of
# port/src/lzmesh_dec.c @401b06b2) + build census-dec CLI. Copy-only; port/
# untouched. Byte-gate: census output == port_cli output on every cell.
import subprocess, sys

SRC = "port/src/lzmesh_dec.c"
DST = "tmp/r2memo/dec_census.c"

HDR = '''#include <stdio.h>
/* R2MEMO census counters (copy-only). TAG 0=meta(maxlen5) 1=main(maxlen10). */
static unsigned long long R2C_TAG = 0;
static unsigned long long R2C_SUBSTREAMS = 0;
static unsigned long long R2C_SUB_COUNT = 0, R2C_SUB_USED = 0;
static unsigned long long R2C_SUB_SI[4] = {0,0,0,0};
static unsigned long long R2C_BUILD_META = 0, R2C_BUILD_MAIN = 0;
static unsigned long long R2C_BUILD_FILL = 0, R2C_BUILD_SCATTER = 0;
static unsigned long long R2C_SYM_UN[2] = {0,0}, R2C_SYM_CH[2] = {0,0};
static unsigned long long R2C_LEN[2][11] = {{0,0,0,0,0,0,0,0,0,0,0},{0,0,0,0,0,0,0,0,0,0,0}};
static unsigned long long R2C_BITS[2] = {0,0};
static unsigned long long R2C_LANE[2][8] = {{0,0,0,0,0,0,0,0},{0,0,0,0,0,0,0,0}};
static unsigned long long R2C_READBITS = 0;
static unsigned long long R2C_MATCH_CALLS = 0, R2C_MATCH_BYTES = 0;
static unsigned long long R2C_REPLAY_TOKENS = 0;
static unsigned long long R2C_RAW_BLOCKS = 0, R2C_RAW_BYTES = 0, R2C_COMP_BLOCKS = 0;
void r2c_reset(void) {
    R2C_TAG=0;R2C_SUBSTREAMS=0;R2C_SUB_COUNT=0;R2C_SUB_USED=0;
    R2C_BUILD_META=0;R2C_BUILD_MAIN=0;R2C_BUILD_FILL=0;R2C_BUILD_SCATTER=0;
    R2C_READBITS=0;R2C_MATCH_CALLS=0;R2C_MATCH_BYTES=0;R2C_REPLAY_TOKENS=0;
    R2C_RAW_BLOCKS=0;R2C_RAW_BYTES=0;R2C_COMP_BLOCKS=0;
    for(int t=0;t<2;t++){R2C_SYM_UN[t]=0;R2C_SYM_CH[t]=0;R2C_BITS[t]=0;
        for(int i=0;i<11;i++)R2C_LEN[t][i]=0;
        for(int k=0;k<8;k++)R2C_LANE[t][k]=0;}
    for(int i=0;i<4;i++)R2C_SUB_SI[i]=0;
}
void r2c_dump(const char *label) {
    int t,k,i;
    printf("R2C %s substreams=%llu subcount=%llu subused=%llu si=%llu/%llu/%llu/%llu\\n",
        label,R2C_SUBSTREAMS,R2C_SUB_COUNT,R2C_SUB_USED,
        R2C_SUB_SI[0],R2C_SUB_SI[1],R2C_SUB_SI[2],R2C_SUB_SI[3]);
    printf("R2C %s build meta=%llu main=%llu fill=%llu scatter=%llu\\n",label,
        R2C_BUILD_META,R2C_BUILD_MAIN,R2C_BUILD_FILL,R2C_BUILD_SCATTER);
    for(t=0;t<2;t++){
        printf("R2C %s %s sym_un=%llu sym_ch=%llu bits=%llu lanes=",label,
            t?"main":"meta",R2C_SYM_UN[t],R2C_SYM_CH[t],R2C_BITS[t]);
        for(k=0;k<8;k++)printf("%s%llu",k?",":"",R2C_LANE[t][k]);
        printf(" lenhist=");
        for(i=1;i<=10;i++)printf("%s%llu",i==1?"":",",R2C_LEN[t][i]);
        printf("\\n");
    }
    printf("R2C %s readbits=%llu replay_tokens=%llu match_calls=%llu match_bytes=%llu\\n",
        label,R2C_READBITS,R2C_REPLAY_TOKENS,R2C_MATCH_CALLS,R2C_MATCH_BYTES);
    printf("R2C %s framing raw_blocks=%llu raw_bytes=%llu comp_blocks=%llu\\n",
        label,R2C_RAW_BLOCKS,R2C_RAW_BYTES,R2C_COMP_BLOCKS);
}
'''

EDITS = []
def ins(anchor, add, after=True):
    EDITS.append((anchor, add, after))

ins('#include "lzmesh.h"',
    "\n" + HDR, after=True)
# substream entry + tags
ins("    if (lanes == NULL || out == NULL || count == (uint32_t)0) {",
    "    R2C_SUBSTREAMS++; R2C_SUB_COUNT += count;\n", after=False)
ins("        size_t npre = (size_t)used;",
    "        R2C_TAG = 0;\n", after=False)
ins("        size_t npre = (size_t)count;",
    "        R2C_TAG = 1; R2C_SUB_USED += used;\n", after=False)
# sym-fn success counters
ins("""    if (pos + (size_t)len > cap_bits) {
        return LZ_U3_FAIL;
    }
    *bpos = pos + (size_t)len;""",
    "\n    R2C_SYM_CH[R2C_TAG]++; R2C_LEN[R2C_TAG][len]++; R2C_BITS[R2C_TAG] += len;")
ins("""    uint32_t e = tab[(w >> sh) & mask];
    uint32_t len = e >> 8;
    if (len == (uint32_t)0 || len > maxlen) {
        return LZ_U3_FAIL;
    }
    *bpos = pos + (size_t)len;""",
    "\n    R2C_SYM_UN[R2C_TAG]++; R2C_LEN[R2C_TAG][len]++; R2C_BITS[R2C_TAG] += len;")
# lane counters: unrolled rounds
for k in range(8):
    ins("LZ_U6H_DEC(q%d, c%d, meta_tab, (uint32_t)5, (uint32_t)0x1F);" % (k, k),
        " R2C_LANE[0][%d]++;" % k)
    ins("LZ_U6H_DEC(q%d, c%d, main_tab, (uint32_t)10, (uint32_t)0x3FF);" % (k, k),
        " R2C_LANE[1][%d]++;" % k)
# lane counters: checked tails (append after FAIL-return block)
ins("""                                   &bpos[li], meta_tab, (uint32_t)5,
                                   &v) != LZ_U3_OK) {
            lz_u6h_sync_bitpos(lanes, bpos);
            return LZ_U3_FAIL;
        }""",
    "\n        R2C_LANE[0][li]++;")
ins("""                                   &bpos[li], main_tab, (uint32_t)10,
                                   &v) != LZ_U3_OK) {
            lz_u6h_sync_bitpos(lanes, bpos);
            return LZ_U3_FAIL;
        }""",
    "\n        R2C_LANE[1][li]++;")
# build counters
ins("    if (lengths == NULL || tab == NULL || nsym == (uint32_t)0 ||",
    "    if (nsym == (uint32_t)11) R2C_BUILD_META++; else R2C_BUILD_MAIN++;\n",
    after=False)
ins("""    for (i = (uint32_t)0; i < tab_n; i++) {
        tab[i] = (uint16_t)0;
    }""",
    "\n    R2C_BUILD_FILL += tab_n;")
ins("""        for (i = (uint32_t)0; i < tab_n; i++) {
            tab[i] = (uint16_t)(((uint32_t)1 << 8) | single_sym);
        }""",
    "\n        R2C_BUILD_FILL += tab_n;")
ins("                tab[idx] = (uint16_t)((len << 8) | s);",
    "\n                R2C_BUILD_SCATTER++;")
# read_bits header
ins("        if (lz_u6h_read_bits(&lanes->l[0], (uint32_t)3, &v) != LZ_U3_OK) {",
    "        R2C_READBITS++;\n", after=False)
ins("    if (lz_u6h_read_bits(&lanes->l[0], (uint32_t)32, &bitmap) != LZ_U3_OK) {",
    "    R2C_READBITS++;\n", after=False)
# match copy + replay + framing + substream si
ins("static void lz_u3_match_copy(uint8_t *dst, size_t w, uint32_t d, size_t n) {",
    "\n    R2C_MATCH_CALLS++; R2C_MATCH_BYTES += n;")
ins("    *out_n = (size_t)0;",
    "    R2C_REPLAY_TOKENS += ss[0].n;\n", after=False)
ins("""            lz_u1_move(dst + written, src + pos + (size_t)LZ_U1_RAW_HDR,
                       take);""",
    "\n            R2C_RAW_BLOCKS++; R2C_RAW_BYTES += take;")
ins("            got = lz_u3_comp_block(dst, written, dst_capacity - written,",
    "            R2C_COMP_BLOCKS++;\n", after=False)
ins("            if (lz_u6h_substream(lanes, ss[si].n, buf) != LZ_U3_OK) {",
    "            R2C_SUB_SI[si]++;\n", after=False)

def main():
    t = open(SRC).read()
    for anchor, add, after in EDITS:
        n = t.count(anchor)
        if n != 1:
            print("ANCHOR x%d: %r" % (n, anchor[:70]))
            sys.exit(1)
        t = t.replace(anchor, (anchor + add) if after else (add + anchor))
    open(DST, "w").write(t)
    print("wrote %s (%d edits)" % (DST, len(EDITS)))

if __name__ == "__main__":
    main()

