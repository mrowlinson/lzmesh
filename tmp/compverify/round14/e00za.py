#!/usr/bin/env python3
"""COMP-VERIFY round9 e00/ZA spots (M24/u6q). Black-box stdio only.
Part A: e00 valid-shape sweep (L0 runs n=0..30 + textures) — certifies the
  u6q decode change is a valid-shape no-op (self/o_dec_p/p_dec_o/ident).
Part B: differential mutant sweep, port vs oracle on the SAME forged bytes:
  truncations at every k + header-byte flips + bo/fo extremes + trailing
  slack. agree = same rc and (both-refuse or byte-equal output).
  Any disagreement is reported with hex (lane-owned triage).
Exit 0 always; verdict in E00ZA.txt."""
import json, os, subprocess

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round14/bin-freeze/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
OUT = os.path.dirname(os.path.abspath(__file__))

def run_cli(cli, op, sel, data, dec_size=None, timeout=60):
    env = dict(os.environ)
    if dec_size is not None:
        env["DECODE_SIZE"] = str(dec_size)
    try:
        p = subprocess.run([cli, op, sel], input=data, capture_output=True,
                           env=env, timeout=timeout)
        return p.returncode, p.stdout
    except subprocess.TimeoutExpired:
        return ("TIMEOUT", b"")

def tag_of(enc, rc):
    if rc != 0:
        return f"exit-{rc}"
    if not enc:
        return "EMPTY"
    return {0x00: "RAW", 0x01: "COMP", 0xFF: "END"}.get(enc[0], f"TAG-{enc[0]:02x}")

A = []
# --- Part A: e00 valid shapes ---
cellsA = [(f"e00-run{n}", "e00", b"A" * n) for n in range(0, 31)]
for n in (22, 258, 259):
    cellsA.append((f"e00-run{n}-00", "e00", b"\x00" * n))
    cellsA.append((f"e00-run{n}-ff", "e00", b"\xff" * n))
for cid, sel, data in cellsA:
    n = len(data)
    slack = n + 1024
    prc, penc = run_cli(PORT, "enc", sel, data)
    orc, oenc = run_cli(ORACLE, "enc", sel, data)
    r = {"id": cid, "n": n, "ptag": tag_of(penc, prc), "otag": tag_of(oenc, orc),
         "plen": len(penc) if prc == 0 else -1,
         "olen": len(oenc) if orc == 0 else -1}
    if prc == 0:
        drc, dout = run_cli(PORT, "dec", sel, penc, slack)
        r["self"] = "PASS" if (drc == 0 and dout == data) else f"exit-{drc}"
        xrc, xout = run_cli(ORACLE, "dec", sel, penc, slack)
        r["o_dec_p"] = "PASS" if (xrc == 0 and xout == data) else f"exit-{xrc}"
    else:
        r["self"] = r["o_dec_p"] = "NOENC"
    if orc == 0:
        yrc, yout = run_cli(PORT, "dec", sel, oenc, slack)
        r["p_dec_o"] = "PASS" if (yrc == 0 and yout == data) else f"exit-{yrc}"
    else:
        r["p_dec_o"] = "NOENC"
    r["ident"] = (prc == 0 and orc == 0 and penc == oenc)
    A.append(r)

# --- Part B: differential mutants ---
B = []
def base_frames():
    """Small valid COMP frames from the oracle (frozen behavior reference)."""
    out = []
    for cid, sel, data in (("e00-run22", "e00", b"A" * 22),
                           ("e00-run258", "e00", b"A" * 258),
                           ("e05-p2n35", "e05", (b"AB" * 18)[:35]),
                           ("e05-run100", "e05", b"A" * 100)):
        orc, oenc = run_cli(ORACLE, "enc", sel, data)
        assert orc == 0 and oenc and oenc[0] == 0x01, (cid, orc)
        out.append((cid, sel, data, oenc))
    return out

def mutant(cid, sel, data, mbytes, note):
    slack = len(data) + 1024
    prc, pout = run_cli(PORT, "dec", sel, mbytes, slack)
    orc, oout = run_cli(ORACLE, "dec", sel, mbytes, slack)
    agree = (prc == orc) and (prc != 0 or pout == oout)
    return {"id": cid, "note": note, "mlen": len(mbytes),
            "prc": prc, "orc": orc,
            "plen": len(pout) if isinstance(pout, bytes) else -1,
            "olen": len(oout) if isinstance(oout, bytes) else -1,
            "agree": agree, "mhex": mbytes.hex() if not agree else None}

for cid, sel, data, oenc in base_frames():
    L = len(oenc)
    # B1: truncations at every k (drop last k bytes)
    for k in range(1, L):
        B.append(mutant(cid, sel, data, oenc[:L-k], f"trunc-{k}"))
    # B2: header-byte flips (bytes 1..8 x 00/FF/+1/-1)
    for pos in range(1, 9):
        for val, vn in ((0x00, "00"), (0xFF, "ff")):
            m = bytearray(oenc); m[pos] = val
            B.append(mutant(cid, sel, data, bytes(m), f"hdr{pos}={vn}"))
        for dv, vn in ((1, "p1"), (-1, "m1")):
            m = bytearray(oenc); m[pos] = (m[pos] + dv) & 0xFF
            B.append(mutant(cid, sel, data, bytes(m), f"hdr{pos}{vn}"))
    # B3: bo/fo extremes (bo=bytes5-6 LE, fo=bytes7-8 LE)
    import struct as _s
    for (bpos, fn) in ((5, "bo"), (7, "fo")):
        for val, vn in ((0, "0"), (0xFFFF, "max")):
            m = bytearray(oenc); m[bpos:bpos+2] = _s.pack("<H", val)
            B.append(mutant(cid, sel, data, bytes(m), f"{fn}={vn}"))
    # B4: trailing slack past END (decoder must ignore per S4.8; differential)
    for extra, vn in ((b"\x00", "1B"), (b"\x00" * 8, "8B"), (b"ABCDEFGH", "8A")):
        B.append(mutant(cid, sel, data, oenc + extra, f"trail-{vn}"))

with open(os.path.join(OUT, "e00za.jsonl"), "w") as f:
    for r in A:
        f.write(json.dumps({"part": "A-valid", **r}) + "\n")
    for r in B:
        f.write(json.dumps({"part": "B-mutant", **r}) + "\n")

L = []
L.append(f"A-VALID cells={len(A)} "
         f"self={sum(1 for r in A if r['self']=='PASS')}/{sum(1 for r in A if r['self']!='NOENC')} "
         f"o_dec_p={sum(1 for r in A if r['o_dec_p']=='PASS')} "
         f"p_dec_o={sum(1 for r in A if r['p_dec_o']=='PASS')} "
         f"ident={sum(1 for r in A if r['ident'])}")
for r in A:
    if r["self"] != "PASS" and r["self"] != "exit-10":
        L.append(f"  A-MISS {r['id']} self={r['self']} o_dec_p={r['o_dec_p']}")
    if not r["ident"]:
        L.append(f"  A-NONIDENT {r['id']} ptag={r['ptag']} otag={r['otag']} "
                 f"plen={r['plen']} olen={r['olen']} self={r['self']}")
L.append(f"B-MUTANT cells={len(B)} agree={sum(1 for r in B if r['agree'])} "
         f"disagree={sum(1 for r in B if not r['agree'])}")
for r in B:
    if not r["agree"]:
        L.append(f"  DISAGREE {r['id']} {r['note']} mlen={r['mlen']} "
                 f"prc={r['prc']} orc={r['orc']} plen={r['plen']} olen={r['olen']} "
                 f"hex={r['mhex']}")
open(os.path.join(OUT, "E00ZA.txt"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
