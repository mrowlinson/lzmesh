#!/usr/bin/env python3
"""boundtblE runner. predictions disk-first already. black-box only."""
import os, struct, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.join(HERE, "enc_probe")
DYLIB = os.environ.get("TARGET_DYLIB", "/usr/lib/libcompression.dylib")
LOG = os.path.join(HERE, "run.log")

CELLS = [
    # (cell, sel, L, d, pred)
    (0, 0xE00, 3, 4095, "T"),
    (1, 0xE00, 3, 4096, "S"),
    (2, 0xE00, 4, 65535, "T"),
    (3, 0xE00, 4, 65536, "S"),
    (4, 0xE00, 5, 1048575, "T"),
    (5, 0xE00, 5, 1048576, "S"),
    (6, 0xE09, 3, 4095, "T"),
    (7, 0xE09, 3, 4096, "S"),
    (8, 0xE09, 4, 65535, "T"),
    (9, 0xE09, 4, 65536, "S"),
    (10, 0xE09, 5, 1048575, "T"),
    (11, 0xE09, 5, 1048576, "S"),
]

def build_input(L, d, cell_idx, control=False):
    # P distinct bytes: P[j]=0xA0+j. Uniform P flawed (rep dist-1 encodes 2nd P, never new_dist).
    P = bytes([0xA0 + j for j in range(L)])
    fill_len = d - L
    assert fill_len >= 0
    fill = bytes([0xCC]) * fill_len
    P2 = bytearray(P)
    if control:
        P2[-1] ^= 0xFF
    P2 = bytes(P2)
    suf = bytes([0xDD]) * 200
    return P + fill + P2 + suf

def parse_stream(b):
    """walk blocks. return dict total_dist, n_blocks, per-block list, err."""
    pos = 0
    n = len(b)
    total_dist = 0
    blocks = []
    while True:
        if pos >= n:
            return {"err": "overrun", "total_dist": total_dist, "blocks": blocks}
        tag = b[pos]
        if tag == 0xFF:
            if pos != n - 1:
                return {"err": f"END not final pos={pos} n={n}", "total_dist": total_dist, "blocks": blocks}
            break
        elif tag == 0x00:
            if pos + 5 > n:
                return {"err": "raw hdr trunc", "total_dist": total_dist, "blocks": blocks}
            ds = struct.unpack_from("<I", b, pos + 1)[0]
            blocks.append(("raw", ds, None))
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n:
                return {"err": "comp hdr trunc", "total_dist": total_dist, "blocks": blocks}
            ds = struct.unpack_from("<I", b, pos + 1)[0]
            bit_off = struct.unpack_from("<H", b, pos + 5)[0]
            foot_off = struct.unpack_from("<H", b, pos + 7)[0]
            fpos = pos + foot_off
            if fpos + 10 > n:
                return {"err": f"footer oob pos={pos} fo={foot_off}", "total_dist": total_dist, "blocks": blocks}
            flags, tok_c, len_c, lit_c, dist_c = struct.unpack_from("<HHHHH", b, fpos)
            total_dist += dist_c
            blocks.append(("comp", ds, {"bit_off": bit_off, "foot_off": foot_off, "flags": flags,
                                        "tok": tok_c, "len": len_c, "lit": lit_c, "dist": dist_c,
                                        "pos": pos}))
            pos += foot_off + 10
        else:
            return {"err": f"bad tag {tag:#x} at {pos}", "total_dist": total_dist, "blocks": blocks}
        if pos > n:
            return {"err": "pos>len", "total_dist": total_dist, "blocks": blocks}
    return {"err": None, "total_dist": total_dist, "blocks": blocks}

def encode(sel, in_path, out_path):
    r = subprocess.run([PROBE, DYLIB, hex(sel), in_path, out_path],
                       capture_output=True, text=True)
    return r

def main():
    t0 = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    with open(LOG, "w") as lf:
        lf.write(f"boundtblE run start {t0} dylib={DYLIB}\n")
        lf.write(f"probe={PROBE}\n")
    results = []
    for idx, (cell, sel, L, d, pred) in enumerate(CELLS):
        p_in = os.path.join(HERE, f"cell{cell:02d}_planted.bin")
        c_in = os.path.join(HERE, f"cell{cell:02d}_control.bin")
        p_out = os.path.join(HERE, f"cell{cell:02d}_planted.lz")
        c_out = os.path.join(HERE, f"cell{cell:02d}_control.lz")
        pb = build_input(L, d, cell, control=False)
        cb = build_input(L, d, cell, control=True)
        open(p_in, "wb").write(pb)
        open(c_in, "wb").write(cb)
        rp = encode(sel, p_in, p_out)
        rc = encode(sel, c_in, c_out)
        row = {"cell": cell, "sel": sel, "L": L, "d": d, "pred": pred,
               "in_len": len(pb)}
        if rp.returncode != 0:
            row.update({"err": f"planted encode rc={rp.returncode} {rp.stderr.strip()}"})
            results.append(row)
            continue
        if rc.returncode != 0:
            row.update({"err": f"control encode rc={rc.returncode} {rc.stderr.strip()}"})
            results.append(row)
            continue
        pe = open(p_out, "rb").read()
        ce = open(c_out, "rb").read()
        pp = parse_stream(pe)
        cp = parse_stream(ce)
        row.update({
            "p_enc": len(pe), "c_enc": len(ce),
            "p_dist": pp.get("total_dist"), "c_dist": cp.get("total_dist"),
            "p_err": pp.get("err"), "c_err": cp.get("err"),
            "p_blocks": len(pp.get("blocks", [])), "c_blocks": len(cp.get("blocks", [])),
            "p_detail": pp.get("blocks"), "c_detail": cp.get("blocks"),
        })
        if pp.get("err") or cp.get("err"):
            row["meas"] = "ERR"
        else:
            if row["p_dist"] == 1 and row["c_dist"] == 0:
                row["meas"] = "T"
            elif row["p_dist"] == 0 and row["c_dist"] == 0:
                row["meas"] = "S"
            else:
                row["meas"] = f"ANOM(p={row['p_dist']},c={row['c_dist']})"
        row["match"] = "Y" if row["meas"] == pred else "N"
        results.append(row)
        # checkpoint every 3 cells
        if (idx + 1) % 3 == 0 or (idx + 1) == len(CELLS):
            with open(LOG, "a") as lf:
                lf.write(f"--- checkpoint {idx+1}/12 ---\n")
                for r2 in results[-3:]:
                    lf.write(f"cell{r2['cell']:02d} sel={r2['sel']:#x} L={r2['L']} d={r2['d']} "
                             f"pred={r2['pred']} meas={r2.get('meas')} match={r2.get('match')} "
                             f"p_dist={r2.get('p_dist')} c_dist={r2.get('c_dist')} "
                             f"p_enc={r2.get('p_enc')} c_enc={r2.get('c_enc')} "
                             f"p_blk={r2.get('p_blocks')} c_blk={r2.get('c_blocks')} "
                             f"in={r2.get('in_len')}\n")
            print(f"checkpoint {idx+1}/12 done", flush=True)
    # final log full
    score = sum(1 for r in results if r.get("match") == "Y")
    with open(LOG, "a") as lf:
        lf.write(f"=== final {score}/12 ===\n")
        for r in results:
            lf.write(f"{r}\n")
    print(f"score {score}/12")
    for r in results:
        print(f"cell{r['cell']:02d} sel={r['sel']:#x} L={r['L']} d={r['d']} "
              f"pred={r['pred']} meas={r.get('meas')} match={r.get('match')} "
              f"p_dist={r.get('p_dist')} c_dist={r.get('c_dist')} "
              f"p_enc={r.get('p_enc')} c_enc={r.get('c_enc')}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
