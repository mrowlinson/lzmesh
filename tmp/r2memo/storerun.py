#!/usr/bin/env python3
# storerun.py -- oracle e00 tag/size/timing sweep for r2store-1/2.
import sys, time
sys.path.insert(0, "tmp/r2memo")
from storebed import split, oenc, ptime, OUT

def tags(fn):
    b = oenc(open(fn, "rb").read())
    sp = split(b)
    kinds = "+".join(t for (t, o, l, ds, bo, fo) in sp)
    ds = [ds for (t, o, l, ds, bo, fo) in sp if t in ("RAW", "COMP")]
    return len(b), kinds, ds

def main():
    files = ["rand-65536", "rand-131072", "rand-262144",
             "ramp-0", "ramp-25", "ramp-50", "ramp-75", "ramp-100",
             "splice",
             "lad-text-65536", "lad-text-131072", "lad-text-262144",
             "lad-mixed-65536", "lad-mixed-131072",
             "lad-per64-65536", "lad-per64-131072", "lad-per64-262144",
             "lad-soup-65536", "lad-soup-131072", "lad-soup-262144"]
    with open("tmp/r2memo/store-tags.tsv", "w") as f:
        for name in files:
            fn = "%s/%s.bin" % (OUT, name)
            n = len(open(fn, "rb").read())
            outlen, kinds, ds = tags(fn)
            med, lo, hi, _ = ptime(open(fn, "rb").read())
            f.write("%s\tn=%d\tout=%d\ttags=%s\tds=%s\tpmed_us=%d\tplo_us=%d\tphi_us=%d\n" % (
                name, n, outlen, kinds, ",".join(map(str, ds)),
                med // 1000, lo // 1000, hi // 1000))
            print("%s n=%d out=%d tags=%s pmed_us=%d" % (name, n, outlen, kinds, med // 1000))
            f.flush()

if __name__ == "__main__":
    main()
