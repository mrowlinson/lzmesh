import random, subprocess, os, concurrent.futures, json
# gap3ceil2: scan wide for litf3-final seeds, then strict ceilings + full prestate.
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
GAP3 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/gap3_cli"
def gen_sparse(rng, size):
    b = bytearray(size)
    for _ in range(max(1, size // 64)): b[rng.randrange(size)] = rng.randrange(1, 256)
    return bytes(b)
def enc(sel, raw):
    p = subprocess.run([ORACLE, "enc", format(sel, "x")], input=raw, stdout=subprocess.PIPE, timeout=20)
    return p.stdout
def trace(sel, blob, olen):
    env = dict(os.environ, DECODE_SIZE=str(olen + 1024))
    p = subprocess.run([GAP3, "dec", format(sel, "x")], input=blob, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    return p.returncode, [l for l in p.stderr.decode().splitlines() if l.startswith("G3")]
def dec_o(sel, blob, olen):
    env = dict(os.environ, DECODE_SIZE=str(olen + 1024))
    p = subprocess.run([ORACLE, "dec", format(sel, "x")], input=blob, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    return "ok" if p.returncode == 0 else "ref"
def kvparse(line):
    return dict(kv.split("=") for kv in line.split()[1:] if "=" in kv)
def norm(line):
    # strip len-lookahead (changes with run byte by construction)
    return " ".join(kv for kv in line.split() if not kv.startswith("lb="))
def scan_seed(sd):
    raw = gen_sparse(random.Random(sd), 1000); blob = enc(0xe05, raw)
    rc0, base = trace(0xe05, blob, 1000)
    toks = [l for l in base if l.startswith("G3 ti=")]
    if rc0 != 0 or not toks: return (sd, None)
    kb = kvparse(toks[-1])
    return (sd, kb.get("litf"))
def one_seed(sd):
    raw = gen_sparse(random.Random(sd), 1000); blob = enc(0xe05, raw)
    ds = int.from_bytes(blob[1:5], "little"); bo = int.from_bytes(blob[5:7], "little"); fo = int.from_bytes(blob[7:9], "little")
    rc0, base = trace(0xe05, blob, 1000)
    toks = [l for l in base if l.startswith("G3 ti=")]
    kb = kvparse(toks[-1])
    ntoks = [norm(l) for l in toks]
    runbyte = None
    for pos in range(9, bo):
        for v in (0x00, 0xff):
            mb = bytearray(blob); mb[pos] = v
            rc, lines = trace(0xe05, bytes(mb), 1000)
            lt = [l for l in lines if l.startswith("G3 ti=")]
            if len(lt) != len(toks) or [norm(l) for l in lt[:-1]] != ntoks[:-1]: continue
            k2 = kvparse(lt[-1])
            if (k2.get("litf"), k2.get("sel"), k2.get("lenf")) != (kb.get("litf"), kb.get("sel"), kb.get("lenf")): continue
            if (k2.get("w0"), k2.get("lu0")) != (kb.get("w0"), kb.get("lu0")): continue
            if k2["run"] != kb["run"]:
                runbyte = pos; break
        if runbyte is not None: break
    if runbyte is None: return {"sd": sd, "err": "no-runbyte", "blen": len(blob)}
    clean = []
    for v in range(256):
        mb = bytearray(blob); mb[runbyte] = v
        rc, lines = trace(0xe05, bytes(mb), 1000)
        lt = [l for l in lines if l.startswith("G3 ti=")]
        if len(lt) != len(toks) or [norm(l) for l in lt[:-1]] != ntoks[:-1]: continue
        k2 = kvparse(lt[-1])
        if (k2.get("litf"), k2.get("sel"), k2.get("lenf")) != (kb.get("litf"), kb.get("sel"), kb.get("lenf")): continue
        if (k2.get("w0"), k2.get("lu0")) != (kb.get("w0"), kb.get("lu0")): continue
        so = dec_o(0xe05, bytes(mb), 1000)
        clean.append({"v": v, "run": int(k2["run"]), "take": int(k2["littake"]), "o": so, "fin": lt[-1]})
    okc = [c for c in clean if c["o"] == "ok"]
    if not okc: return {"sd": sd, "err": "no-oracle-accept", "clean_n": len(clean)}
    rmax = max(c["run"] for c in okc); rmin = min(c["run"] for c in okc)
    accset = set(c["run"] for c in okc)
    contiguous = all(r in accset for r in range(rmin, rmax+1))
    return {"sd": sd, "blen": len(blob), "bo": bo, "fo": fo, "gh": base[0],
            "pre": toks[-2] if len(toks) > 1 else None, "fin0": toks[-1],
            "runbyte": runbyte, "orig": blob[runbyte], "clean_n": len(clean),
            "oracle_n": len(okc), "rmin": rmin, "rmax": rmax,
            "take": okc[0]["take"], "contiguous": contiguous,
            "accruns": sorted(accset)}
sds = list(range(4000, 4800))
litf3 = []
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    for sd, lf in ex.map(scan_seed, sds):
        if lf == "3": litf3.append(sd)
print(f"litf3 seeds: {len(litf3)}/{len(sds)}: {litf3[:60]}")
rows = []
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    for r in ex.map(one_seed, litf3):
        rows.append(r)
        if "rmax" in r:
            print(f"sd={r['sd']} R={r['rmax']} rmin={r['rmin']} take={r['take']} O={r['rmax']-r['take']} clean={r['clean_n']} orac={r['oracle_n']} contig={r['contiguous']} rb={r['runbyte']}")
        else:
            print(f"sd={r['sd']} ERR {r.get('err')}")
json.dump(rows, open("gap3ceil2.json", "w"), indent=1)
print("done")
