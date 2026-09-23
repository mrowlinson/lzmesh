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
def tracelines(sel, blob, olen):
    env = dict(os.environ, DECODE_SIZE=str(olen + 1024))
    p = subprocess.run([TOK, "dec", format(sel, "x")], input=blob, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    return p.returncode, [l for l in p.stderr.decode().splitlines() if l.startswith("T ")]
def dec_o(sel, blob, olen):
    env = dict(os.environ, DECODE_SIZE=str(olen + 1024))
    p = subprocess.run([ORACLE, "dec", format(sel, "x")], input=blob, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    return ("ok" if p.returncode == 0 else "ref")
for sd in (4361, 4365, 4355, 4357):
    raw = gen_sparse(random.Random(sd), 1000); blob = enc(0xe05, raw)
    ds = int.from_bytes(blob[1:5], "little"); bo = int.from_bytes(blob[5:7], "little"); fo = int.from_bytes(blob[7:9], "little")
    ftr = blob[fo:fo+10]
    cnt = [int.from_bytes(ftr[2+i:4+i], "little") for i in (0, 2, 4, 6)]
    rc0, base = tracelines(0xe05, blob, 1000)
    if rc0 != 0: print(f"sd={sd} valid rc={rc0}"); continue
    kb = dict(x.split("=") for x in base[-1].split()[1:])
    print(f"=== sd={sd} bo={bo} distc={cnt[3]} litc={cnt[2]} tokc={cnt[0]} lenc={cnt[1]} final run={kb['run']} take={kb['take']} w={kb['wblk']} lu={kb['litused']} litf={kb['litf']}")
    runbyte = None
    for pos in range(9, bo):
        for v in (0x00, 0xff):
            mb = bytearray(blob); mb[pos] = v
            rc, lines = tracelines(0xe05, bytes(mb), 1000)
            if len(lines) != len(base) or lines[:-1] != base[:-1]: continue
            kv = dict(x.split("=") for x in lines[-1].split()[1:])
            if (kv["litf"], kv["sel"], kv["lenf"]) != (kb["litf"], kb["sel"], kb["lenf"]): continue
            if kv["run"] != kb["run"]:
                runbyte = pos; break
        if runbyte is not None: break
    print(f"  runbyte={runbyte}")
    if runbyte is None: continue
    clean = []
    for v in range(256):
        mb = bytearray(blob); mb[runbyte] = v
        rc, lines = tracelines(0xe05, bytes(mb), 1000)
        if len(lines) != len(base) or lines[:-1] != base[:-1]: continue
        kv = dict(x.split("=") for x in lines[-1].split()[1:])
        if (kv["litf"], kv["sel"], kv["lenf"]) != (kb["litf"], kb["sel"], kb["lenf"]): continue
        if (kv["wblk"], kv["litused"]) != (kb["wblk"], kb["litused"]): continue
        so = dec_o(0xe05, bytes(mb), 1000)
        clean.append((v, int(kv["run"]), int(kv["take"]), so))
    okc = [(v, r, t) for v, r, t, s in clean if s == "ok"]
    print(f"  clean_n={len(clean)} oracle_n={len(okc)} runmax={max(r for _,r,_ in okc) if okc else '-'} omax={max(r-t for _,r,t in okc) if okc else '-'}")
