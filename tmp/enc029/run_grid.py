#!/usr/bin/env python3
# run_grid.py — enc029 dst-fit cliff grid. Black-box Apple encoder only.
# Runs: huge->want, exact, dst-1/+1/+8, dst=0, dst-huge, NULL-dst, binary-search cliff, twocall.
import os, re, subprocess, sys, json, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.join(HERE, "enc029_probe")
TWOCALL = os.path.join(HERE, "enc029_twocall")
INDIR = os.path.join(HERE, "inputs")
LOGDIR = os.path.join(HERE, "logs")
os.makedirs(LOGDIR, exist_ok=True)

LEVELS = [("L1", 0xE01), ("L5", 0xE05), ("L9", 0xE09)]
INPUTS = [
    ("empty", "@empty", 0),
    ("1B", os.path.join(INDIR, "in_1B_A.bin"), 1),
    ("100B_text", os.path.join(INDIR, "in_100B_text.bin"), 100),
    ("4KB_rand", os.path.join(INDIR, "in_4KB_rand.bin"), 4096),
    ("64KB_zeros", os.path.join(INDIR, "in_64KB_zeros.bin"), 65536),
    ("300KB_mixed", os.path.join(INDIR, "in_300KB_mixed.bin"), 300000),
]
HUGE_FOR_WANT = lambda slen: max(slen + 65536 + 1024, 1 << 20)
DST_HUGE = 16 << 20  # 16MB

def run_probe(algo, inpath, dst_size, extra=None, timeout=120):
    cmd = [PROBE, hex(algo), inpath, str(dst_size)] + (extra or [])
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return p.returncode, (p.stdout or "").strip(), (p.stderr or "").strip()
    except subprocess.TimeoutExpired:
        return -99, "", "TIMEOUT"

def parse(line):
    # ret=.. dst_size=.. src_len=.. algo=.. dylib=.. hash=.. first16=.. touched=.. guard=.. decode=.. enc_scratch=.. dec_scratch=..
    d = {}
    for m in re.finditer(r"(\w+)=([^\s]+)", line):
        d[m.group(1)] = m.group(2)
    return d

results = {}
rawlog = open(os.path.join(LOGDIR, "grid_raw.log"), "w")

def log(s):
    rawlog.write(s + "\n"); rawlog.flush()

# Phase 0: want via huge dst
for lname, algo in LEVELS:
    for iname, ipath, slen in INPUTS:
        key = f"{iname}/{lname}"
        huge = HUGE_FOR_WANT(slen)
        rc, out, err = run_probe(algo, ipath, huge, ["--decode-check", f"--dump={HERE}/oneshot_{iname}_{lname}.bin"])
        log(f"[want] {key} huge={huge} rc={rc} out={out} err={err}")
        d = parse(out) if rc == 0 else {}
        want = int(d.get("ret", "-1")) if d else -1
        results[key] = {"algo": algo, "lname": lname, "iname": iname, "slen": slen,
                        "want": want, "want_hash": d.get("hash"), "want_first16": d.get("first16"),
                        "want_touched": d.get("touched"), "want_decode": d.get("decode"),
                        "huge": huge}
        # verify dump file size
        dp = os.path.join(HERE, f"oneshot_{iname}_{lname}.bin")
        if os.path.exists(dp):
            results[key]["dump_size"] = os.path.getsize(dp)
            results[key]["dump_sha"] = hashlib.sha256(open(dp, "rb").read()).hexdigest()[:16]
        else:
            results[key]["dump_size"] = None

json.dump(results, open(os.path.join(HERE, "phase0_want.json"), "w"), indent=1)
print("=== PHASE0 want ===")
for k, v in results.items():
    print(f"{k}: want={v['want']} hash={v['want_hash']} touched={v['want_touched']} decode={v['want_decode']} dump={v['dump_size']} sha={v.get('dump_sha')}")

# Phase 1: exact / dst-1 / dst+1 / dst+8 / dst=0 / dst-huge
for lname, algo in LEVELS:
    for iname, ipath, slen in INPUTS:
        key = f"{iname}/{lname}"
        want = results[key]["want"]
        if want is None or want < 0:
            print(f"SKIP {key}: no want"); continue
        cells = {}
        tests = {"exact": want, "dst-1": want - 1, "dst+1": want + 1, "dst+8": want + 8,
                 "dst=0": 0, "dst-huge": DST_HUGE}
        for tname, dsize in tests.items():
            if dsize < 0:
                cells[tname] = {"skip": "neg"}
                continue
            rc, out, err = run_probe(algo, ipath, dsize, ["--decode-check"])
            log(f"[cell] {key} {tname}={dsize} rc={rc} out={out} err={err}")
            d = parse(out) if rc == 0 else {}
            cells[tname] = {"dst": dsize, "rc": rc, "ret": d.get("ret"), "touched": d.get("touched"),
                            "hash": d.get("hash"), "first16": d.get("first16"), "guard": d.get("guard"),
                            "decode": d.get("decode"), "err": err[:120] if err else ""}
        results[key]["cells"] = cells

json.dump(results, open(os.path.join(HERE, "phase1_cells.json"), "w"), indent=1)
print("=== PHASE1 cells done ===")

# Phase 2: NULL-dst size-query probes (NULL,0) and (NULL,huge) and (NULL,want)
for lname, algo in LEVELS:
    for iname, ipath, slen in INPUTS:
        key = f"{iname}/{lname}"
        want = results[key]["want"]
        nres = {}
        for tname, dsize in [("null0", 0), ("null-want", want), ("null-huge", DST_HUGE)]:
            if dsize is None or dsize < 0:
                nres[tname] = {"skip": "neg"}; continue
            rc, out, err = run_probe(algo, ipath, dsize, ["--null-dst"])
            # detect crash: rc negative (signal) e.g. -11
            log(f"[null] {key} {tname}={dsize} rc={rc} out={out} err={err}")
            d = parse(out) if rc == 0 and out else {}
            nres[tname] = {"dst": dsize, "rc": rc, "ret": d.get("ret"), "err": (err[:200] if err else "")}
        results[key]["null"] = nres

json.dump(results, open(os.path.join(HERE, "phase2_null.json"), "w"), indent=1)
print("=== PHASE2 null done ===")

# Phase 3: cliff edge binary search: first-passing dst (ret==want, ret>0) in [0, want]
for lname, algo in LEVELS:
    for iname, ipath, slen in INPUTS:
        key = f"{iname}/{lname}"
        want = results[key]["want"]
        if want is None or want <= 0:
            results[key]["cliff"] = {"note": "want<=0, no search"}; continue
        # check dst=0 already: pass iff ret==want
        def probe_ret(dsize):
            rc, out, err = run_probe(algo, ipath, dsize)
            log(f"[cliff] {key} dst={dsize} rc={rc} out={out}")
            if rc != 0: return None
            d = parse(out)
            try: return int(d.get("ret", "-999"))
            except: return None
        # linear for small want (<=64), binary otherwise
        first_pass = None; nprobes = 0
        if want <= 64:
            for dsize in range(0, want + 1):
                r = probe_ret(dsize); nprobes += 1
                if r == want:
                    first_pass = dsize; break
        else:
            lo, hi = 0, want  # hi passes (exact passed? verify)
            rhi = probe_ret(hi); nprobes += 1
            if rhi != want:
                results[key]["cliff"] = {"note": f"exact dst={want} ret={rhi} != want; no clean edge", "nprobes": nprobes}
                continue
            rlo = probe_ret(lo); nprobes += 1
            if rlo == want:
                first_pass = 0
            else:
                while lo + 1 < hi:
                    mid = (lo + hi) // 2
                    r = probe_ret(mid); nprobes += 1
                    if r == want: hi = mid
                    else: lo = mid
                first_pass = hi
        # last-failing = first_pass-1 (if first_pass>0); verify neighbor rets
        last_fail = first_pass - 1 if first_pass is not None and first_pass > 0 else None
        verify = {}
        if first_pass is not None:
            verify["first_pass_ret"] = probe_ret(first_pass); nprobes += 1
        if last_fail is not None and last_fail >= 0:
            verify["last_fail_ret"] = probe_ret(last_fail); nprobes += 1
        results[key]["cliff"] = {"first_pass": first_pass, "last_fail": last_fail, "want": want,
                                 "nprobes": nprobes, "verify": verify}

json.dump(results, open(os.path.join(HERE, "phase3_cliff.json"), "w"), indent=1)
print("=== PHASE3 cliff done ===")
for k, v in results.items():
    print(f"{k}: cliff={v.get('cliff')}")

# Phase 4: twocall (small=want-1 or want//2, adequate=want and adequate=huge)
print("=== PHASE4 twocall ===")
for lname, algo in LEVELS:
    for iname, ipath, slen in INPUTS:
        key = f"{iname}/{lname}"
        want = results[key]["want"]
        if want is None or want <= 1:
            small = 0
        else:
            small = want - 1
        for aname, adeq in [("adeq=want", want), ("adeq=huge", HUGE_FOR_WANT(slen))]:
            if adeq is None or adeq < 0: continue
            cmd = [TWOCALL, hex(algo), ipath, str(small), str(adeq)]
            try:
                p = subprocess.run(cmd, capture_output=True, text=True, timeout=120, cwd=HERE)
                out = (p.stdout or "").strip(); err = (p.stderr or "").strip()
            except subprocess.TimeoutExpired:
                out, err, p = "", "TIMEOUT", None
            rc = p.returncode if p else -99
            log(f"[twocall] {key} small={small} {aname}={adeq} rc={rc} out={out} err={err}")
            # compare dump hash to oneshot
            dump = os.path.join(HERE, f"twocall_0x{algo:x}_{slen}.dump")
            one = os.path.join(HERE, f"oneshot_{iname}_{lname}.bin")
            eq = None
            if os.path.exists(dump) and os.path.exists(one):
                a = open(dump, "rb").read(); b = open(one, "rb").read()
                eq = (a == b)
                # rename to keyed name to avoid collisions across same slen? slen unique per iname so ok
                os.rename(dump, os.path.join(HERE, f"twocall_{iname}_{lname}_{aname}.bin"))
            results[key].setdefault("twocall", {})[aname] = {"small": small, "adeq": adeq, "rc": rc, "out": out, "byte_equal_one_shot": eq}
            print(f"{key} {aname}: {out} equal={eq}")

json.dump(results, open(os.path.join(HERE, "results_all.json"), "w"), indent=1)
rawlog.close()
print("ALL DONE. results_all.json written.")
