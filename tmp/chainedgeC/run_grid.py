#!/usr/bin/env python3
"""chainedge-C: lit_run 0..40 on copy tokens, fixed (L=16,d=8) + 3 confirm (L=32,d=1).
Block: 2 tokens, all-RAW footer, empty bitstream. Token1: lit7 rep0 L2 (pad so C13 holds
for d=8). Token2: probe (lit R, new_dist, L). Flush per cell; CHECKPOINT every 4."""
import struct, subprocess, os, sys

D = os.path.dirname(os.path.abspath(__file__))
H = os.path.join(D, "harness")

def dist_sym(d):
    v = d + 7
    sb = v.bit_length() - 1 - 3
    assert sb >= 0
    return ((sb << 3) | (v & 7)), sb

def build_cell(R, L, d):
    assert 0 <= R <= 40
    # token1: lit_short=3 esc extra=4 -> lit 7; rep0; len_short=0 -> L=2
    t1 = (3 << 6) | (0 << 5) | (0 << 3) | 0
    lens = [4]
    # token2: probe
    ls = R if R < 3 else 3
    mc = L - 2
    assert mc <= 30  # new_dist 5-bit short, no escape
    t2 = (ls << 6) | (1 << 5) | mc
    if R >= 3:
        lens.append(R - 3)
    dsym, sb = dist_sym(d)
    assert sb == 0, "design needs zero suffix bits"
    first = bytes([0x41])
    pad = bytes(0x50 + i for i in range(7))
    probe = bytes(0x61 + i for i in range(R))
    lits = first + pad + probe
    toks = bytes([t1, t2])
    lenb = bytes(lens)
    dist = bytes([dsym])
    nlit, ntok, nlen, ndist = len(lits), 2, len(lens), 1
    body = lits + toks + lenb + dist
    bo = fo = 9 + len(body)
    ds = 1 + 7 + 2 + R + L
    blk = (b"\x01" + struct.pack("<I", ds) + struct.pack("<HH", bo, fo)
           + body + struct.pack("<HHHHH", 0, ntok, nlen, nlit, ndist))
    assert fo < ds, (fo, ds)
    # expected output
    out = bytearray(first + pad)
    for _ in range(2):  # token1 match d=1 L=2
        out.append(out[len(out) - 1])
    out += probe
    for _ in range(L):  # token2 match
        out.append(out[len(out) - d])
    assert len(out) == ds, (len(out), ds)
    return blk + b"\xff", bytes(out)

def run_cell(name, R, L, d, log):
    src, exp = build_cell(R, L, d)
    binp, outp = os.path.join(D, f"{name}.bin"), os.path.join(D, f"{name}.out")
    open(binp, "wb").write(src)
    p = subprocess.run([H, binp, outp, str(len(exp))], capture_output=True, text=True)
    ret = int(p.stdout.split("ret=")[1].split()[0])
    got = open(outp, "rb").read() if os.path.exists(outp) else b""
    if ret == len(exp) and got == exp:
        verdict = "ACCEPT-EXACT"
    elif ret == 0:
        verdict = "REJECT"
    else:
        verdict = f"OTHER(ret={ret},outlen={len(got)},match={got == exp[:len(got)]})"
    log.write(f"{name} R={R} L={L} d={d} ds={len(exp)} ret={ret} outlen={len(got)} {verdict}\n")
    log.flush()
    return verdict

def main():
    cells = [(f"c{R:02d}", R, 16, 8) for R in range(41)]
    cells += [(f"k{R}", R, 32, 1) for R in (0, 1, 2)]
    assert len(cells) == 44
    log = open(os.path.join(D, "CHAINEDGE_C_raw.log"), "w")
    log.write("host: macOS 27 26A428 arm64, Apple libcompression via -lcompression, COMPRESSION_LZMESH=0xE05\n")
    log.write("design: 2-token all-RAW block, empty bitstream; t1=lit7/rep0/L2; t2=litR/new/L; dstcap=ds exact\n")
    log.flush()
    for i, (name, R, L, d) in enumerate(cells, 1):
        v = run_cell(name, R, L, d, log)
        if i % 4 == 0:
            log.write(f"CHECKPOINT {i}/44 done, last={name} {v}\n")
            log.flush()
    log.write("GRID COMPLETE 44/44\n")
    log.close()
    print("done 44/44")

if __name__ == "__main__":
    main()
