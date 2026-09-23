#!/usr/bin/env python3
"""R23 period-exclusion census: over R21 failset vectors, count DIFF cells
where port RAW + oracle COMP + u35 excluded by p12/p18 while that rung's
own want=0 (spurious exclusion class). Uses r23scent-cli trace.
Out: r23work/census.log."""
import subprocess, os, glob, re
from collections import Counter

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = ROOT + "/tmp/portrepo"
WORK = ROOT + "/tmp/encbatt/r23work"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"
DBG = WORK + "/r23scent-cli"

def enc(probe, sel, data):
    p = subprocess.run([probe, "enc", sel], input=data,
                       capture_output=True, timeout=60)
    return p.stdout if p.returncode == 0 else None

def trace(data, sel):
    p = subprocess.run([DBG, "enc", sel], input=data,
                       capture_output=True, timeout=60)
    return p.stdout, p.stderr.decode(errors="replace")

def first_tag(buf):
    return "RAW" if buf[0] == 0x00 else ("COMP" if buf[0] == 0x01 else "?")

vecs = sorted(glob.glob(PORT + "/results/encbatt-r21/shard*/vectors/*.bin"))
print(f"vectors: {len(vecs)}", flush=True)
log = open(WORK + "/census.log", "w")
cls = Counter()
members = []
for i, vf in enumerate(vecs):
    base = vf.split("/")[-1]
    sel = base.rsplit("-", 1)[1].split(".")[0]
    d = open(vf, "rb").read()
    o = enc(ORACLE, sel, d); p = enc(PCLI, sel, d)
    if o is None or p is None:
        cls["enc-fail"] += 1; continue
    if o == p:
        cls["agree"] += 1; continue
    ot, pt = first_tag(o), first_tag(p)
    if not (ot == "COMP" and pt == "RAW"):
        cls[f"diff-other-{ot}-{pt}"] += 1; continue
    # DIFF COMP/RAW: trace port path
    _, err = trace(d, sel)
    m = re.search(r"U35 entry run=(\d+) p12=(\d+) p18=(\d+) n=(\d+)", err)
    w = re.findall(r"WANT (\S+)", err)
    claimed = [x for x in w if "=" not in x]
    if m and sel == "0xe01":
        run, p12, p18 = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if p18 and not claimed:
            ml = len(d) - p18
            cls[f"P18EXCL-ml{ml}"] += 1
            members.append((base, len(d), p18, ml, len(o), len(p)))
            log.write(f"P18EXCL {base} n={len(d)} p={p18} ml={ml} o={len(o)} p={len(p)}\n")
        elif p12 and not claimed:
            cls["P12EXCL"] += 1
            members.append((base, len(d), -p12, len(d)-p12, len(o), len(p)))
            log.write(f"P12EXCL {base} n={len(d)} p={p12} o={len(o)} p={len(p)}\n")
        else:
            cls[f"litonly-other-run{run}-p12{p12}-p18{p18}-cl{claimed}"] += 1
    else:
        cls[f"diff-{sel}-trace{bool(m)}-cl{claimed}"] += 1
    if (i + 1) % 1000 == 0:
        print(f"  ...{i+1}/{len(vecs)} {dict(cls)}", flush=True)
log.write(f"CENSUS: {dict(cls)}\n")
print("CENSUS:", dict(cls), flush=True)
for mb in members[:40]:
    print("  MEMBER", mb, flush=True)
log.close()
print("wrote", WORK + "/census.log", flush=True)
