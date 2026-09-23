#!/usr/bin/env python3
"""compraw8 driver: gen 63 cells, encode e05+e01, compare vs PREDICTED.csv. Terse logs."""
import csv, hashlib, os, random, subprocess, sys

BASE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw8"
ENC = os.path.join(BASE, "compraw8_enc")
WORK = os.path.join(BASE, "work")
PRED = os.path.join(BASE, "PREDICTED.csv")
TOTAL, P = 8192, 2000

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        h.update(f.read())
    return h.hexdigest()[:8]

def gen(seed, S):
    rng = random.Random(seed)
    d = bytearray(rng.getrandbits(8) for _ in range(TOTAL))
    d[P:P+S] = b"A" * S
    return bytes(d)

def run_enc(algo, inp, outp):
    r = subprocess.run([ENC, algo, inp, outp], capture_output=True, text=True)
    return r.returncode, (r.stdout or "").strip(), (r.stderr or "").strip()

def parse(out):
    # line1: enc=.. tag=.. ... ; line2 opt: foot ...
    d = {}
    for line in out.splitlines():
        for tok in line.split():
            if "=" in tok:
                k, v = tok.split("=", 1)
                d[k] = v
    return d

def verdict(tag, enc):
    if tag == "01": return "COMP"
    if tag == "00": return "RAW"
    return "OTHER"

def main():
    rows = list(csv.DictReader(open(PRED)))
    assert len(rows) == 63, len(rows)
    meas_path = os.path.join(BASE, "MEASURED.csv")
    log_path = os.path.join(BASE, "RUN8.log")
    log = open(log_path, "w")
    mout = open(meas_path, "w", newline="")
    mw = csv.writer(mout)
    mw.writerow(["seed","S","pred_verdict","pred_size","pred_T2",
                 "e05_enc","e05_tag","e05_verdict","e05_sha","e05_foot",
                 "e01_enc","e01_tag","e01_verdict","e01_sha","e01_foot",
                 "flip","v05_hit","v01_hit","s01_hit","s05_hit"])
    v05h=v01h=s01h=s01n=s05h=s05n=flips=0
    for r in rows:
        seed, S = int(r["seed"]), int(r["S"])
        pv, ps, pt = r["pred_verdict"], int(r["pred_size"]), int(r["pred_T2"])
        ib = os.path.join(WORK, f"s{seed}_S{S}.bin")
        if not os.path.exists(ib):
            open(ib, "wb").write(gen(seed, S))
        o5 = os.path.join(WORK, f"s{seed}_S{S}.e05.lz")
        o1 = os.path.join(WORK, f"s{seed}_S{S}.e01.lz")
        rc5, out5, err5 = run_enc("e05", ib, o5)
        rc1, out1, err1 = run_enc("e01", ib, o1)
        d5, d1 = parse(out5), parse(out1)
        try: e5 = int(d5.get("enc", "0"))
        except: e5 = 0
        try: e1 = int(d1.get("enc", "0"))
        except: e1 = 0
        t5, t1 = d5.get("tag", "--"), d1.get("tag", "--")
        v5, v1 = verdict(t5, e5), verdict(t1, e1)
        s5 = sha(o5) if os.path.exists(o5) and e5>0 else "--------"
        s1 = sha(o1) if os.path.exists(o1) and e1>0 else "--------"
        f5 = d5.get("fl", "")+":"+d5.get("tok","")+"/"+d5.get("lit","") if "fl" in d5 else ""
        f1 = d1.get("fl", "")+":"+d1.get("tok","")+"/"+d1.get("lit","") if "fl" in d1 else ""
        flip = 1 if (e5!=e1 or s5!=s1) else 0
        flips += flip
        h5 = 1 if (v5==pv and e5==ps) else 0
        h1 = 1 if (v1==pv and e1==ps) else 0
        # verdict-only hits (for x/63): verdict match regardless size? spec: PREDICTED vs MEASURED per cell.
        # Use strict (verdict+size) as primary, also track verdict-only below.
        v05h += 1 if v5==pv else 0
        v01h += 1 if v1==pv else 0
        # T2-size exactness on COMP preds: e01 size==pred?
        if pv=="COMP":
            s01n += 1
            if e1==ps: s01h += 1
            if flip==0:
                s05n += 1
                if e5==ps: s05h += 1
        mw.writerow([seed,S,pv,ps,pt,e5,t5,v5,s5,f5,e1,t1,v1,s1,f1,flip,
                     1 if v5==pv else 0, 1 if v1==pv else 0,
                     1 if e1==ps else 0, 1 if e5==ps else 0])
        log.write(f"s{seed}/S{S:02d} pred {pv}{ps} T2_{pt} | e05 {v5}{e5} {t5} {s5} {f5} | e01 {v1}{e1} {t1} {s1} {f1} | flip{flip} v5_{v5==pv} v1_{v1==pv}\n")
        if rc5!=0 or rc1!=0:
            log.write(f"  RC rc5={rc5} rc1={rc1} out5={out5!r} err5={err5!r} out1={out1!r} err1={err1!r}\n")
    mout.close()
    log.write(f"SUMMARY e05_verdict {v05h}/63 e01_verdict {v01h}/63 flips {flips}/63 e01_size {s01h}/{s01n} e05_noflip_size {s05h}/{s05n}\n")
    log.close()
    print(f"e05_verdict {v05h}/63 e01_verdict {v01h}/63 flips {flips}/63 e01_size {s01h}/{s01n} e05_noflip_size {s05h}/{s05n}")

if __name__ == "__main__":
    main()
