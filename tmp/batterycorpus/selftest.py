#!/usr/bin/env python3
"""selftest — regen-identity + battery-framework ingest, no codec involved.

1. verify manifest: regenerate every enc input, rehash every adv file,
   compare shas + per-seed aggregates + totals.
2. determinism: 3 seeds regenerated twice -> byte-identical.
3. battery ingest: import scaffold battery.py (read-only, no pycache
   writes outside this dir), run run_cell with loopback adapters over a
   stratified sample (every family x size classes), assert cell schema
   holds (findings are dicts w/ bucket+check, zero CRASH/TIMEOUT on
   loopback). Adv vectors exercised through loopback dec path.
"""

import importlib.util
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import corpus_adapter as ca

BATTERY_PY = ("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/stage6scaf"
              "/battery/battery.py")


def load_battery():
    spec = importlib.util.spec_from_file_location("stage6_battery", BATTERY_PY)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def size_class(n):
    if n == 0:
        return "empty"
    if n < 65:
        return "small"
    if n < 4096:
        return "mid"
    if n < 65536:
        return "large"
    return "xlarge"


def main():
    man = ca.load_manifest()
    assert man["version"] == "batterycorpus-v1", man["version"]
    assert man["seeds"] == 77, man["seeds"]

    # 1. full regen-identity
    ok, errors, stats = ca.verify(man)
    print(f"verify: enc={stats['enc']} ({stats['enc_bytes']} bytes) "
          f"adv={stats['adv']} ({stats['adv_bytes']} bytes)")
    if not ok:
        for e in errors[:20]:
            print("  MISMATCH:", e)
        print("SELFTEST FAIL: regen mismatch")
        return 1
    print("verify: all shas identical")

    # 2. determinism spot check
    import gen_corpus as gc
    for seed in (0, 38, 76):
        for rec in [r for r in man["inputs"] if r["seed"] == seed][:5]:
            a = gc.gen_input(seed, rec["size"], rec["family"], rec["k"])
            b = gc.gen_input(seed, rec["size"], rec["family"], rec["k"])
            assert a == b and len(a) == rec["size"]
    print("determinism: seeds 0/38/76 re-gen byte-identical")

    # 3. battery ingest via loopback cells
    bat = load_battery()
    assert set(man["families"]) == set(gc.FAMILIES)
    # stratified sample: 2 inputs per (family x size-class), cap 200
    buckets = {}
    for rec in man["inputs"]:
        buckets.setdefault((rec["family"], size_class(rec["size"])),
                           []).append(rec)
    sample = []
    for k in sorted(buckets):
        sample += buckets[k][:2]
    sample = sample[:200]
    n_cells = 0
    bad = 0
    fams_seen = set()
    for rec in sample:
        data = ca.regen(rec)
        fams_seen.add(rec["family"])
        for sel in (0xE05, 0xE00):
            found = bat.run_cell(bat.LoopbackSide(), bat.LoopbackSide(),
                                 sel, rec["id"], data)
            n_cells += 1
            for f in found:
                assert {"bucket", "check", "input"} <= set(f), f
                if f["bucket"] in ("CRASH", "TIMEOUT"):
                    bad += 1
                    print("  BAD CELL:", f)
    print(f"ingest: {n_cells} loopback cells over {len(sample)} inputs, "
          f"fams={sorted(fams_seen)}, crash/timeout={bad}")
    if bad or fams_seen != set(gc.FAMILIES):
        print("SELFTEST FAIL: ingest")
        return 1

    # 3b. adv vectors through loopback dec path (shape check only)
    lb = bat.LoopbackSide()
    n_adv = 0
    for aid, blob in ca.iter_adv(man):
        st, _ = lb.run("dec", 0xE05, blob, dec_size=len(blob))
        assert st in ("ok", "refused", "crash", "timeout"), st
        n_adv += 1
    print(f"ingest: {n_adv} adv vectors through dec path, all shaped")

    print("SELFTEST PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
