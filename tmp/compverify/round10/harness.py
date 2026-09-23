#!/usr/bin/env python3
"""COMP-VERIFY round4 harness. Black-box stdio vs port_cli + oracle_probe.
Corpus = R3's 165 cells byte-verbatim (delta-exact) + M12/u16 new cells
(L0 65535/65536/32768/100k + general 62881 x3) + EXP cap-sweep section.
No source reads. Exit 0 always; verdict in SUMMARY.txt.
"""
import json, os, subprocess

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round10/bin-freeze/port_cli"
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
    for sel in ["e01", "e05", "e09"]:
        for n in [21, 22, 23, 24, 25, 28, 29, 30, 35, 100, 300, 1000]:
            out.append((f"p2-n{n}-{sel}", sel, period(b"AB", n)))
    for n in [23, 35, 100]:
        out.append((f"p2-n{n}-e00", "e00", period(b"AB", n)))
    for n in [21, 22, 28, 29, 30, 35, 100, 300, 1000]:
        out.append((f"p7-n{n}-e05", "e05", period(b"ABCDEFG", n)))
    for sel in ["e01", "e09"]:
        for n in [29, 100]:
            out.append((f"p7-n{n}-{sel}", sel, period(b"ABCDEFG", n)))
    for p, pat in [(3, b"ABC"), (4, b"ABCD"), (5, b"ABCDE"),
                   (6, b"ABCDEF"), (8, b"ABCDEFGH")]:
        ns = [30, 100, 300] if p in (3, 8) else [100]
        for n in ns:
            out.append((f"p{p}-n{n}-e05", "e05", period(pat, n)))
    out.append(("g4neg-e05", "e05", b"AABA" * 100))
    out.append(("run62880-e00", "e00", b"A" * 62880))
    out.append(("run62881-e00", "e00", b"A" * 62881))
    # --- R4: M12/u16 new cells ---
    out.append(("run65535-e00", "e00", b"A" * 65535))
    out.append(("run65536-e00", "e00", b"A" * 65536))
    out.append(("run32768-e00", "e00", b"A" * 32768))
    out.append(("run100000-e00", "e00", b"A" * 100000))
    out.append(("run62881-e01", "e01", b"A" * 62881))
    out.append(("run62881-e05", "e05", b"A" * 62881))
    out.append(("run62881-e09", "e09", b"A" * 62881))
    # --- R4: U15 SHAPE-P-LONG (M18: AABA/AAAB/AABABA long periodic RAW->COMP) ---
    out.append(("aaba64-e05", "e05", b"AABA" * 16))
    out.append(("aaba100-e05", "e05", b"AABA" * 25))
    out.append(("aaba300-e05", "e05", b"AABA" * 75))
    out.append(("aaab100-e05", "e05", b"AAAB" * 25))
    out.append(("aababa100-e05", "e05", (b"AABABA" * 17)[:100]))
    out.append(("aaba100-e01", "e01", b"AABA" * 25))
    out.append(("aaba100-e09", "e09", b"AABA" * 25))
    return out

def exp_sweep():
    """EXP cap-sweep: legit COMP decoded under small caps, port vs oracle.
    Returns list of dicts. No giant allocs: caps <= n+1024, inputs legit."""
    rows = []
    # selected (id, sel, data) with known COMP output
    targets = [
        ("run62880-e00", "e00", b"A" * 62880),
        ("p2-n1000-e05", "e05", (b"AB" * 500)[:1000]),
        ("run5000-e05", "e05", b"A" * 5000),
    ]
    capsets = {
        "run62880-e00": [511, 512, 513, 1536, 62880, 63904],
        "p2-n1000-e05": [511, 512, 513, 1536, 2024],
        "run5000-e05": [511, 512, 513, 1536, 6024],
    }
    for cid, sel, data in targets:
        n = len(data)
        prc, penc = run_cli(PORT, "enc", sel, data)
        orc, oenc = run_cli(ORACLE, "enc", sel, data)
        for src_label, erc, ebytes in (("port", prc, penc), ("oracle", orc, oenc)):
            if erc != 0:
                rows.append({"exp": cid, "src": src_label, "enc": f"exit-{erc}"})
                continue
            for cap in capsets[cid]:
                drc_p, dout_p = run_cli(PORT, "dec", sel, ebytes, cap)
                drc_o, dout_o = run_cli(ORACLE, "dec", sel, ebytes, cap)
                # prefix check: short cap => len==cap and prefix of full?
                rows.append({"exp": cid, "src": src_label, "cap": cap,
                             "plen": len(ebytes),
                             "prc": drc_p, "oplen_p": len(dout_p) if isinstance(dout_p, bytes) else -1,
                             "orc": drc_o, "oplen_o": len(dout_o) if isinstance(dout_o, bytes) else -1,
                             "bytes_ident": (dout_p == dout_o),
                             "p_prefix_ok": (dout_p == data[:len(dout_p)]),
                             "o_prefix_ok": (dout_o == data[:len(dout_o)])})
    # giant-ds forge: ds->0x5B000200 on oracle period-512 COMP, capped decodes only
    try:
        raw512 = (b"AB" * 256)[:512]
        frc, fenc = run_cli(ORACLE, "enc", "e05", raw512)
        if frc == 0 and len(fenc) >= 10 and fenc[0] == 0x01:
            import struct
            mut = bytearray(fenc)
            mut[1:5] = struct.pack("<I", 0x5B000200)
            mut = bytes(mut)
            for cap in (512, 1536):
                drc_p, dout_p = run_cli(PORT, "dec", "e05", mut, cap)
                drc_o, dout_o = run_cli(ORACLE, "dec", "e05", mut, cap)
                rows.append({"exp": "giant-ds", "src": "oracle-mutant", "cap": cap,
                             "plen": len(mut),
                             "prc": drc_p, "oplen_p": len(dout_p) if isinstance(dout_p, bytes) else -1,
                             "orc": drc_o, "oplen_o": len(dout_o) if isinstance(dout_o, bytes) else -1,
                             "bytes_ident": (dout_p == dout_o),
                             "p_prefix_ok": (dout_p == raw512[:len(dout_p)]),
                             "o_prefix_ok": (dout_o == raw512[:len(dout_o)])})
        else:
            rows.append({"exp": "giant-ds", "src": "oracle-mutant", "enc": "no-COMP-base"})
    except Exception as e:
        rows.append({"exp": "giant-ds", "error": repr(e)})
    return rows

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
        if cid.startswith("p2-n35-") and prc == 0 and len(penc) >= 13:
            r["pin11_13"] = penc[11:13].hex()
        if cid.startswith("p2-n35-") and orc == 0 and len(oenc) >= 13:
            r["opin11_13"] = oenc[11:13].hex()
        rows.append(r)
    with open(os.path.join(OUT, "results.jsonl"), "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    # EXP sweep (separate file, no giant allocs)
    exprows = exp_sweep()
    with open(os.path.join(OUT, "exp.jsonl"), "w") as f:
        for r in exprows:
            f.write(json.dumps(r) + "\n")
    def cnt(pred):
        return sum(1 for r in rows if pred(r))
    # R3 id set (165) for delta-exact subset
    r3ids = set()
    for sel in SELS:
        for i, nn in enumerate(BIG + SMALL + [0]):
            r3ids.add(f"run{nn}-{sel}-b{BYTES[i % 3]:02x}")
    r3ids.update(["seq-e05", "text-e05", "altAB-e05", "period7-e05", "lcg-e05"])
    def period(pat, n):
        q, r = divmod(n, len(pat))
        return pat * q + pat[:r]
    for sel in ["e01", "e05", "e09"]:
        for n in [21, 22, 23, 24, 25, 28, 29, 30, 35, 100, 300, 1000]:
            r3ids.add(f"p2-n{n}-{sel}")
    for n in [23, 35, 100]:
        r3ids.add(f"p2-n{n}-e00")
    for n in [21, 22, 28, 29, 30, 35, 100, 300, 1000]:
        r3ids.add(f"p7-n{n}-e05")
    for sel in ["e01", "e09"]:
        for n in [29, 100]:
            r3ids.add(f"p7-n{n}-{sel}")
    for p in [3, 4, 5, 6, 8]:
        ns = [30, 100, 300] if p in (3, 8) else [100]
        for n in ns:
            r3ids.add(f"p{p}-n{n}-e05")
    r3ids.add("g4neg-e05")
    r3ids.add("run62880-e00")
    r3ids.add("run62881-e00")
    r3 = [r for r in rows if r["id"] in r3ids]
    r4new = [r for r in rows if r["id"] not in r3ids]
    comp = [r for r in rows if r["ptag"] == "COMP"]
    lines = []
    lines.append(f"cells={len(rows)} (r3subset={len(r3)} new={len(r4new)}) "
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
        c = [r for r in rows if r["sel"] == sel and r["ptag"] == "COMP"]
        p = [r for r in c if r["self"] == "PASS"]
        lines.append(f"{sel}: COMP={len(c)} self_pass={len(p)}")
    lines.append(f"R3SUBSET port_COMP={sum(1 for r in r3 if r['ptag']=='COMP')} "
                 f"self_COMP={sum(1 for r in r3 if r['ptag']=='COMP' and r['self']=='PASS')} "
                 f"o_dec_p={sum(1 for r in r3 if r['o_dec_p']=='PASS')} "
                 f"p_dec_o={sum(1 for r in r3 if r['p_dec_o']=='PASS')} "
                 f"ident={sum(1 for r in r3 if r['ident'])}")
    for r in sorted(r4new, key=lambda r: r["id"]):
        lines.append(f"R4NEW {r['id']} n={r['n']} ptag={r['ptag']} otag={r['otag']} "
                     f"self={r['self']} o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']} "
                     f"ident={r['ident']} plen={r['plen']} olen={r['olen']}")
    for r in rows:
        if r["id"] in ("run62880-e00", "run62881-e00"):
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
    # EXP summary lines
    for e in exprows:
        if "cap" in e:
            lines.append(f"EXP {e['exp']}/{e['src']} cap={e['cap']} plen={e['plen']} "
                         f"prc={e['prc']} plen_p={e['oplen_p']} orc={e['orc']} plen_o={e['oplen_o']} "
                         f"ident={e['bytes_ident']} ppref={e['p_prefix_ok']} opref={e['o_prefix_ok']}")
        else:
            lines.append(f"EXP {e.get('exp')}/{e.get('src')} note={e.get('enc', e.get('error'))}")
    open(os.path.join(OUT, "SUMMARY.txt"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))

main()
