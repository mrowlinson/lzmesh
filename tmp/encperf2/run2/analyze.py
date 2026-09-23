#!/usr/bin/env python3
"""encperf2 run2 analysis — fits + derived deltas. Reads own CSVs only."""
import csv, math

rows = list(csv.DictReader(open('encperf2_raw.csv')))
def f(r, k):
    try: return float(r[k])
    except: return 0.0

print("=== linear fit time(n)=C0+n/Rinf per level/alpha, n>=16K (main-run medians) ===")
for alpha in ('Z', 'T', 'R'):
    for lv in ('E00', 'E01', 'E05', 'E09'):
        pts = [(int(r['size']), f(r, 'enc_ns_med')) for r in rows
               if r['level'] == lv and r['alpha'] == alpha and int(r['size']) >= 16384]
        n = len(pts)
        sx = sum(p[0] for p in pts); sy = sum(p[1] for p in pts)
        sxx = sum(p[0]*p[0] for p in pts); sxy = sum(p[0]*p[1] for p in pts)
        slope = (n*sxy - sx*sy) / (n*sxx - sx*sx)
        c0 = (sy - slope*sx) / n
        mean = sy / n
        ss = sum((p[1]-mean)**2 for p in pts)
        res = sum((p[1]-(c0+slope*p[0]))**2 for p in pts)
        r2 = 1 - res/ss if ss else 0
        rinf_MBps = (1e9 / slope) / 1048576.0  # slope ns/byte -> MiB/s
        print(f"{lv}/{alpha}: C0={c0/1000:.1f}us Rinf={rinf_MBps:.1f}MB/s R2={r2:.4f}")

print("\n=== 1M cells: per-MB time + level deltas (us/MB) ===")
for alpha in ('Z', 'T', 'R', 'H-note'):
    pass
for alpha in ('Z', 'T', 'R'):
    cells = {r['level']: f(r, 'enc_ns_med') for r in rows if r['alpha'] == alpha and r['size'] == '1048576'}
    us = {k: v/1000.0 for k, v in cells.items()}
    print(f"{alpha} 1M us/MB: " + " ".join(f"{k}={us[k]:.0f}" for k in ('E00','E01','E05','E09')))
    print(f"  F(E01-E00)={us['E01']-us['E00']:.0f} L(E05-E01)={us['E05']-us['E01']:.0f} P1(E09-E05)={us['E09']-us['E05']:.0f}")

print("\n=== 16M cells ===")
for alpha in ('Z', 'T', 'R'):
    cells = {r['level']: f(r, 'enc_ns_med') for r in rows if r['alpha'] == alpha and r['size'] == '16777216'}
    us = {k: v/1000.0/16.0 for k, v in cells.items()}
    print(f"{alpha} 16M us/MB: " + " ".join(f"{k}={us[k]:.0f}" for k in ('E00','E01','E05','E09')))

print("\n=== T ratios by level/size (enc_bytes/n) ===")
for r in rows:
    if r['alpha'] == 'T':
        print(f"{r['level']} {int(r['size'])//1024}K ratio={f(r,'ratio'):.4f} encB={r['enc_bytes']}")

print("\n=== E09 vs E05 size delta on T (bytes, + means E09 bigger) ===")
for sz in ('1024','4096','16384','65536','262144','1048576','4194304','16777216'):
    e5 = [int(r['enc_bytes']) for r in rows if r['level']=='E05' and r['alpha']=='T' and r['size']==sz][0]
    e9 = [int(r['enc_bytes']) for r in rows if r['level']=='E09' and r['alpha']=='T' and r['size']==sz][0]
    print(f"{sz}: E05={e5} E09={e9} delta={e9-e5} ({100*(e9-e5)/e5:+.2f}%)")

print("\n=== E00 Z enc_bytes growth (multi-block literals-only) ===")
for r in rows:
    if r['level']=='E00' and r['alpha']=='Z':
        print(f"n={r['size']} enc={r['enc_bytes']}")
