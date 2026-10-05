#!/usr/bin/env python3
"""flex3-cov-regions.py: fn + REGION-level exec counts from llvm-cov export JSON.

Extends banked cov-parse.py (lanes/r27-r27-memo, git-show): fn counts for
path/locus fns + max region-exec per source-loop line (llvm-cov convention:
region rows [line_s,col_s,line_e,col_e,exec,...], match on line_s).
Lines @R28 base fdd6327ba (port/src/lzmesh_enc.c).
Usage: flex3-cov-regions.py <export.json> <label>
"""
import json
import sys

FNS = ("lzmesh_r2_emit_write", "lzmesh_u35_acc_put", "lzmesh_u35_acc_put_fast",
       "lzmesh_u35_acc_put_l0", "lzmesh_u35_acc_put_huff",
       "lzmesh_u35_acc_put_slow", "lzmesh_u35_acc_flush", "lzmesh_u35_lengths",
       "lzmesh_u35_emit_inner", "lzmesh_u35_emit", "lzmesh_u36_emit",
       "lzmesh_u35_tryq", "lzmesh_u35_rank_assign", "lzmesh_u36m_block_tables",
       "lzmesh_u36m_block", "lzmesh_u36m_want", "lzmesh_u36_want",
       "lzmesh_u36m_emit", "lzmesh_u35m_parse", "lzmesh_u9_is_run",
       "lzmesh_u35_radix_idx", "lzmesh_u35_rank_msort", "lzmesh_s3_huff",
       "lzmesh_s3_huff_ord", "lzmesh_pack1_solve", "lzmesh_qm_meta_build",
       "lzmesh_pack1_canon", "lzmesh_pack1_gather", "lzmesh_pack1_bitmap",
       "lzmesh_pack1_w23")

# line -> region tag (source loop @R28 base)
LINES = {
    # tryq fixed + V2d
    8725: "tryq.unsym256", 8733: "tryq.qfreq256", 8746: "tryq.mx256",
    8766: "tryq.mfreqU", 8772: "tryq.nz11", 8806: "tryq.mbitsU",
    8808: "tryq.fbits256", 8821: "V2d.m8", 8839: "V2d.tail",
    # lengths hist
    8896: "hist.sca.zero256", 8898: "hist.sca.n", 8901: "hist.4lane.zero256",
    8909: "hist.4lane.m4", 8915: "hist.tail", 8917: "hist.combine256",
    8921: "hist.u10.256", 8931: "hist.copy256", 8936: "hist.copym11",
    8940: "hist.copybitc8",
    # r2 emit
    9384: "r2.payload8", 9398: "r2.lenC", 9403: "r2.laneinit8",
    9419: "r2.mlens11", 9424: "r2.bitmap32", 9436: "r2.metaUsed",
    9452: "r2.stock.m8", 9470: "r2.stock.tail", 9475: "r2.ctab256",
    9477: "r2.m8", 9494: "r2.tail", 9499: "r2.flush8", 9501: "r2.guard8",
    9512: "r2.pads8", 9526: "r2.idxsz",
    # rank/sort/solve/huff/qm/canon/gather/bitmap
    8489: "rank.cnt11", 8491: "rank.scan256", 8510: "rank.nfreq256",
    8512: "rank.revN2", 8522: "rank.L10", 8524: "rank.assignN",
    8394: "radix.initN", 8406: "radix.pass", 8409: "radix.zero256",
    8411: "radix.countN", 8413: "radix.prefix256", 8417: "radix.scatterN",
    8429: "radix.copyN", 8448: "msort.w", 8449: "msort.i",
    8456: "msort.merge", 8465: "msort.tailx", 8467: "msort.taily",
    8477: "msort.copyN",
    15351: "s3.scanN", 15356: "s3.gatherN", 15365: "s3.ordN",
    15381: "s3.insN", 15384: "s3.insWhile", 15391: "s3.init512",
    15397: "s3.leafN", 15404: "s3.queue", 15437: "s3.depthN",
    15440: "s3.depthWhile",
    7142: "solve.initN", 7154: "solve.copyN", 7163: "solve.lv",
    7166: "solve.pairN", 7177: "solve.adjN", 7186: "solve.nxtN",
    7202: "solve.ndA", 7204: "solve.ndB", 7213: "solve.takeK",
    7219: "solve.whileN", 7226: "solve.finN", 7231: "solve.lensN",
    7241: "solve.outN", 7259: "solve.fixN", 7275: "solve.forever",
    6996: "canon.symN", 7000: "canon.lenM", 7001: "canon.symM",
    7310: "bm.g32", 7311: "bm.j8", 7331: "gath.g32", 7334: "gath.j8",
    7343: "gath.whileN",
    8556: "qm.zero11", 8558: "qm.scan11", 8566: "qm.insN", 8569: "qm.insWhile",
    8580: "qm.iter32", 8590: "qm.sumN", 8592: "qm.huff2q", 8645: "qm.mergeQ",
    8663: "qm.init272", 8666: "qm.depthNd", 8689: "qm.lensN",
}


def main(path, label):
    with open(path) as f:
        data = json.load(f)
    fns = {}
    loops = {}
    for mod in data.get("data", []):
        for fn in mod.get("functions", []):
            name = fn.get("name", "").split(":")[-1]
            if name not in FNS:
                continue
            fns[name] = fn.get("count", 0)
            for reg in fn.get("regions", []):
                if len(reg) >= 5 and reg[0] in LINES:
                    loops[reg[0]] = max(loops.get(reg[0], 0), reg[4])
    print(f"== {label}")
    for name in FNS:
        if name in fns:
            print(f"fn\t{name}\t{fns[name]}")
    for ln in sorted(LINES):
        print(f"region\t{ln}\t{LINES[ln]}\t{loops.get(ln, 'unseen')}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
