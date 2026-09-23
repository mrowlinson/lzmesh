"""Run V1 cells. Logs to v1.log + v1_results.txt"""
import struct, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dlopen_harness import apple_decode, apple_encode, E05, scratch_sizes
from forge_v1 import v1_cell, build_compressed, stream_single, BORE, FLAGS0

LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "v1.log")
RES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "v1_results.txt")

def log(s):
    print(s, flush=True)
    with open(LOG, "a") as f:
        f.write(s + "\n")

def run_cell(name, src, dst_cap, pred, pred_bytes):
    ret, out, _ = apple_decode(src, dst_cap, E05)
    verdict = "ACCEPT" if ret else "REJECT"
    # bytes check: ret value
    ok = (verdict == pred) and (ret == pred_bytes if pred_bytes is not None else True)
    # for ACCEPT cells also verify content prefix? base run: all 'A'? match dist1 run of 'A' => all A.
    extra = ""
    if ret and len(out) >= 4:
        extra = f" head={out[:8].hex()} allA={all(c==0x41 for c in out)}"
    status = "PASS" if ok else "FAIL"
    log(f"{name}: pred={pred}/{pred_bytes} meas={verdict}/{ret}{extra} -> {status} srclen={len(src)} dstcap={dst_cap}")
    return (name, pred, pred_bytes, verdict, ret, status)

def main():
    open(LOG, "w").write("")
    rows = []
    try:
        ds_scratch, es_scratch = scratch_sizes(E05)
        log(f"scratch dec={ds_scratch} enc={es_scratch} (expect 65536 / 1388428)")
    except Exception as e:
        log(f"scratch query failed: {e}")

    # V1-01..08 region23
    cases = [
        ("V1-01", 23, 0, "REJECT", 0),
        ("V1-02", 23, 1, "ACCEPT", 100),
        ("V1-03", 23, 2, "ACCEPT", 100),
        ("V1-04", 23, 22, "ACCEPT", 100),
        ("V1-05", 23, 23, "ACCEPT", 100),
        ("V1-06", 23, 24, "REJECT", 0),
        ("V1-07", 23, 25, "REJECT", 0),
        ("V1-08", 23, 31, "REJECT", 0),
    ]
    for name, rs, ib, pred, pb in cases:
        src, _ = v1_cell(rs, ib)
        rows.append(run_cell(name, src, 128, pred, pb))

    # V1-09..12 region5
    for name, rs, ib, pred, pb in [
        ("V1-09", 5, 1, "ACCEPT", 100),
        ("V1-10", 5, 0, "REJECT", 0),
        ("V1-11", 5, 4, "REJECT", 0),
        ("V1-12", 5, 24, "REJECT", 0),
    ]:
        src, _ = v1_cell(rs, ib)
        rows.append(run_cell(name, src, 128, pred, pb))

    # V1-13..16 HUFF confound: Apple 4K text
    txt = (b"The quick brown fox jumps over the lazy dog. " * 100)[:4096]
    eret, enc = apple_encode(txt, E05)
    log(f"V1-carrier: enc4K ret={eret} enclen={len(enc)}")
    # walk: expect single compressed block + END
    def walk(b):
        pos = 0
        blocks = []
        while True:
            if pos >= len(b):
                return None
            tag = b[pos]
            if tag == 0xFF:
                return (blocks, pos)
            elif tag == 0x00:
                if pos + 5 > len(b):
                    return None
                ds = struct.unpack_from("<I", b, pos+1)[0]
                blocks.append(("raw", pos, ds))
                pos += 5 + ds
            elif tag == 0x01:
                if pos + 9 > len(b):
                    return None
                ds = struct.unpack_from("<I", b, pos+1)[0]
                boff, foff = struct.unpack_from("<HH", b, pos+5)
                blocks.append(("comp", pos, ds, boff, foff))
                pos += foff + 10
            else:
                return None
    w = walk(enc)
    log(f"V1-carrier walk: {w}")
    ret0, out0, _ = apple_decode(enc, 4096, E05)
    log(f"V1-13: pred=ACCEPT/{len(txt)} meas={'ACCEPT' if ret0 else 'REJECT'}/{ret0} match={out0==txt} -> {'PASS' if ret0==len(txt) and out0==txt else 'FAIL'}")
    rows.append(("V1-13", "ACCEPT", len(txt), "ACCEPT" if ret0 else "REJECT", ret0, "PASS" if ret0==len(txt) else "FAIL"))
    if w and len(w[0]) == 1 and w[0][0][0] == "comp":
        _, bpos, ds0, boff0, foff0 = w[0][0]
        old_last = enc[bpos+foff0-1]
        old_ib = old_last >> 3
        log(f"V1-carrier orig ib={old_ib} last=0x{old_last:02x} boff={boff0} foff={foff0} ds={ds0}")
        for name, tib, pred in [("V1-14",22,"REJECT"),("V1-15",23,"REJECT"),("V1-16",24,"REJECT")]:
            patched = bytearray(enc)
            patched[bpos+foff0-1] = ((tib << 3) | (old_last & 0x07)) & 0xFF
            rows.append(run_cell(name, bytes(patched), 4096, pred, 0))
    else:
        log("V1-14..16: SKIP carrier not single-comp-block")
        for name in ["V1-14","V1-15","V1-16"]:
            rows.append((name, "REJECT", 0, "SKIP", -1, "SKIP"))

    # V1-17/18 0xFF fill
    for name, ib, pred in [("V1-17",23,"REJECT"),("V1-18",24,"REJECT")]:
        src, _ = v1_cell(23, ib, fill=0xFF)
        rows.append(run_cell(name, src, 128, pred, 0))

    # V1-19/20 empty region
    src19, _ = v1_cell(0, None)
    # v1_cell with region 0: bitstream_region(0,None) => b"" ok
    rows.append(run_cell("V1-19", src19, 128, "ACCEPT", 100))
    # V1-20: literals HUFFMAN flags mode_literals=2
    blk20 = build_compressed(100, BORE, b"", 0x0002, 1, 1, 1, 0)
    rows.append(run_cell("V1-20", stream_single(blk20), 128, "REJECT", 0))

    # V1-21 tc=0
    src21, _ = v1_cell(23, 23, tc=0)
    rows.append(run_cell("V1-21", src21, 128, "REJECT", 0))
    # V1-22 foff=200>ds
    src22, _ = v1_cell(23, 23, foff_override=200)
    rows.append(run_cell("V1-22", src22, 128, "REJECT", 0))

    # V1-24 cap50
    src24a, _ = v1_cell(23, 23)
    rows.append(run_cell("V1-24a", src24a, 50, "ACCEPT", 50))
    src24b, _ = v1_cell(23, 24)
    rows.append(run_cell("V1-24b", src24b, 50, "REJECT", 0))

    # V1-23 census
    rejects = [r for r in rows if r[1]=="REJECT" and r[5]!="SKIP"]
    nonzero = [r for r in rejects if r[4] != 0]
    log(f"V1-23: reject-cells={len(rejects)} nonzero={len(nonzero)} {'PASS 0-only' if not nonzero else 'FAIL'}")
    if nonzero:
        for r in nonzero:
            log(f"  nonzero: {r}")

    # summary
    npass = sum(1 for r in rows if r[5]=="PASS")
    nfail = sum(1 for r in rows if r[5]=="FAIL")
    nskip = sum(1 for r in rows if r[5]=="SKIP")
    log(f"V1 SUMMARY: pass={npass} fail={nfail} skip={nskip} total={len(rows)}")
    with open(RES, "w") as f:
        for r in rows:
            f.write(f"{r[0]} pred={r[1]}/{r[2]} meas={r[3]}/{r[4]} {r[5]}\n")
        f.write(f"SUMMARY pass={npass} fail={nfail} skip={nskip}\n")

if __name__ == "__main__":
    main()
