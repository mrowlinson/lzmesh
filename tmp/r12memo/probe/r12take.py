#!/usr/bin/env python3
# r12take.py — T4TAKE census (r12-memo probe-diet bed; r4take.py-adapted).
# line: T4TAKE m=.. run=.. len=.. dist=.. isn=.. chw=.. pre=.. chwv=.. cisrep=.. q=..
import statistics, sys


def load(path):
    takes = []
    with open(path) as f:
        for line in f:
            if not line.startswith("T4TAKE "):
                continue
            d = dict(kv.split("=", 1) for kv in line.split()[1:])
            takes.append({k: int(d[k]) for k in
                          ("m", "run", "len", "dist", "isn", "chw", "pre", "chwv", "cisrep", "q")})
    return takes


def pct(v, n):
    return 100.0 * v / n if n else 0.0


def census(takes, outlen, rawlen, tag):
    n = len(takes)
    if not n:
        print(f"[{tag}] takes=0 outlen={outlen} (no-take path)")
        return
    lens = [t["len"] for t in takes]
    runs = [t["run"] for t in takes]
    ds = [t["dist"] for t in takes]
    lq = statistics.quantiles(sorted(lens), n=100)
    rq = statistics.quantiles(sorted(runs), n=100)
    dq = statistics.quantiles(sorted(ds), n=100)
    mbytes = sum(lens)
    litbytes = sum(runs)
    print(f"[{tag}] takes={n} outlen={outlen} rawlen={rawlen} B/take={rawlen/n:.1f}")
    print(f"[{tag}] len mean={statistics.mean(lens):.2f} p50={lq[49]} p90={lq[89]} "
          f"max={max(lens)} le8={sum(1 for v in lens if v <= 8)} "
          f"9-14={sum(1 for v in lens if 9 <= v <= 14)} "
          f"15-22={sum(1 for v in lens if 15 <= v <= 22)} "
          f"gt22={sum(1 for v in lens if v > 22)} mbytes={mbytes}")
    print(f"[{tag}] run(lit) mean={statistics.mean(runs):.2f} p50={rq[49]} p90={rq[89]} "
          f"max={max(runs)} litbytes={litbytes} run0={sum(1 for v in runs if v == 0)} "
          f"({pct(sum(1 for v in runs if v == 0), n):.1f}%)")
    print(f"[{tag}] dist p50={dq[49]} p90={dq[89]} max={max(ds)} "
          f"le19={sum(1 for d in ds if d <= 19)} le256={sum(1 for d in ds if d <= 256)} "
          f"le4K={sum(1 for d in ds if d <= 4096)}")
    print(f"[{tag}] chw={sum(t['chw'] for t in takes)} isn0={sum(1 for t in takes if t['isn'] == 0)} "
          f"cisrep={sum(t['cisrep'] for t in takes)} qnz={sum(1 for t in takes if t['q'] != 0)}")


if __name__ == "__main__":
    # args: tag log outlen rawlen [x N]
    for i in range(1, len(sys.argv), 4):
        tag, log, outlen, rawlen = sys.argv[i:i + 4]
        census(load(log), int(outlen), int(rawlen), tag)
