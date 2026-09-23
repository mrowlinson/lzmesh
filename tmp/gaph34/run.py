#!/usr/bin/env python3
"""gaph34 behavioral runner. Every cell: pred vs meas + bytes. Appends logs/run.log."""
import os, struct, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
VEC = os.path.join(HERE, "vec")
OUT = os.path.join(HERE, "out")
LOG = os.path.join(HERE, "logs")
os.makedirs(OUT, exist_ok=True); os.makedirs(LOG, exist_ok=True)
G34 = os.path.join(HERE, "g34")
LIB = "/usr/lib/libcompression.dylib"
RUNLOG = os.path.join(LOG, "run.log")

def log(s):
    print(s, flush=True)
    open(RUNLOG, "a").write(s + "\n")

def ds_of(path):
    b = open(path, "rb").read()
    if b[0] == 0x01: return struct.unpack_from("<I", b, 1)[0]
    return len(b)

def run_dec(cell, vec, alg, cap, scratch="aligned", srcoff=None, dstoff=None,
            pred="?", expect_bytes=None):
    src = os.path.join(VEC, vec + ".bin")
    dst = os.path.join(OUT, cell + ".out")
    cmd = [G34, "dec", LIB, hex(alg), str(cap), src, dst, scratch]
    if srcoff is not None or dstoff is not None:
        cmd += [str(srcoff or 0), str(dstoff or 0)]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    ret = None
    for line in p.stdout.splitlines():
        if line.startswith("dec "):
            for tok in line.split():
                if tok.startswith("ret="): ret = int(tok[4:])
    body_ok = None
    if ret and expect_bytes == "A":
        got = open(dst, "rb").read() if os.path.exists(dst) else b""
        body_ok = (len(got) == ret and got.count(0x41) == len(got))
    elif ret and expect_bytes is not None:
        got = open(dst, "rb").read() if os.path.exists(dst) else b""
        body_ok = (got == expect_bytes)
    verdict = "?"
    if isinstance(pred, int):
        verdict = "PASS" if ret == pred and body_ok in (None, True) else "FAIL"
    elif pred == "ACCEPT":
        verdict = "PASS" if (ret and ret > 0 and body_ok in (None, True)) else "FAIL"
    log(f"{cell} pred={pred} ret={ret} body_ok={body_ok} {verdict} :: {' '.join(cmd)}")
    if p.stderr.strip(): log(f"  stderr: {p.stderr.strip()[:300]}")
    for line in p.stdout.splitlines():
        if line.startswith(("srchex:", "dec ")): log(f"  {line[:220]}")
    return (cell, str(pred), str(ret), str(body_ok), verdict)

def run_enc(cell, txt, alg, outname):
    src = os.path.join(VEC, txt)
    dst = os.path.join(VEC, outname + ".bin")
    cmd = [G34, "enc", LIB, hex(alg), src, dst]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    ret = None
    for line in p.stdout.splitlines():
        if line.startswith("enc "):
            for tok in line.split():
                if tok.startswith("ret="): ret = int(tok[4:])
    log(f"{cell} enc alg={hex(alg)} ret={ret} :: {' '.join(cmd)}")
    for line in p.stdout.splitlines():
        if line.startswith(("outhex:", "enc ")): log(f"  {line[:220]}")
    return ret

def walk_blocks(path):
    """S2.8 walk. Returns list of (pos, tag, ds, bo, fo)."""
    b = open(path, "rb").read()
    out, pos = [], 0
    while pos < len(b):
        tag = b[pos]
        if tag == 0xFF:
            out.append((pos, tag, None, None, None)); pos += 1; break
        if tag == 0x00:
            ds = struct.unpack_from("<I", b, pos + 1)[0]
            out.append((pos, tag, ds, None, None)); pos += 5 + ds
        elif tag == 0x01:
            ds, bo, fo = struct.unpack_from("<IHH", b, pos + 1)
            out.append((pos, tag, ds, bo, fo)); pos += fo + 10
        else:
            out.append((pos, f"BAD{tag:02x}", None, None, None)); break
    return out, len(b) - pos

RESULTS = []
def main():
    open(RUNLOG, "a").write("\n=== RUN ===\n")
    A = lambda n: "A"  # all-A check marker
    # CMP-09..10
    for tc in (17, 18, 183, 184):
        RESULTS.append(run_dec(f"H3-CMP-{'09' if tc in (17,18) else '10'}t{tc}",
            f"t_{tc}", 0xE05, 1 + 2 * tc, pred="ACCEPT", expect_bytes="A"))
    # CMP-11
    RESULTS.append(run_dec("H3-CMP-11a", "ulit_16", 0xE05, 49, pred="ACCEPT", expect_bytes="A"))
    RESULTS.append(run_dec("H3-CMP-11b", "ulit_17", 0xE05, 52, pred="ACCEPT", expect_bytes="A"))
    # CMP-12
    RESULTS.append(run_dec("H3-CMP-12a", "lesc_17", 0xE05, 86, pred="ACCEPT", expect_bytes="A"))
    RESULTS.append(run_dec("H3-CMP-12b", "lesc_18", 0xE05, 91, pred="ACCEPT", expect_bytes="A"))
    # CMP-13
    RESULTS.append(run_dec("H3-CMP-13a", "dnew_17", 0xE05, 35, pred="ACCEPT", expect_bytes="A"))
    RESULTS.append(run_dec("H3-CMP-13b", "dnew_18", 0xE05, 37, pred="ACCEPT", expect_bytes="A"))
    # CMP-14
    RESULTS.append(run_dec("H3-CMP-14a", "t_91", 0xE05, 183, pred="ACCEPT", expect_bytes="A"))
    RESULTS.append(run_dec("H3-CMP-14b", "ulit_61", 0xE05, 184, pred="ACCEPT", expect_bytes="A"))
    # CMP-15
    RESULTS.append(run_dec("H3-CMP-15a", "t10_pad17", 0xE05, 21, pred="ACCEPT", expect_bytes="A"))
    RESULTS.append(run_dec("H3-CMP-15b", "t10_pad18", 0xE05, 21, pred="ACCEPT", expect_bytes="A"))
    # PAL host
    RESULTS.append(run_dec("H3-PAL-01", "t_65407", 0xE05, 130815, pred=0))
    RESULTS.append(run_dec("H3-PAL-02", "t_65406", 0xE05, 130813, pred=0))
    RESULTS.append(run_dec("H3-PAL-03", "t_62816", 0xE05, 125633, pred="ACCEPT", expect_bytes="A"))
    RESULTS.append(run_dec("H3-PAL-04", "t_62817", 0xE05, 125635, pred=0))
    RESULTS.append(run_dec("H3-PAL-07", "ulit_65406", 0xE05, 196219, pred=0))
    # SGH
    for tc in (32768, 40000, 50000, 60000):
        RESULTS.append(run_dec(f"H3-SGH-t{tc}", f"t_{tc}", 0xE05, 1 + 2 * tc,
                               pred="ACCEPT", expect_bytes="A"))
    RESULTS.append(run_dec("H3-SGH-05", "t_65535", 0xE05, 131071, pred=0))
    RESULTS.append(run_dec("H3-SGH-10", "t10_ds80000001", 0xE05, 1048576, pred=0))
    # MIS (t_100 ds=201)
    RESULTS.append(run_dec("H3-MIS-01", "t_100", 0xE05, 201, scratch="null", pred="ACCEPT", expect_bytes="A"))
    RESULTS.append(run_dec("H3-MIS-02", "t_100", 0xE05, 201, scratch="aligned", pred="ACCEPT", expect_bytes="A"))
    for off in (1, 2, 8, 3):
        RESULTS.append(run_dec(f"H3-MIS-off{off}", "t_100", 0xE05, 201,
                               scratch=f"off{off}", pred="ACCEPT", expect_bytes="A"))
    RESULTS.append(run_dec("H3-MIS-06", "t_100", 0xE05, 201, scratch="aligned",
                         dstoff=1, pred="ACCEPT", expect_bytes="A"))
    RESULTS.append(run_dec("H3-MIS-07", "t_100", 0xE05, 201, scratch="aligned",
                         srcoff=1, pred="ACCEPT", expect_bytes="A"))
    # DR0
    RESULTS.append(run_dec("H3-DR0-01", "carrier_a", 0xE05, 16777216, pred="ACCEPT", expect_bytes="A"))
    RESULTS.append(run_dec("H3-DR0-02", "t_10", 0xE05, 21, pred="ACCEPT", expect_bytes="A"))
    RESULTS.append(run_dec("H3-DR0-03", "t10_tok20", 0xE05, 64, pred=0))
    RESULTS.append(run_dec("H3-DR0-04", "t10_tok08", 0xE05, 21, pred="ACCEPT", expect_bytes="A"))
    RESULTS.append(run_dec("H3-DR0-05", "t10_tok10", 0xE05, 21, pred="ACCEPT", expect_bytes="A"))
    RESULTS.append(run_dec("H3-DR0-06", "t10_tok18", 0xE05, 21, pred="ACCEPT", expect_bytes="A"))
    RESULTS.append(run_dec("H3-DR0-07", "dr0_07", 0xE05, 10, pred="ACCEPT", expect_bytes="A"))
    RESULTS.append(run_dec("H3-DR0-08", "dr0_08", 0xE05, 10, pred="ACCEPT", expect_bytes="A"))
    # SEL decode-selector
    for alg, nm in ((0xE00, "SEL-01"), (0xE01, "SEL-02"), (0xE09, "SEL-03"), (0xE05, "SEL-04")):
        RESULTS.append(run_dec(f"H4-{nm}", "carrier_a", alg, 16777216, pred="ACCEPT", expect_bytes="A"))
    for alg, nm in ((0xE00, "SEL-05"), (0xE01, "SEL-06"), (0xE09, "SEL-07")):
        RESULTS.append(run_dec(f"H4-{nm}", "t_10", alg, 21, pred="ACCEPT", expect_bytes="A"))
    for alg, nm in ((0xE00, "SEL-08"), (0xE01, "SEL-09"), (0xE09, "SEL-10")):
        RESULTS.append(run_dec(f"H4-{nm}", "t10_tok20", alg, 64, pred=0))
    # RC
    RESULTS.append(run_dec("H4-RC-01", "trunc20", 0xE05, 4096, pred=0))
    RESULTS.append(run_dec("H4-RC-02", "badtag02", 0xE05, 4096, pred=0))
    RESULTS.append(run_dec("H4-RC-03", "c13_d8", 0xE05, 64, pred=0))
    RESULTS.append(run_dec("H4-RC-04", "c15", 0xE05, 64, pred=0))
    RESULTS.append(run_dec("H4-RC-05", "t10_tok07", 0xE05, 64, pred=0))
    RESULTS.append(run_dec("H4-RC-06", "c18", 0xE05, 64, pred=0))
    RESULTS.append(run_dec("H4-RC-07", "c19", 0xE05, 64, pred=0))
    # HUFF-C encodes
    txt = "huff_text.txt"
    for alg, nm in ((0xE05, "e05"), (0xE00, "e00"), (0xE01, "e01"), (0xE09, "e09")):
        run_enc(f"HUFF-enc-{nm}", txt, alg, f"huff_{nm}")
    # SEL-11/12 cross-decode
    orig = open(os.path.join(VEC, txt), "rb").read()
    for nm, cell in (("e00", "SEL-11"), ("e01", "SEL-12a"), ("e09", "SEL-12b")):
        RESULTS.append(run_dec(f"H4-{cell}", f"huff_{nm}", 0xE05, len(orig),
                               pred="ACCEPT", expect_bytes=orig))
    # walk huff_e05, patch index byte for CMP-16 + RC-08
    blocks, trail = walk_blocks(os.path.join(VEC, "huff_e05.bin"))
    log(f"HUFF-WALK nblocks={len(blocks)} trail={trail}")
    for b in blocks[:12]: log(f"  blk pos={b[0]} tag={b[1]} ds={b[2]} bo={b[3]} fo={b[4]}")
    patched = False
    for (pos, tag, ds, bo, fo) in blocks:
        if tag == 0x01 and bo is not None and fo > bo:
            raw = bytearray(open(os.path.join(VEC, "huff_e05.bin"), "rb").read())
            idx = pos + fo - 1  # last bitstream byte holds index_bits top5
            old = raw[idx]
            raw[idx] = old ^ 0x80  # flip top bit -> index_bits changes
            open(os.path.join(VEC, "huff_e05_idxflip.bin"), "wb").write(bytes(raw))
            log(f"HUFF-IDXFLIP blkpos={pos} fo={fo} byteoff={idx} {old:02x}->{raw[idx]:02x}")
            patched = True
            break
    if patched:
        RESULTS.append(run_dec("H3-CMP-16", "huff_e05_idxflip", 0xE05, len(orig), pred=0))
        RESULTS.append(run_dec("H4-RC-08", "huff_e05_idxflip", 0xE05, len(orig), pred=0))
    else:
        log("HUFF-IDXFLIP none (no nonempty bitstream) OPEN")
    # summary
    npass = sum(1 for r in RESULTS if r[4] == "PASS")
    log(f"SUMMARY pass={npass}/{len(RESULTS)}")
    open(os.path.join(LOG, "results.tsv"), "w").write(
        "cell\tpred\tret\tbody\tverdict\n" +
        "\n".join("\t".join(r) for r in RESULTS) + "\n")

if __name__ == "__main__":
    main()
