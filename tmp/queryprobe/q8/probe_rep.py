#!/usr/bin/env python3
# Q8 probe driver: forge R20-B2 over-long replicas/twins on oracle natives, probe oracle.
import struct, subprocess, os
Q = os.path.dirname(os.path.abspath(__file__))
OQ = os.path.join(Q, "oq8")
DECS = [0]  # oracle decode counter

def enc(raw: bytes, sel: str) -> bytes:
    p = subprocess.run([OQ, "enc", sel], input=raw, capture_output=True)
    assert p.returncode == 0, f"enc {sel} rc={p.returncode}"
    return p.stdout

def odec(comp: bytes, cap: int) -> tuple:
    DECS[0] += 1
    p = subprocess.run([OQ, "dec", str(cap)], input=comp, capture_output=True)
    return (p.returncode, p.stdout)

def parse1(b: bytes, strict=True):
    assert b[0] == 0x01 and b[-1] == 0xFF, "not single-COMP"
    ds, bo, fo = struct.unpack_from("<IHH", b, 1)
    assert len(b) == fo + 11, f"len {len(b)} != fo+11 {fo+11}"
    modes, tc, lc, lic, dc = struct.unpack_from("<HHHHH", b, fo)
    mm = [(modes >> s) & 7 for s in (0, 3, 6, 9)]  # lit,tok,len,dist
    assert all(m in (0, 1) for m in mm), f"Huffman unsupported {mm}"
    data = b[9:fo]
    off = 0; parts = []
    for cnt, m in zip((lic, tc, lc, dc), mm):
        n = 0 if cnt == 0 else (1 if m == 1 else cnt)
        parts.append(data[off:off+n]); off += n
    if strict:
        assert off == len(data), f"data {len(data)} != split {off}"
    lit, tok, ln = parts[0], parts[1], parts[2]
    return dict(ds=ds, bo=bo, fo=fo, modes=modes, tc=tc, lc=lc, lic=lic, dc=dc,
                lit=lit, tok=tok, ln=ln, data=data, lnoff=9+len(parts[0])+len(parts[1]))

def forge_ol(native: bytes, pos_in_len: int, u: int) -> bytes:
    """Replace len-lane byte at pos with FF+u32le(u); bo/fo += 4."""
    P = parse1(native)
    assert P["bo"] == P["fo"], "only no-Huffman bo==fo supported"
    off = P["lnoff"] + pos_in_len
    assert off < P["fo"], "len pos out of range"
    nb = bytearray(native)
    nb[off:off+1] = b"\xff" + struct.pack("<I", u)
    struct.pack_into("<H", nb, 5, P["bo"] + 4)
    struct.pack_into("<H", nb, 7, P["fo"] + 4)
    out = bytes(nb)
    Q2 = parse1(out, strict=False)  # framing validate (lane grows by design)
    assert (Q2["ds"], Q2["bo"], Q2["fo"], Q2["modes"], Q2["tc"], Q2["lc"], Q2["lic"], Q2["dc"]) == \
           (P["ds"], P["bo"]+4, P["fo"]+4, P["modes"], P["tc"], P["lc"], P["lic"], P["dc"])
    return out

def forge_twin(native: bytes, pos_in_len: int, u: int) -> bytes:
    P = parse1(native)
    off = P["lnoff"] + pos_in_len
    nb = bytearray(native); nb[off] = u
    return bytes(nb)

def hx(b: bytes) -> str:
    return b.hex()

if __name__ == "__main__":
    import json
    FLIP = b"A"*14 + b"X"*2 + b"B"*14 + b"Y"
    U19 = b"A"*12 + b"B"*12
    log = {}
    for name, raw in [("FLIP", FLIP), ("u19n24", U19)]:
        log[name] = {}
        for sel in ["e01", "e05", "e09"]:
            nat = enc(raw, sel)
            P = parse1(nat)
            rc, out = odec(nat, len(raw) + 1024)
            log[name][sel] = dict(
                nat_hex=hx(nat), nat_len=len(nat),
                ds=P["ds"], bo=P["bo"], fo=P["fo"], modes=P["modes"],
                counts=[P["tc"], P["lc"], P["lic"], P["dc"]],
                tok=hx(P["tok"]), lenlane=hx(P["ln"]),
                nat_first_u=P["ln"][0],
                ctrl_rc=rc, ctrl_exact=(rc == 0 and out == raw))
            # replica: over-long at first-len with native u value
            u0 = P["ln"][0]
            rep = forge_ol(nat, 0, u0)
            rc, out = odec(rep, len(raw) + 1024)
            log[name][sel]["rep_hex"] = hx(rep)
            log[name][sel]["rep_rc"] = rc
            log[name][sel]["rep_exact"] = (rc == 0 and out == raw)
            log[name][sel]["rep_outlen"] = len(out) if rc == 0 else 0
    log["oracle_decodes"] = DECS[0]
    with open(os.path.join(Q, "replicas.json"), "w") as f:
        json.dump(log, f, indent=1)
    for name in ["FLIP", "u19n24"]:
        for sel in ["e01", "e05", "e09"]:
            e = log[name][sel]
            print(f"{name} {sel}: nat{ e['nat_len']}B u0={e['nat_first_u']:02x} "
                  f"ctrl={'ACC' if e['ctrl_rc']==0 else 'REF'} exact={e['ctrl_exact']} "
                  f"| REPLICA u={e['nat_first_u']:02x}: {'ACC' if e['rep_rc']==0 else 'REF'} "
                  f"exact={e['rep_exact']} outlen={e['rep_outlen']}")
    print("oracle_decodes:", DECS[0])
