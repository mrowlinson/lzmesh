#!/usr/bin/env python3
# R12 Q8-census redrive: 30 REF-expected + 7 controls (+9 ACC-twin char + 3 tw18 spot).
# Legs per vector: O=oq8 live, A=frozen CLI, B=fresh CLI (x3 sels), L=lane API, Bapi=treeB API.
import json, os, struct, subprocess, sys

H = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp"
Q = f"{H}/queryprobe/q8"
R = f"{H}/compverify/round12/r12ref"
OQ, PA, PB = f"{Q}/oq8", f"{H}/compverify/round20/bin-freeze/port_cli.frozen", \
             f"{H}/compverify/round21/scratch-tree/port_cli"
APIL, APIB = f"{R}/r12_lane", f"{R}/r12_treeB"

FLIP = b"A" * 14 + b"X" * 2 + b"B" * 14 + b"Y"
U19 = b"A" * 12 + b"B" * 12
N44 = b"A" * 18 + b"X" * 2 + b"B" * 22 + b"Y" * 2

def parse1(b):
    assert b[0] == 0x01 and b[-1] == 0xFF
    ds, bo, fo = struct.unpack_from("<IHH", b, 1)
    assert len(b) == fo + 11
    modes, tc, lc, lic, dc = struct.unpack_from("<HHHHH", b, fo)
    data = b[9:fo]
    off = 0
    parts = []
    for cnt, m in zip((lic, tc, lc, dc), [(modes >> s) & 7 for s in (0, 3, 6, 9)]):
        n = 0 if cnt == 0 else (1 if m == 1 else cnt)
        parts.append(data[off:off + n]); off += n
    assert off == len(data)
    return dict(ds=ds, bo=bo, fo=fo, modes=modes, tc=tc, lc=lc, lic=lic, dc=dc,
                ln=parts[2], lnoff=9 + len(parts[0]) + len(parts[1]))

def forge_ol(nat, pos, u):
    P = parse1(nat)
    assert P["bo"] == P["fo"]
    nb = bytearray(nat)
    nb[P["lnoff"] + pos:P["lnoff"] + pos + 1] = b"\xff" + struct.pack("<I", u)
    struct.pack_into("<H", nb, 5, P["bo"] + 4)
    struct.pack_into("<H", nb, 7, P["fo"] + 4)
    return bytes(nb)

def forge_twin(nat, pos, u):
    P = parse1(nat)
    nb = bytearray(nat); nb[P["lnoff"] + pos] = u
    return bytes(nb)

def run_cli(path, sel, cap, data):
    e = dict(os.environ); e["DECODE_SIZE"] = str(cap)
    p = subprocess.run([path, "dec", sel], input=data, capture_output=True, env=e)
    return p.returncode, p.stdout

def run_api(path, cap, data):
    p = subprocess.run([path, str(cap)], input=(data.hex() + "\n").encode(),
                       capture_output=True)
    assert p.returncode == 0, p.stderr
    ret = int(p.stderr.decode().strip().split("ret=")[1])
    return ret, p.stdout[:ret] if ret > 0 else b""

def run_oq8(cap, data):
    p = subprocess.run([OQ, "dec", str(cap)], input=data, capture_output=True)
    return p.returncode, p.stdout

def main():
    rep = json.load(open(f"{Q}/replicas.json"))
    twn = json.load(open(f"{Q}/twins.json"))
    q8b = json.load(open(f"{Q}/q8b.json"))
    q8c = json.load(open(f"{Q}/q8c.json"))
    vecs = []  # (vid, hex, raw, expect, oracle_rec)
    for fam, raw in [("FLIP", FLIP), ("u19n24", U19)]:
        for sel in ["e01", "e05", "e09"]:
            e = rep[fam][sel]
            vecs.append((f"ctrl-{fam}-{sel}", e["nat_hex"], raw, ("ACC", raw), ("ACC", True)))
            vecs.append((f"rep-{fam}-{sel}", e["rep_hex"], raw, ("REF", None), ("REF", None)))
    fnat = bytes.fromhex(rep["FLIP"]["e05"]["nat_hex"])
    # forge self-checks vs recorded bytes (byte-exact or stop)
    assert forge_ol(fnat, 0, 4).hex() == rep["FLIP"]["e05"]["rep_hex"], "forge_ol drift"
    assert forge_twin(fnat, 0, 18).hex() == twn["e05"]["u18"]["twin_hex"], "forge_twin drift"
    assert forge_ol(fnat, 1, parse1(fnat)["ln"][1]).hex() == q8b["litpos_ol"]["hex"], "lit drift"
    n44nat = bytes.fromhex(q8c["n44"]["nat_hex"])
    assert forge_ol(n44nat, 0, parse1(n44nat)["ln"][0]).hex() == q8c["n44"]["ol_hex"], "n44 drift"
    print("forge self-checks: 4/4 byte-exact")
    for sel in ["e01", "e05", "e09"]:
        for u in [2, 3, 4, 18]:
            t = twn[sel][f"u{u}"]
            if u == 18:
                vecs.append((f"tw18-{sel}", t["twin_hex"], FLIP, ("SPOT", None), ("REF", None)))
            elif u == 4:
                vecs.append((f"twin-u4-{sel}", t["twin_hex"], FLIP, ("ACC", FLIP), ("ACC", True)))
            else:
                want = bytes.fromhex(t["twin_out_hex"])
                vecs.append((f"twin-u{u}-{sel}", t["twin_hex"], FLIP, ("ACCX", want), ("ACCX", want)))
            vecs.append((f"ol-u{u}-{sel}", t["ol_hex"], FLIP, ("REF", None), ("REF", None)))
    for u in [0, 1, 5, 27, 254]:
        s = q8b["agree_spots"][str(u)]
        assert s["twin_rc"] == 10 and s["ol_rc"] == 10
        vecs.append((f"spot-tw-u{u}", forge_twin(fnat, 0, u).hex(), FLIP, ("REF", None), ("REF", None)))
        vecs.append((f"spot-ol-u{u}", forge_ol(fnat, 0, u).hex(), FLIP, ("REF", None), ("REF", None)))
    vecs.append(("litpos-ol", q8b["litpos_ol"]["hex"], FLIP, ("REF", None), ("REF", None)))
    assert q8c["n44"]["ctrl_rc"] == 0 and q8c["n44"]["ctrl_exact"]
    vecs.append(("ctrl-n44-e05", q8c["n44"]["nat_hex"], N44, ("ACC", N44), ("ACC", True)))
    vecs.append(("n44-ol", q8c["n44"]["ol_hex"], N44, ("REF", None), ("REF", None)))
    n_ref = sum(1 for v in vecs if v[3][0] == "REF")
    n_acc = sum(1 for v in vecs if v[3][0] in ("ACC", "ACCX"))
    print(f"vectors: {len(vecs)} (REF-census {n_ref}, ACC {n_acc}, SPOT 3)")
    assert n_ref == 30, n_ref
    assert n_acc == 7 + 9, n_acc
    out = []
    bad = []
    for vid, hx, raw, exp, orec in vecs:
        data = bytes.fromhex(hx)
        big, rl = len(raw) + 1024, len(raw)
        legs = {}
        rc, ob = run_oq8(big, data); legs["O"] = (rc, len(ob), ob == raw)
        if exp[0] == "ACCX":
            legs["O"] += (ob == exp[1],)
        for nm, path in [("A", PA), ("B", PB)]:
            for sel in ["e01", "e05", "e09"]:
                rc, cb = run_cli(path, sel, big, data)
                legs[f"{nm}{sel}"] = (rc, len(cb), cb == raw)
                if exp[0] == "ACCX":
                    legs[f"{nm}{sel}"] += (cb == exp[1],)
        for nm, path in [("L", APIL), ("b", APIB)]:
            for cp, tag in [(big, "big"), (rl, "rl")]:
                ret, ab = run_api(path, cp, data)
                legs[f"{nm}{tag}"] = (ret, len(ab), ab == raw)
                if exp[0] == "ACCX":
                    legs[f"{nm}{tag}"] += (ab == exp[1],)
        row = dict(vid=vid, n=len(data), exp=exp[0], legs={k: v for k, v in legs.items()})
        out.append(row)
        # check vs oracle record + expectations
        ok = True
        orc, oob = legs["O"][0], legs["O"]
        if not ((orc == 10 and orec[0] == "REF") or (orc == 0 and orec[0].startswith("ACC"))):
            ok = False
        if exp[0] == "REF":
            for k, v in legs.items():
                if k == "O":
                    continue
                isref = (v[0] == 10) if (k[0] in "AB") else (v[0] == 0)
                if not isref:
                    ok = False
        elif exp[0] == "ACC":
            for k, v in legs.items():
                good = v[2] and (v[0] == 0 if (k == "O" or k[0] in "AB") else v[0] == rl)
                if not good:
                    ok = False
        elif exp[0] == "ACCX":
            for k, v in legs.items():
                if len(v) < 4 or not v[3]:
                    ok = False
        if not ok:
            bad.append(vid)
        flag = "OK " if ok else "MISS"
        o = legs["O"]
        # compact: O rc + A/B(all3 agree? rc set) + Lbig/Lrl + bbig/brl rets
        a = {legs[f"A{s}"][0] for s in ["e01", "e05", "e09"]}
        b = {legs[f"B{s}"][0] for s in ["e01", "e05", "e09"]}
        print(f"{flag} {vid:14s} exp={exp[0]:4s} O={o[0]} A={sorted(a)} B={sorted(b)} "
              f"L={legs['Lbig'][0]}/{legs['Lrl'][0]} b={legs['bbig'][0]}/{legs['brl'][0]}")
    json.dump(out, open(f"{R}/census.json", "w"), indent=0)
    print(f"oracle decodes this run: {len(vecs)}")
    print(f"MISS: {len(bad)} {bad if bad else ''}")
    return 1 if bad else 0

sys.exit(main())
