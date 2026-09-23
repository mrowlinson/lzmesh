#!/usr/bin/env python3
"""oracle_cache_run — pre-compute ALL Apple oracle outputs for full battery.

Reads: batterycorpus generator + manifest (regen inputs, assert shas).
Writes (this dir only): e00.zip e01.zip e05.zip e09.zip (all oracle
outputs, deflated), manifest.json (per-cell records + census), run.log.

Per cell (input x level): input-sha, level, output-sha, output size,
dec-ok (Apple decode roundtrips byte-exact).
"""
import collections
import hashlib
import json
import os
import sys
import time
import zipfile

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/batterycorpus")
sys.path.insert(0, HERE)
import gen_corpus as gc  # noqa: E402
import corpus_adapter as ca  # noqa: E402
import oracle_harness as oh  # noqa: E402

CORPUS = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/batterycorpus"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    t0 = time.time()
    man = ca.load_manifest(os.path.join(CORPUS, "manifest.json"))
    assert man["version"] == "batterycorpus-v1"
    recs = man["inputs"]
    print(f"inputs={len(recs)} levels={[oh.level_name(a) for a in oh.levels()]}",
          flush=True)

    zips = {a: zipfile.ZipFile(os.path.join(HERE, oh.level_name(a) + ".zip"),
                               "w", zipfile.ZIP_DEFLATED, compresslevel=1)
            for a in oh.levels()}
    cells = []
    n_enc_fail = n_dec_fail = n_mismatch = n_insha = 0
    out_bytes = collections.Counter()
    in_bytes = 0
    # MOK census: block-kind + footer0 (mode/flags word) histograms
    mok_kind = collections.Counter()      # (level, kind) -> n
    mok_f0 = collections.Counter()        # (level, footer0) -> n
    mok_mode = collections.Counter()      # (level, footer0&3) -> n
    mok_multi = []                        # non-single-block streams
    mok_badtail = []                      # trailing != 0

    for idx, rec in enumerate(recs):
        data = ca.regen(rec)
        ish = sha(data)
        if ish != rec["sha256"] or len(data) != rec["bytes"]:
            n_insha += 1
            continue
        in_bytes += len(data)
        iid = rec["id"]
        for alg in oh.levels():
            lv = oh.level_name(alg)
            blob = oh.apple_encode(data, alg)
            if blob is None:
                n_enc_fail += 1
                cells.append([iid, lv, ish, None, -1, False, "enc-fail"])
                continue
            osh = sha(blob)
            out_bytes[lv] += len(blob)
            blocks, trailing = oh.walk(blob)
            kinds = tuple(b[0] for b in blocks)
            for kind, _ds, f0 in blocks:
                mok_kind[(lv, kind)] += 1
                if f0 is not None:
                    mok_f0[(lv, f0)] += 1
                    mok_mode[(lv, f0 & 3)] += 1
            if not (len(blocks) == 2 and blocks[1][0] == "end"
                    or len(blocks) == 1 and blocks[0][0] == "end"):
                mok_multi.append([iid, lv, len(blob), kinds])
            if trailing != 0:
                mok_badtail.append([iid, lv, len(blob), trailing])
            rt = oh.apple_decode(blob, alg, len(data))
            if rt is None:
                n_dec_fail += 1
                ok, note = False, "dec-fail"
            elif rt != data:
                n_mismatch += 1
                ok, note = False, "roundtrip-mismatch"
            else:
                ok, note = True, ""
            zips[alg].writestr(f"{iid}.{lv}.bin", blob)
            cells.append([iid, lv, ish, osh, len(blob), ok, note])
        if (idx + 1) % 2000 == 0:
            print(f"  ...{idx+1}/{len(recs)} {time.time()-t0:.0f}s", flush=True)
    for z in zips.values():
        z.close()

    # adv decode bonus: Apple-decode 45 forged vectors at all levels
    adv_rows = []
    big = b"\0" * 0  # placeholder
    for rec in man["adversarial"]:
        with open(os.path.join(CORPUS, rec["file"]), "rb") as f:
            blob = f.read()
        row = {"id": rec["id"], "expect": rec["expect"], "bytes": len(blob),
               "levels": {}}
        for alg in oh.levels():
            lv = oh.level_name(alg)
            # dst slack: 16MiB+64 covers s313-control legit output
            import ctypes
            lib = ctypes.CDLL("/usr/lib/libcompression.dylib")
            lib.compression_decode_buffer.argtypes = [
                ctypes.c_char_p, ctypes.c_size_t, ctypes.c_char_p,
                ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
            lib.compression_decode_buffer.restype = ctypes.c_size_t
            dst_n = 16777216 + 64
            dst = ctypes.create_string_buffer(dst_n)
            got = lib.compression_decode_buffer(dst, dst_n, blob, len(blob),
                                                None, alg)
            if got > 0:
                out = bytes(dst.raw[:got])
                row["levels"][lv] = {"st": "ok", "out": got,
                                     "sha12": sha(out)[:12]}
            else:
                row["levels"][lv] = {"st": "refused", "out": 0}
        adv_rows.append(row)

    out_manifest = {
        "version": "oraclecache-v1",
        "oracle": {"lib": "/usr/lib/libcompression.dylib",
                   "api": "compression_encode_buffer/compression_decode_buffer",
                   "algorithms": {oh.level_name(a): hex(a)
                                  for a in oh.levels()}},
        "corpus": {"version": man["version"], "domain": man["domain"],
                   "inputs": len(recs), "per_seed_sha": [p["sha256"] for p in
                                                         man["per_seed"]]},
        "store_policy": ("all oracle outputs stored, deflate-compressed, "
                         "one zip per level (e00/e01/e05/e09.zip); entry "
                         "{input_id}.{level}.bin. repro recipe: "
                         "oracle_harness.apple_encode(corpus regen) — "
                         "encoder verified deterministic, S3.13 anchor "
                         "reproduces spec bytes at e01/e05/e09."),
        "counts": {"cells": len(cells), "inputs": len(recs),
                   "levels": len(oh.levels()), "input_bytes": in_bytes,
                   "output_bytes": dict(out_bytes),
                   "enc_fail": n_enc_fail, "dec_fail": n_dec_fail,
                   "mismatch": n_mismatch, "input_sha_fail": n_insha},
        "mok_census": {
            "block_kind": {f"{lv}/{k}": n
                           for (lv, k), n in sorted(mok_kind.items())},
            "footer0": {f"{lv}/{f0}": n
                        for (lv, f0), n in sorted(mok_f0.items())},
            "mode_low2": {f"{lv}/m{m}": n
                          for (lv, m), n in sorted(mok_mode.items())},
            "multi_block": mok_multi,
            "bad_trailing": mok_badtail},
        "adv_decode": adv_rows,
        # per-cell: [input_id, level, input_sha, output_sha, out_size,
        #            dec_ok, note]
        "cells": cells,
        "elapsed_s": round(time.time() - t0, 1),
    }
    mp = os.path.join(HERE, "manifest.json")
    with open(mp, "w") as f:
        json.dump(out_manifest, f, indent=0)
    wall = time.time() - t0
    print(f"DONE cells={len(cells)} wall={wall:.0f}s out={dict(out_bytes)} "
          f"enc_fail={n_enc_fail} dec_fail={n_dec_fail} "
          f"mismatch={n_mismatch} insha_fail={n_insha}")
    print(f"multi={len(mok_multi)} badtail={len(mok_badtail)} "
          f"f0vals={len(mok_f0)} manifest={os.path.getsize(mp)}B")


if __name__ == "__main__":
    main()
