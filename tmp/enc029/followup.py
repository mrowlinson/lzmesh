#!/usr/bin/env python3
# followup.py — F1 failure-prefix, F2 overwrite-beyond-ret, F3 NULL crash boundary.
import os, re, subprocess, json

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.join(HERE, "enc029_probe")
INDIR = os.path.join(HERE, "inputs")
LOG = open(os.path.join(HERE, "logs", "followup_raw.log"), "w")
def log(s): LOG.write(s + "\n"); LOG.flush()

def run(args, timeout=120):
    try:
        p = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
        return p.returncode, (p.stdout or "").strip(), (p.stderr or "").strip()
    except subprocess.TimeoutExpired:
        return -99, "", "TIMEOUT"

def parse(line):
    return dict(re.findall(r"(\w+)=([^\s]+)", line))

res = json.load(open(os.path.join(HERE, "results_all.json")))
INPUTS = {v["iname"]: (v["lname"], v["want"]) for v in res.values()}  # iname -> need per level; rebuild below
# rebuild want map
wantmap = {(v["iname"], v["lname"]): v["want"] for v in res.values()}
inpath = {"empty": "@empty", "1B": f"{INDIR}/in_1B_A.bin", "100B_text": f"{INDIR}/in_100B_text.bin",
          "4KB_rand": f"{INDIR}/in_4KB_rand.bin", "64KB_zeros": f"{INDIR}/in_64KB_zeros.bin",
          "300KB_mixed": f"{INDIR}/in_300KB_mixed.bin"}
algo = {"L1": 0xE01, "L5": 0xE05, "L9": 0xE09}

print("=== F1: failed dst-1 buffer == one-shot prefix? ===")
f1 = {}
for (iname, lname), want in sorted(wantmap.items()):
    if want <= 1:  # dst-1 = 0, vacuous
        f1[f"{iname}/{lname}"] = {"note": "want<=1, dst-1=0 vacuous prefix"}
        print(f"{iname}/{lname}: want={want} dst-1=0 vacuous"); continue
    ip = inpath[iname]; a = algo[lname]
    raw = os.path.join(HERE, f"f1_{iname}_{lname}.raw")
    rc, out, err = run([PROBE, hex(a), ip, str(want - 1), f"--rawdump={raw}"])
    log(f"[F1] {iname}/{lname} dst={want-1} rc={rc} out={out}")
    d = parse(out)
    one = open(os.path.join(HERE, f"oneshot_{iname}_{lname}.bin"), "rb").read()
    got = open(raw, "rb").read() if os.path.exists(raw) else b""
    # count A5-canary survivors in failed buffer (unwritten or coincidental)
    a5 = sum(1 for b in got if b == 0xA5)
    prefix = one[:want - 1]
    # compare allowing canary-coincidence ambiguity: report first diff offset
    firstdiff = None
    for i in range(min(len(got), len(prefix))):
        if got[i] != prefix[i]:
            firstdiff = i; break
    if len(got) != len(prefix) and firstdiff is None:
        firstdiff = min(len(got), len(prefix))
    eq = (got == prefix)
    f1[f"{iname}/{lname}"] = {"ret": d.get("ret"), "touched": d.get("touched"), "a5count": a5,
                              "len_got": len(got), "prefix_equal": eq, "firstdiff": firstdiff,
                              "got_head": got[:32].hex(), "want_head": prefix[:32].hex()}
    print(f"{iname}/{lname}: ret={d.get('ret')} touched={d.get('touched')} a5={a5} prefix_equal={eq} firstdiff={firstdiff}")

print("=== F2: bytes beyond ret (overwrite) ===")
f2 = {}
for iname in ["1B", "100B_text", "64KB_zeros", "4KB_rand", "300KB_mixed"]:
    for lname in ["L5"]:
        want = wantmap[(iname, lname)]; ip = inpath[iname]; a = algo[lname]
        for tname, dsize in [("dst+1", want + 1), ("dst+8", want + 8), ("dst+64", want + 64)]:
            raw = os.path.join(HERE, f"f2_{iname}_{tname}.raw")
            rc, out, err = run([PROBE, hex(a), ip, str(dsize), f"--rawdump={raw}"])
            log(f"[F2] {iname}/{lname} {tname}={dsize} rc={rc} out={out}")
            d = parse(out)
            got = open(raw, "rb").read() if os.path.exists(raw) else b""
            ret = int(d.get("ret", "-1"))
            beyond = got[ret:ret + 16].hex() if ret >= 0 else "?"
            # how many non-A5 beyond ret within dst?
            n_beyond = sum(1 for b in got[ret:] if b != 0xA5) if ret >= 0 else -1
            one = open(os.path.join(HERE, f"oneshot_{iname}_{lname}.bin"), "rb").read()
            in_bounds_eq = (got[:ret] == one[:ret]) if ret >= 0 else None
            f2[f"{iname}/{tname}"] = {"ret": ret, "touched": d.get("touched"), "beyond16": beyond,
                                      "n_beyond": n_beyond, "in_bounds_equal_oneshot": in_bounds_eq}
            print(f"{iname} {tname}: ret={ret} touched={d.get('touched')} n_beyond={n_beyond} beyond16={beyond} in_eq={in_bounds_eq}")
# also 1B at L1/L9 dst+8 to confirm level-independence
for lname in ["L1", "L9"]:
    want = wantmap[("1B", lname)]; a = algo[lname]
    raw = os.path.join(HERE, f"f2_1B_{lname}_dst8.raw")
    rc, out, err = run([PROBE, hex(a), inpath["1B"], str(want + 8), f"--rawdump={raw}"])
    d = parse(out); got = open(raw, "rb").read()
    ret = int(d.get("ret", "-1"))
    print(f"1B/{lname} dst+8: ret={ret} beyond16={got[ret:ret+16].hex()} n_beyond={sum(1 for b in got[ret:] if b != 0xA5)}")
    log(f"[F2] 1B/{lname} dst+8 rc={rc} out={out}")

print("=== F3: NULL crash boundary ===")
f3 = {}
for iname in ["empty", "1B", "100B_text", "4KB_rand", "64KB_zeros", "300KB_mixed"]:
    for lname in ["L5"]:
        want = wantmap[(iname, lname)]; ip = inpath[iname]; a = algo[lname]
        sizes = sorted(set([s for s in [0, 1, 2, 7, 8, 16, 26, 27, 28, want - 1, want, want + 1, want + 8, 2 * want if want < 10**6 else want + 1000, 1 << 20] if s >= 0]))
        row = {}
        for s in sizes:
            rc, out, err = run([PROBE, hex(a), ip, str(s), "--null-dst"])
            d = parse(out) if rc == 0 else {}
            row[s] = {"rc": rc, "ret": d.get("ret")}
            log(f"[F3] {iname}/{lname} null,{s} rc={rc} out={out} err={err[:100]}")
        f3[f"{iname}/{lname}"] = {"want": want, "row": {str(k): v for k, v in row.items()}}
        desc = " ".join(f"{s}:{'CRASH' if v['rc'] != 0 else 'ret'+str(v['ret'])}" for s, v in row.items())
        print(f"{iname}/L5 want={want}: {desc}")
# spot L1/L9 for two inputs
for iname, lname in [("100B_text", "L1"), ("100B_text", "L9"), ("4KB_rand", "L1"), ("empty", "L9")]:
    want = wantmap[(iname, lname)]; ip = inpath[iname]; a = algo[lname]
    sizes = sorted(set([s for s in [0, 1, want, want + 1, 1 << 20] if s >= 0]))
    row = {}
    for s in sizes:
        rc, out, err = run([PROBE, hex(a), ip, str(s), "--null-dst"])
        d = parse(out) if rc == 0 else {}
        row[s] = {"rc": rc, "ret": d.get("ret")}
        log(f"[F3spot] {iname}/{lname} null,{s} rc={rc} out={out}")
    print(f"{iname}/{lname} want={want}: " + " ".join(f"{s}:{'CRASH' if v['rc'] != 0 else 'ret'+str(v['ret'])}" for s, v in row.items()))

json.dump({"F1": f1, "F2": f2, "F3": f3}, open(os.path.join(HERE, "followup.json"), "w"), indent=1)
LOG.close()
print("FOLLOWUP DONE")
