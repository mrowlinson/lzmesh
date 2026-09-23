#!/usr/bin/env python3
"""shapefuzz.py — R4 B12 SHAPE-R12 API-surface battery (M25 vs R3).

S1: worker X_HEX fixture streams, all 4 levels x 7 inputs (sid=l*10+i),
    new lib vs old lib byte-exact.
S2: CLI enc matrix, levels e00/e01/e05/e09 x 13 inputs, new vs old CLI
    byte-exact + roundtrip + walk-eq (both libs) + D_STDIN ret-eq
    (new/old/apple). Child-proc per case; crash/timeout safe.
"""
import hashlib
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
WORKER = os.path.join(HERE, "af_worker_r4")
WORKER_OLD = os.path.join(HERE, "tmp", "af_worker_old")
CLI_NEW = os.path.join(HERE, "frozen", "port_cli.r4")
CLI_OLD = os.path.join(HERE, "..", "round3", "frozen", "port_cli.r3")
LOGDIR = os.path.join(HERE, "logs")


def parse_result(out):
    res, det, hexs = None, [], None
    for ln in out.splitlines():
        if ln.startswith("RESULT "):
            d = {}
            for tok in ln.split()[1:]:
                if "=" in tok:
                    k, v = tok.split("=", 1)
                    d[k] = v
            res = d
        elif ln.startswith("DETAIL "):
            det.append(ln)
        elif ln.startswith("HEX "):
            hexs = ln.split()[1] if len(ln.split()) > 1 else ""
    return res, det, hexs


def run_worker(worker, target, case, args=(), stdin_bytes=None, timeout=25):
    cmd = [worker, target, case] + [str(a) for a in args]
    try:
        p = subprocess.run(cmd, input=stdin_bytes, capture_output=True,
                           timeout=timeout)
    except subprocess.TimeoutExpired:
        return {"status": "TIMEOUT"}, [], None
    if p.returncode != 0:
        if p.returncode < 0:
            return {"status": f"CRASH sig={-p.returncode}"}, [], None
        return {"status": f"EXIT{p.returncode}"}, [], None
    res, det, hexs = parse_result(p.stdout.decode("latin1"))
    if res is None:
        return {"status": "NORESULT"}, [], None
    res["status"] = "OK"
    return res, det, hexs


def run_cli(cli, mode, sel, data, timeout):
    t0 = time.time()
    try:
        p = subprocess.run([cli, mode, sel], input=data,
                           capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return {"status": "TIMEOUT", "wall": timeout}
    wall = time.time() - t0
    if p.returncode is not None and p.returncode < 0:
        return {"status": f"CRASH sig={-p.returncode}", "wall": wall}
    if p.stderr:
        return {"status": "OK", "exit": p.returncode, "outlen": len(p.stdout),
                "sha": hashlib.sha256(p.stdout).hexdigest()[:16],
                "wall": wall, "chatter": p.stderr[:60], "out": p.stdout}
    return {"status": "OK", "exit": p.returncode, "outlen": len(p.stdout),
            "sha": hashlib.sha256(p.stdout).hexdigest()[:16], "wall": wall,
            "chatter": None, "out": p.stdout}


def lcg_bytes(seed, n):
    s = (0x9E3779B97F4A7C15 ^ seed) & 0xFFFFFFFFFFFFFFFF
    b = bytearray(n)
    for i in range(n):
        s = (s * 6364136223846793005 + 1442695040888963407) & 0xFFFFFFFFFFFFFFFF
        b[i] = (s >> 33) & 0xFF
    return bytes(b)


def battery_s1():
    log = open(os.path.join(LOGDIR, "B12-S1.log"), "w")
    counts, deltas = {}, []
    for l in range(4):
        for i in range(7):
            sid = l * 10 + i
            rn, _, hn = run_worker(WORKER, "port", "X_HEX", (sid,))
            ro, _, ho = run_worker(WORKER_OLD, "port", "X_HEX", (sid,))
            if rn["status"] != "OK" or ro["status"] != "OK":
                cls = "FAULT"
            elif hn == ho:
                cls = "SHAPE-EQ"
            else:
                cls = "SHAPE-DELTA"
                deltas.append(f"sid{sid}")
            counts[cls] = counts.get(cls, 0) + 1
            log.write("KEY sid=%d lvl=%d inp=%d\n  new=%s hex=%s\n"
                      "  old=%s hex=%s\n  class=%s\n" % (
                          sid, l, i, rn,
                          (hn[:64] + ".." if hn and len(hn) > 64 else hn),
                          ro,
                          (ho[:64] + ".." if ho and len(ho) > 64 else ho),
                          cls))
            log.flush()
    log.close()
    lines = ["battery=B12-S1 cases=28"]
    for k in sorted(counts):
        lines.append("  %-16s %d" % (k, counts[k]))
    if deltas:
        lines.append("  DELTAS: %s" % " ".join(deltas))
    txt = "\n".join(lines) + "\n"
    open(os.path.join(LOGDIR, "B12-S1.summary.txt"), "w").write(txt)
    print(txt)


def battery_s2():
    log = open(os.path.join(LOGDIR, "B12-S2.log"), "w")
    counts, deltas = {}, []
    sent = b"the quick brown fox jumps over the lazy dog. "
    inputs = [
        ("empty", b""),
        ("one-A", b"A"),
        ("seven", b"ABCDEFG"),
        ("pat32", bytes(0x41 + (i % 26) for i in range(32))),
        ("text1K", (sent * (1024 // len(sent) + 1))[:1024]),
        ("rand4K", lcg_bytes(5, 4096)),
        ("zeros64K", bytes(65536)),
        ("rand64K", lcg_bytes(6, 65536)),
        ("zeros1M", bytes(1 << 20)),
        ("rand1M", lcg_bytes(7, 1 << 20)),
        ("alt256", bytes([0xAA, 0x55] * 128)),
        ("text70K", (sent * (70000 // len(sent) + 1))[:70000]),
        ("zeros5", bytes(5)),
    ]
    for lv in ("e00", "e01", "e05", "e09"):
        for name, blob in inputs:
            key = f"{lv}-{name}"
            rn = run_cli(CLI_NEW, "enc", lv, blob, 120)
            ro = run_cli(CLI_OLD, "enc", lv, blob, 120)
            if rn["status"] != "OK" or ro["status"] != "OK":
                cls = "CLI-FAULT"
            elif (rn["exit"], rn["outlen"], rn["sha"]) != \
                    (ro["exit"], ro["outlen"], ro["sha"]):
                cls = "SHAPE-DELTA"
                deltas.append("enc-" + key)
            elif rn.get("chatter") or ro.get("chatter"):
                cls = "CHATTER"
            else:
                cls = "SHAPE-EQ"
            # roundtrip + walk + decode-ret checks on success
            rt, wk, dc = "-", "-", "-"
            if cls == "SHAPE-EQ" and rn["exit"] == 0:
                back = run_cli(CLI_NEW, "dec", "e01", rn["out"], 120)
                rt = "RT-OK" if (back["status"] == "OK" and
                                 back["exit"] == 0 and
                                 back["out"] == blob) else "RT-FAIL"
                wn, _, _ = run_worker(WORKER, "port", "W_STDIN", (),
                                      rn["out"][: 1 << 20])
                wo, _, _ = run_worker(WORKER_OLD, "port", "W_STDIN", (),
                                      rn["out"][: 1 << 20])
                wk = "W-EQ" if wn.get("ret") == wo.get("ret") \
                    else "W-DELTA"
                dn, _, _ = run_worker(WORKER, "port", "D_STDIN", (),
                                      rn["out"][: 1 << 20])
                do, _, _ = run_worker(WORKER_OLD, "port", "D_STDIN", (),
                                      rn["out"][: 1 << 20])
                da, _, _ = run_worker(WORKER, "apple", "D_STDIN", (),
                                      rn["out"][: 1 << 20])
                if dn.get("ret") == do.get("ret") == da.get("ret"):
                    dc = "D-MATCH3"
                elif dn.get("ret") == do.get("ret"):
                    dc = f"D-EQlib-apple{da.get('ret')}"
                else:
                    dc = "D-DELTA"
                if rt != "RT-OK" or wk != "W-EQ" or dc == "D-DELTA":
                    deltas.append(f"{key}:{rt}/{wk}/{dc}")
            for k in (cls, rt, wk, dc):
                if k != "-":
                    counts[k] = counts.get(k, 0) + 1
            log.write("KEY %s slen=%d\n  new=%s\n  old=%s\n"
                      "  rt=%s walk=%s dec=%s class=%s\n" % (
                          key, len(blob),
                          {k: rn[k] for k in ("status", "exit", "outlen",
                                              "sha") if k in rn},
                          {k: ro[k] for k in ("status", "exit", "outlen",
                                              "sha") if k in ro},
                          rt, wk, dc, cls))
            log.flush()
    log.close()
    lines = ["battery=B12-S2 cases=%d" % (4 * len(inputs))]
    for k in sorted(counts):
        lines.append("  %-16s %d" % (k, counts[k]))
    if deltas:
        lines.append("  DELTAS: %s" % " ".join(deltas))
    txt = "\n".join(lines) + "\n"
    open(os.path.join(LOGDIR, "B12-S2.summary.txt"), "w").write(txt)
    print(txt)


which = sys.argv[1]
if which == "S1":
    battery_s1()
elif which == "S2":
    battery_s2()
