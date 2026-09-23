#!/usr/bin/env python3
"""sweep.py — copysteps-A: L=1..64 x d={1,2,4,8,16,32}. Craft + Apple decode + memmove compare.
Writes: cells.csv (append, flushed per cell), matrix checkpoint every 16 cells, per-cell raw logs.
All paths under tmp/copystepsA only.
"""
import os, subprocess, struct, hashlib, sys, time

W = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/copystepsA"
H = os.path.join(W, "mesh_copy_probe")
CELLS_CSV = os.path.join(W, "cells.csv")
RAWLOG = os.path.join(W, "raw.log")
MATRIX_MD = os.path.join(W, "COPYSTEPS_A.md")
CHECKPOINT_EVERY = 16

DS = [1, 2, 4, 8, 16, 32]
LS = list(range(1, 65))

def dist_params(d):
    v = d + 7
    sb = (v.bit_length() - 1) - 3
    assert sb >= 0, d
    low3 = v & 7
    sym = (sb << 3) | low3
    suffix = ((v >> 3) & ((1 << sb) - 1)) if sb > 0 else 0
    # verify invert
    rec = (8 << sb) + low3 + 8 * suffix - 7
    assert rec == d, (d, sb, low3, suffix, rec)
    return sb, low3, sym, suffix

def rep_token(L):
    """return (token_byte, [extras]) for new_dist=0 rep0. None if L<2."""
    if L < 2:
        return None
    mc = L - 2
    if L <= 8:
        return (mc & 0xFF, [])
    else:
        return (0x07, [L - 9])

def new_token(L):
    if L < 2:
        return None
    mc = L - 2
    if L <= 32:
        return ((0x20 | mc) & 0xFF, [])
    else:
        return (0x3F, [L - 33])

def build_bitstream_for_suffixes(sb, suffixes):
    """Dc suffixes, lane i gets suffixes[i] (sb bits each). Only Dc==1 supported (lane0).
    Returns bitstream bytes. Empty if sb==0."""
    if sb == 0:
        assert all(s == 0 for s in suffixes)
        return b""
    assert len(suffixes) == 1, "only Dc==1 bitstream supported"
    sfx = suffixes[0]
    assert 0 <= sfx < (1 << sb)
    # lane0: 1 payload byte holding sb bits LSB-first; lanes1..7 empty
    lane0 = bytes([sfx & 0xFF])
    payload = lane0  # size 1
    ib = 1  # index_bits: max_lane_bytes=1 -> floor(log2(1))+1
    # index fields: [1,0,0,0,0,0,0] packed 1 bit each -> byte0=0x01
    idx = bytes([0x01, 0x00, 0x00, (ib << 3) & 0xF8])
    assert len(idx) == 4
    return payload + idx

def craft(L, d):
    """Return (stream_bytes, expected_bytes, meta) or (None, None, {'reason':...}) if unencodable."""
    if L < 2:
        return None, None, {"reason": "UNENCODABLE: grammar min match_length=2 (match_code+2), L=1 has no encoding"}
    sb, low3, sym, suffix = dist_params(d)
    history = bytes([i & 0xFF for i in range(d)])
    # solve N minimal satisfying C6
    for N in range(1, 101):
        if d == 1:
            toks = []
            lens = []
            ok = True
            for _ in range(N):
                t = rep_token(L)
                if t is None:
                    ok = False
                    break
                toks.append(t[0])
                lens.extend(t[1])
            if not ok:
                continue
            dists = []
            suffixes = []
        else:
            t0 = new_token(L)
            tr = rep_token(L)
            if t0 is None or tr is None:
                continue
            toks = [t0[0]] + [tr[0]] * (N - 1)
            lens = list(t0[1]) + list(tr[1]) * (N - 1)
            # lengths concat: t0 extras + (N-1)*tr extras
            lens = list(t0[1])
            for _ in range(N - 1):
                lens.extend(tr[1])
            dists = [sym]
            suffixes = [suffix]
        Lc = len(lens)
        Dc = len(dists)
        byte_region = bytes(toks) + bytes(lens) + bytes(dists)
        bitstream = build_bitstream_for_suffixes(sb, suffixes)
        bitstream_offset = 9 + len(byte_region)
        footer_offset = bitstream_offset + len(bitstream)
        dec1 = N * L
        # constraint checks
        if footer_offset >= 65536 or bitstream_offset >= 65536:
            continue
        if not (bitstream_offset >= 9 and bitstream_offset <= footer_offset):
            continue
        if not (footer_offset < dec1):  # C6
            continue
        if not (N != 0 and N <= dec1 and Lc <= dec1 and 0 <= dec1 and Dc <= N):
            continue
        # scratch S4.2.e: ceil32 each + 2576 <= 65536
        def c32(n):
            return ((n + 31) // 32) * 32
        # order distances(u32 4*Dc), distance_symbols(Dc), length_bytes(Lc), literals(0), tokens(N)
        tot = c32(4 * Dc) + c32(Dc) + c32(Lc) + c32(0) + c32(N) + 2576
        if tot > 65536:
            continue
        # build blocks
        block0 = b"\x00" + struct.pack("<I", d) + history
        hdr = b"\x01" + struct.pack("<I", dec1) + struct.pack("<H", bitstream_offset) + struct.pack("<H", footer_offset)
        footer = struct.pack("<HHHHH", 0x0000, N, Lc, 0, Dc)
        block1 = hdr + byte_region + bitstream + footer
        assert len(block1) == footer_offset + 10, (len(block1), footer_offset)
        stream = block0 + block1 + b"\xff"
        # expected via naive memmove
        out = bytearray(history)
        for _ in range(N):
            base = len(out)
            for i in range(L):
                out.append(out[base + i - d] if False else out[len(out) - d])
        expected = bytes(out)
        assert len(expected) == d + N * L
        meta = {"N": N, "Lc": Lc, "Dc": Dc, "sb": sb, "sym": sym, "suffix": suffix,
                "bitstream_offset": bitstream_offset, "footer_offset": footer_offset,
                "dec1": dec1, "total": len(expected), "enc_len": len(stream),
                "byte_region_len": len(byte_region), "bitstream_len": len(bitstream)}
        return stream, expected, meta
    return None, None, {"reason": "no N<=100 satisfies C6"}

def overlap_class(L, d):
    if L < 2:
        return "N/A(L=1)"
    if d < L:
        return "OVERLAP(d<L)"
    elif d == L:
        return "BLOCK(d==L)"
    else:
        return "DISJOINT(d>L)"

def run_cell(L, d):
    cls = overlap_class(L, d)
    stream, expected, meta = craft(L, d)
    if stream is None:
        return {"L": L, "d": d, "cls": cls, "verdict": "UNENCODABLE",
                "ret": "", "exp": "", "match": "", "note": meta.get("reason", ""),
                "N": "", "enc_len": "", "sha_exp": "", "sha_got": ""}
    exp_size = len(expected)
    enc_p = os.path.join(W, f"cell_L{L:02d}_d{d:02d}.enc")
    out_p = os.path.join(W, f"cell_L{L:02d}_d{d:02d}.out")
    with open(enc_p, "wb") as f:
        f.write(stream)
    try:
        r = subprocess.run([H, enc_p, str(exp_size), out_p],
                           capture_output=True, text=True, timeout=60)
    except Exception as ex:
        return {"L": L, "d": d, "cls": cls, "verdict": "HARNESS_ERROR",
                "ret": "", "exp": exp_size, "match": "", "note": f"subprocess {ex}",
                "N": meta["N"], "enc_len": len(stream),
                "sha_exp": hashlib.sha256(expected).hexdigest()[:16], "sha_got": ""}
    if r.returncode != 0:
        return {"L": L, "d": d, "cls": cls, "verdict": "HARNESS_ERROR",
                "ret": "", "exp": exp_size, "match": "",
                "note": (r.stderr or "")[-200:], "N": meta["N"],
                "enc_len": len(stream),
                "sha_exp": hashlib.sha256(expected).hexdigest()[:16], "sha_got": ""}
    ret = None
    for tok in r.stdout.split():
        if tok.startswith("RET="):
            try:
                ret = int(tok.split("=")[1])
            except Exception:
                pass
    with open(out_p, "rb") as f:
        got = f.read()
    sha_e = hashlib.sha256(expected).hexdigest()
    sha_g = hashlib.sha256(got[:exp_size]).hexdigest() if len(got) >= exp_size else hashlib.sha256(got).hexdigest()
    exact = (len(got) == exp_size and got == expected)
    if ret == 0:
        verdict = "REJECT(ret=0)"
        match = "n/a"
    elif ret != exp_size:
        verdict = f"PARTIAL(ret={ret})"
        match = "NO" if not exact else "YES?"
    else:
        if exact:
            verdict = "ACCEPT+EXACT"
            match = "YES"
        else:
            verdict = "ACCEPT+MISMATCH"
            match = "NO-DIFFERS-FROM-MEMMOVE"
    # find first diff offset for mismatches
    note = f"N={meta['N']} Lc={meta['Lc']} Dc={meta['Dc']} sb={meta['sb']} fo={meta['footer_offset']} bo={meta['bitstream_offset']}"
    if verdict == "ACCEPT+MISMATCH":
        off = next((i for i in range(min(len(expected), len(got))) if expected[i] != got[i]), -1)
        note += f" firstdiff@{off} exp={expected[off:off+8].hex() if off>=0 else '?'} got={got[off:off+8].hex() if off>=0 else '?'}"
    return {"L": L, "d": d, "cls": cls, "verdict": verdict, "ret": ret, "exp": exp_size,
            "match": match, "note": note, "N": meta["N"], "enc_len": len(stream),
            "sha_exp": sha_e[:16], "sha_got": sha_g[:16]}

def write_matrix(results, path):
    # results dict (L,d)->row
    with open(path, "w") as f:
        f.write("# COPYSTEPS_A — match-length sweep + overlap classes (black-box Apple decoder)\n\n")
        f.write(f"_generated {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} cells={len(results)}_\n\n")
        f.write("Legend: A=ACCEPT+EXACT . R=REJECT(ret=0) M=ACCEPT+MISMATCH(differs from memmove) P=PARTIAL U=UNENCODABLE E=ERROR\n\n")
        f.write("| L\\d | 1 | 2 | 4 | 8 | 16 | 32 | class per cell (O=overlap B=block D=disjoint) |\n")
        f.write("|---:|---|---|---|---|---|---|---|\n")
        for L in LS:
            cells = []
            cl = []
            for d in DS:
                r = results.get((L, d))
                if r is None:
                    cells.append("?")
                    cl.append("?")
                    continue
                v = r["verdict"]
                ch = {"ACCEPT+EXACT": "A", "REJECT(ret=0)": "R", "ACCEPT+MISMATCH": "M",
                      "UNENCODABLE": "U"}.get(v, "P" if v.startswith("PARTIAL") else "E")
                cells.append(ch)
                c = r["cls"]
                cl.append("O" if "OVERLAP" in c else ("B" if "BLOCK" in c else ("D" if "DISJOINT" in c else "-")))
            f.write(f"| {L} | {' | '.join(cells)} | {' '.join(cl)} |\n")
        f.write("\n## Per-class verdict\n\n")
        # aggregate
        for cname in ["OVERLAP(d<L)", "BLOCK(d==L)", "DISJOINT(d>L)"]:
            tot = sum(1 for r in results.values() if r["cls"] == cname)
            acc = sum(1 for r in results.values() if r["cls"] == cname and r["verdict"] == "ACCEPT+EXACT")
            rej = sum(1 for r in results.values() if r["cls"] == cname and r["verdict"] == "REJECT(ret=0)")
            mis = sum(1 for r in results.values() if r["cls"] == cname and r["verdict"] == "ACCEPT+MISMATCH")
            part = sum(1 for r in results.values() if r["cls"] == cname and str(r["verdict"]).startswith("PARTIAL"))
            f.write(f"- {cname}: n={tot} ACCEPT+EXACT={acc} REJECT={rej} MISMATCH={mis} PARTIAL={part}\n")
        f.write("\n## Mismatches (Apple differs from memmove)\n\n")
        mism = [r for r in results.values() if r["verdict"] == "ACCEPT+MISMATCH"]
        if not mism:
            f.write("none\n")
        else:
            for r in mism:
                f.write(f"- L={r['L']} d={r['d']} {r['cls']} ret={r['ret']} exp={r['exp']} {r['note']} sha_exp={r['sha_exp']} sha_got={r['sha_got']}\n")
        f.write("\n## Rejects / partials / errors\n\n")
        odd = [r for r in results.values() if r["verdict"] != "ACCEPT+EXACT" and r["verdict"] != "UNENCODABLE"]
        if not odd:
            f.write("none\n")
        else:
            for r in sorted(odd, key=lambda x: (x["d"], x["L"])):
                f.write(f"- L={r['L']} d={r['d']} {r['cls']} {r['verdict']} ret={r['ret']} exp={r['exp']} {r['note']}\n")
        f.write("\n## Unencodable\n\n")
        un = [r for r in results.values() if r["verdict"] == "UNENCODABLE"]
        for r in un:
            f.write(f"- L={r['L']} d={r['d']} {r['note']}\n")
        f.write("\n## Method (brief)\n\n")
        f.write("- raw block D=d distinct bytes [0..d-1]; compressed block N tokens lit_run=0 match L@distance d (first new_dist if d!=1 else all rep0); N minimal s.t. footer_offset<decoded_size (C6); lengths/distances RAW; bitstream empty for d<=8 else 5B lane0 suffix; dst prefilled 0xCC; Apple decode via dlopen /usr/lib/libcompression.dylib compression_decode_buffer 0xE05; expected = byte-by-byte forward memmove.\n")

def main():
    # fresh logs
    for p in [CELLS_CSV, RAWLOG]:
        if os.path.exists(p):
            os.remove(p)
    with open(CELLS_CSV, "w") as f:
        f.write("L,d,class,verdict,ret,exp,match,N,enc_len,sha_exp,sha_got,note\n")
    results = {}
    count = 0
    t0 = time.time()
    # order: d outer, L inner? task says L sweep at fixed d. use d outer.
    order = [(L, d) for d in DS for L in LS]
    for (L, d) in order:
        row = run_cell(L, d)
        results[(L, d)] = row
        count += 1
        # append csv + raw log, flush
        with open(CELLS_CSV, "a") as f:
            # quote note
            note = str(row["note"]).replace('"', "'")
            f.write(f"{row['L']},{row['d']},{row['cls']},{row['verdict']},{row['ret']},{row['exp']},{row['match']},{row['N']},{row['enc_len']},{row['sha_exp']},{row['sha_got']},\"{note}\"\n")
        with open(RAWLOG, "a") as f:
            f.write(f"cell {count}/384 L={L} d={d} {row['cls']} {row['verdict']} ret={row['ret']} exp={row['exp']} match={row['match']} N={row['N']} enc={row['enc_len']} sha_e={row['sha_exp']} sha_g={row['sha_got']} note={row['note']}\n")
        if count % CHECKPOINT_EVERY == 0 or count == len(order):
            write_matrix(results, MATRIX_MD)
            # fsync not needed; print progress
            el = time.time() - t0
            print(f"checkpoint {count}/{len(order)} elapsed={el:.1f}s", flush=True)
    print(f"done {count} cells", flush=True)

if __name__ == "__main__":
    main()
