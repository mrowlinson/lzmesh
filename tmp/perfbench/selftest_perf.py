#!/usr/bin/env python3
"""selftest_perf — prove harness wiring without port code.

1. builds zeros mock DUT dylib (lzmesh_ API shape);
2. apple-only tiny run -> verdict PASS, A6 PASS, timers advance;
3. compare tiny run vs mock -> completes, mismatch DETECTED (A7 INFO),
   verdict still PASS (parity is INFO, not a PERF-MUST), port timed.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "selftest_out")
MOCK_SRC = os.path.join(HERE, "mock_lzmesh.c")
MOCK_LIB = os.path.join(HERE, "mock_lzmesh.dylib")
LZ_H = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/include"


def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    if r.returncode != 0:
        print("CMD FAILED: %s\n%s\n%s" % (cmd, r.stdout[-2000:], r.stderr[-2000:]))
        sys.exit(1)
    return r


def main():
    os.makedirs(OUT, exist_ok=True)
    print("== build mock dylib ==")
    sh(["cc", "-O2", "-dynamiclib", "-o", MOCK_LIB, MOCK_SRC, "-I", LZ_H,
        "-Wl,-install_name,@rpath/mock_lzmesh.dylib"])
    print("== apple-only tiny ==")
    sh([sys.executable, os.path.join(HERE, "perfbench.py"),
        "--mode", "apple-only", "--matrix", "tiny",
        "--out", OUT, "--tag", "self_apple"])
    with open(os.path.join(OUT, "self_apple.json")) as f:
        ra = json.load(f)
    assert ra["verdict"] == "PASS", ra["verdict"]
    a6 = next(a for a in ra["assertions"] if a["id"] == "A6-ORACLE-VALIDITY")
    assert a6["verdict"] == "PASS", a6
    assert len(ra["cells"]) == 12, len(ra["cells"])
    assert all(c["enc_med_ns"] > 0 and c["dec_med_ns"] > 0 for c in ra["cells"]), \
        "timers must advance"
    assert any(c["size"] == 0 for c in ra["cells"]), "tiny must cover size 0"
    a1 = next(a for a in ra["assertions"] if a["id"] == "A1-ENC-NOINV")
    assert a1["verdict"] == "PASS", a1
    print("apple-only tiny: PASS (%d cells, A6 PASS, timers advance)" % len(ra["cells"]))

    print("== compare tiny vs mock ==")
    sh([sys.executable, os.path.join(HERE, "perfbench.py"),
        "--mode", "compare", "--matrix", "tiny", "--port-lib", MOCK_LIB,
        "--out", OUT, "--tag", "self_mock"])
    with open(os.path.join(OUT, "self_mock.json")) as f:
        rm = json.load(f)
    a7 = next(a for a in rm["assertions"] if a["id"] == "A7-PORT-PARITY")
    assert a7["detail"]["enc_mismatch_cells"] > 0, \
        "mock zeros must MISMATCH apple bytes (wiring proof)"
    assert all("port" in c and c["port"]["enc_med_ns"] > 0 for c in rm["cells"]), \
        "port path must be timed"
    assert rm["verdict"] == "PASS", rm["verdict"]  # parity is INFO-only
    print("compare tiny vs mock: mismatch detected on %d/%d cells, verdict=%s" % (
        a7["detail"]["enc_mismatch_cells"], len(rm["cells"]), rm["verdict"]))
    print("SELFTEST PASS")


if __name__ == "__main__":
    sys.exit(main())
