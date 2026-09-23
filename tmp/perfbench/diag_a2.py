#!/usr/bin/env python3
"""diag_a2 — diagnose identical-stream decode spread (harness dev only)."""
import ctypes
import statistics
import sys
import time

HERE = __import__("os").path.dirname(__import__("os").path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/batterycorpus")
import gen_corpus as gc
from apple_oracle import AppleOracle
from perfbench import build_matrix


def dec_dist(oracle, blob, out_len, warmup, reps):
    blob_buf = ctypes.create_string_buffer(bytes(blob), len(blob) or 1)
    dec_buf = ctypes.create_string_buffer(max(out_len, 1))
    for _ in range(warmup):
        oracle.decode_into(dec_buf, out_len, blob_buf, len(blob))
    ts = []
    for _ in range(reps):
        t0 = time.perf_counter_ns()
        oracle.decode_into(dec_buf, out_len, blob_buf, len(blob))
        ts.append(time.perf_counter_ns() - t0)
    ts.sort()
    return {"min": ts[0], "p10": ts[len(ts) // 10],
            "med": int(statistics.median(ts)), "p90": ts[-len(ts) // 10 - 1],
            "max": ts[-1]}


def main():
    oracle = AppleOracle()
    groups = {}
    for (tag, seed, size, fam, k, level) in build_matrix("all"):
        if size < 1024:
            continue
        groups.setdefault((tag, seed, size, fam, k), {})[level] = True
    print("groups>=1K: %d" % len(groups))
    n_pairs = 0
    for gkey, levels in sorted(groups.items()):
        tag, seed, size, fam, k = gkey
        data = gc.gen_input(seed, size, fam, k)
        blobs = {lv: oracle.encode(data, lv) for lv in (0, 1, 5, 9)}
        by_blob = {}
        for lv, b in blobs.items():
            by_blob.setdefault(b, []).append(lv)
        for b, lvs in by_blob.items():
            if len(lvs) < 2:
                continue
            n_pairs += 1
            dists = {lv: dec_dist(oracle, b, size, 10, 51) for lv in lvs}
            meds = [d["med"] for d in dists.values()]
            mins = [d["min"] for d in dists.values()]
            mskew = (max(meds) - min(meds)) / min(meds) if min(meds) else 0
            nskew = (max(mins) - min(mins)) / min(mins) if min(mins) else 0
            flag = "FAIL25" if mskew > 0.25 else "ok"
            print("%s L%s blob=%dB medskew=%.3f minskew=%.3f %s" % (
                "-".join(map(str, gkey)), lvs, len(b), mskew, nskew, flag))
            if mskew > 0.25:
                for lv in lvs:
                    print("   L%d: %s" % (lv, dists[lv]))
    print("identical pairs: %d" % n_pairs)


if __name__ == "__main__":
    sys.exit(main())
