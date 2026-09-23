#!/usr/bin/env python3
"""COMP-VERIFY round3 harness. Black-box stdio vs port_cli + oracle_probe.
Corpus = R2's 101 cells verbatim (delta-exact) + SHAPE-P periodic sweeps
(GAPLOG-u12 claims) + L0-62881 boundary (MERGE-M12) + G4-negative.
No source reads. Exit 0 always; verdict in SUMMARY.txt.
"""
import json, os, subprocess

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
OUT = os.path.dirname(os.path.abspath(__file__))
SELS = ["e00", "e01", "e05", "e09"]
BIG = [22, 23, 24, 30, 50, 64, 100, 200, 258, 259, 264, 265, 300, 1000, 4096, 5000]
SMALL = [1, 2, 5, 9, 10, 15, 21]
BYTES = [0x41, 0x00, 0xFF]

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

def tag_of(enc_bytes, rc):
    if rc != 0:
        return f"exit-{rc}"
    if not enc_bytes:
        return "EMPTY"
    t = enc_bytes[0]
    return {0x00: "RAW", 0x01: "COMP", 0xFF: "END"}.get(t, f"TAG-{t:02x}")

def cells():
    out = []
    # --- R2 corpus verbatim (101 cells) ---
    for sel in SELS:
        sizes = BIG + SMALL + [0]
        for i, n in enumerate(sizes):
            b = BYTES[i % 3]
            out.append((f"run{n}-{sel}-b{b:02x}", sel, bytes([b]) * n))
    out.append(("seq-e05", "e05", bytes(i % 256 for i in range(300))))
    out.append(("text-e05", "e05", (b"lorem ipsum dolor sit amet " * 20)[:500]))
    out.append(("altAB-e05", "e05", b"AB" * 150))
    out.append(("period7-e05", "e05", (b"ABCDEFG" * 50)[:350]))
    x = 12345
    rnd = bytearray()
    for _ in range(400):
        x = (1103515245 * x + 12345) & 0x7FFFFFFF
        rnd.append((x >> 16) & 0xFF)
    out.append(("lcg-e05", "e05", bytes(rnd)))
    # --- R3: SHAPE-P sweeps (u12 claims) ---
    def period(pat, n):
        q, r = divmod(n, len(pat))
        return pat * q + pat[:r]
    # altAB p=2 threshold sweep x L1/L5/L9
    for sel in ["e01", "e05", "e09"]:
        for n in [21, 22, 23, 24, 25, 28, 29, 30, 35, 100, 300, 1000]:
            out.append((f"p2-n{n}-{sel}", sel, period(b"AB", n)))
    # altAB L0 control (expect RAW)
    for n in [23, 35, 100]:
        out.append((f"p2-n{n}-e00", "e00", period(b"AB", n)))
    # period7 p=7 threshold sweep
    for n in [21, 22, 28, 29, 30, 35, 100, 300, 1000]:
        out.append((f"p7-n{n}-e05", "e05", period(b"ABCDEFG", n)))
    for sel in ["e01", "e09"]:
        for n in [29, 100]:
            out.append((f"p7-n{n}-{sel}", sel, period(b"ABCDEFG", n)))
    # other periods p=3..6,8
    for p, pat in [(3, b"ABC"), (4, b"ABCD"), (5, b"ABCDE"),
                   (6, b"ABCDEF"), (8, b"ABCDEFGH")]:
        ns = [30, 100, 300] if p in (3, 8) else [100]
        for n in ns:
            out.append((f"p{p}-n{n}-e05", "e05", period(pat, n)))
    # G4-negative: rep2-live kill -> expect RAW
    out.append(("g4neg-e05", "e05", b"AABA" * 100))
    # L0-62881 boundary (M12): S4.2 REPEAT-lit ceiling 62880
    out.append(("run62880-e00", "e00", b"A" * 62880))
    out.append(("run62881-e00", "e00", b"A" * 62881))
    return out

def main():
    rows = []
    for cid, sel, data in cells():
        n = len(data)
        slack = n + 1024
        prc, penc = run_cli(PORT, "enc", sel, data)
        orc, oenc = run_cli(ORACLE, "enc", sel, data)
        ptag, otag = tag_of(penc, prc), tag_of(oenc, orc)
        prc2, penc2 = run_cli(PORT, "enc", sel, data)
        nondet = (penc != penc2 or prc != prc2)
        if prc == 0:
            drc, dout = run_cli(PORT, "dec", sel, penc, slack)
            self_rt = "PASS" if (drc == 0 and dout == data) else f"exit-{drc}"
        else:
            self_rt = "NOENC"
        if prc == 0:
            xrc, xout = run_cli(ORACLE, "dec", sel, penc, slack)
            o_dec_p = "PASS" if (xrc == 0 and xout == data) else f"exit-{xrc}"
        else:
            o_dec_p = "NOENC"
        if orc == 0:
            yrc, yout = run_cli(PORT, "dec", sel, oenc, slack)
            p_dec_o = "PASS" if (yrc == 0 and yout == data) else f"exit-{yrc}"
        else:
            p_dec_o = "NOENC"
        ident = (prc == 0 and orc == 0 and penc == oenc)
        r = {"id": cid, "sel": sel, "n": n, "ptag": ptag, "otag": otag,
             "self": self_rt, "o_dec_p": o_dec_p, "p_dec_o": p_dec_o,
             "ident": ident, "nondet": nondet,
             "plen": len(penc) if prc == 0 else -1,
             "olen": len(oenc) if orc == 0 else -1}
        # N35 pin bytes for altAB-35 cells
        if cid.startswith("p2-n35-") and prc == 0 and len(penc) >= 13:
            r["pin11_13"] = penc[11:13].hex()
        if cid.startswith("p2-n35-") and orc == 0 and len(oenc) >= 13:
            r["opin11_13"] = oenc[11:13].hex()
        rows.append(r)
    with open(os.path.join(OUT, "results.jsonl"), "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    def cnt(pred):
        return sum(1 for r in rows if pred(r))
    r2ids = set()
    for sel in SELS:
        for i, nn in enumerate(BIG + SMALL + [0]):
            r2ids.add(f"run{nn}-{sel}-b{BYTES[i % 3]:02x}")
    r2ids.update(["seq-e05", "text-e05", "altAB-e05", "period7-e05", "lcg-e05"])
    r2 = [r for r in rows if r["id"] in r2ids]
    r3new = [r for r in rows if r["id"] not in r2ids]
    comp = [r for r in rows if r["ptag"] == "COMP"]
    lines = []
    lines.append(f"cells={len(rows)} (r2subset={len(r2)} new={len(r3new)}) "
                 f"port_COMP={cnt(lambda r: r['ptag']=='COMP')} "
                 f"port_RAW={cnt(lambda r: r['ptag']=='RAW')} "
                 f"port_END={cnt(lambda r: r['ptag']=='END')} "
                 f"port_fail={cnt(lambda r: r['ptag'].startswith('exit') or r['ptag']=='EMPTY')}")
    lines.append(f"oracle_COMP={cnt(lambda r: r['otag']=='COMP')} "
                 f"oracle_RAW={cnt(lambda r: r['otag']=='RAW')} "
                 f"oracle_END={cnt(lambda r: r['otag']=='END')}")
    lines.append(f"self_COMP_pass={cnt(lambda r: r['ptag']=='COMP' and r['self']=='PASS')}/{len(comp)} "
                 f"self_RAW_pass={cnt(lambda r: r['ptag']=='RAW' and r['self']=='PASS')}/"
                 f"{cnt(lambda r: r['ptag']=='RAW')}")
    lines.append(f"self_all_pass={cnt(lambda r: r['self']=='PASS')} "
                 f"nondet={cnt(lambda r: r['nondet'])}")
    lines.append(f"oracle_dec_port={cnt(lambda r: r['o_dec_p']=='PASS')} "
                 f"port_dec_oracle={cnt(lambda r: r['p_dec_o']=='PASS')} "
                 f"byte_ident={cnt(lambda r: r['ident'])}")
    for sel in SELS:
        c = [r for r in rows if r['sel'] == sel and r['ptag'] == 'COMP']
        p = [r for r in c if r['self'] == 'PASS']
        lines.append(f"{sel}: COMP={len(c)} self_pass={len(p)}")
    # R2-subset line (delta-exact)
    lines.append(f"R2SUBSET port_COMP={sum(1 for r in r2 if r['ptag']=='COMP')} "
                 f"self_COMP={sum(1 for r in r2 if r['ptag']=='COMP' and r['self']=='PASS')} "
                 f"o_dec_p={sum(1 for r in r2 if r['o_dec_p']=='PASS')} "
                 f"p_dec_o={sum(1 for r in r2 if r['p_dec_o']=='PASS')} "
                 f"ident={sum(1 for r in r2 if r['ident'])}")
    # periodic shape detail
    for r in sorted(r3new, key=lambda r: r["id"]):
        if r["id"].startswith("run62"):
            continue
        lines.append(f"SHAPE {r['id']} n={r['n']} ptag={r['ptag']} otag={r['otag']} "
                     f"self={r['self']} o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']} "
                     f"ident={r['ident']} plen={r['plen']} olen={r['olen']}"
                     + (f" pin={r.get('pin11_13')} opin={r.get('opin11_13')}" if "pin11_13" in r or "opin11_13" in r else ""))
    for r in rows:
        if r["id"].startswith("run62"):
            lines.append(f"L0BIG {r['id']} ptag={r['ptag']} otag={r['otag']} "
                         f"self={r['self']} o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']} "
                         f"ident={r['ident']} plen={r['plen']} olen={r['olen']}")
    for r in rows:
        if r["ptag"] == "COMP" and r["self"] != "PASS":
            lines.append(f"COMP-FAIL {r['id']} n={r['n']} self={r['self']} o_dec_p={r['o_dec_p']}")
    for r in rows:
        if r["nondet"] or (r["ptag"] not in ("RAW", "COMP", "END")):
            lines.append(f"ODD {r['id']} ptag={r['ptag']} nondet={r['nondet']}")
    for r in rows:
        if r["n"] == 0:
            lines.append(f"ZERO {r['id']} ptag={r['ptag']} otag={r['otag']} self={r['self']}")
    open(os.path.join(OUT, "SUMMARY.txt"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))

main()
