#!/usr/bin/env python3
"""run_anchor.py — encode input list at E05+E09, emit matrix CSV + log.
Usage: run_anchor.py <inputs_dir> <out_prefix> <trials> <name1> [name2 ...]
Runs ep2 for both sels, walk2 brief, compares sha.
Appends rows to matrices/<out_prefix>.csv, raw lines to logs/<out_prefix>.log
Row: name,inb,e05_out,e05_sha,e05_min,e05_med,e09_out,e09_sha,e09_min,e09_med,verdict,delta,trat,e05_walk,e09_walk
"""
import subprocess, sys, os, csv

HERE = os.path.dirname(os.path.abspath(__file__))

def run_ep(sel, inp, outp, trials):
    p = subprocess.run([f"{HERE}/ep2", sel, inp, outp, str(trials)],
                       capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"ep2 {sel} {inp}: {p.stderr.strip()}")
    f = p.stdout.strip().split()
    # sel inb outb sha min med mean max rt decb ds es
    return {"sel": f[0], "inb": int(f[1]), "outb": int(f[2]), "sha": f[3],
            "min": int(f[4]), "med": int(f[5]), "mean": int(f[6]), "max": int(f[7]),
            "rt": int(f[8]), "raw": p.stdout.strip()}

def walk_brief(path):
    p = subprocess.run(["python3", f"{HERE}/walk2.py", path, "--brief"],
                       capture_output=True, text=True)
    if p.returncode != 0:
        return f"WALKFAIL:{p.stdout.strip()} {p.stderr.strip()}"
    return p.stdout.strip()

def main():
    inpdir, prefix, trials = sys.argv[1], sys.argv[2], sys.argv[3]
    names = sys.argv[4:]
    os.makedirs(f"{HERE}/matrices", exist_ok=True)
    csvp = f"{HERE}/matrices/{prefix}.csv"
    logp = f"{HERE}/logs/{prefix}.log"
    new = not os.path.exists(csvp)
    cf = open(csvp, "a", newline="")
    lf = open(logp, "a")
    w = csv.writer(cf)
    if new:
        w.writerow(["name", "inb", "e05_out", "e05_sha", "e05_min", "e05_med",
                    "e09_out", "e09_sha", "e09_min", "e09_med", "verdict",
                    "delta", "trat", "e05_walk", "e09_walk"])
    for nm in names:
        inp = f"{inpdir}/{nm}.bin"
        o5 = f"{HERE}/out/{prefix}_e05_{nm}.bin"
        o9 = f"{HERE}/out/{prefix}_e09_{nm}.bin"
        a = run_ep("e05", inp, o5, trials)
        b = run_ep("e09", inp, o9, trials)
        w5, w9 = walk_brief(o5), walk_brief(o9)
        ident = (a["sha"] == b["sha"] and a["outb"] == b["outb"])
        verdict = "IDENT" if ident else "DIFFER"
        delta = b["outb"] - a["outb"]
        trat = round(b["min"] / a["min"], 3) if a["min"] else 0
        w.writerow([nm, a["inb"], a["outb"], a["sha"], a["min"], a["med"],
                    b["outb"], b["sha"], b["min"], b["med"], verdict, delta, trat, w5, w9])
        cf.flush()
        lf.write(f"== {nm} {verdict} d={delta} trat={trat}\n  E05: {a['raw']}\n  {w5}\n  E09: {b['raw']}\n  {w9}\n")
        lf.flush()
        print(f"{nm}: {verdict} d={delta:+d} trat={trat} E05={a['outb']}B/{a['min']}ns E09={b['outb']}B/{b['min']}ns", flush=True)
        if not (a["rt"] and b["rt"]):
            print(f"  WARN roundtrip fail E05={a['rt']} E09={b['rt']}", flush=True)
    cf.close(); lf.close()

if __name__ == "__main__":
    main()
