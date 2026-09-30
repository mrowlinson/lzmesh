#!/usr/bin/env python3
"""P18-pack count beds: B-SPLITGATE (split arm census+timers) + B-HUF (measure
gates, alleq, g1, sb) + B-EMIT (acc n-dist, sbstash hit/fb).
Usage: bed_p18_pack.py <lzmesh_enc.c>  (patches in place; asserts anchors).
Behavior-null: counters + stderr destructor dump only. Bed build never ships.
Base: 26dd545a (line numbers pinned to it).
"""
import sys

HDR = '''
/* P18-PACK BED (counts+timers; behavior-null; bed build only, never ships). */
#include <time.h>
static unsigned long long bed_now(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (unsigned long long)ts.tv_sec * 1000000000ULL + (unsigned long long)ts.tv_nsec;
}
static unsigned long long bed_sp_c[12], bed_sp_nreal, bed_sp_iters;
static unsigned long long bed_sp_arms, bed_sp_litcut, bed_sp_spcuts;
static unsigned long long bed_sp_tokcut, bed_sp_smallrem, bed_sp_rem0;
static unsigned long long bed_sp_tailrem, bed_sp_lastit, bed_sp_gate;
static unsigned long long bed_sp_blkchg, bed_sp_prevblk;
static unsigned long long bed_sp_sea5, bed_sp_sea1, bed_sp_sea9, bed_sp_yf;
static unsigned long long bed_sp_cutB, bed_sp_cutM, bed_sp_cutS, bed_sp_cuttaken;
static unsigned long long bed_sp_fillns, bed_sp_loopns, bed_sp_armsns, bed_sp_totalns;
static unsigned long long bed_sp_t0, bed_lt0, bed_f0, bed_sp_at0;
static int bed_sp_on, bed_sp_inarms;
static void bed_sp_entry(int level, int f1mid, unsigned long long nreal) {
    int li = level == 9 ? 3 : (level == 5 ? 2 : (level == 1 ? 1 : 0));
    int fi = f1mid < 0 ? 0 : (f1mid > 2 ? 2 : f1mid);
    bed_sp_on = 1; bed_sp_prevblk = 0;
    bed_sp_c[li * 3 + fi]++;
    bed_sp_nreal += nreal;
    bed_sp_t0 = bed_now();
}
static unsigned long long bed_hm_calls, bed_hm_ok;
static unsigned long long bed_hm_e_null, bed_hm_e_len, bed_hm_e_se;
static unsigned long long bed_hm_e_nomode, bed_hm_e_bo, bed_hm_e_slot;
static unsigned long long bed_hm_e_pay, bed_hm_e_idx, bed_hm_e_fo;
static unsigned long long bed_hm_e_gate, bed_hm_e_tier, bed_hm_e_first, bed_hm_e_b1;
static unsigned long long bed_hm_alleqit, bed_hm_alleq, bed_hm_n10;
static unsigned long long bed_g1_calls, bed_g1_nsum, bed_g1_fail, bed_g1_pack0;
static unsigned long long bed_mode2;
static unsigned long long bed_sbb_calls, bed_sbb_bytes, bed_sbb_store;
static unsigned long long bed_mtakes, bed_etakes, bed_sbb_hit, bed_sbb_fb;
static unsigned long long bed_acc_calls, bed_acc_n0, bed_acc_n4, bed_acc_n10;
static unsigned long long bed_acc_n32, bed_acc_nx, bed_acc_flush, bed_acc_room;
static unsigned long long bed_posfail;
__attribute__((destructor)) static void bed_p18_dump(void) {
    fprintf(stderr, "BED-P18 spc=%llu,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%llu"
            " nreal=%llu/iters=%llu/arms=%llu/litcut=%llu/spcuts=%llu"
            " tokcut=%llu/smallrem=%llu/rem0=%llu/tailrem=%llu/lastit=%llu"
            " gate=%llu/blkchg=%llu/sea=%llu,%llu,%llu/yf=%llu"
            " cut=%llu,%llu,%llu/taken=%llu"
            " fillns=%llu/loopns=%llu/armsns=%llu/totalns=%llu"
            " hm=%llu/ok=%llu/en=%llu,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%llu"
            " alleqit=%llu/alleq=%llu/n10=%llu"
            " g1=%llu/nsum=%llu/fail=%llu/pack0=%llu/mode2=%llu"
            " sbb=%llu/%llu/store=%llu mt=%llu/et=%llu/hit=%llu/fb=%llu"
            " acc=%llu/n0=%llu/n4=%llu/n10=%llu/n32=%llu/nx=%llu/fl=%llu/room=%llu"
            " posfail=%llu\\n",
            bed_sp_c[0], bed_sp_c[1], bed_sp_c[2], bed_sp_c[3], bed_sp_c[4],
            bed_sp_c[5], bed_sp_c[6], bed_sp_c[7], bed_sp_c[8], bed_sp_c[9],
            bed_sp_c[10], bed_sp_c[11],
            bed_sp_nreal, bed_sp_iters, bed_sp_arms, bed_sp_litcut,
            bed_sp_spcuts, bed_sp_tokcut, bed_sp_smallrem, bed_sp_rem0,
            bed_sp_tailrem, bed_sp_lastit, bed_sp_gate, bed_sp_blkchg,
            bed_sp_sea5, bed_sp_sea1, bed_sp_sea9, bed_sp_yf,
            bed_sp_cutB, bed_sp_cutM, bed_sp_cutS, bed_sp_cuttaken,
            bed_sp_fillns, bed_sp_loopns, bed_sp_armsns, bed_sp_totalns,
            bed_hm_calls, bed_hm_ok, bed_hm_e_null, bed_hm_e_len, bed_hm_e_se,
            bed_hm_e_nomode, bed_hm_e_bo, bed_hm_e_slot, bed_hm_e_pay,
            bed_hm_e_idx, bed_hm_e_fo, bed_hm_e_gate, bed_hm_e_tier,
            bed_hm_e_first, bed_hm_e_b1,
            bed_hm_alleqit, bed_hm_alleq, bed_hm_n10,
            bed_g1_calls, bed_g1_nsum, bed_g1_fail, bed_g1_pack0, bed_mode2,
            bed_sbb_calls, bed_sbb_bytes, bed_sbb_store, bed_mtakes,
            bed_etakes, bed_sbb_hit, bed_sbb_fb,
            bed_acc_calls, bed_acc_n0, bed_acc_n4, bed_acc_n10,
            bed_acc_n32, bed_acc_nx, bed_acc_flush, bed_acc_room,
            bed_posfail);
}
'''

# (lineno1, expects, mode, code)
# modes: HDR-AFTER, PREPEND (new line before), APPEND (new line after),
# EOL (code at end of line; ONLY for braced/plain statements, never unbraced
# if-bodies), REPLACE (whole-line replacement incl original statement).
P = [
    (13, "#include <stdio.h>", "HDR-AFTER", None),
    # acc_put head
    (8956, "uint64_t v;", "APPEND",
     "    bed_acc_calls++; if (n == 0u) bed_acc_n0++; else if (n <= 4u) bed_acc_n4++; else if (n <= 10u) bed_acc_n10++; else if (n == 32u) bed_acc_n32++; else bed_acc_nx++;\n"
     "    if (a->nbits >= 32u) bed_acc_flush++; else if (a->nbits + n < 32u) bed_acc_room++;"),
    # split entry + fill timer
    (15779, "for (i = 0u; i < n_real; i++) {", "PREPEND",
     "    bed_sp_entry(level, f1mid, (unsigned long long)n_real);\n    bed_f0 = bed_now();"),
    (15784, "    }", "APPEND", "    bed_sp_fillns += bed_now() - bed_f0;"),
    (15799, "S = 1u;", "EOL", " bed_lt0 = bed_now();"),
    (15800, "for (i = 0u; i < n_real; i++) {", "APPEND", "        bed_sp_iters++;"),
    (15823, "int firstcut = 1;", "EOL", " bed_sp_arms++; bed_sp_at0 = bed_now(); bed_sp_inarms = 1;"),
    (15865, "litcut = 1;", "EOL", " bed_sp_litcut++;"),
    (15866, "spcuts++;", "EOL", " bed_sp_spcuts++;"),
    (15877, "nwi = toks[i].is_new ? 1 : 0;", "PREPEND",
     "        if (bed_sp_inarms) { bed_sp_armsns += bed_now() - bed_sp_at0; bed_sp_inarms = 0; }"),
    (15901, "if (nb + 1u >= cap) {", "PREPEND", "            bed_sp_tokcut++;"),
    (15923, "if (nb + 1u >= cap) {", "PREPEND", "                bed_sp_smallrem++;"),
    (15954, "if (nb + 1u >= cap) {", "PREPEND", "            bed_sp_rem0++;"),
    (15976, "if (i + 1u != n_real)", "PREPEND", "            bed_sp_tailrem++;"),
    (16000, "uint32_t M = lzmesh_h3_max_for(blk);", "PREPEND", "            bed_sp_lastit++;"),
    (16183, "uint32_t B = lzmesh_u3_budget_for(blk);", "PREPEND",
     "            bed_sp_gate++; bed_sp_blkchg += (blk != bed_sp_prevblk); bed_sp_prevblk = blk;"),
    (16201, "seacut = 1;", "REPLACE", "                { seacut = 1; bed_sp_sea5++; }"),
    (16208, "seacut = 1;", "REPLACE", "                { seacut = 1; bed_sp_sea1++; }"),
    (16221, "seacut = 1;", "REPLACE", "                { seacut = 1; bed_sp_sea9++; }"),
    (16234, "yf++;", "REPLACE", "                { yf++; bed_sp_yf++; }"),
    (16236, "cut = 1;", "EOL", " bed_sp_cutB++;"),
    (16238, "cut = 1;", "EOL", " bed_sp_cutM++;"),
    (16247, "cut = 1;", "EOL", " bed_sp_cutS++;"),
    (16250, "if (nb + 1u >= cap) {", "PREPEND", "            bed_sp_cuttaken++;"),
    (16331, "done:", "APPEND",
     "    if (bed_sp_on) { unsigned long long bed_te = bed_now(); bed_sp_loopns += bed_te - bed_lt0; bed_sp_totalns += bed_te - bed_sp_t0; bed_sp_on = 0; }"),
    (16342, "fail:", "APPEND",
     "    if (bed_sp_on) { unsigned long long bed_te = bed_now(); bed_sp_loopns += bed_te - bed_lt0; bed_sp_totalns += bed_te - bed_sp_t0; bed_sp_on = 0; }"),
    # measure
    (16702, "if (ctx != NULL)", "PREPEND", "    bed_hm_calls++;"),
    (16706, "return 0u;", "REPLACE", "        { bed_hm_e_null++; return 0u; }"),
    (16709, "return 0u;", "REPLACE", "        { bed_hm_e_len++; return 0u; }"),
    (16711, "return 0u;", "REPLACE", "        { bed_hm_e_se++; return 0u; }"),
    (16728, "if (sp[i] != sp[0]) {", "EOL", " bed_hm_alleqit++;"),
    (16734, "mode[s] = 1u;", "EOL", " bed_hm_alleq++;"),
    (16738, "continue;", "REPLACE", "            { bed_hm_n10++; continue; }"),
    (16739, "if (!lzmesh_g1_build(sp, n, &h[s]))", "PREPEND",
     "        bed_g1_calls++; bed_g1_nsum += (unsigned long long)n;"),
    (16740, "continue;", "REPLACE", "            { bed_g1_fail++; continue; }"),
    (16743, "continue;", "REPLACE", "            { bed_g1_pack0++; continue; }"),
    (16744, "mode[s] = 2u;", "EOL", " bed_mode2++;"),
    (16750, "return 0u;", "REPLACE", "        { bed_hm_e_nomode++; return 0u; }"),
    (16762, "return 0u;", "REPLACE", "            { bed_hm_e_bo++; return 0u; }"),
    (16783, "ctx->sbb = (distc == 0u)", "REPLACE", "        { ctx->sbb = (distc == 0u) ? NULL : (uint8_t *)malloc(distc); bed_sbb_calls += (distc != 0u); bed_sbb_bytes += (unsigned long long)distc; }"),
    (16788, "sb = lzmesh_u3_sb_of(toks[t].dist);", "EOL", " bed_mtakes++;"),
    (16790, "ctx->sbb[slot] = (uint8_t)sb;", "REPLACE", "                { ctx->sbb[slot] = (uint8_t)sb; bed_sbb_store++; }"),
    (16796, "return 0u;", "REPLACE", "            { bed_hm_e_slot++; return 0u; }"),
    (16803, "return 0u;", "REPLACE", "        { bed_hm_e_pay++; return 0u; }"),
    (16806, "return 0u;", "REPLACE", "        { bed_hm_e_idx++; return 0u; }"),
    (16809, "return 0u;", "REPLACE", "        { bed_hm_e_fo++; return 0u; }"),
    (16812, "return 0u;", "REPLACE", "        { bed_hm_e_gate++; return 0u; }"),
    (16815, "return 0u;", "REPLACE", "        { bed_hm_e_tier++; return 0u; }"),
    (16817, "return 0u;", "REPLACE", "        { bed_hm_e_first++; return 0u; }"),
    (16823, "return 0u;", "REPLACE", "            { bed_hm_e_b1++; return 0u; }"),
    (16838, "return (size_t)fo + 10u;", "PREPEND", "    bed_hm_ok++;"),
    # emit sstash + takes + posfail
    (16962, "sb = ctx->sbb[slot];", "EOL", " bed_sbb_hit++;"),
    (16968, "lzmesh_u4_dist_split_nc(toks[t].dist, &sb, &low, &suf);", "EOL", " bed_sbb_fb++;"),
    (16972, "lzmesh_u35_put(dst + bo + startb[kk], &pos[kk], suf, sb);", "PREPEND",
     "            bed_etakes++;"),
    (16978, "return 0u;", "REPLACE", "            { bed_posfail++; return 0u; }"),
]


def main():
    path = sys.argv[1]
    with open(path) as f:
        lines = f.readlines()
    for lineno, expects, mode, code in sorted(P, key=lambda e: -e[0]):
        i = lineno - 1
        assert 0 <= i < len(lines), f"line {lineno} out of range"
        assert expects in lines[i], f"line {lineno}: {lines[i]!r} lacks {expects!r}"
        if mode == "HDR-AFTER":
            lines[i] = lines[i] + HDR
        elif mode == "PREPEND":
            lines[i] = code + "\n" + lines[i]
        elif mode == "APPEND":
            lines[i] = lines[i] + code + "\n"
        elif mode == "EOL":
            lines[i] = lines[i].rstrip("\n") + code + "\n"
        elif mode == "REPLACE":
            lines[i] = code + "\n"
        else:
            raise AssertionError(mode)
    with open(path, "w") as f:
        f.writelines(lines)
    print(f"BED-PATCHED {path} edits={len(P)}")


main()
