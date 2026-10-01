#!/usr/bin/env python3
# mkdec3.py -- generate tmp/r3memo/dec_census.c (counter-instrumented COPY of
# port/src/lzmesh_dec.c @969b3e5cf, decv2-era) + build census-dec3 CLI.
# Copy-only; port/ untouched. Byte-gate: census output == port_cli output.
# R2 set re-anchored (npre/tail/match sites moved under R2-V1/V2) + R3 new:
#  per-substream rows, reguard phases, npre sums, lanes_parse, lit legs,
#  match chunk mix, fast-path legs, per-comp-block split.
import subprocess, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(ROOT, "port", "src", "lzmesh_dec.c")
DST = os.path.join(HERE, "dec_census.c")

HDR = '''#include <stdio.h>
/* R3MEMO census counters (copy-only). TAG 0=meta(maxlen5) 1=main(maxlen10). */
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
/* R3 new */
static unsigned long long R3C_PH_META = 0, R3C_PH_MAIN = 0;
static unsigned long long R3C_NPRE_META_SUM = 0, R3C_NPRE_MAIN_SUM = 0;
static unsigned long long R3C_NPRE_META_FULL = 0, R3C_NPRE_MAIN_FULL = 0;
static unsigned long long R3C_LP_CALLS = 0, R3C_LP_BYTES = 0;
static unsigned long long R3C_LIT_BYTES = 0, R3C_LIT_FILL = 0, R3C_LIT_PTR = 0;
static unsigned long long R3C_LIT_SSB = 0, R3C_LIT_CAPSTOP = 0;
static unsigned long long R3C_M_D16 = 0, R3C_M_N16 = 0, R3C_M_NEONB = 0;
static unsigned long long R3C_M_DLT16B = 0;
static unsigned long long R3C_FAST_U32 = 0, R3C_FAST_B3 = 0, R3C_FAST_EDGE = 0;
static unsigned long long R3C_FAST_NULL = 0;
#define R3C_MAXSUB 256
#define R3C_MAXBLK 64
static unsigned long long R3C_ROW_SI[R3C_MAXSUB];
static unsigned long long R3C_ROW_N[R3C_MAXSUB];
static unsigned long long R3C_ROW_USED[R3C_MAXSUB];
static unsigned long long R3C_ROW_MUN[R3C_MAXSUB], R3C_ROW_MCH[R3C_MAXSUB];
static unsigned long long R3C_ROW_NUN[R3C_MAXSUB], R3C_ROW_NCH[R3C_MAXSUB];
static unsigned long long R3C_ROW_PHM[R3C_MAXSUB], R3C_ROW_PHN[R3C_MAXSUB];
static unsigned long long R3C_NROWS = 0;
static unsigned long long R3C_CUR_SI = 0, R3C_CUR_N = 0, R3C_SUB_OPEN = 0;
static unsigned long long R3C_PREV_SI = 0, R3C_PREV_N = 0;
static unsigned long long R3C_M_NLO8 = 0, R3C_M_NLO8B = 0, R3C_M_N815 = 0;
static unsigned long long R3C_M_N815B = 0, R3C_M_N16B = 0, R3C_M_DLO8B = 0;
static unsigned long long R3C_M_D815B = 0, R3C_M_WORDOKB = 0, R3C_M_D1B = 0;
static unsigned long long R3C_SUB_USED_CUR = 0;
static unsigned long long R3C_B_MUN = 0, R3C_B_MCH = 0, R3C_B_NUN = 0, R3C_B_NCH = 0;
static unsigned long long R3C_B_PHM = 0, R3C_B_PHN = 0;
static unsigned long long R3C_BLK_SYM[R3C_MAXBLK], R3C_BLK_MATCH[R3C_MAXBLK];
static unsigned long long R3C_BLK_TOK[R3C_MAXBLK], R3C_BLK_DS[R3C_MAXBLK];
static unsigned long long R3C_NBLK = 0;
static unsigned long long R3C_BB_SYM = 0, R3C_BB_MATCH = 0, R3C_BB_TOK = 0;
static void r3c_sub_flush(void) {
    unsigned long long i;
    if (R3C_SUB_OPEN == 0 || R3C_NROWS >= R3C_MAXSUB) return;
    i = R3C_NROWS++;
    R3C_ROW_SI[i] = R3C_PREV_SI; R3C_ROW_N[i] = R3C_PREV_N;
    R3C_ROW_USED[i] = R3C_SUB_USED_CUR;
    R3C_ROW_MUN[i] = R2C_SYM_UN[0] - R3C_B_MUN;
    R3C_ROW_MCH[i] = R2C_SYM_CH[0] - R3C_B_MCH;
    R3C_ROW_NUN[i] = R2C_SYM_UN[1] - R3C_B_NUN;
    R3C_ROW_NCH[i] = R2C_SYM_CH[1] - R3C_B_NCH;
    R3C_ROW_PHM[i] = R3C_PH_META - R3C_B_PHM;
    R3C_ROW_PHN[i] = R3C_PH_MAIN - R3C_B_PHN;
}
static void r3c_sub_open(void) {
    R3C_B_MUN = R2C_SYM_UN[0]; R3C_B_MCH = R2C_SYM_CH[0];
    R3C_B_NUN = R2C_SYM_UN[1]; R3C_B_NCH = R2C_SYM_CH[1];
    R3C_B_PHM = R3C_PH_META; R3C_B_PHN = R3C_PH_MAIN;
    R3C_SUB_USED_CUR = 0; R3C_SUB_OPEN = 1;
}
static void r3c_blk_open(unsigned long long ds) {
    unsigned long long i;
    if (R3C_NBLK >= R3C_MAXBLK) return;
    i = R3C_NBLK++;
    R3C_BLK_DS[i] = ds;
    R3C_BB_SYM = R2C_SYM_UN[0]+R2C_SYM_CH[0]+R2C_SYM_UN[1]+R2C_SYM_CH[1];
    R3C_BB_MATCH = R2C_MATCH_BYTES; R3C_BB_TOK = R2C_REPLAY_TOKENS;
    R3C_BLK_SYM[i] = R3C_BB_SYM; R3C_BLK_MATCH[i] = R3C_BB_MATCH;
    R3C_BLK_TOK[i] = R3C_BB_TOK;
}
void r2c_reset(void) {
    unsigned long long i;
    R2C_TAG=0;R2C_SUBSTREAMS=0;R2C_SUB_COUNT=0;R2C_SUB_USED=0;
    R2C_BUILD_META=0;R2C_BUILD_MAIN=0;R2C_BUILD_FILL=0;R2C_BUILD_SCATTER=0;
    R2C_READBITS=0;R2C_MATCH_CALLS=0;R2C_MATCH_BYTES=0;R2C_REPLAY_TOKENS=0;
    R2C_RAW_BLOCKS=0;R2C_RAW_BYTES=0;R2C_COMP_BLOCKS=0;
    for(int t=0;t<2;t++){R2C_SYM_UN[t]=0;R2C_SYM_CH[t]=0;R2C_BITS[t]=0;
        for(int i2=0;i2<11;i2++)R2C_LEN[t][i2]=0;
        for(int k=0;k<8;k++)R2C_LANE[t][k]=0;}
    for(int i2=0;i2<4;i2++)R2C_SUB_SI[i2]=0;
    R3C_PH_META=0;R3C_PH_MAIN=0;R3C_NPRE_META_SUM=0;R3C_NPRE_MAIN_SUM=0;
    R3C_NPRE_META_FULL=0;R3C_NPRE_MAIN_FULL=0;R3C_LP_CALLS=0;R3C_LP_BYTES=0;
    R3C_LIT_BYTES=0;R3C_LIT_FILL=0;R3C_LIT_PTR=0;R3C_LIT_SSB=0;
    R3C_LIT_CAPSTOP=0;R3C_M_D16=0;R3C_M_N16=0;R3C_M_NEONB=0;
    R3C_M_DLT16B=0;R3C_FAST_U32=0;R3C_FAST_B3=0;R3C_FAST_EDGE=0;
    R3C_FAST_NULL=0;R3C_NROWS=0;R3C_CUR_SI=0;R3C_CUR_N=0;R3C_SUB_OPEN=0;
    R3C_PREV_SI=0;R3C_PREV_N=0;R3C_M_NLO8=0;R3C_M_NLO8B=0;R3C_M_N815=0;
    R3C_M_N815B=0;R3C_M_N16B=0;R3C_M_DLO8B=0;R3C_M_D815B=0;R3C_M_WORDOKB=0;
    R3C_M_D1B=0;
    R3C_SUB_USED_CUR=0;R3C_NBLK=0;
    R3C_B_MUN=0;R3C_B_MCH=0;R3C_B_NUN=0;R3C_B_NCH=0;R3C_B_PHM=0;R3C_B_PHN=0;
    R3C_BB_SYM=0;R3C_BB_MATCH=0;R3C_BB_TOK=0;
    for(i=0;i<R3C_MAXSUB;i++){R3C_ROW_SI[i]=0;R3C_ROW_N[i]=0;
        R3C_ROW_USED[i]=0;R3C_ROW_MUN[i]=0;R3C_ROW_MCH[i]=0;
        R3C_ROW_NUN[i]=0;R3C_ROW_NCH[i]=0;R3C_ROW_PHM[i]=0;R3C_ROW_PHN[i]=0;}
    for(i=0;i<R3C_MAXBLK;i++){R3C_BLK_SYM[i]=0;R3C_BLK_MATCH[i]=0;
        R3C_BLK_TOK[i]=0;R3C_BLK_DS[i]=0;}
}
void r2c_dump(const char *label) {
    int t,k,i2;
    unsigned long long i;
    R3C_PREV_SI = R3C_CUR_SI; R3C_PREV_N = R3C_CUR_N;
    r3c_sub_flush();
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
        for(i2=1;i2<=10;i2++)printf("%s%llu",i2==1?"":",",R2C_LEN[t][i2]);
        printf("\\n");
    }
    printf("R2C %s readbits=%llu replay_tokens=%llu match_calls=%llu match_bytes=%llu\\n",
        label,R2C_READBITS,R2C_REPLAY_TOKENS,R2C_MATCH_CALLS,R2C_MATCH_BYTES);
    printf("R2C %s framing raw_blocks=%llu raw_bytes=%llu comp_blocks=%llu\\n",
        label,R2C_RAW_BLOCKS,R2C_RAW_BYTES,R2C_COMP_BLOCKS);
    printf("R3C %s phases meta=%llu main=%llu npre_meta_sum=%llu npre_main_sum=%llu npre_full=%llu/%llu\\n",
        label,R3C_PH_META,R3C_PH_MAIN,R3C_NPRE_META_SUM,R3C_NPRE_MAIN_SUM,
        R3C_NPRE_META_FULL,R3C_NPRE_MAIN_FULL);
    printf("R3C %s lanes_parse calls=%llu bytes=%llu\\n",label,
        R3C_LP_CALLS,R3C_LP_BYTES);
    printf("R3C %s lit bytes=%llu fill=%llu ptr=%llu ssb=%llu capstop=%llu\\n",
        label,R3C_LIT_BYTES,R3C_LIT_FILL,R3C_LIT_PTR,R3C_LIT_SSB,
        R3C_LIT_CAPSTOP);
    printf("R3C %s match d16=%llu n16=%llu neonB=%llu dlt16B=%llu\\n",label,
        R3C_M_D16,R3C_M_N16,R3C_M_NEONB,R3C_M_DLT16B);
    printf("R3C %s mhist nlo8=%llu/%llu n815=%llu/%llu n16B=%llu dlo8B=%llu d815B=%llu wordokB=%llu d1B=%llu\\n",
        label,R3C_M_NLO8,R3C_M_NLO8B,R3C_M_N815,R3C_M_N815B,R3C_M_N16B,
        R3C_M_DLO8B,R3C_M_D815B,R3C_M_WORDOKB,R3C_M_D1B);
    printf("R3C %s fast u32=%llu b3=%llu edge=%llu null=%llu\\n",label,
        R3C_FAST_U32,R3C_FAST_B3,R3C_FAST_EDGE,R3C_FAST_NULL);
    for(i=0;i<R3C_NROWS;i++)
        printf("R3R %s sub=%llu si=%llu n=%llu used=%llu mun=%llu mch=%llu nun=%llu nch=%llu phm=%llu phn=%llu\\n",
            label,i,R3C_ROW_SI[i],R3C_ROW_N[i],R3C_ROW_USED[i],
            R3C_ROW_MUN[i],R3C_ROW_MCH[i],R3C_ROW_NUN[i],R3C_ROW_NCH[i],
            R3C_ROW_PHM[i],R3C_ROW_PHN[i]);
    for(i=0;i<R3C_NBLK;i++){
        unsigned long long se = (i+1<R3C_NBLK)?R3C_BLK_SYM[i+1]:
            (R2C_SYM_UN[0]+R2C_SYM_CH[0]+R2C_SYM_UN[1]+R2C_SYM_CH[1]);
        unsigned long long me = (i+1<R3C_NBLK)?R3C_BLK_MATCH[i+1]:R2C_MATCH_BYTES;
        unsigned long long te = (i+1<R3C_NBLK)?R3C_BLK_TOK[i+1]:R2C_REPLAY_TOKENS;
        printf("R3B %s blk=%llu ds=%llu syms=%llu matchB=%llu toks=%llu\\n",
            label,i,R3C_BLK_DS[i],se-R3C_BLK_SYM[i],me-R3C_BLK_MATCH[i],
            te-R3C_BLK_TOK[i]);
    }
}
'''

EDITS = []
def ins(anchor, add, after=True):
    EDITS.append((anchor, add, after))

ins('#include "lzmesh.h"', "\n" + HDR, after=True)
# substream entry (after NULL guard): flush prev row, count, open new
ins("    if (lanes == NULL || out == NULL || count == (uint32_t)0) {\n"
    "        return LZ_U3_FAIL;\n    }",
    "\n    r3c_sub_flush(); R2C_SUBSTREAMS++; R2C_SUB_COUNT += count; r3c_sub_open();")
# si capture at caller
ins("            if (lz_u6h_substream(lanes, ss[si].n, buf) != LZ_U3_OK) {",
    "            R2C_SUB_SI[si]++; R3C_PREV_SI = R3C_CUR_SI; "
    "R3C_PREV_N = R3C_CUR_N; R3C_CUR_SI = (unsigned long long)si; "
    "R3C_CUR_N = (unsigned long long)ss[si].n;\n", after=False)
# R2 subused (once per substream, at main checked-tail loop)
ins("    for (; i < count; i++) {",
    "    R2C_SUB_USED += used;\n", after=False)
# TAG + phase counters at reguard-loop npre lines (decv2-era text)
ins("        size_t npre = (size_t)used - (size_t)i;",
    "        R2C_TAG = 0; R3C_PH_META++; R3C_SUB_USED_CUR = used;\n",
    after=False)
ins("        size_t npre = (size_t)count - (size_t)i;",
    "        R2C_TAG = 1; R3C_PH_MAIN++;\n", after=False)
# npre sums + FULL (guard covered whole remainder) per phase
ins("        for (k = 0; k < 8; k++) {\n"
    "            size_t lim = (size_t)k + (size_t)8 *\n"
    "                lz_u6h_unchecked_budget(lp[k], bpos[k], cap_bits[k],\n"
    "                                        cap_bytes[k], (uint32_t)5,\n"
    "                                        (uint32_t)4);\n"
    "            if (lim < npre) {\n"
    "                npre = lim;\n"
    "            }\n"
    "        }\n"
    "        nrounds = npre / (size_t)8;",
    "\n        R3C_NPRE_META_SUM += npre; "
    "if (npre == (size_t)used - (size_t)i) R3C_NPRE_META_FULL++;")
ins("        for (k = 0; k < 8; k++) {\n"
    "            size_t lim = (size_t)k + (size_t)8 *\n"
    "                lz_u6h_unchecked_budget(lp[k], bpos[k], cap_bits[k],\n"
    "                                        cap_bytes[k], (uint32_t)10,\n"
    "                                        (uint32_t)4);\n"
    "            if (lim < npre) {\n"
    "                npre = lim;\n"
    "            }\n"
    "        }\n"
    "        nrounds = npre / (size_t)8;",
    "\n        R3C_NPRE_MAIN_SUM += npre; "
    "if (npre == (size_t)count - (size_t)i) R3C_NPRE_MAIN_FULL++;")
# checked sym success (fast fn)
ins("    if (pos + (size_t)len > cap_bits) {\n"
    "        return LZ_U3_FAIL;\n"
    "    }\n"
    "    *bpos = pos + (size_t)len;",
    "\n    R2C_SYM_CH[R2C_TAG]++; R2C_LEN[R2C_TAG][len]++; "
    "R2C_BITS[R2C_TAG] += len;")
# unchecked sym success (unchecked32 fn)
ins("    uint32_t e = tab[(w >> sh) & mask];\n"
    "    uint32_t len = e >> 8;\n"
    "    if (len == (uint32_t)0 || len > maxlen) {\n"
    "        return LZ_U3_FAIL;\n"
    "    }\n"
    "    *bpos = pos + (size_t)len;",
    "\n    R2C_SYM_UN[R2C_TAG]++; R2C_LEN[R2C_TAG][len]++; "
    "R2C_BITS[R2C_TAG] += len;")
# lane counters: unrolled rounds
for k in range(8):
    ins("LZ_U6H_DEC(q%d, c%d, meta_tab, (uint32_t)5, (uint32_t)0x1F);" % (k, k),
        " R2C_LANE[0][%d]++;" % k)
    ins("LZ_U6H_DEC(q%d, c%d, main_tab, (uint32_t)10, (uint32_t)0x3FF);" % (k, k),
        " R2C_LANE[1][%d]++;" % k)
# lane counters: checked tails
ins("                                   &bpos[li], meta_tab, (uint32_t)5,\n"
    "                                   &v) != LZ_U3_OK) {\n"
    "            lz_u6h_sync_bitpos(lanes, bpos);\n"
    "            return LZ_U3_FAIL;\n"
    "        }",
    "\n        R2C_LANE[0][li]++;")
ins("                                   &bpos[li], main_tab, (uint32_t)10,\n"
    "                                   &v) != LZ_U3_OK) {\n"
    "            lz_u6h_sync_bitpos(lanes, bpos);\n"
    "            return LZ_U3_FAIL;\n"
    "        }",
    "\n        R2C_LANE[1][li]++;")
# build counters
ins("    if (lengths == NULL || tab == NULL || nsym == (uint32_t)0 ||",
    "    if (nsym == (uint32_t)11) R2C_BUILD_META++; else R2C_BUILD_MAIN++;\n",
    after=False)
ins("    for (i = (uint32_t)0; i < tab_n; i++) {\n"
    "        tab[i] = (uint16_t)0;\n"
    "    }",
    "\n    R2C_BUILD_FILL += tab_n;")
ins("        for (i = (uint32_t)0; i < tab_n; i++) {\n"
    "            tab[i] = (uint16_t)(((uint32_t)1 << 8) | single_sym);\n"
    "        }",
    "\n        R2C_BUILD_FILL += tab_n;")
ins("                tab[idx] = (uint16_t)((len << 8) | s);",
    "\n                R2C_BUILD_SCATTER++;")
# read_bits header
ins("        if (lz_u6h_read_bits(&lanes->l[0], (uint32_t)3, &v) != LZ_U3_OK) {",
    "        R2C_READBITS++;\n", after=False)
ins("    if (lz_u6h_read_bits(&lanes->l[0], (uint32_t)32, &bitmap) != LZ_U3_OK) {",
    "    R2C_READBITS++;\n", after=False)
# lanes_parse (R3)
ins("    if (bs == NULL || lanes == NULL || bs_len == (uint32_t)0) {",
    "    R3C_LP_CALLS++; R3C_LP_BYTES += bs_len;\n", after=False)
# match copy + chunk mix (R2+R3)
ins("static void lz_u3_match_copy(uint8_t *dst, size_t w, uint32_t d, size_t n) {",
    "\n    R2C_MATCH_CALLS++; R2C_MATCH_BYTES += n;\n"
    "    if (d >= (uint32_t)16) R3C_M_D16++; else R3C_M_DLT16B += n;\n"
    "    if (n >= (size_t)16) { R3C_M_N16++; R3C_M_N16B += n; }\n"
    "    else if (n >= (size_t)8) { R3C_M_N815++; R3C_M_N815B += n; }\n"
    "    else { R3C_M_NLO8++; R3C_M_NLO8B += n; }\n"
    "    if (d < (uint32_t)8) R3C_M_DLO8B += n;\n"
    "    else if (d < (uint32_t)16) R3C_M_D815B += n;\n"
    "    if (d == (uint32_t)1) R3C_M_D1B += n;\n"
    "    if (d >= (uint32_t)8 && n >= (size_t)8) R3C_M_WORDOKB += n;\n"
    "    if (d >= (uint32_t)16 && n >= (size_t)16) R3C_M_NEONB += (n & ~((size_t)15));")
# replay tokens (R2)
ins("    *out_n = (size_t)0;",
    "    R2C_REPLAY_TOKENS += ss[0].n;\n", after=False)
# lit bytes by leg (R3)
ins("        lit_used += (uint32_t)take;",
    "        R3C_LIT_BYTES += take; "
    "if (lit_mode == (uint32_t)1) R3C_LIT_FILL += take; "
    "else if (lit_p != NULL) R3C_LIT_PTR += take; "
    "else R3C_LIT_SSB += take;\n", after=False)
# cap-stop lit leg (R3)
ins("            *out_n = room;\n"
    "            *cap_hit = 1;\n"
    "            return LZ_U3_OK;\n"
    "        }\n"
    "        /* P2-bitio: direct lit copy (bounds verified above). */",
    "            R3C_LIT_BYTES += nn; R3C_LIT_CAPSTOP += nn;\n", after=False)
# fast-path legs (R3)
ins("            b0 = lz_u3_mc_ld32(p + byte_off);",
    " R3C_FAST_U32++;")
ins("        } else if (byte_off + (size_t)2 < cap_bytes) {",
    "\n            R3C_FAST_B3++;")
ins("            b0 = (byte_off < cap_bytes) ? (uint32_t)p[byte_off] : (uint32_t)0;",
    "            R3C_FAST_EDGE++;\n", after=False)
ins("    if (p == NULL || pos >= cap_bits) {",
    "    if (p == NULL) R3C_FAST_NULL++;\n", after=False)
# RAW framing (R2)
ins("            lz_u1_move(dst + written, src + pos + (size_t)LZ_U1_RAW_HDR,\n"
    "                       take);",
    "\n            R2C_RAW_BLOCKS++; R2C_RAW_BYTES += take;")
# COMP framing + per-block snapshot (R2+R3)
ins("            got = lz_u3_comp_block(dst, written, dst_capacity - written,",
    "            R2C_COMP_BLOCKS++; r3c_blk_open((unsigned long long)ds);\n",
    after=False)

def main():
    t = open(SRC).read()
    for anchor, add, after in EDITS:
        n = t.count(anchor)
        if n != 1:
            print("ANCHOR x%d: %r" % (n, anchor[:80]))
            sys.exit(1)
        t = t.replace(anchor, (anchor + add) if after else (add + anchor))
    open(DST, "w").write(t)
    print("wrote %s (%d edits)" % (DST, len(EDITS)))

if __name__ == "__main__":
    main()
