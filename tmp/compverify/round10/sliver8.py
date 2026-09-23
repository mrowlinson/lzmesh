#!/usr/bin/env python3
"""COMP-VERIFY round9 sliver-8 forensics (M24/u22). Black-box stdio only.
Probes all 8 sliver windows (16394-16397 + 49162-49165, 0x41 texture):
legs (self / o_dec_p / p_dec_o / ident / nondet) + frame forensics on
PORT bytes: first-header ds, RAW-tail tag+u32, END-exact, block walk.
Exit 0 always; verdict in SLIVER8.txt."""
import json, os, struct, subprocess

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round10/bin-freeze/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
OUT = os.path.dirname(os.path.abspath(__file__))

def run_cli(cli, op, sel, data, dec_size=None, timeout=120):
    env = dict(os.environ)
    if dec_size is not None:
        env["DECODE_SIZE"] = str(dec_size)
    try:
        p = subprocess.run([cli, op, sel], input=data, capture_output=True,
                           env=env, timeout=timeout)
        return p.returncode, p.stdout
    except subprocess.TimeoutExpired:
        return ("TIMEOUT", b"")

def walk(enc):
    """Walk blocks: COMP hdr(5: tag+u32 ds)+body, RAW hdr(5: tag+u32 len)+payload,
    END(1). Returns (ds_list, raw_list, end_ok, err). Body lengths derived from
    total: COMP body = 21B for single-COMP L0-run shape only when frame is
    single-block; for multi-block, locate next tag by scanning candidate
    offsets is ambiguous -> instead verify: hdr0 ds, then find RAW tail by
    (len - tail) anchor and END tag. Generic: parse headers at 0, then use
    known L0-run COMP body size 21 (26B block) vs RAW tail (5+ds)."""
    if not enc or enc[0] != 0x01:
        return ([], [], False, "not-COMP-first")
    ds, raw, off = [], [], 0
    n = len(enc)
    # multi-block L0-run: COMP blocks are 26B each except last may be RAW tail
    while off < n:
        t = enc[off]
        if t == 0xFF:
            return (ds, raw, off == n - 1, None if off == n - 1 else "trailing-past-END")
        if off + 5 > n:
            return (ds, raw, False, "trunc-hdr")
        v = struct.unpack("<I", enc[off+1:off+5])[0]
        if t == 0x01:
            ds.append(v)
            # COMP body: 21B if another block follows or END follows at +26;
            # last-COMP-block body is also 21B for L0-run shape (27B single).
            off += 26
            if off > n:
                return (ds, raw, False, "comp-overrun")
        elif t == 0x00:
            raw.append(v)
            off += 5 + v
            if off > n:
                return (ds, raw, False, "raw-overrun")
        else:
            return (ds, raw, False, f"bad-tag-{t:02x}@{off}")
    return (ds, raw, False, "no-END")

rows = []
for n in [16394, 16395, 16396, 16397, 49162, 49163, 49164, 49165]:
    data = b"A" * n
    slack = n + 1024
    prc, penc = run_cli(PORT, "enc", "e00", data)
    orc, oenc = run_cli(ORACLE, "enc", "e00", data)
    prc2, penc2 = run_cli(PORT, "enc", "e00", data)
    r = {"n": n, "prc": prc, "orc": orc,
         "plen": len(penc) if prc == 0 else -1,
         "olen": len(oenc) if orc == 0 else -1,
         "nondet": (penc != penc2 or prc != prc2)}
    if prc == 0:
        drc, dout = run_cli(PORT, "dec", "e00", penc, slack)
        r["self"] = "PASS" if (drc == 0 and dout == data) else f"exit-{drc}"
        xrc, xout = run_cli(ORACLE, "dec", "e00", penc, slack)
        r["o_dec_p"] = "PASS" if (xrc == 0 and xout == data) else f"exit-{xrc}"
        pds, praw, pend, perr = walk(penc)
        r["p_ds"] = pds; r["p_raw"] = praw; r["p_end"] = pend; r["p_walkerr"] = perr
        r["p_hex"] = penc.hex()
    else:
        r["self"] = r["o_dec_p"] = "NOENC"
    if orc == 0:
        yrc, yout = run_cli(PORT, "dec", "e00", oenc, slack)
        r["p_dec_o"] = "PASS" if (yrc == 0 and yout == data) else f"exit-{yrc}"
        ods, oraw, oend, oerr = walk(oenc)
        r["o_ds"] = ods; r["o_raw"] = oraw; r["o_end"] = oend; r["o_walkerr"] = oerr
    else:
        r["p_dec_o"] = "NOENC"
    r["ident"] = (prc == 0 and orc == 0 and penc == oenc)
    rows.append(r)

with open(os.path.join(OUT, "sliver8.jsonl"), "w") as f:
    for r in rows:
        f.write(json.dumps(r) + "\n")

L = []
for r in rows:
    L.append(f"SLIVER n={r['n']} plen={r['plen']} olen={r['olen']} "
             f"self={r['self']} o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']} "
             f"ident={r['ident']} nondet={r['nondet']} "
             f"p_ds={r.get('p_ds')} p_raw={r.get('p_raw')} p_end={r.get('p_end')} "
             f"o_ds={r.get('o_ds')} o_raw={r.get('o_raw')} o_end={r.get('o_end')}")
    if r.get("p_walkerr") or r.get("o_walkerr"):
        L.append(f"  walkerr p={r.get('p_walkerr')} o={r.get('o_walkerr')}")
# tail-12 hex pin (n=16397): RAW tail tag00+u32(12)+12 literals+END
r12 = [r for r in rows if r["n"] == 16397][0]
L.append(f"TAIL12-HEX p={r12['p_hex'][-2*(5+12+1):]}")
L.append(f"TOTAL slivers=8 ident={sum(1 for r in rows if r['ident'])} "
         f"self={sum(1 for r in rows if r['self']=='PASS')}/8 "
         f"o_dec_p={sum(1 for r in rows if r['o_dec_p']=='PASS')}/8 "
         f"p_dec_o={sum(1 for r in rows if r['p_dec_o']=='PASS')}/8 "
         f"p_end={sum(1 for r in rows if r.get('p_end'))}/8 "
         f"nondet={sum(1 for r in rows if r['nondet'])}")
open(os.path.join(OUT, "SLIVER8.txt"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
