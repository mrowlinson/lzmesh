#!/usr/bin/env python3
"""cov-parse.py: per-flavor L0 execution counts from llvm-cov export JSON.

Reports: function execution counts for locus fns + max region-exec on the two
m8 loop lines (9452/9477). Usage: cov-parse.py <export.json> <label>
"""
import json
import sys

FNS = ("lzmesh_r2_emit_write", "lzmesh_u35_acc_put", "lzmesh_u35_acc_put_fast",
       "lzmesh_u35_acc_put_l0", "lzmesh_u35_acc_put_huff",
       "lzmesh_u35_acc_put_slow", "lzmesh_u35_acc_flush", "lzmesh_u35_lengths",
       "lzmesh_u35_emit_inner", "lzmesh_u35_emit")


def main(path, label):
    with open(path) as f:
        data = json.load(f)
    fns = {}
    loop_exec = {}
    for mod in data.get("data", []):
        for fn in mod.get("functions", []):
            name = fn.get("name", "").split(":")[-1]
            if name not in FNS:
                continue
            fns[name] = fn.get("count", 0)
            for reg in fn.get("regions", []):
                # [line_s,col_s,line_e,col_e,exec_count,...]
                if len(reg) >= 5 and reg[0] in (9452, 9477):
                    loop_exec[reg[0]] = max(loop_exec.get(reg[0], 0), reg[4])
    print(f"== {label}")
    for name in FNS:
        if name in fns:
            print(f"fn\t{name}\t{fns[name]}")
    for ln in (9452, 9477):
        print(f"loop-line\t{ln}\t{loop_exec.get(ln, 'unseen')}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
