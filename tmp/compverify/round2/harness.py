#!/usr/bin/env python3
"""COMP-VERIFY round2 harness. Black-box stdio vs port_cli + oracle_probe.
Corpus mirrors round1 (COMP-VERIFY.md): 24 runs/sel x4 + 5 non-runs = 101.
No source reads. Exit 0 always; verdict in SUMMARY.txt.
"""
import json, os, subprocess, sys, hashlib

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
OUT = os.path.dirname(os.path.abspath(__file__))
SELS = ["e00", "e01", "e05", "e09"]
BIG = [22, 23, 24, 30, 50, 64, 100, 200, 258, 259, 264, 265, 300, 1000, 4096, 5000]
SMALL = [1, 2, 5, 9, 10, 15, 21]
BYTES = [0x41, 0x00, 0xFF]

def run_cli(cli, op, sel, data, dec_size=None, timeout=30):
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
    for sel in SELS:
        sizes = BIG + SMALL + [0]
        for i, n in enumerate(sizes):
            b = BYTES[i % 3]
            out.append((f"run{n}-{sel}-b{b:02x}", sel, bytes([b]) * n))
    # 5 non-runs on e05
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
    return out

def main():
    rows = []
    for cid, sel, data in cells():
        n = len(data)
        slack = n + 1024
        prc, penc = run_cli(PORT, "enc", sel, data)
        orc, oenc = run_cli(ORACLE, "enc", sel, data)
        ptag, otag = tag_of(penc, prc), tag_of(oenc, orc)
        # determinism: re-encode port
        prc2, penc2 = run_cli(PORT, "enc", sel, data)
        nondet = (penc != penc2 or prc != prc2)
        # self roundtrip port dec(port enc)
        if prc == 0:
            drc, dout = run_cli(PORT, "dec", sel, penc, slack)
            self_rt = "PASS" if (drc == 0 and dout == data) else f"exit-{drc}"
        else:
            self_rt = "NOENC"
        # oracle dec(port enc)
        if prc == 0:
            xrc, xout = run_cli(ORACLE, "dec", sel, penc, slack)
            o_dec_p = "PASS" if (xrc == 0 and xout == data) else f"exit-{xrc}"
        else:
            o_dec_p = "NOENC"
        # port dec(oracle enc)
        if orc == 0:
            yrc, yout = run_cli(PORT, "dec", sel, oenc, slack)
            p_dec_o = "PASS" if (yrc == 0 and yout == data) else f"exit-{yrc}"
        else:
            p_dec_o = "NOENC"
        ident = (prc == 0 and orc == 0 and penc == oenc)
        rows.append({"id": cid, "sel": sel, "n": n, "ptag": ptag, "otag": otag,
                     "self": self_rt, "o_dec_p": o_dec_p, "p_dec_o": p_dec_o,
                     "ident": ident, "nondet": nondet,
                     "plen": len(penc) if prc == 0 else -1,
                     "olen": len(oenc) if orc == 0 else -1})
    with open(os.path.join(OUT, "results.jsonl"), "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    # summary
    def cnt(pred):
        return sum(1 for r in rows if pred(r))
    comp = [r for r in rows if r["ptag"] == "COMP"]
    lines = []
    lines.append(f"cells={len(rows)} port_COMP={cnt(lambda r: r['ptag']=='COMP')} "
                 f"port_RAW={cnt(lambda r: r['ptag']=='RAW')} port_END={cnt(lambda r: r['ptag']=='END')} "
                 f"port_fail={cnt(lambda r: r['ptag'].startswith('exit') or r['ptag']=='EMPTY')}")
    lines.append(f"oracle_COMP={cnt(lambda r: r['otag']=='COMP')} oracle_RAW={cnt(lambda r: r['otag']=='RAW')} "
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
    # failures detail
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
