#!/usr/bin/env python3
"""R16 sched: u20-schedule agreement on oracle-multi cells (ARCH-BLK leg 2).
u20 stops: ds0=16385, ds1=32768, ds2+=62448, TEST2 absorb tail<9.
Out: r16work/sched.log"""
import json
from collections import Counter

WORK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r16work"

def u20_sched(n):
    if n <= 16393:
        return [n]
    out, r = [16385], n - 16385
    caps = [32768]
    while True:
        cap = caps[0] if caps else 62448
        if r <= cap or r - cap < 9:
            out.append(r)
            return out
        out.append(cap)
        r -= cap
        caps = []

def main():
    rows = [json.loads(l) for l in open(WORK + "/struct.jsonl")]
    om = [r for r in rows if len(r["o"]) > 1]
    log = open(WORK + "/sched.log", "w")
    log.write("oracle-multi N=%d\n" % len(om))
    agree = sum(1 for r in om
                if [b["ds"] for b in r["o"]] == u20_sched(r["size"]))
    log.write("u20-exact ds-seq: %d/%d\n" % (agree, len(om)))
    by = Counter()
    for r in om:
        ok = [b["ds"] for b in r["o"]] == u20_sched(r["size"])
        by[(r["selector"], ok)] += 1
    log.write("by sel+agree: %s\n" % dict(sorted(by.items())))
    # e00 split (u16/u20 path live in port) vs L1/5/9
    e00 = [r for r in om if r["selector"] == "0xe00"]
    lax = [r for r in om if r["selector"] != "0xe00"]
    log.write("e00 u20-exact: %d/%d\n" % (
        sum(1 for r in e00
            if [b["ds"] for b in r["o"]] == u20_sched(r["size"])), len(e00)))
    log.write("L1/5/9 u20-exact: %d/%d\n" % (
        sum(1 for r in lax
            if [b["ds"] for b in r["o"]] == u20_sched(r["size"])), len(lax)))
    # first-block ds==16385 rate at L1/5/9
    log.write("L1/5/9 ds0==16385: %d/%d\n" % (
        sum(1 for r in lax if r["o"][0]["ds"] == 16385), len(lax)))
    # TEST2 tail: last-block ds<9 anywhere?
    tiny = [r for r in om if r["o"][-1]["ds"] < 9]
    log.write("oracle last-ds<9: %d\n" % len(tiny))
    # RAW-tail multis (oracle COMP+RAW mix)
    mixed = [r for r in om
             if any(b["tag"] == "RAW" for b in r["o"])]
    log.write("oracle mixed COMP/RAW multi: %d/%d\n" % (len(mixed), len(om)))
    log.write("mixed by sel: %s\n"
              % dict(Counter(r["selector"] for r in mixed)))
    log.close()
    print(open(WORK + "/sched.log").read())

if __name__ == "__main__":
    main()
