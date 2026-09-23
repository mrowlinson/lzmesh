#!/usr/bin/env python3
"""Sampled outcome denominators: regen mutants for a pool subset, count
(both-ok-equal, both-refused, asym-either-way, diff, crash). Black-box."""
import base64, json, os, random, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzharness")
from common import Side, sha
from mutators import mutate_layered

O = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec"
oracle = Side(["/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzharness/oracle_probe"])
port = Side([os.path.join(O, "bin/port_cli.frozen")])

pool = []
for line in open(os.path.join(O, "shard00.pool.jsonl")):
    r = json.loads(line)
    pool.append((r["input"], int(r["selector"], 16), r["raw_len"],
                 base64.b64decode(r["stream_b64"])))
sub = pool[::7]  # 40 streams
print("streams", len(sub))
cnt = {"both_ok_equal": 0, "both_ok_DIFF": 0, "both_refused": 0,
       "asym_o_ok_p_ref": 0, "asym_o_ref_p_ok": 0, "crash_timeout": 0}
for iid, sel, raw_len, stream in sub:
    rng = random.Random(hash((iid, sel)) & 0xFFFFFFFF)
    for m in range(48):
        _, mutant = mutate_layered(rng, stream, m, 1)
        o_st, o_out, _ = oracle.run("dec", sel, mutant, dec_size=raw_len)
        p_st, p_out, _ = port.run("dec", sel, mutant, dec_size=raw_len)
        if o_st in ("crash", "timeout") or p_st in ("crash", "timeout"):
            cnt["crash_timeout"] += 1
        elif o_st == "refused" and p_st == "refused":
            cnt["both_refused"] += 1
        elif o_st == "ok" and p_st == "refused":
            cnt["asym_o_ok_p_ref"] += 1
        elif o_st == "refused" and p_st == "ok":
            cnt["asym_o_ref_p_ok"] += 1
        elif sha(o_out) != sha(p_out):
            cnt["both_ok_DIFF"] += 1
        else:
            cnt["both_ok_equal"] += 1
tot = sum(cnt.values())
print("mutants", tot)
for k, v in cnt.items():
    print("  %-16s %5d %5.1f%%" % (k, v, 100.0 * v / tot))
print("extrapolated both-ok-equal over 107520: ~%d" % (cnt["both_ok_equal"] / tot * 107520))
