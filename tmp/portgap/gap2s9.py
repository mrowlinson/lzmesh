import random, subprocess, os
TOK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/tok_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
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
def dec_o(sel, blob, olen):
    env = dict(os.environ, DECODE_SIZE=str(olen + 1024))
    p = subprocess.run([ORACLE, "dec", format(sel, "x")], input=blob, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    return ("ok" if p.returncode == 0 else "ref")
for sd in (4401, 4398, 4361, 4355):
    raw = gen_sparse(random.Random(sd), 1000); blob = enc(0xe05, raw)
    ds = int.from_bytes(blob[1:5], "little"); bo = int.from_bytes(blob[5:7], "little"); fo = int.from_bytes(blob[7:9], "little")
    ftr = blob[fo:fo+10]
    cnt = [int.from_bytes(ftr[2+i:4+i], "little") for i in (0, 2, 4, 6)]
    rc0, base = trace(0xe05, blob, 1000)
    fti = max(base); fb = base[fti]
    print(f"=== sd={sd} blen={len(blob)} bo={bo} distc={cnt[3]} litc={cnt[2]} final ti={fti} run={fb['run']} take={fb['take']} w={fb['wblk']} lu={fb['litused']}")
    runbyte = None
    for pos in range(9, bo):
        mb = bytearray(blob); mb[pos] = 0x00
        rc, d = trace(0xe05, bytes(mb), 1000)
        if fti in d and d[fti]["run"] != fb["run"] and all(d.get(t, {}).get("run") == base[t]["run"] for t in base if t < fti and t in d):
            runbyte = pos; break
        mb = bytearray(blob); mb[pos] = 0xff
        rc, d = trace(0xe05, bytes(mb), 1000)
        if fti in d and d[fti]["run"] != fb["run"] and all(d.get(t, {}).get("run") == base[t]["run"] for t in base if t < fti and t in d):
            runbyte = pos; break
    print(f"  runbyte={runbyte}")
    if runbyte is None: continue
    oruns = {}
    for v in range(256):
        mb = bytearray(blob); mb[runbyte] = v
        so = dec_o(0xe05, bytes(mb), 1000)
        rc, d = trace(0xe05, bytes(mb), 1000)
        run = d.get(fti, {}).get("run", "-")
        if so == "ok" and run != "-": oruns[v] = int(run)
    if oruns:
        rs = sorted(oruns.values())
        take0 = int(fb["take"])
        print(f"  oracle n={len(oruns)} runmax={rs[-1]} overhangmax={rs[-1]-take0} runmin={rs[0]}")
