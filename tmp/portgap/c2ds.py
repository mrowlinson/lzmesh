import random, subprocess, os
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/port_cli"
def run(argv, op, sel, data, dec_size):
    cmd = [argv, op, format(sel, "x")]
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024)) if op == "dec" else None
    p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    if p.returncode == 0: return ("ok", p.stdout)
    if p.returncode == 10: return ("refused", b"")
    return ("crash", b"")
# e00 run-N: find len-stream u32 (br[3..6] when shape matches case A) then sweep low byte
for N in (500, 2000):
    raw = bytes([0x5A]) * N
    st, blob = run(ORACLE, "enc", 0xe00, raw, 0)
    assert st == "ok", N
    print(f"N={N} blen={len(blob)} blob={blob.hex()}")
    ds = int.from_bytes(blob[1:5], "little"); bo = int.from_bytes(blob[5:7], "little"); fo = int.from_bytes(blob[7:9], "little")
    print(f"  ds={ds} bo={bo} fo={fo}")
    ftr = blob[fo:fo+10]
    modes = int.from_bytes(ftr[0:2], "little")
    cnt = [int.from_bytes(ftr[2+i:4+i], "little") for i in (0, 2, 4, 6)]
    print(f"  modes=0x{modes:04x} cnt(tok,len,lit,dist)={cnt}")
    br = blob[9:bo]
    print(f"  br={br.hex()}")
    # sweep each br byte position fully on oracle
    for pos in range(9, bo):
        acc = []
        for v in range(256):
            mb = bytearray(blob); mb[pos] = v
            so, boc = run(ORACLE, "dec", 0xe00, bytes(mb), N)
            if so == "ok": acc.append(v)
        print(f"  brpos={pos-9} (blob{pos}) orig=0x{blob[pos]:02x} oracle_accepts={len(acc)} range={[hex(acc[0]),hex(acc[-1])] if acc else []}")
