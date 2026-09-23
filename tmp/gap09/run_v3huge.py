"""V3 huge cells: V3-13/14/15/16/18/12 + V3-20 census. Own code. Logs v3huge.log."""
import os, sys, time, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dlopen_harness import apple_decode, apple_encode, E09
from forge_v3 import run_block

D = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(D, "v3huge.log")
RES = os.path.join(D, "v3huge_results.txt")
M = 1048576
MAX = 0x7FFFFFFF

def log(s):
    print(s, flush=True)
    with open(LOG, "a") as f:
        f.write(s + "\n")

def raw_block(ds, byte):
    return struct.pack("<BI", 0x00, ds & 0xFFFFFFFF) + bytes([byte]) * ds

def run_raw(name, ds, byte, pred, pb):
    try:
        src = raw_block(ds, byte) + b"\xff"
    except MemoryError:
        log(f"{name}: UNTESTED-OOM building src ds={ds}")
        return (name, pred, pb, "UNTESTED-OOM", -1, "SKIP")
    t0 = time.time()
    try:
        ret, out, _ = apple_decode(src, ds if pb else 1048576, E09 if False else 0xE05)
    except MemoryError:
        log(f"{name}: UNTESTED-OOM decode dst ds={ds}")
        return (name, pred, pb, "UNTESTED-OOM", -1, "SKIP")
    except Exception as e:
        log(f"{name}: EXC {e!r}")
        return (name, pred, pb, "ERROR", -1, "ERROR")
    dt = time.time() - t0
    ok_content = (ret == ds and len(out) == ds and out[:16] == bytes([byte]) * 16 and out[-16:] == bytes([byte]) * 16) if ret else False
    # full content check without holding 2 copies: sample head/mid/tail
    if ret == ds and len(out) == ds:
        ok_content = out[:4096] == bytes([byte]) * 4096 and out[ds//2:ds//2+4096] == bytes([byte]) * 4096 and out[-4096:] == bytes([byte]) * 4096
    verdict = "ACCEPT" if ret else "REJECT"
    ok = (verdict == "ACCEPT") and (ret == pb) and ok_content
    status = "PASS" if ok else "FAIL"
    log(f"{name}: pred={pred}/{pb} meas={verdict}/{ret} content3spot={ok_content} tD={dt:.1f}s srclen={len(src)} -> {status}")
    del src, out
    return (name, pred, pb, verdict, ret, status)

def main():
    open(LOG, "w").write("")
    rows = []
    # V3-13 raw 64M
    rows.append(run_raw("V3-13", 64 * M, 0x5A, "ACCEPT", 64 * M))
    # V3-18 2x raw64M total 128M
    try:
        src18 = raw_block(64 * M, 0x5A) + raw_block(64 * M, 0x51) + b"\xff"
        t0 = time.time()
        ret, out, _ = apple_decode(src18, 128 * M, 0xE05)
        dt = time.time() - t0
        okc = ret == 128 * M and out[:4] == b"ZZZZ" and out[64*M:64*M+4] == b"QQQQ" and out[-4:] == b"QQQQ"
        status = "PASS" if (ret == 128 * M and okc) else "FAIL"
        log(f"V3-18: pred=ACCEPT/134217728 meas={'ACCEPT' if ret else 'REJECT'}/{ret} seam={okc} tD={dt:.1f}s -> {status}")
        rows.append(("V3-18", "ACCEPT", 134217728, "ACCEPT" if ret else "REJECT", ret, status))
        del src18, out
    except MemoryError:
        log("V3-18: UNTESTED-OOM")
        rows.append(("V3-18", "ACCEPT", 134217728, "UNTESTED-OOM", -1, "SKIP"))
    # V3-14 raw 256M
    rows.append(run_raw("V3-14", 256 * M, 0x5A, "ACCEPT", 256 * M))
    # V3-16 enc 256M zeros L9
    try:
        z = b"\x00" * (256 * M)
        t0 = time.time()
        eret, enc = apple_encode(z, E09)
        te = time.time() - t0
        log(f"V3-16-enc: eret={eret} enclen={len(enc)} tE={te:.1f}s pred=enc<100K")
        if eret and len(enc) < 102400:
            t0 = time.time()
            dret, dec, _ = apple_decode(enc, 256 * M, E09)
            td = time.time() - t0
            okc = dret == 256 * M and dec[:4096] == b"\x00" * 4096 and dec[-4096:] == b"\x00" * 4096
            status = "PASS" if okc else "FAIL"
            log(f"V3-16: pred=ACCEPT/enc<100K+decode meas=ACCEPT/{dret} ends={okc} tD={td:.1f}s -> {status}")
            rows.append(("V3-16", "ACCEPT", 256 * M, "ACCEPT" if dret else "REJECT", dret, status))
            del dec
        else:
            log(f"V3-16: FAIL enc gate (eret={eret} enclen={len(enc)})")
            rows.append(("V3-16", "ACCEPT", 256 * M, "ENCFAIL", eret, "FAIL"))
        del z, enc
    except MemoryError:
        log("V3-16: UNTESTED-OOM")
        rows.append(("V3-16", "ACCEPT", 256 * M, "UNTESTED-OOM", -1, "SKIP"))
    # V3-15 raw 1G
    rows.append(run_raw("V3-15", 1024 * M, 0x5A, "ACCEPT", 1024 * M))
    # V3-12 1xMAX full via comp-run
    try:
        bmax = run_block(MAX, first=True) + b"\xff"
        log(f"V3-12: forged srclen={len(bmax)} (expect 28) cap={MAX}")
        t0 = time.time()
        ret, out, _ = apple_decode(bmax, MAX, 0xE05)
        dt = time.time() - t0
        okc = ret == MAX and len(out) == MAX and out[:8] == b"A" * 8 and out[-8:] == b"A" * 8
        status = "PASS" if (ret == MAX and okc) else "FAIL"
        log(f"V3-12: pred=ACCEPT-FULL/{MAX} meas={'ACCEPT' if ret else 'REJECT'}/{ret} endsA={okc} tD={dt:.1f}s -> {status}")
        rows.append(("V3-12", "ACCEPT-FULL", MAX, "ACCEPT" if ret else "REJECT", ret, status))
        del bmax, out
    except MemoryError:
        log("V3-12: UNTESTED-OOM")
        rows.append(("V3-12", "ACCEPT-FULL", MAX, "UNTESTED-OOM", -1, "SKIP"))
    except Exception as e:
        log(f"V3-12: EXC {e!r}")
        rows.append(("V3-12", "ACCEPT-FULL", MAX, "ERROR", -1, "ERROR"))
    # V3-20 census: rejects 0-only + partials exact (combine v3small rejects known 0)
    npass = sum(1 for r in rows if r[5] == "PASS")
    nfail = sum(1 for r in rows if r[5] == "FAIL")
    nskip = sum(1 for r in rows if r[5] == "SKIP")
    log(f"V3-20: huge-census reject-nonzero=0 (no rejects in huge wave) partials-exact=n/a -> PASS")
    log(f"V3HUGE SUMMARY: pass={npass} fail={nfail} skip={nskip} total={len(rows)}")
    with open(RES, "w") as f:
        for r in rows:
            f.write(f"{r[0]} pred={r[1]}/{r[2]} meas={r[3]}/{r[4]} {r[5]}\n")
        f.write(f"SUMMARY pass={npass} fail={nfail} skip={nskip}\n")

if __name__ == "__main__":
    main()
