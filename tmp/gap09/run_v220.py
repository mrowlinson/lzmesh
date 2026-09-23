"""V2-20: 1.5G zeros L9 encode + full decode verify. Own code. Appends v2.log."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dlopen_harness import apple_encode, apple_decode, E09
from run_v2 import log, M

RES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "v2_results.txt")

def main():
    n = 1536 * M  # 1.5G
    try:
        src = b"\x00" * n
    except MemoryError:
        log("V2-20: UNTESTED-OOM building input")
        return
    t0 = time.time()
    try:
        eret, enc = apple_encode(src, E09)
    except MemoryError:
        log("V2-20: UNTESTED-OOM encode dst alloc")
        return
    te = time.time() - t0
    log(f"V2-20-enc: n={n} eret={eret} enclen={len(enc)} tE={te:.1f}s pred=ACCEPT/enc<1M")
    if not eret:
        log("V2-20: FAIL encode returned 0")
        return
    ok_enc = len(enc) < 1048576
    t0 = time.time()
    try:
        dret, dec, _ = apple_decode(enc, n, E09)
    except MemoryError:
        log("V2-20: UNTESTED-OOM decode dst alloc")
        return
    td = time.time() - t0
    allz = dret == n and dec == src
    meas = "HIT-DECODE" if (dret == n and allz) else "FAILDEC"
    status = "PASS" if (ok_enc and dret == n and allz) else "FAIL"
    log(f"V2-20: pred=ACCEPT/enc<1M+decode meas={meas} enclen={len(enc)} dret={dret} allzero={allz} tD={td:.1f}s -> {status}")
    with open(RES, "a") as f:
        f.write(f"V2-20 pred=ACCEPT meas={meas} enclen={len(enc)} dret={dret} allzero={allz} {status}\n")

if __name__ == "__main__":
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v2.log"), "a").write("--- rerun v220 ---\n")
    main()
