import random, subprocess, json
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
def gen_text(rng, size):
    w = ["the","mesh","block","token","stream","Apple","codec","seed","bytes"]
    o = bytearray()
    while len(o) < size: o += rng.choice(w).encode() + b" "
    return bytes(o[:size])
def run(argv, op, sel, data, dec_size):
    cmd = [argv, op, format(sel, "x")]
    import os
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024)) if op == "dec" else None
    p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    if p.returncode == 0: return ("ok", p.stdout)
    if p.returncode == 10: return ("refused", b"")
    return ("crash", b"")
raw = gen_text(random.Random(4444), 4096)
blob = run(ORACLE, "enc", 0xe01, raw, 0)[1]
print(f"blen={len(blob)}")
ds = int.from_bytes(blob[1:5], "little"); bo = int.from_bytes(blob[5:7], "little"); fo = int.from_bytes(blob[7:9], "little")
print(f"ds={ds} bo={bo} fo={fo}")
ftr = blob[fo:fo+10]
modes = int.from_bytes(ftr[0:2], "little")
cnt = [int.from_bytes(ftr[2+i:4+i], "little") for i in (0, 2, 4, 6)]
print(f"modes=0x{modes:04x} m(lit,tok,len,dist)={[(modes >> (3*i)) & 7 for i in range(4)]} cnt(tok,len,lit,dist)={cnt}")
gaps = [g for g in json.load(open("gaps2.json")) if g["sel"] == "0xe01" and g["size"] == 4096 and g["pat"] == "textlike"]
print(f"ngaps={len(gaps)} pos={[ (g['pos'], g['bit']) for g in gaps ]}")
br = blob[9:bo]
print(f"br_len={len(br)} br={br.hex()}")
