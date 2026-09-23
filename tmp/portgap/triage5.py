import random, subprocess, os
FIX = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/fix_cli"
FIXDBG = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/fixdbg_cli"
PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
def gen_sparse(rng, size):
    b = bytearray(size)
    for _ in range(max(1, size // 64)): b[rng.randrange(size)] = rng.randrange(1, 256)
    return bytes(b)
def run(argv, op, sel, data, dec_size):
    cmd = [argv, op, format(sel, "x")]
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024)) if op == "dec" else None
    p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    if p.returncode == 0: return ("ok", p.stdout, p.stderr)
    if p.returncode == 10: return ("refused", b"", p.stderr)
    return ("crash", b"", p.stderr)
for sel in (0xe05, 0xe09):
    raw = gen_sparse(random.Random(4343), 1000)
    st, blob, _ = run(ORACLE, "enc", sel, raw, 0)
    ds = int.from_bytes(blob[1:5], "little"); bo = int.from_bytes(blob[5:7], "little"); fo = int.from_bytes(blob[7:9], "little")
    ftr = blob[fo:fo+10]
    modes = int.from_bytes(ftr[0:2], "little")
    cnt = [int.from_bytes(ftr[2+i:4+i], "little") for i in (0, 2, 4, 6)]
    print(f"=== sel={hex(sel)} blen={len(blob)} ds={ds} bo={bo} fo={fo} modes=0x{modes:04x} m={[(modes >> (3*i)) & 7 for i in range(4)]} cnt={cnt}")
    print(f"    br={blob[9:bo].hex()}")
    for pos in range(len(blob)):
        for bit in range(8):
            mb = bytearray(blob); mb[pos] ^= (1 << bit)
            so, bo_, _ = run(ORACLE, "dec", sel, bytes(mb), 1000)
            sf, bf, _ = run(FIX, "dec", sel, bytes(mb), 1000)
            ok = (so == sf) and (bo_ == bf if so == "ok" else True)
            if not ok:
                sp, bp, _ = run(PORT, "dec", sel, bytes(mb), 1000)
                print(f"  GAP pos={pos} bit={bit} 0x{blob[pos]:02x}->0x{mb[pos]:02x} o={so} f={sf} oldport={sp} flen={len(bf) if sf=='ok' else -1}")
