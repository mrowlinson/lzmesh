import random, subprocess, os
TOK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/tok_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
FIX = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/fix_cli"
def gen_sparse(rng, size):
    b = bytearray(size)
    for _ in range(max(1, size // 64)): b[rng.randrange(size)] = rng.randrange(1, 256)
    return bytes(b)
def enc(sel, raw):
    p = subprocess.run([ORACLE, "enc", format(sel, "x")], input=raw, stdout=subprocess.PIPE, timeout=20)
    return p.stdout
def trace(sel, blob, olen):
    env = dict(os.environ, DECODE_SIZE=str(olen + 1024))
    p = subprocess.run([TOK, "dec", format(sel, "x")], input=blob, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    d = {}
    for l in p.stderr.decode().splitlines():
        if l.startswith("T "):
            kv = dict(x.split("=") for x in l.split()[1:])
            d[int(kv["ti"])] = kv
    return p.returncode, d
def dec_st(argv, sel, blob, olen):
    env = dict(os.environ, DECODE_SIZE=str(olen + 1024))
    p = subprocess.run([argv, "dec", format(sel, "x")], input=blob, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    return ("ok" if p.returncode == 0 else ("refused" if p.returncode == 10 else "crash"), p.stdout)
for sd in (4344, 4345):
    raw = gen_sparse(random.Random(sd), 1000); blob = enc(0xe05, raw)
    ds = int.from_bytes(blob[1:5], "little"); bo = int.from_bytes(blob[5:7], "little"); fo = int.from_bytes(blob[7:9], "little")
    ftr = blob[fo:fo+10]
    cnt = [int.from_bytes(ftr[2+i:4+i], "little") for i in (0, 2, 4, 6)]
    print(f"=== seed={sd} blen={len(blob)} ds={ds} bo={bo} fo={fo} cnt(tok,len,lit,dist)={cnt}")
    rc0, base = trace(0xe05, blob, 1000)
    if rc0 != 0 or not base:
        print("  valid trace failed"); continue
    fti = max(base)
    fb = base[fti]
    print(f"  final ti={fti} run={fb['run']} take={fb['take']} w={fb['wblk']} lu={fb['litused']} litc={fb['litc']} (take==run: {fb['run']==fb['take']})")
    # map br bytes to final-run changes
    runbyte = None
    for pos in range(9, bo):
        for v in (0x00, 0xff):
            mb = bytearray(blob); mb[pos] = v
            rc, d = trace(0xe05, bytes(mb), 1000)
            if fti in d and fti in base and d[fti]["run"] != base[fti]["run"]:
                # check earlier tokens unchanged
                early_same = all(d.get(t, {}).get("run") == base[t]["run"] for t in base if t < fti and t in d)
                if early_same and runbyte is None:
                    runbyte = pos
    print(f"  runbyte={runbyte}")
    if runbyte is None: continue
    print(f"  sweep pos={runbyte} orig=0x{blob[runbyte]:02x}:")
    oacc = []
    for v in range(256):
        mb = bytearray(blob); mb[runbyte] = v
        so, bo_ = dec_st(ORACLE, 0xe05, bytes(mb), 1000)
        sf, bf = dec_st(FIX, 0xe05, bytes(mb), 1000)
        rc, d = trace(0xe05, bytes(mb), 1000)
        run = d.get(fti, {}).get("run", "-") if rc == 0 else "-"
        take = d.get(fti, {}).get("take", "-") if rc == 0 else "-"
        if so == "ok": oacc.append((v, run, take))
        agree = (so == sf and (bo_ == bf if so == "ok" else True))
        if not agree:
            print(f"    DIV v=0x{v:02x} run={run} take={take} o={so} f={sf}")
    if oacc:
        runs = sorted(set(int(r) for _, r, _ in oacc if r != "-"))
        print(f"  oracle_accepts={len(oacc)} run_min={runs[0]} run_max={runs[-1]} take_at_max={[t for _, r, t in oacc if r == str(runs[-1])][:3]}")
