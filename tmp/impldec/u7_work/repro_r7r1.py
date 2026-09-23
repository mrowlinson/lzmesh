#!/usr/bin/env python3
"""u7 Task1 REPRO: extract 29 R7R1 oracle blobs (e00.zip, dec_triage.py recipe)
+ redrive oracle/port/lane/m36. CLI-only on oracle+port binaries (no src reads)."""
import os, subprocess, zipfile, sys

CR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/"
R7 = CR + "tmp/fullbattery/round7/"
W = CR + "tmp/impldec/u7_work/"
ORA = CR + "tmp/fullbattery/oracle_probe"
PORT = R7 + "bin-port-r7-1308-109720"

rows = []
for ln in open(R7 + "dec_triage.log"):
    p = ln.split()
    if len(p) >= 7 and p[1] == "0xe00" and p[2].startswith("n="):
        iid = p[0]
        n = int(p[2][2:])
        rows.append((iid, n))
assert len(rows) == 29, len(rows)

os.makedirs(W + "r7r1", exist_ok=True)
z = zipfile.ZipFile(CR + "tmp/oraclecache/e00.zip")
for iid, n in rows:
    blob = z.read(f"{iid}.e00.bin")
    assert len(blob) == 51 and blob[:1] == b"\x01", (iid, len(blob))
    open(W + f"r7r1/{iid}.bin", "wb").write(blob)

# repro bin must match extracted s37 blob
a = open(R7 + "r7r1-e00-n50-olen51.bin", "rb").read()
b = open(W + "r7r1/s37-n000050-runs.bin", "rb").read()
print("repro-vs-extracted:", "MATCH" if a == b else "***DIFF***")

def run_cli(cli, sel, data, dec_size):
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024))
    p = subprocess.run([cli, "dec", sel], input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, timeout=120, env=env)
    return p.returncode, p.stdout

def run_lane(exe, path, cap):
    p = subprocess.run([exe, str(cap), path], stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, timeout=120)
    ret = int(p.stdout.decode().split()[0])
    return ret

lo, lp, ll, lm = 0, 0, 0, 0
for iid, n in rows:
    blob = open(W + f"r7r1/{iid}.bin", "rb").read()
    orc, oo = run_cli(ORA, "e00", blob, n)
    prc, po = run_cli(PORT, "e00", blob, n)
    lr = run_lane(W + "redrive_lane", W + f"r7r1/{iid}.bin", n + 1024)
    mr = run_lane(W + "redrive_m36", W + f"r7r1/{iid}.bin", n + 1024)
    ok_o = (orc == 0 and len(oo) == n)
    ok_p = (prc == 10 and len(po) == 0)
    ok_l = (lr == 0)
    ok_m = (mr == 0)
    lo += ok_o
    lp += ok_p
    ll += ok_l
    lm += ok_m
    flag = "" if (ok_o and ok_p and ok_l and ok_m) else " ***DIFF***"
    print(f"{iid} n={n} oracle=rc{orc}:{len(oo)} port=rc{prc}:{len(po)} "
          f"lane={lr} m36={mr}{flag}")
print(f"SUMMARY oracle-ok-exact {lo}/29 port-refused {lp}/29 "
      f"lane-refused {ll}/29 m36-refused {lm}/29")
