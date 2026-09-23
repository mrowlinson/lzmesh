#!/usr/bin/env python3
"""T5-FROZEN-R1 redrive: port-only (~100 legs), ZERO oracle.
Substrates: on-disk _*.bin + corp/* + filed REPLAY.md text (in-dir).
Decodes ONLY via frozen port_cli (tmp/portrepo/port_cli). No mesh_replay,
no oracle_probe, no compression lib anywhere in this process tree.
Usage: python3 redrive.py  -> legs.jsonl + summary printed.
"""
import hashlib
import json
import os
import struct
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPLAY = os.path.dirname(HERE)
PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/port_cli"

def apply_patch(data, spec):
    b = bytearray(data)
    if not spec:
        return b
    for op in spec.split(","):
        op = op.strip()
        if not op:
            continue
        if op.startswith("b"):
            off_s, hx = op[1:].split("=")
            off = int(off_s, 0)
            raw = bytes.fromhex(hx)
            b[off:off + len(raw)] = raw
        elif op.startswith("w16"):
            off_s, v = op[3:].split("=")
            struct.pack_into("<H", b, int(off_s, 0), int(v, 0))
        elif op.startswith("w32"):
            off_s, v = op[3:].split("=")
            struct.pack_into("<I", b, int(off_s, 0), int(v, 0))
        elif op.startswith("ins"):
            off_s, hx = op[3:].split("=")
            b[int(off_s, 0):0] = bytes.fromhex(hx)
        elif op.startswith("del"):
            off_s, n = op[3:].split(":")
            off = int(off_s, 0)
            del b[off:off + int(n, 0)]
        else:
            raise ValueError(f"bad op {op}")
    return bytes(b)

def dec_once(vec, env_cap=None, timeout=60):
    env = dict(os.environ)
    if env_cap is not None:
        env["DECODE_SIZE"] = str(env_cap)
    else:
        env.pop("DECODE_SIZE", None)
    try:
        p = subprocess.run([PORT, "dec", "x"], input=vec, capture_output=True,
                           env=env, timeout=timeout)
    except subprocess.TimeoutExpired:
        return ("TIMEOUT", None, b"")
    crashed = p.returncode not in (0, 10)
    status = "CRASH" if crashed else ("ACC" if p.returncode == 0 else "REF")
    return (status, bytes(p.stdout), bytes(p.stderr[:200]))

def run_leg(leg):
    vec = leg["vec"]
    cap = leg.get("cap")
    s1, o1, e1 = dec_once(vec, cap)
    s2, o2, e2 = dec_once(vec, cap)
    det = (s1 == s2 and o1 == o2)
    exp = leg.get("exp")  # ("acc", bytes) | ("ref",) | ("obs",)
    if exp[0] == "acc":
        ok = (s1 == "ACC" and o1 == exp[1])
        verdict = "IDENT" if ok else ("FLIP" if s1 in ("ACC", "REF") else s1)
    elif exp[0] == "ref":
        ok = (s1 == "REF" and (o1 == b""))
        verdict = "IDENT" if ok else ("FLIP" if s1 in ("ACC", "REF") else s1)
    else:
        verdict, ok = "OBSERVE", None
    return dict(id=leg["id"], src=leg.get("src", "REPLAY-filed"),
                status=s1, outlen=-1 if o1 is None else len(o1),
                sha=hashlib.sha256(o1).hexdigest()[:16] if o1 is not None else "-",
                det=det, verdict=verdict, stderr=e1.decode("utf-8", "replace"))

def load(p):
    with open(os.path.join(REPLAY, p), "rb") as f:
        return f.read()

def main():
    run100 = load("_m_in.bin")          # 23B comp, A*100
    spl = load("_spl.bin")              # rawB + run22 comp
    lor = load("_lor.bin")              # lorem1m comp, 16 blocks
    c_abab = load("corp/abab")
    c_lorem = load("corp/lorem1m")
    c_p3 = load("corp/period3")
    assert len(run100) == 23 and len(spl) == 29, "substrate size drift"
    # abab comp rebuilt from filed fields (§0): must be exactly 29B
    abab = bytes.fromhex("01e803000012001200") + bytes.fromhex("4142") \
        + bytes.fromhex("7f") + bytes.fromhex("ffc5030000") + bytes.fromhex("01") \
        + bytes.fromhex("0802") + bytes.fromhex("0100") + bytes.fromhex("0500") \
        + bytes.fromhex("0200") + bytes.fromhex("0100") + bytes.fromhex("ff")
    assert len(abab) == 29, f"abab rebuild {len(abab)} != 29"
    # period3 RECON (len bytes inferred ff c4..., ds=1000); behavioral check only
    p3 = bytes.fromhex("01e803000013001300") + bytes.fromhex("58595a") \
        + bytes.fromhex("bf") + bytes.fromhex("ffc4030000") + bytes.fromhex("02") \
        + bytes.fromhex("0802") + bytes.fromhex("0100") + bytes.fromhex("0500") \
        + bytes.fromhex("0300") + bytes.fromhex("0100") + bytes.fromhex("ff")
    rawB = bytes.fromhex("000100000042")
    A100 = b"A" * 100
    legs = []
    def leg(i, v, exp, cap=None, src="REPLAY-filed"):
        legs.append(dict(id=i, vec=v, exp=exp, cap=cap, src=src))
    P = apply_patch
    # ---- RUN100 (46) ----
    leg("R1", run100, ("acc", A100))
    leg("R2", P(run100, "b9=42"), ("acc", b"B" * 100))
    leg("R3", P(run100, "w1618=0"), ("ref",))
    leg("R4", P(run100, "w1612=0x48,w1618=0,del9:1,w165=11,w167=11"), ("ref",))
    leg("R5", P(run100, "b10=27"), ("ref",))
    leg("R6", P(run100, "w1612=0x9,w1616=0,del11:1,w165=11,w167=11"), ("ref",))
    leg("R7", P(run100, "w1618=2"), ("ref",))
    leg("R8", P(run100, "w1616=2"), ("ref",))
    leg("R9", P(run100, "w1614=2"), ("ref",))
    leg("R10", P(run100, "w321=1"), ("ref",))
    leg("R11", P(run100, "w1614=2"), ("acc", b"A" * 50), cap=50)
    for j, N in enumerate([99, 50, 15, 16, 17, 18, 20, 24, 32, 40, 48, 49]):
        leg(f"R{12+j}", P(run100, f"w321={N}"), ("acc", b"A" * N))
    leg("R24", P(run100, "w321=101"), ("ref",))
    leg("R25", P(run100, "w321=200"), ("ref",))
    leg("R26", P(run100, "w321=12"), ("ref",))
    leg("R27", P(run100, "b11=5b,w321=101"), ("acc", b"A" * 101))
    leg("R28", P(run100, "b9=42,b11=5b,w321=101"), ("acc", b"B" * 101))
    for j, C in enumerate([1, 2, 3, 4, 5, 16, 50, 99, 100, 101]):
        leg(f"R{29+j}", run100, ("acc", A100[:min(C, 100)]), cap=C)
    leg("R39", P(run100, "w1612=0x249"), ("ref",))
    leg("R40", P(run100, "w1612=0x49"), ("acc", A100))
    leg("R41", P(run100, "w1612=0x4A"), ("ref",))
    leg("R42", P(run100, "w1612=0x4A,w1618=0"), ("ref",))
    leg("R43", P(run100, "w1612=0x4B"), ("ref",))
    leg("R44", run100, ("acc", A100))  # dup-clean (2nd identity anchor)
    leg("R45", P(run100, "b0=02"), ("ref",))
    leg("R46", P(run100, "del10:13"), ("ref",))
    # ---- ABAB (28+1 observe) ----
    leg("A1", abab, ("acc", c_abab))
    leg("A2", P(abab, "b9=43"), ("acc", b"CB" * 500))
    leg("A3", P(abab, "w1624=0"), ("ref",))
    leg("A4", P(abab, "w1624=0,del9:2,w165=16,w167=16"), ("ref",))
    leg("A5", P(abab, "b17=00"), ("acc", b"AB" + b"B" * 998))
    leg("A6", P(abab, "b17=02"), ("ref",))
    leg("A7", P(abab, "b17=07"), ("ref",))
    leg("A8", P(abab, "b17=08"), ("ref",))
    leg("A9", P(abab, "b11=3f"), ("ref",))
    leg("A10", P(abab, "b11=3f,b17=00,w321=999"), ("acc", b"A" * 999))
    leg("A10b", P(abab, "b11=3f,b17=00"), ("obs",), src="OBSERVE-nofiled")
    leg("A11", P(abab, "w1618=0x8,w1626=0,del17:1,w165=17,w167=17"), ("ref",))
    leg("A13", P(abab, "w1624=1,del10:1,w165=17,w167=17"), ("ref",))
    leg("A15", P(abab, "w1622=1"), ("ref",))
    leg("A16", P(abab, "w1626=2"), ("ref",))
    leg("A17", P(abab, "w1622=6,ins17=00,w165=19,w167=19"), ("ref",))
    leg("A18", P(abab, "w1624=3,ins11=00,w165=19,w167=19"), ("ref",))
    leg("A19", P(abab, "w321=999"), ("acc", c_abab[:999]))
    leg("A20", P(abab, "w321=1001"), ("ref",))
    leg("A21", P(abab, "b9=43,b10=44"), ("acc", b"CD" * 500))
    for j, C in enumerate([1, 2, 3, 4, 5, 999, 1000, 1001]):
        leg(f"A{23+j}", abab, ("acc", c_abab[:min(C, 1000)]), cap=C)
    # ---- SPLICE (6) ----
    leg("S1", spl, ("ref",))
    leg("S2", P(spl, "w327=23"), ("ref",))
    leg("S3", P(rawB + spl[6:28] + bytes([0xFF]),
               "w1618=0x48,w1624=0,del15:1,w1611=11,w1613=11,w327=21"),
        ("acc", b"B" * 22), src="ANALOG-of-filed")
    abab_spl = P(rawB + abab[0:28] + bytes([0xFF]),
                 "del15:1,w1630=1,w1611=17,w1613=17,w327=999")
    leg("S4", abab_spl, ("acc", b"B" * 1000))
    leg("S5a", P(rawB + run100[0:22] + bytes([0xFF]),
                 "w1618=0x48,w1624=0,del15:1,w1611=11,w1613=11,w327=99"),
        ("acc", b"B" * 100))
    leg("S5b", P(rawB + run100[0:22] + bytes([0xFF]),
                 "w1624=0,del15:1,w1611=11,w1613=11,w327=99"), ("ref",))
    # ---- DEGENERATE (3) ----
    leg("D1", bytes.fromhex("ff"), ("ref",))
    leg("D2", bytes.fromhex("000100000041ff"), ("acc", b"A"))
    leg("D3", bytes.fromhex("00020000004142ff"), ("acc", b"AB"))
    # ---- LOREM (9) ----
    leg("L1", lor, ("acc", c_lorem))
    leg("L2", P(lor, "w321=17632"), ("ref",))
    for j, C in enumerate([1, 17631, 17632, 100000, 999999, 1000000, 1000001]):
        leg(f"L{3+j}", lor, ("acc", c_lorem[:min(C, 1000000)]), cap=C)
    # ---- PERIOD3 recon (1, behavioral) ----
    leg("P1", p3, ("acc", c_p3), src="RECON-len-guess")
    out = open(os.path.join(HERE, "legs.jsonl"), "w")
    n_id = n_fl = n_cr = n_obs = n_nondet = 0
    for lg in legs:
        r = run_leg(lg)
        out.write(json.dumps(r) + "\n")
        out.flush()
        v = r["verdict"]
        if v == "IDENT":
            n_id += 1
        elif v == "OBSERVE":
            n_obs += 1
        elif v in ("CRASH", "TIMEOUT"):
            n_cr += 1
        else:
            n_fl += 1
        if not r["det"]:
            n_nondet += 1
        print(f"{r['id']:6s} {r['status']:4s} len={r['outlen']:7d} "
              f"det={'Y' if r['det'] else 'N'} {v}", flush=True)
    out.close()
    print(f"LEGS={len(legs)} IDENT={n_id} FLIP={n_fl} CRASH={n_cr} "
          f"OBSERVE={n_obs} NONDET={n_nondet}")
    return 0 if (n_cr == 0 and n_nondet == 0) else 1

if __name__ == "__main__":
    sys.exit(main())
