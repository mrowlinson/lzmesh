#!/usr/bin/env python3
"""R9 closed-cell hunt: scan seeds 35/41/55/75 (the narrowed seeds) for
passing-COMP cells, tabulate by (family,size) to isolate the 12 E1 closures.
Own-wall inputs only: batterycorpus manifest (read-only) + oraclecache + R9 DUT."""
import collections
import subprocess
import sys
import zipfile

CR = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
R9 = CR + "/tmp/fullbattery/round9"
PORT = R9 + "/bin-port-r9-1709-128248"
CACHE = CR + "/tmp/oraclecache/"

sys.path.insert(0, CR + "/tmp/batterycorpus")
import corpus_adapter as ca

man = ca.load_manifest(CR + "/tmp/batterycorpus/manifest.json")
zips = {lv: zipfile.ZipFile(CACHE + lv + ".zip") for lv in ("e01", "e05", "e09")}


def port_enc(sel, data):
    p = subprocess.run([PORT, "enc", sel], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.stdout if p.returncode == 0 else None


tab = collections.Counter()
hits = []
for rec in man["inputs"]:
    if rec["seed"] not in (35, 41, 55, 75):
        continue
    data = ca.regen(rec)
    for lv in ("e01", "e05", "e09"):
        pb = port_enc(lv, data)
        cb = zips[lv].read("%s.%s.bin" % (rec["id"], lv))
        if pb is not None and pb == cb and cb[:1] == b"\x01":
            tab[(rec["family"], rec["size"])] += 1
            hits.append((rec["id"], lv, rec["family"], rec["size"], len(cb)))
print("passing-COMP cells in 4 seeds x3 sels:", len(hits))
for k in sorted(tab):
    print("  family=%s size=%d count=%d" % (k[0], k[1], tab[k]))
print("--- cells with count==12 (candidate closed set) ---")
cands = [k for k, v in tab.items() if v == 12]
for k in sorted(cands):
    for h in sorted(h for h in hits if (h[2], h[3]) == k):
        print("  ", h)
