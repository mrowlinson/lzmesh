"""determ.py — (b) each miss cell re-encoded 10x, stability."""
import os
import c7lib

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "work")

# 7 miss cells: (seed,S)
MISSES = [(100,38),(101,38),(102,38),(103,38),(100,41),(102,41),(103,41)]

for seed, S in MISSES:
    name = f"s{seed}_S{S}"
    bin_path = os.path.join(WORK, name + ".bin")
    # bin already exists from run32; regen if missing
    if not os.path.exists(bin_path):
        with open(bin_path, "wb") as f:
            f.write(c7lib.gen_input(seed, S))
    e05_shas = set()
    e05_encs = set()
    e01_shas = set()
    e01_encs = set()
    for i in range(10):
        for algo in ("e05", "e01"):
            lz_path = os.path.join(WORK, f"{name}.{algo}.det{i}.lz")
            r = c7lib.run_enc(algo, bin_path, lz_path)
            with open(lz_path, "rb") as f:
                lz = f.read()
            sha = c7lib.sha256_bytes(lz)
            tag = lz[0]
            if algo == "e05":
                e05_shas.add(sha); e05_encs.add(r["enc"])
            else:
                e01_shas.add(sha); e01_encs.add(r["enc"])
            if i == 0:
                first_tag = tag
    stable_e05 = len(e05_shas) == 1 and len(e05_encs) == 1
    stable_e01 = len(e01_shas) == 1 and len(e01_encs) == 1
    # verdict stability: tag of first vs all? enc sizes stable implies verdict stable (RAW 8198 vs COMP ~819x)
    print(f"s{seed} S{S}: e05 stable={stable_e05} encs={sorted(e05_encs)} shas={len(e05_shas)} | "
          f"e01 stable={stable_e01} encs={sorted(e01_encs)} shas={len(e01_shas)} | "
          f"verdict_stable={stable_e05 and stable_e01}")
print("done (b)")
