"""run_a — block-dump forensics sizes 38..48 @P2000 e05."""
import os, struct, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
from c3lib import *

SIZES = [38, 39, 40, 41, 42, 46, 47, 48]
POS = 2000
ALGO = "e05"

rows = []
for sz in SIZES:
    data = island_input(sz, POS, "A")
    tag = f"a_P{POS}_S{sz}"
    r = run_enc(data, ALGO, tag)
    enc = r["enc"]
    kv = r["kv"]
    w = walk(enc)
    nblk = len(w["blocks"])
    verdict = "?"
    detail = ""
    dump_path = os.path.join(ROOT, "dumps", f"{tag}.txt")
    os.makedirs(os.path.join(ROOT, "dumps"), exist_ok=True)
    with open(dump_path, "w") as df:
        df.write(f"cell {tag} algo={ALGO} size={sz} pos={POS}\n")
        df.write(f"harness: {r['log']}\n")
        df.write(f"enc_len={len(enc)} sha8={sha8(enc)} head16={hexs(enc,16)}\n")
        df.write(f"walk ok={w['ok']} nblk={nblk} end={w.get('end')} trailing={w.get('trailing')}\n")
        for i, b in enumerate(w["blocks"]):
            df.write(f" block{i}: {b}\n")
            if b["tag"] == 0x00:
                payload = enc[b["pos"]+5:b["pos"]+5+min(32, b["ds"])]
                df.write(f"  RAW ds={b['ds']} head32={hexs(payload,32)}\n")
                # verbatim check
                verb = enc[b["pos"]+5:b["pos"]+5+b["ds"]] == data[b["pos"]+0:b["pos"]+0] if False else "skip"
            else:
                pc = parse_comp(enc, b)
                df.write(f"  COMP ds={b['ds']} bo={b['bo']} fo={b['fo']} blen={b['len']}\n")
                df.write(f"  footer flags={pc['flags']:#06x} t={pc['tc']} l={pc['lc']} L={pc['litc']} d={pc['dc']} modes={pc['modes']}\n")
                df.write(f"  byr_len={pc['byr_len']} byr_used={pc['byr_used']} bs_len={len(pc['bs'])} bs_hex={hexs(pc['bs'],32)}\n")
                df.write(f"  footer_hex={hexs(pc['footer'],10)} byr_head32={hexs(pc['byr'],32)}\n")
                toks = pc["parts"].get("toks", b"")
                lens = pc["parts"].get("lens", b"")
                if isinstance(toks, bytes):
                    df.write(f"  toks_hex={hexs(toks,len(toks))} lens_hex={hexs(lens,len(lens))}\n")
                    dec, cur = decode_lens(toks, lens)
                    for j, d in enumerate(dec):
                        df.write(f"   tok{j}: {d}\n")
                    df.write(f"  lens_cursor_end={cur}/{len(lens)}\n")
                lits = pc["parts"].get("lits", b"")
                if isinstance(lits, bytes) and len(lits) > 0:
                    df.write(f"  lits_len={len(lits)} lits_sha8={sha8(lits)} lits_head={hexs(lits,16)} lits_tail={hexs(lits[-16:],16)}\n")
                dists = pc["parts"].get("dists", b"")
                if isinstance(dists, bytes) and len(dists) > 0:
                    df.write(f"  dists_hex={hexs(dists,len(dists))}\n")
    # verdict
    if nblk == 1 and w["blocks"][0]["tag"] == 0x00:
        verdict = "R"
        detail = f"enc={len(enc)}"
    elif nblk == 1 and w["blocks"][0]["tag"] == 0x01:
        b = w["blocks"][0]
        pc = parse_comp(enc, b)
        verdict = "C"
        detail = f"enc={len(enc)} fo={b['fo']} t{pc['tc']} l{pc['lc']} L{pc['litc']} d{pc['dc']} f{pc['flags']:#x} bo={b['bo']}"
    else:
        verdict = f"M{nblk}"
        detail = f"enc={len(enc)}"
    print(f"{sz:3d} {verdict} {detail} sha={sha8(enc)} match={kv.get('match')} {r['log']}", flush=True)
    rows.append((sz, verdict, detail, sha8(enc)))

print("DONE_A")
