"""Run V3 small-dst + multi-block sanity. Logs v3small.log"""
import os, sys, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dlopen_harness import apple_decode, E05
from forge_v3 import run_block, run_block_small100
from forge_v1 import v1_cell

LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "v3small.log")
RES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "v3small_results.txt")

def log(s):
    print(s, flush=True)
    with open(LOG, "a") as f:
        f.write(s + "\n")

def run(name, src, cap, pred, pb):
    ret, out, _ = apple_decode(src, cap, E05)
    verdict = "ACCEPT" if ret else "REJECT"
    # ACCEPT-PARTIAL counts as ACCEPT with ret==cap
    ok = (verdict == ("ACCEPT" if "ACCEPT" in pred else "REJECT")) and (ret == pb)
    extra = ""
    if ret and len(out) >= 8:
        extra = f" head={out[:8].hex()} allA={all(c==0x41 for c in out[:min(len(out),1024)])}"
    status = "PASS" if ok else "FAIL"
    log(f"{name}: pred={pred}/{pb} meas={verdict}/{ret}{extra} -> {status} srclen={len(src)} cap={cap}")
    return (name, pred, pb, verdict, ret, status)

def main():
    open(LOG, "w").write("")
    rows = []
    MAX = 0x7FFFFFFF
    C1M = 1048576

    # sanity: single small100 first-block
    b = run_block_small100(first=True)
    rows.append(run("SAN-1x100", b + b"\xff", 128, "ACCEPT", 100))
    # sanity: 2x100 multi (first + non-first)
    b1 = run_block_small100(first=True)
    b2 = run_block_small100(first=False)
    rows.append(run("SAN-2x100", b1 + b2 + b"\xff", 256, "ACCEPT", 200))
    # sanity: 1G-shape but tiny dst? use ds=1G single, cap 1M
    G = 1073741824
    bG = run_block(G, first=True)
    rows.append(run("SAN-1G-cap1M", bG + b"\xff", C1M, "ACCEPT-PARTIAL", C1M))

    # V3-01..06
    rows.append(run("V3-01", run_block(MAX-1, True) + b"\xff", C1M, "ACCEPT-PARTIAL", C1M))
    rows.append(run("V3-02", run_block(MAX, True) + b"\xff", C1M, "ACCEPT-PARTIAL", C1M))
    rows.append(run("V3-03", run_block(MAX+1, True) + b"\xff", C1M, "REJECT", 0))
    rows.append(run("V3-04", run_block(0x80000001, True) + b"\xff", C1M, "REJECT", 0))
    rows.append(run("V3-05", run_block(0xFFFFFFFF, True) + b"\xff", C1M, "REJECT", 0))
    # V3-06 ds=0: use small100 shape but ds patched 0
    blk0 = bytearray(run_block_small100(first=True))
    struct.pack_into("<I", blk0, 1, 0)
    rows.append(run("V3-06", bytes(blk0) + b"\xff", C1M, "REJECT", 0))
    # V3-07 raw ds=1
    raw1 = bytes([0x00, 0x01, 0x00, 0x00, 0x00, 0x41]) + b"\xff"
    rows.append(run("V3-07", raw1, 16, "ACCEPT", 1))
    # V3-08 true+1: V1 base ds100->101
    src8, _ = v1_cell(23, 23)
    # src8 = block + END. patch ds at offset1
    b8 = bytearray(src8)
    struct.pack_into("<I", b8, 1, 101)
    # need full dst inspect: decode with cap 128, check ret
    rows.append(run("V3-08", bytes(b8), 128, "ACCEPT-PLUS1", 101))

    # V3-09/10/11 multi-block totals
    b1G = run_block(G, first=True)
    b2G = run_block(G, first=False)
    rows.append(run("V3-09", b1G + b2G + b"\xff", 2*1048576, "ACCEPT-PARTIAL", 2*1048576))
    rows.append(run("V3-10", b1G + b2G + b"\xff", 10*1048576, "ACCEPT-PARTIAL", 10*1048576))
    b3G = run_block(G, first=False)
    rows.append(run("V3-11", b1G + b2G + b3G + b"\xff", 2*1048576, "ACCEPT-PARTIAL", 2*1048576))

    # V3-17 census
    rej = [r for r in rows if "REJECT" in r[1]]
    nz = [r for r in rej if r[4] != 0]
    log(f"V3-17: reject-cells={len(rej)} nonzero={len(nz)} {'PASS 0-only' if not nz else 'FAIL'}")

    npass = sum(1 for r in rows if r[5]=="PASS")
    nfail = sum(1 for r in rows if r[5]=="FAIL")
    log(f"V3SMALL SUMMARY: pass={npass} fail={nfail} total={len(rows)}")
    with open(RES, "w") as f:
        for r in rows:
            f.write(f"{r[0]} pred={r[1]}/{r[2]} meas={r[3]}/{r[4]} {r[5]}\n")

if __name__ == "__main__":
    main()
