"""run32.py — reproduce COMPRAW6 32 cells (e05+e01), own harness."""
import os
import c7lib

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "work")
os.makedirs(WORK, exist_ok=True)

SEEDS = (100, 101, 102, 103)
SIZES = (38, 39, 40, 41, 42, 46, 47, 48)

def one(seed, S):
    name = f"s{seed}_S{S}"
    bin_path = os.path.join(WORK, name + ".bin")
    buf = c7lib.gen_input(seed, S)
    with open(bin_path, "wb") as f:
        f.write(buf)
    iend = 2000 + S
    # scan (for trig count)
    cands = c7lib.scan_3mers(buf)
    shape = [c for c in cands if c["ml"] == 3 and c["backext"] == 0]
    down = [c for c in shape if c["dst"] >= iend]
    res = {}
    for algo in ("e05", "e01"):
        lz_path = os.path.join(WORK, f"{name}.{algo}.lz")
        r = c7lib.run_enc(algo, bin_path, lz_path)
        with open(lz_path, "rb") as f:
            lz = f.read()
        sha = c7lib.sha256_bytes(lz)
        tag = lz[0] if len(lz) else -1
        blocks, raw_sum, walk_ok, tags = c7lib.block_walk(lz)
        foot = c7lib.parse_comp_footer(lz) if tag == 0x01 else None
        res[algo] = {
            "enc": r["enc"], "dec": r["dec"], "match": r["match"],
            "enc_scratch": r["enc_scratch"], "dec_scratch": r["dec_scratch"],
            "sha": sha, "tag": tag, "blocks": blocks,
            "raw_sum": raw_sum, "walk": walk_ok, "foot": foot,
        }
    same = (res["e05"]["sha"] == res["e01"]["sha"])
    return {
        "seed": seed, "S": S, "iend": iend, "mod6": iend % 6,
        "down_n": len(down), "down": down,
        "e05": res["e05"], "e01": res["e01"], "same": same,
    }

rows = []
for seed in SEEDS:
    for S in SIZES:
        r = one(seed, S)
        rows.append(r)
        f = r["e05"]["foot"]
        fs = ""
        if f:
            fs = f" T{f['token_count']} L{f['length_count']} lit{f['literal_count']} d{f['distance_count']} fl{f['flags']:04x}"
        print(f"s{r['seed']} S{r['S']} end{r['iend']}%6={r['mod6']} down{r['down_n']} | "
              f"e05 {r['e05']['enc']} tag{r['e05']['tag']:02x} {r['e05']['sha'][:8]} m{r['e05']['match']} w{int(r['e05']['walk'])} b{r['e05']['blocks']}{fs} | "
              f"e01 {r['e01']['enc']} tag{r['e01']['tag']:02x} {r['e01']['sha'][:8]} | same={int(r['same'])}")
# summary
import json
with open(os.path.join(HERE, "RUN32.json"), "w") as f:
    # foot dicts JSON-safe; convert
    json.dump(rows, f, indent=1)
print("wrote RUN32.json")
