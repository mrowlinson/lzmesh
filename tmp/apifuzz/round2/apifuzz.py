#!/usr/bin/env python3
"""apifuzz.py — child-proc-per-case API/ABI contract fuzz driver.
Runs af_worker for each (battery, case, args, target), classifies
port-vs-apple outcomes, writes logs + summary. Crash/timeout safe.
"""
import json
import subprocess
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
WORKER = os.path.join(HERE, "af_worker_r2")
LOGDIR = os.path.join(HERE, "logs")

LVLS = [0, 1, 5, 9]
ENC_SCR = {0: 323468, 1: 1372044, 5: 1388428, 9: 8728460}


def battery_cases(bat):
    c = []  # (case, [args], targets)
    P = ["port"]
    B = ["port", "apple"]
    if bat == "B1":
        for lv in LVLS:
            for iid in (0, 1, 2, 4):
                for cap in (0, 1, 5, 6, 7, 8, 16, 40, 1030):
                    c.append(("E_ND_CAP", [lv, iid, cap], B))
        for lv in (0, 1, 9):
            for ln in (0, 1, 7, 32, 1024):
                c.append(("E_NS_LEN", [lv, ln], B))
        for sid in (1, 14, 104):
            for cap in (0, 1, 2, 7, 8, 1024, 1030):
                c.append(("D_ND_CAP", [sid, cap], B))
        for ln in (0, 1, 7, 32, 1030):
            c.append(("D_NS_LEN", [ln], B))
        for ln in (0, 1, 7, 1030):
            c.append(("W_NS_LEN", [ln], P))
    elif bat == "B2":
        for lv in LVLS:
            for iid in (0, 1, 4, 5, 6):
                for cap in (0, 1, 6, 7, 8, 37, 1030, 90000):
                    for nsc in (0, 1):
                        c.append(("E_CAP", [lv, iid, cap, nsc], B))
        for lv in LVLS:
            for iid in (0, 1, 2, 3, 4, 5, 6):
                c.append(("E_EXTRA", [lv, iid], B))
        for sid in (1, 3, 14, 15, 104, 105):
            for cap in (0, 1, 2, 7, 31, 32, 33, 1023, 1024, 4096,
                        90000):
                for nsc in (0, 1):
                    c.append(("D_CAP", [sid, cap, nsc], B))
    elif bat == "B3":
        for lv in LVLS:
            for iid in (1, 2, 3, 4, 5, 6):
                c.append(("E_INPLACE", [lv, iid], B))
        for lv in (0, 9):
            for iid in (3, 4):
                for off in (-64, -7, -1, 0, 1, 7, 64):
                    c.append(("E_OVL", [lv, iid, off], B))
        for sid in (1, 3, 14, 104):
            c.append(("D_INPLACE", [sid], B))
        for sid in (14, 104):
            for off in (-64, -7, -1, 0, 1, 7, 64):
                c.append(("D_OVL", [sid, off], B))
    elif bat == "B4":
        for seed in (1, 2, 3):
            for ln in (0, 1, 7, 37, 64, 1030, 4096):
                c.append(("D_GARB", [seed, ln], B))
        for sid in (14, 104):
            for pre in (0, 1, 2, 5, 6, 7, 36, 100, 500, 1029):
                c.append(("D_TRUNC", [sid, pre], B))
        for sid in (14, 104):
            for off in (0, 1, 5, 6, 36, 500, 1028):
                for bit in (0, 7):
                    c.append(("D_FLIP", [sid, off, bit], B))
        for sid in (14, 104):
            for fe in (0, 1, 2):
                for m in (0x40, 0x80, 0xC0):
                    c.append(("D_FOOT", [sid, fe, m], B))
        for lv in (-1, 2, 3, 4, 6, 7, 8, 10, 100, 1000,
                   -2147483648, 2147483647):
            for iid in (1, 4):
                c.append(("E_CAP", [lv, iid, 90000, 0], B))
    elif bat == "B5":
        for lv in (0, 9):
            for iid in (3, 4):
                for t in ((1, 1, 1), (3, 7, 3), (1, 0, 0),
                          (0, 1, 0), (0, 0, 1), (7, 7, 7)):
                    c.append(("E_UNAL", [lv, iid, *t], B))
        for sid in (14, 104):
            for t in ((1, 1, 1), (3, 7, 3), (1, 0, 0),
                      (0, 1, 0), (0, 0, 1), (7, 7, 7)):
                c.append(("D_UNAL", [sid, *t], B))
        for lv in LVLS:
            req = ENC_SCR[lv]
            for b in (1, 16, 1024, req // 2, req - 1, req, req + 1):
                c.append(("E_TSCR", [lv, 4, b], B))
        for sid in (14, 104):
            for b in (1, 16, 1024, 32768, 65535, 65536, 65537):
                c.append(("D_TSCR", [sid, b], B))
    elif bat == "B6":
        for lv in LVLS:
            for iid in (3, 4, 5, 6):
                c.append(("E_DET", [lv, iid], B))
        for sid in (1, 3, 14, 15, 104):
            c.append(("D_DET", [sid], B))
        for sid in (1, 14, 15, 104):
            c.append(("D_PAST", [sid], B))
        for li in range(4):
            for i in range(7):
                c.append(("W_VALID", [li * 10 + i], P))
        for i in range(7):
            c.append(("W_VALID", [100 + i], P))
        for seed in (1, 2):
            for ln in (0, 1, 7, 37, 1030):
                c.append(("W_GARB", [seed, ln], P))
        for sid in (14, 104):
            for pre in (0, 1, 5, 6, 7, 100):
                c.append(("W_TRUNC", [sid, pre], P))
    elif bat == "B7":
        for v in (0, 1):
            c.append(("T_HAMMER", [v], B))
    elif bat == "B8":
        for lv in (0, 1, 5, 9, -1, 2, 3, 4, 6, 7, 8, 10, 100):
            c.append(("S_ENC", [lv], B))
        c.append(("S_DEC", [], B))
    elif bat == "B9":
        # R2 M1 boundary: direct-id matrix (bare/wide/neg/full) +
        # full-id edge spot checks (NULL/cap/exact/inplace/ovl).
        IDS = [0, 1, 5, 9, 0xE00, 0xE01, 0xE05, 0xE09,
               0xE02, 0xE04, 0xE08, 0xE0F,
               0x10000, 0x1E05, 0x100E05, 0x80000E05,
               -1, -2147483648, 2147483647, 2, 3, 4, 6, 7, 8, 10,
               100, 1000]
        for i in IDS:
            for iid in (1, 4):
                c.append(("E_ID", [i, iid], B))
            c.append(("S_ID", [i], B))
        F = 0xE01
        for cap in (0, 1, 5, 6, 7, 8, 16, 40, 1030):
            c.append(("E_ND_CAP_F", [F, 1, cap], B))
        for ln in (0, 1, 7, 32, 1024):
            c.append(("E_NS_LEN_F", [F, ln], B))
        for cap in (0, 1, 6, 7, 8, 37, 1030, 90000):
            for nsc in (0, 1):
                c.append(("E_CAP_F", [F, 4, cap, nsc], B))
        for iid in (0, 1, 4, 5, 6):
            c.append(("E_EXTRA_F", [F, iid], B))
        for iid in (1, 2, 3, 4, 5, 6):
            c.append(("E_INPLACE_F", [F, iid], B))
        for off in (-64, -7, -1, 0, 1, 7, 64):
            c.append(("E_OVL_F", [F, 4, off], B))
    return c


def parse_result(out):
    res, det = None, []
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
    return res, det


def run_one(target, case, args, timeout):
    cmd = [WORKER, target, case] + [str(a) for a in args]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True,
                           timeout=timeout)
    except subprocess.TimeoutExpired:
        return {"status": "TIMEOUT"}, []
    if p.returncode != 0:
        if p.returncode < 0:
            return {"status": f"CRASH sig={-p.returncode}"}, []
        return {"status": f"EXIT{p.returncode} err={p.stderr.strip()[:80]}"}, []
    res, det = parse_result(p.stdout)
    if res is None:
        return {"status": f"NORESULT out={p.stdout.strip()[:80]}"}, []
    res["status"] = "OK"
    return res, det


def classify(key, rp, ra):
    """rp/ra: result dicts (port/apple) or None. Returns class string."""
    sp = rp["status"] if rp else "SKIP"
    sa = ra["status"] if ra else "SKIP"
    if sp != "OK":
        return f"PORT-{sp.split()[0]}"
    # port-side absolute contract checks
    if rp.get("dstcan") == "0":
        return "PORT-OOB"
    if rp.get("src", ":").split(":")[-1] not in ("0", "-1"):
        return "PORT-SRCMUT"
    e = rp.get("errno", "")
    if e and e.split("->")[-1] not in ("5", "0"):
        return "PORT-ERRNO"
    if rp.get("ref") == "NONDET":
        return "PORT-NONDET"
    if ra is None:
        return "PORT-ONLY-OK"
    if sa != "OK":
        if rp.get("ret") == "0":
            return "FAIL-CLOSED-OK"
        return "DIVERGE apple-%s-port-ret%s" % (sa.split()[0],
                                                 rp.get("ret"))
    if rp.get("ret") == ra.get("ret"):
        return "MATCH"
    return "DIVERGE ret port=%s apple=%s" % (rp.get("ret"), ra.get("ret"))


def main():
    bat = sys.argv[1]
    cases = battery_cases(bat)
    log = open(os.path.join(LOGDIR, bat + ".log"), "w")
    counts = {}
    for case, args, targets in cases:
        to = 150 if case == "T_HAMMER" else 25
        if "port" in targets:
            rp, dp = run_one("port", case, args, to)
        else:
            rp, dp = None, []
        if "apple" in targets:
            ra, da = run_one("apple", case, args, to)
        else:
            ra, da = None, []
        key = "%s %s" % (case, " ".join(str(a) for a in args))
        cls = classify(key, rp, ra)
        counts[cls] = counts.get(cls, 0) + 1
        log.write("KEY %s\n  port=%s\n  apple=%s\n  class=%s\n"
                  % (key, rp, ra, cls))
        for d in dp + da:
            log.write("  %s\n" % d)
        log.flush()
    log.close()
    lines = ["battery=%s cases=%d" % (bat, len(cases))]
    for k in sorted(counts):
        lines.append("  %-44s %d" % (k, counts[k]))
    txt = "\n".join(lines) + "\n"
    open(os.path.join(LOGDIR, bat + ".summary.txt"), "w").write(txt)
    print(txt)


main()