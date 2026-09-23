#!/usr/bin/env python3
"""hugefuzz.py — R3 huge-walk API+CLI fuzz (B10 lib, B10a arg-caps, B11 CLI).

Corpus shared lib+CLI: crafted huge-ds RAW/COMP, ds-flip mutants of
valid COMP (framing-valid huge walks from tiny inputs), truncs,
garbage, valid high-ratio streams, multi-block sums. Child-proc per
case; crash/timeout safe. Compares new (r3) vs old (r2 frozen) + apple.
"""
import hashlib
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
WORKER = os.path.join(HERE, "af_worker_r3")
WORKER_OLD = os.path.join(HERE, "tmp", "af_worker_old")
CLI_NEW = os.path.join(HERE, "frozen", "port_cli.r3")
CLI_OLD = os.path.join(HERE, "..", "round2", "frozen", "port_cli.r2")
LOGDIR = os.path.join(HERE, "logs")
MAX32 = 0x7FFFFFFF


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
    t0 = time.time()
    try:
        p = subprocess.run(cmd, input=stdin_bytes, capture_output=True,
                           timeout=timeout)
    except subprocess.TimeoutExpired:
        return {"status": "TIMEOUT"}, [], None, timeout
    wall = time.time() - t0
    if p.returncode != 0:
        if p.returncode < 0:
            return {"status": f"CRASH sig={-p.returncode}"}, [], None, wall
        return {"status": f"EXIT{p.returncode} err={p.stderr[:60]!r}"}, [], \
            None, wall
    res, det, hexs = parse_result(p.stdout.decode("latin1"))
    if res is None:
        return {"status": f"NORESULT out={p.stdout[:60]!r}"}, [], None, wall
    res["status"] = "OK"
    return res, det, hexs, wall


def dump_stream(sid):
    res, _, hexs, _ = run_worker(WORKER, "port", "X_HEX", (sid,))
    assert res["status"] == "OK" and hexs is not None, (sid, res)
    return bytes.fromhex(hexs)


def lcg_bytes(seed, n):
    s = (0x9E3779B97F4A7C15 ^ seed) & 0xFFFFFFFFFFFFFFFF
    b = bytearray(n)
    for i in range(n):
        s = (s * 6364136223846793005 + 1442695040888963407) & 0xFFFFFFFFFFFFFFFF
        b[i] = (s >> 33) & 0xFF
    return bytes(b)


def raw_block(ds, payload, tail):
    m = bytes([0x00]) + ds.to_bytes(4, "little") + payload
    if tail == "end":
        return m + bytes([0xFF])
    if tail == "trail":
        return m + bytes([0xFF]) + bytes(16)
    return m  # no-END


def comp_block(ds, bo, fo, paybyte=0x00):
    return bytes([0x01]) + ds.to_bytes(4, "little") + \
        bo.to_bytes(2, "little") + fo.to_bytes(2, "little") + \
        bytes([paybyte]) * fo


def build_corpus():
    C = []  # (mid, bytes)
    # A. crafted RAW: ds x payload x tail
    ds_core = [0, 1, MAX32 - 1, MAX32, MAX32 + 1, 0xFFFFFFFF]
    for ds in ds_core:
        for plen in (0, 1, 9):
            for tail in ("end", "trail", "noend"):
                C.append((f"A-raw-ds{ds:#x}-p{plen}-{tail}",
                          raw_block(ds, bytes([0x41]) * plen, tail)))
    for ds in (2, 8, 9, 65536, 0x7FFFFF00, 0x80000001, 0xFFFFFFFE):
        C.append((f"A-raw-ds{ds:#x}-p1-end",
                  raw_block(ds, bytes([0x41]), "end")))
    # B. crafted COMP: (ds,bo,fo) + trunc prefixes
    comp_params = [(1, 9, 16), (9, 9, 16), (MAX32, 9, 16),
                   (MAX32, 0, 0), (MAX32, 9, 9), (MAX32 + 1, 9, 16),
                   (0xFFFFFFFF, 9, 16), (0, 9, 16), (1024, 9, 16),
                   (MAX32, 9, 65535), (MAX32, 17, 70), (256, 0, 16)]
    comp_full = []
    for ds, bo, fo in comp_params:
        fo_c = min(fo, 80)  # keep inputs small; fo field still huge
        m = bytes([0x01]) + ds.to_bytes(4, "little") + \
            bo.to_bytes(2, "little") + fo.to_bytes(2, "little") + \
            bytes(fo_c) + bytes([0xFF])
        comp_full.append(m)
        C.append((f"B-comp-ds{ds:#x}-bo{bo}-fo{fo}", m))
    for i, m in enumerate(comp_full[:4]):
        for pre in (0, 1, 5, 9, 10, 20):
            C.append((f"B-trunc{i}-pre{pre}", m[:pre]))
    # C+D. ds-flip mutants of valid streams (COMP + RAW)
    streams = {}
    for sid in (1, 4, 14, 34, 16, 100, 101, 102, 103, 104, 105, 106):
        streams[sid] = dump_stream(sid)
    mods = []
    for i in range(4):
        mods.append((f"setFF{i}", lambda b, i=i: b[:1] + bytes(
            (b[1:5][j] if j != i else 0xFF) for j in range(4)) + b[5:]))
    mods.append(("set00", lambda b: b[:1] + bytes(4) + b[5:]))
    mods.append(("setMAX", lambda b: b[:1] + MAX32.to_bytes(4, "little") + b[5:]))
    mods.append(("setMAXp1", lambda b: b[:1] + (MAX32 + 1).to_bytes(4, "little") + b[5:]))
    mods.append(("setF", lambda b: b[:1] + bytes([0xFF]) * 4 + b[5:]))
    mods.append(("or80b3", lambda b: b[:4] + bytes([b[4] | 0x80]) + b[5:]))
    mods.append(("xor01b0", lambda b: b[:1] + bytes([b[1] ^ 0x01]) + b[2:]))
    for sid, b in streams.items():
        if len(b) < 6 or b[0] not in (0, 1):
            continue
        kind = "C-comp" if b[0] == 1 else "D-raw"
        for name, fn in mods:
            C.append((f"{kind}-s{sid}-{name}", fn(bytearray(b))))
    # E. truncs of huge-walk mutants
    blk = bytearray(streams[104][:-1])
    blk[1:5] = MAX32.to_bytes(4, "little")
    multi2 = bytes(blk) * 2 + bytes([0xFF])
    dsmax = streams[104][:1] + MAX32.to_bytes(4, "little") + streams[104][5:]
    for name, m in (("E-multi2", multi2), ("E-dsmax", dsmax)):
        for pre in (0, 1, 5, 6, 9, 10, 79, 80, 81, 100):
            C.append((f"{name}-pre{pre}", m[:pre]))
    z16 = open(os.path.join(HERE, "tmp", "zeros16M.comp"), "rb").read()
    for pre in (0, 1, 9, 10, 25, 26):
        C.append((f"E-z16-pre{pre}", z16[:pre]))
    # END-cut characterization (replay-complete, END missing)
    z64 = open(os.path.join(HERE, "tmp", "zeros64M.comp"), "rb").read()
    z256 = open(os.path.join(HERE, "tmp", "zeros256M.comp"), "rb").read()
    for name, m in (("s104", streams[104]), ("s106", streams[106]),
                    ("s101", streams[101]), ("s14", streams[14]),
                    ("z16", z16), ("z64", z64), ("z256", z256)):
        C.append((f"E-endcut1-{name}", m[:-1]))
        C.append((f"E-endcut2-{name}", m[:-2] if len(m) >= 2 else m[:0]))
    # F. garbage + tag-forced
    for seed in (1, 2, 3):
        for ln in (0, 1, 7, 37, 1030, 4096):
            C.append((f"F-garb-s{seed}-l{ln}", lcg_bytes(seed, ln)))
    C.append(("F-force-rawMAX", bytes([0x00]) + MAX32.to_bytes(4, "little") + lcg_bytes(9, 32)))
    C.append(("F-force-compMAX", bytes([0x01]) + MAX32.to_bytes(4, "little") + bytes([9, 0, 16, 0]) + lcg_bytes(9, 32)))
    C.append(("F-bareFF", bytes([0xFF])))
    C.append(("F-empty", bytes()))
    # G. valids
    C.append(("G-A-raw", bytes([0x00, 0x01, 0, 0, 0, 0x41, 0xFF])))
    C.append(("G-ff", bytes([0xFF])))
    for sid in (101, 104, 14, 34):
        C.append((f"G-valid-s{sid}", streams[sid]))
    for n in (16, 64, 256):
        C.append((f"G-z{n}M",
                  open(os.path.join(HERE, "tmp", f"zeros{n}M.comp"), "rb").read()))
    # H. multi-block sums
    for K in (2, 3, 5, 10, 20, 40, 100):
        C.append((f"H-multi{K}xMAX", bytes(blk) * K + bytes([0xFF])))
    C.append(("H-validx2", streams[104][:-1] + streams[101][:-1] + bytes([0xFF])))
    C.append(("H-valid+flip", streams[104][:-1] + dsmax[:-1] + bytes([0xFF])))
    C.append(("H-flip+valid", dsmax[:-1] + streams[104][:-1] + bytes([0xFF])))
    C.append(("H-raw+comp", streams[14][:-1] + streams[104][:-1] + bytes([0xFF])))
    return C, streams


def abs_check(r):
    """Absolute port-side contract faults; None if clean."""
    if r["status"] != "OK":
        return r["status"]
    if r.get("dstcan") == "0":
        return "OOB"
    if r.get("src", ":").split(":")[-1] not in ("0", "-1"):
        return "SRCMUT"
    e = r.get("errno", "")
    if e and e.split("->")[-1] not in ("5", "0"):
        return "ERRNO"
    if r.get("ref") == "NONDET":
        return "NONDET"
    return None


def battery_b10(C):
    log = open(os.path.join(LOGDIR, "B10.log"), "w")
    man = open(os.path.join(LOGDIR, "B10.corpus.txt"), "w")
    counts, huge_n, wdelta, ddelta = {}, 0, [], []
    for mid, mut in C:
        man.write("%-28s slen=%-6d sha=%s\n" % (
            mid, len(mut), hashlib.sha256(mut).hexdigest()[:16]))
        wn, _, _, _ = run_worker(WORKER, "port", "W_STDIN", (), mut)
        wo, _, _, _ = run_worker(WORKER_OLD, "port", "W_STDIN", (), mut)
        dn, _, _, _ = run_worker(WORKER, "port", "D_STDIN", (), mut)
        do, _, _, _ = run_worker(WORKER_OLD, "port", "D_STDIN", (), mut)
        da, _, _, _ = run_worker(WORKER, "apple", "D_STDIN", (), mut)
        # walk class
        fw = abs_check(wn) or abs_check(wo)
        if fw:
            wc = f"W-FAULT-{fw}"
        elif wn.get("ret") == wo.get("ret"):
            wc = "W-EQ"
        else:
            wc = f"W-DELTA old={wo.get('ret')} new={wn.get('ret')}"
            wdelta.append(mid)
        try:
            if int(wn.get("ret", "0")) >= MAX32:
                huge_n += 1
                wc += "+HUGE"
        except ValueError:
            pass
        # decode class (new vs apple, apifuzz-style)
        fn = abs_check(dn)
        if fn and fn not in ("OK",):
            dc = f"PORT-{fn}" if dn["status"] == "OK" else f"PORT-{dn['status'].split()[0]}"
        elif da["status"] != "OK":
            dc = "FAIL-CLOSED-OK" if dn.get("ret") == "0" else \
                f"DIVERGE apple-{da['status'].split()[0]}-port-ret{dn.get('ret')}"
        elif dn.get("ret") == da.get("ret"):
            dc = "MATCH"
        else:
            dc = f"DIVERGE ret port={dn.get('ret')} apple={da.get('ret')}"
        dd = "D-EQ" if dn.get("ret") == do.get("ret") else \
            f"D-DELTA old={do.get('ret')} new={dn.get('ret')}"
        if dd != "D-EQ":
            ddelta.append(mid)
        for k in (wc.split("+")[0], dc.split()[0] + ("+D" if dc.startswith("DIVERGE") else ""), dd.split()[0]):
            counts[k] = counts.get(k, 0) + 1
        log.write("KEY %s slen=%d\n  walk_new=%s walk_old=%s\n"
                  "  dec_new=%s dec_old=%s dec_apple=%s\n"
                  "  class=%s / %s / %s\n" % (
                      mid, len(mut), wn, wo, dn, do, da, wc, dc, dd))
        log.flush()
    log.close()
    man.close()
    lines = ["battery=B10 cases=%d huge_walks=%d" % (len(C), huge_n)]
    for k in sorted(counts):
        lines.append("  %-28s %d" % (k, counts[k]))
    if wdelta:
        lines.append("  W-DELTA mids: %s" % " ".join(wdelta))
    if ddelta:
        lines.append("  D-DELTA mids: %s" % " ".join(ddelta))
    txt = "\n".join(lines) + "\n"
    open(os.path.join(LOGDIR, "B10.summary.txt"), "w").write(txt)
    print(txt)


def battery_b10a():
    log = open(os.path.join(LOGDIR, "B10a.log"), "w")
    counts = {}
    HUGE = [0x7FFFFFFF, 0x80000000, 0xFFFFFFFF, 0x100000000,
            0xFFFFFFFFFFFFFFFF]
    keys = []
    F = 0xE01
    for iid in (1, 4):
        for cap in HUGE:
            keys.append(("E_ND_CAP_F", [F, iid, cap], ("port", "apple")))
    for ln in HUGE:
        keys.append(("E_NS_LEN_F", [F, ln], ("port", "apple")))
    for sid in (14, 104):
        for cap in HUGE:
            keys.append(("D_ND_CAP", [sid, cap], ("port", "apple")))
    for ln in HUGE:
        keys.append(("D_NS_LEN", [ln], ("port", "apple")))
    for ln in HUGE:
        keys.append(("W_NS_LEN", [ln], ("port",)))
    for case, args, targets in keys:
        rp = run_worker(WORKER, "port", case, args)[0] \
            if "port" in targets else None
        ra = run_worker(WORKER, "apple", case, args)[0] \
            if "apple" in targets else None
        sp = rp["status"] if rp else "SKIP"
        sa = ra["status"] if ra else "SKIP"
        if sp != "OK":
            cls = f"PORT-{sp.split()[0]}"
        elif abs_check(rp):
            cls = f"PORT-{abs_check(rp)}"
        elif ra is None:
            cls = "PORT-ONLY-OK"
        elif sa != "OK":
            cls = "FAIL-CLOSED-OK" if rp.get("ret") == "0" else \
                f"DIVERGE apple-{sa.split()[0]}-port-ret{rp.get('ret')}"
        elif rp.get("ret") == ra.get("ret"):
            cls = "MATCH"
        else:
            cls = f"DIVERGE ret port={rp.get('ret')} apple={ra.get('ret')}"
        counts[cls] = counts.get(cls, 0) + 1
        log.write("KEY %s %s\n  port=%s\n  apple=%s\n  class=%s\n" % (
            case, " ".join(str(a) for a in args), rp, ra, cls))
        log.flush()
    log.close()
    lines = ["battery=B10a cases=%d" % len(keys)]
    for k in sorted(counts):
        lines.append("  %-44s %d" % (k, counts[k]))
    txt = "\n".join(lines) + "\n"
    open(os.path.join(LOGDIR, "B10a.summary.txt"), "w").write(txt)
    print(txt)


TIME_KEYS = ("real", "maximum resident", "average shared",
             "average unshared", "data seg", "stack seg", "page reclaim",
             "page fault", "swap", "block input", "block output",
             "message", "signal", "context switch", "instruction",
             "cycle", "peak memory")


def run_cli(cli, mode, sel, data, timeout):
    t0 = time.time()
    try:
        p = subprocess.run(["/usr/bin/time", "-l", cli, mode, sel],
                           input=data, capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return {"status": "TIMEOUT", "wall": timeout}
    wall = time.time() - t0
    if p.returncode is not None and p.returncode < 0:
        return {"status": f"CRASH sig={-p.returncode}", "wall": wall}
    err = p.stderr.decode("latin1")
    rss, chatter = 0, []
    for ln in err.splitlines():
        if "maximum resident set size" in ln:
            try:
                rss = int(ln.strip().split()[0])
            except ValueError:
                pass
        elif not any(k in ln for k in TIME_KEYS):
            chatter.append(ln)
    return {"status": "OK", "exit": p.returncode, "outlen": len(p.stdout),
            "sha": hashlib.sha256(p.stdout).hexdigest()[:16], "rss": rss,
            "wall": wall, "chatter": chatter, "out": p.stdout}


def battery_b11(C):
    log = open(os.path.join(LOGDIR, "B11.log"), "w")
    counts = {}
    diffs = []
    # dec-direction over shared corpus
    for mid, mut in C:
        to = 180 if mid.startswith("G-z") else 60
        rn = run_cli(CLI_NEW, "dec", "e01", mut, to)
        ro = run_cli(CLI_OLD, "dec", "e01", mut, to)
        for tag, r in (("new", rn), ("old", ro)):
            if r["status"] != "OK":
                cls = f"CLI-{r['status'].split()[0]}"
            elif r["exit"] not in (0, 10):
                cls = f"CLI-EXIT{r['exit']}"
            else:
                cls = "CAP-OK"
                bound = 2 * max(len(mut), r["outlen"]) + (64 << 20)
                if r["rss"] > bound:
                    cls += "+RSS-FLAG"
                if r["chatter"]:
                    cls += "+CHATTER"
            counts[f"{tag}-{cls.split('+')[0]}"] = \
                counts.get(f"{tag}-{cls.split('+')[0]}", 0) + 1
            if "+RSS-FLAG" in cls:
                counts[f"{tag}-RSS-FLAG"] = counts.get(f"{tag}-RSS-FLAG", 0) + 1
            if "+CHATTER" in cls:
                counts[f"{tag}-CHATTER"] = counts.get(f"{tag}-CHATTER", 0) + 1
            r["cls"] = cls
        if rn["status"] == "OK" and ro["status"] == "OK":
            eq = (rn["exit"], rn["outlen"], rn["sha"]) == \
                 (ro["exit"], ro["outlen"], ro["sha"])
        else:
            eq = rn["status"] == ro["status"]
        if not eq:
            diffs.append(mid)
        log.write("KEY %s slen=%d\n  new=%s\n  old=%s\n  diff=%s\n" % (
            mid, len(mut),
            {k: rn[k] for k in ("status", "exit", "outlen", "sha", "rss", "wall", "chatter", "cls") if k in rn},
            {k: ro[k] for k in ("status", "exit", "outlen", "sha", "rss", "wall", "chatter", "cls") if k in ro},
            not eq))
        log.flush()
    # enc-direction: selector forms + big inputs + roundtrip
    enc_keys = [("sel-%s" % s, b"A", s, 30) for s in
                ("e01", "E01", "0xe01", "0XE01", "1", "e00", "E09", "zz")]
    import random
    rnd = random.Random(1234)
    big = [("zeros1M", bytes(1 << 20)), ("zeros16M", bytes(16 << 20)),
           ("zeros64M", bytes(64 << 20)), ("zeros256M", bytes(256 << 20)),
           ("rand1M", rnd.randbytes(1 << 20)),
           ("rand16M", rnd.randbytes(16 << 20))]
    for name, blob in big:
        enc_keys.append((name, blob, "e01", 300))
    for name, blob, sel, to in enc_keys:
        rn = run_cli(CLI_NEW, "enc", sel, blob, to)
        ro = run_cli(CLI_OLD, "enc", sel, blob, to)
        for tag, r in (("new", rn), ("old", ro)):
            if r["status"] != "OK":
                cls = f"CLI-{r['status'].split()[0]}"
            elif r["exit"] not in (0, 10):
                cls = f"CLI-EXIT{r['exit']}"
            else:
                cls = "CAP-OK"
                bound = 2 * max(len(blob), r["outlen"]) + (64 << 20)
                if r["rss"] > bound:
                    cls += "+RSS-FLAG"
                if r["chatter"]:
                    cls += "+CHATTER"
            counts[f"enc-{tag}-{cls.split('+')[0]}"] = \
                counts.get(f"enc-{tag}-{cls.split('+')[0]}", 0) + 1
            if "+RSS-FLAG" in cls:
                counts[f"enc-{tag}-RSS-FLAG"] = \
                    counts.get(f"enc-{tag}-RSS-FLAG", 0) + 1
            r["cls"] = cls
        rt = ""
        if rn["status"] == "OK" and rn["exit"] == 0:
            back = run_cli(CLI_NEW, "dec", "e01", rn["out"], 180)
            ok = (back["status"] == "OK" and back["exit"] == 0 and
                  back["out"] == blob)
            rt = "RT-OK" if ok else "RT-FAIL"
            counts[rt] = counts.get(rt, 0) + 1
        if rn["status"] == "OK" and ro["status"] == "OK":
            eq = (rn["exit"], rn["outlen"], rn["sha"]) == \
                 (ro["exit"], ro["outlen"], ro["sha"])
        else:
            eq = rn["status"] == ro["status"]
        if not eq:
            diffs.append("enc-" + name)
        log.write("KEY enc-%s sel=%s slen=%d\n  new=%s\n  old=%s\n"
                  "  rt=%s diff=%s\n" % (
                      name, sel, len(blob),
                      {k: rn[k] for k in ("status", "exit", "outlen", "sha",
                                          "rss", "wall", "cls") if k in rn},
                      {k: ro[k] for k in ("status", "exit", "outlen", "sha",
                                          "rss", "wall", "cls") if k in ro},
                      rt, not eq))
        log.flush()
    log.close()
    lines = ["battery=B11 cases=%d diffs=%d" % (len(C) + len(enc_keys),
                                                len(diffs))]
    for k in sorted(counts):
        lines.append("  %-24s %d" % (k, counts[k]))
    if diffs:
        lines.append("  DIFF mids: %s" % " ".join(diffs))
    txt = "\n".join(lines) + "\n"
    open(os.path.join(LOGDIR, "B11.summary.txt"), "w").write(txt)
    print(txt)


def battery_b11b():
    log = open(os.path.join(LOGDIR, "B11b.log"), "w")
    counts = {}
    diffs = []

    def rec(key, rn, ro, extra=""):
        for tag, r in (("new", rn), ("old", ro)):
            if r["status"] != "OK":
                cls = f"CLI-{r['status'].split()[0]}"
            elif r["exit"] not in (0, 10):
                cls = f"CLI-EXIT{r['exit']}"
            else:
                cls = "CAP-OK"
            counts[f"{key}-{tag}-{cls.split('+')[0]}"] = \
                counts.get(f"{key}-{tag}-{cls.split('+')[0]}", 0) + 1
            r["cls"] = cls
        if rn["status"] == "OK" and ro["status"] == "OK":
            eq = (rn["exit"], rn["outlen"], rn["sha"]) == \
                 (ro["exit"], ro["outlen"], ro["sha"])
        else:
            eq = rn["status"] == ro["status"]
        if not eq:
            diffs.append(key)
        log.write("KEY %s %s\n  new=%s\n  old=%s\n  diff=%s\n" % (
            key, extra,
            {k: rn[k] for k in ("status", "exit", "outlen", "sha", "rss",
                                "wall", "cls") if k in rn},
            {k: ro[k] for k in ("status", "exit", "outlen", "sha", "rss",
                                "wall", "cls") if k in ro},
            not eq))
        log.flush()

    streams = {}
    for n, tag in ((1 << 30, "1G"), (MAX32, "MAX"), (2 << 30, "2G"),
                   (3 << 30, "3G")):
        blob = bytes(n)
        rn = run_cli(CLI_NEW, "enc", "e01", blob, 600)
        ro = run_cli(CLI_OLD, "enc", "e01", blob, 600)
        rec(f"enc-zeros{tag}", rn, ro, f"slen={n}")
        if rn["status"] == "OK" and rn["exit"] == 0:
            streams[tag] = rn["out"]
        del blob
    for tag, comp in streams.items():
        rn = run_cli(CLI_NEW, "dec", "e01", comp, 600)
        ro = run_cli(CLI_OLD, "dec", "e01", comp, 600)
        rec(f"dec-comp{tag}", rn, ro, f"slen={len(comp)}")
        for mtag, mut in ((f"{tag}-endcut", comp[:-1]),
                          (f"{tag}+garb", comp + bytes(range(16))),
                          (f"garb+{tag}", bytes(range(16)) + comp)):
            rn = run_cli(CLI_NEW, "dec", "e01", mut, 600)
            ro = run_cli(CLI_OLD, "dec", "e01", mut, 600)
            rec(f"dec-{mtag}", rn, ro, f"slen={len(mut)}")
    if "1G" in streams:
        two = streams["1G"][:-1] + streams["1G"][:-1] + bytes([0xFF])
        rn = run_cli(CLI_NEW, "dec", "e01", two, 600)
        ro = run_cli(CLI_OLD, "dec", "e01", two, 600)
        rec("dec-1G+1G", rn, ro, f"slen={len(two)}")
    log.close()
    lines = ["battery=B11b diffs=%d" % len(diffs)]
    for k in sorted(counts):
        lines.append("  %-28s %d" % (k, counts[k]))
    if diffs:
        lines.append("  DIFF mids: %s" % " ".join(diffs))
    txt = "\n".join(lines) + "\n"
    open(os.path.join(LOGDIR, "B11b.summary.txt"), "w").write(txt)
    print(txt)


def battery_b11c():
    log = open(os.path.join(LOGDIR, "B11c.log"), "w")
    counts = {}
    diffs = []

    def rec(key, rn, ro, extra=""):
        for tag, r in (("new", rn), ("old", ro)):
            cls = "CAP-OK" if r["status"] == "OK" and r["exit"] in (0, 10) \
                else f"CLI-{r['status'].split()[0] if r['status'] != 'OK' else 'EXIT' + str(r['exit'])}"
            counts[f"{key}-{tag}-{cls}"] = \
                counts.get(f"{key}-{tag}-{cls}", 0) + 1
            r["cls"] = cls
        if rn["status"] == "OK" and ro["status"] == "OK":
            eq = (rn["exit"], rn["outlen"], rn["sha"]) == \
                 (ro["exit"], ro["outlen"], ro["sha"])
        else:
            eq = rn["status"] == ro["status"]
        if not eq:
            diffs.append(key)
        log.write("KEY %s %s\n  new=%s\n  old=%s\n  diff=%s\n" % (
            key, extra,
            {k: rn[k] for k in ("status", "exit", "outlen", "sha", "rss",
                                "wall", "cls") if k in rn},
            {k: ro[k] for k in ("status", "exit", "outlen", "sha", "rss",
                                "wall", "cls") if k in ro},
            not eq))
        log.flush()
        return eq

    def probe(n, tag):
        blob = bytes(n)
        rn = run_cli(CLI_NEW, "enc", "e01", blob, 600)
        ro = run_cli(CLI_OLD, "enc", "e01", blob, 600)
        rec(f"enc-{tag}", rn, ro, f"slen={n}")
        comp = None
        if rn["status"] == "OK" and rn["exit"] == 0:
            comp = rn["out"]
        del blob
        if comp is not None:
            rn = run_cli(CLI_NEW, "dec", "e01", comp, 600)
            ro = run_cli(CLI_OLD, "dec", "e01", comp, 600)
            rec(f"dec-{tag}", rn, ro, f"slen={len(comp)}")
            return rn, ro
        return None, None

    rn, ro = probe((1 << 30) + 1, "1Gp1")
    if ro is not None and ro["status"] == "OK" and ro["exit"] == 0:
        # old passed 1G+1: bisect higher
        probe((3 << 29) + (1 << 28), "1.75G")
    else:
        # old failed at 1G+1: confirm it passes just below/at 1G edge
        probe((1 << 30) - 1, "1Gm1")
    log.close()
    lines = ["battery=B11c diffs=%d" % len(diffs)]
    for k in sorted(counts):
        lines.append("  %-28s %d" % (k, counts[k]))
    if diffs:
        lines.append("  DIFF mids: %s" % " ".join(diffs))
    txt = "\n".join(lines) + "\n"
    open(os.path.join(LOGDIR, "B11c.summary.txt"), "w").write(txt)
    print(txt)


def battery_b11d():
    log = open(os.path.join(LOGDIR, "B11d.log"), "w")
    counts = {}
    diffs = []

    def rec(key, rn, ro, extra=""):
        for tag, r in (("new", rn), ("old", ro)):
            cls = "CAP-OK" if r["status"] == "OK" and r["exit"] in (0, 10) \
                else "CLI-FAIL"
            counts[f"{key}-{tag}-{cls}"] = \
                counts.get(f"{key}-{tag}-{cls}", 0) + 1
            r["cls"] = cls
        if rn["status"] == "OK" and ro["status"] == "OK":
            eq = (rn["exit"], rn["outlen"], rn["sha"]) == \
                 (ro["exit"], ro["outlen"], ro["sha"])
        else:
            eq = rn["status"] == ro["status"]
        if not eq:
            diffs.append(key)
        log.write("KEY %s %s\n  new=%s\n  old=%s\n  diff=%s\n" % (
            key, extra,
            {k: rn[k] for k in ("status", "exit", "outlen", "sha", "rss",
                                "wall", "cls") if k in rn},
            {k: ro[k] for k in ("status", "exit", "outlen", "sha", "rss",
                                "wall", "cls") if k in ro},
            not eq))
        log.flush()

    for n, tag in ((MAX32 - (1 << 20), "MAXm1M"), (MAX32 - 64, "MAXm64"),
                   (MAX32 - 1, "MAXm1")):
        blob = bytes(n)
        rn = run_cli(CLI_NEW, "enc", "e01", blob, 600)
        ro = run_cli(CLI_OLD, "enc", "e01", blob, 600)
        rec(f"enc-{tag}", rn, ro, f"slen={n}")
        comp = rn["out"] if rn["status"] == "OK" and rn["exit"] == 0 else None
        del blob
        if comp is not None:
            rn = run_cli(CLI_NEW, "dec", "e01", comp, 600)
            ro = run_cli(CLI_OLD, "dec", "e01", comp, 600)
            rec(f"dec-{tag}", rn, ro, f"slen={len(comp)}")
    log.close()
    lines = ["battery=B11d diffs=%d" % len(diffs)]
    for k in sorted(counts):
        lines.append("  %-28s %d" % (k, counts[k]))
    if diffs:
        lines.append("  DIFF mids: %s" % " ".join(diffs))
    txt = "\n".join(lines) + "\n"
    open(os.path.join(LOGDIR, "B11d.summary.txt"), "w").write(txt)
    print(txt)


def battery_b11f():
    log = open(os.path.join(LOGDIR, "B11f.log"), "w")
    counts = {}
    diffs = []

    def rec(key, rn, ro, extra=""):
        for tag, r in (("new", rn), ("old", ro)):
            cls = "CAP-OK" if r["status"] == "OK" and r["exit"] in (0, 10) \
                else "CLI-FAIL"
            counts[f"{key}-{tag}-{cls}"] = \
                counts.get(f"{key}-{tag}-{cls}", 0) + 1
            r["cls"] = cls
        if rn["status"] == "OK" and ro["status"] == "OK":
            eq = (rn["exit"], rn["outlen"], rn["sha"]) == \
                 (ro["exit"], ro["outlen"], ro["sha"])
        else:
            eq = rn["status"] == ro["status"]
        if not eq:
            diffs.append(key)
        log.write("KEY %s %s\n  new=%s\n  old=%s\n  diff=%s\n" % (
            key, extra,
            {k: rn[k] for k in ("status", "exit", "outlen", "sha", "rss",
                                "wall", "cls") if k in rn},
            {k: ro[k] for k in ("status", "exit", "outlen", "sha", "rss",
                                "wall", "cls") if k in ro},
            not eq))
        log.flush()

    for n, tag in ((MAX32 - (1 << 19), "MAXm512K"),
                   (MAX32 - (1 << 17), "MAXm128K"),
                   (MAX32 - (1 << 15), "MAXm32K"),
                   (MAX32 - (1 << 13), "MAXm8K"),
                   (MAX32 - (1 << 10), "MAXm1K"),
                   (MAX32 - 256, "MAXm256")):
        blob = bytes(n)
        rn = run_cli(CLI_NEW, "enc", "e01", blob, 600)
        ro = run_cli(CLI_OLD, "enc", "e01", blob, 600)
        rec(f"enc-{tag}", rn, ro, f"slen={n}")
        comp = rn["out"] if rn["status"] == "OK" and rn["exit"] == 0 else None
        del blob
        if comp is not None:
            rn = run_cli(CLI_NEW, "dec", "e01", comp, 600)
            ro = run_cli(CLI_OLD, "dec", "e01", comp, 600)
            rec(f"dec-{tag}", rn, ro, f"slen={len(comp)}")
    log.close()
    lines = ["battery=B11f diffs=%d" % len(diffs)]
    for k in sorted(counts):
        lines.append("  %-28s %d" % (k, counts[k]))
    if diffs:
        lines.append("  DIFF mids: %s" % " ".join(diffs))
    txt = "\n".join(lines) + "\n"
    open(os.path.join(LOGDIR, "B11f.summary.txt"), "w").write(txt)
    print(txt)



def battery_b11g():
    log = open(os.path.join(LOGDIR, "B11g.log"), "w")
    counts = {}
    diffs = []

    def rec(key, rn, ro, extra=""):
        for tag, r in (("new", rn), ("old", ro)):
            cls = "CAP-OK" if r["status"] == "OK" and r["exit"] in (0, 10) \
                else "CLI-FAIL"
            counts[f"{key}-{tag}-{cls}"] = \
                counts.get(f"{key}-{tag}-{cls}", 0) + 1
            r["cls"] = cls
        if rn["status"] == "OK" and ro["status"] == "OK":
            eq = (rn["exit"], rn["outlen"], rn["sha"]) == \
                 (ro["exit"], ro["outlen"], ro["sha"])
        else:
            eq = rn["status"] == ro["status"]
        if not eq:
            diffs.append(key)
        log.write("KEY %s %s\n  new=%s\n  old=%s\n  diff=%s\n" % (
            key, extra,
            {k: rn[k] for k in ("status", "exit", "outlen", "sha", "rss",
                                "wall", "cls") if k in rn},
            {k: ro[k] for k in ("status", "exit", "outlen", "sha", "rss",
                                "wall", "cls") if k in ro},
            not eq))
        log.flush()

    for n, tag in ((MAX32 - 768, "MAXm768"), (MAX32 - 512, "MAXm512"),
                   (MAX32 - 511, "MAXm511")):
        blob = bytes(n)
        rn = run_cli(CLI_NEW, "enc", "e01", blob, 600)
        ro = run_cli(CLI_OLD, "enc", "e01", blob, 600)
        rec(f"enc-{tag}", rn, ro, f"slen={n}")
        comp = rn["out"] if rn["status"] == "OK" and rn["exit"] == 0 else None
        del blob
        if comp is not None:
            rn = run_cli(CLI_NEW, "dec", "e01", comp, 600)
            ro = run_cli(CLI_OLD, "dec", "e01", comp, 600)
            rec(f"dec-{tag}", rn, ro, f"slen={len(comp)}")
    log.close()
    lines = ["battery=B11g diffs=%d" % len(diffs)]
    for k in sorted(counts):
        lines.append("  %-28s %d" % (k, counts[k]))
    if diffs:
        lines.append("  DIFF mids: %s" % " ".join(diffs))
    txt = "\n".join(lines) + "\n"
    open(os.path.join(LOGDIR, "B11g.summary.txt"), "w").write(txt)
    print(txt)


def battery_b11f():
    log = open(os.path.join(LOGDIR, "B11f.log"), "w")
    counts = {}
    diffs = []

    def rec(key, rn, ro, extra=""):
        for tag, r in (("new", rn), ("old", ro)):
            cls = "CAP-OK" if r["status"] == "OK" and r["exit"] in (0, 10) \
                else "CLI-FAIL"
            counts[f"{key}-{tag}-{cls}"] = \
                counts.get(f"{key}-{tag}-{cls}", 0) + 1
            r["cls"] = cls
        if rn["status"] == "OK" and ro["status"] == "OK":
            eq = (rn["exit"], rn["outlen"], rn["sha"]) == \
                 (ro["exit"], ro["outlen"], ro["sha"])
        else:
            eq = rn["status"] == ro["status"]
        if not eq:
            diffs.append(key)
        log.write("KEY %s %s\n  new=%s\n  old=%s\n  diff=%s\n" % (
            key, extra,
            {k: rn[k] for k in ("status", "exit", "outlen", "sha", "rss",
                                "wall", "cls") if k in rn},
            {k: ro[k] for k in ("status", "exit", "outlen", "sha", "rss",
                                "wall", "cls") if k in ro},
            not eq))
        log.flush()

    for n, tag in ((MAX32 - (1 << 19), "MAXm512K"),
                   (MAX32 - (1 << 17), "MAXm128K"),
                   (MAX32 - (1 << 15), "MAXm32K"),
                   (MAX32 - (1 << 13), "MAXm8K"),
                   (MAX32 - (1 << 10), "MAXm1K"),
                   (MAX32 - 256, "MAXm256")):
        blob = bytes(n)
        rn = run_cli(CLI_NEW, "enc", "e01", blob, 600)
        ro = run_cli(CLI_OLD, "enc", "e01", blob, 600)
        rec(f"enc-{tag}", rn, ro, f"slen={n}")
        comp = rn["out"] if rn["status"] == "OK" and rn["exit"] == 0 else None
        del blob
        if comp is not None:
            rn = run_cli(CLI_NEW, "dec", "e01", comp, 600)
            ro = run_cli(CLI_OLD, "dec", "e01", comp, 600)
            rec(f"dec-{tag}", rn, ro, f"slen={len(comp)}")
    log.close()
    lines = ["battery=B11f diffs=%d" % len(diffs)]
    for k in sorted(counts):
        lines.append("  %-28s %d" % (k, counts[k]))
    if diffs:
        lines.append("  DIFF mids: %s" % " ".join(diffs))
    txt = "\n".join(lines) + "\n"
    open(os.path.join(LOGDIR, "B11f.summary.txt"), "w").write(txt)
    print(txt)




def battery_b11e():
    log = open(os.path.join(LOGDIR, "B11e.log"), "w")
    counts = {}
    diffs = []

    def rec(key, rn, ro, extra=""):
        for tag, r in (("new", rn), ("old", ro)):
            cls = "CAP-OK" if r["status"] == "OK" and r["exit"] in (0, 10) \
                else "CLI-FAIL"
            counts[f"{key}-{tag}-{cls}"] = \
                counts.get(f"{key}-{tag}-{cls}", 0) + 1
            r["cls"] = cls
        if rn["status"] == "OK" and ro["status"] == "OK":
            eq = (rn["exit"], rn["outlen"], rn["sha"]) == \
                 (ro["exit"], ro["outlen"], ro["sha"])
        else:
            eq = rn["status"] == ro["status"]
        if not eq:
            diffs.append(key)
        log.write("KEY %s %s\n  new=%s\n  old=%s\n  diff=%s\n" % (
            key, extra,
            {k: rn[k] for k in ("status", "exit", "outlen", "sha", "rss",
                                "wall", "cls") if k in rn},
            {k: ro[k] for k in ("status", "exit", "outlen", "sha", "rss",
                                "wall", "cls") if k in ro},
            not eq))
        log.flush()

    for n, tag in ((MAX32 - (1 << 20) - 1, "MAXm1Mm1"),
                   (MAX32 - (1 << 20) + 1, "MAXm1Mp1")):
        blob = bytes(n)
        rn = run_cli(CLI_NEW, "enc", "e01", blob, 600)
        ro = run_cli(CLI_OLD, "enc", "e01", blob, 600)
        rec(f"enc-{tag}", rn, ro, f"slen={n}")
        comp = rn["out"] if rn["status"] == "OK" and rn["exit"] == 0 else None
        del blob
        if comp is not None:
            rn = run_cli(CLI_NEW, "dec", "e01", comp, 600)
            ro = run_cli(CLI_OLD, "dec", "e01", comp, 600)
            rec(f"dec-{tag}", rn, ro, f"slen={len(comp)}")
    log.close()
    lines = ["battery=B11e diffs=%d" % len(diffs)]
    for k in sorted(counts):
        lines.append("  %-28s %d" % (k, counts[k]))
    if diffs:
        lines.append("  DIFF mids: %s" % " ".join(diffs))
    txt = "\n".join(lines) + "\n"
    open(os.path.join(LOGDIR, "B11e.summary.txt"), "w").write(txt)
    print(txt)



def main():
    which = sys.argv[1]
    if which in ("B10", "B11"):
        C, _ = build_corpus()
        print("corpus=%d" % len(C), flush=True)
    if which == "B10":
        battery_b10(C)
    elif which == "B10a":
        battery_b10a()
    elif which == "B11":
        battery_b11(C)
    elif which == "B11b":
        battery_b11b()
    elif which == "B11c":
        battery_b11c()
    elif which == "B11d":
        battery_b11d()
    elif which == "B11e":
        battery_b11e()
    elif which == "B11f":
        battery_b11f()
    elif which == "B11g":
        battery_b11g()


main()
