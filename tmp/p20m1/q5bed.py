#!/usr/bin/env python3
"""p20-memo1 Q5 bed: E1-analog O-COUNT (zeros + text-prefix small-n x 4 sels)
+ scratch closed-form check. Port-side only (oracle side = E1 floors, cited).
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
CLI = os.path.join(WT, "port", "port_cli")
PROBE = os.path.join(HERE, "p20probe")
CORPUS = os.path.join(WT, "port", "bench", "corpus", "text-256k.bin")


def run(cmd, data, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    return subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, env=e)


def main():
    text = open(CORPUS, "rb").read()
    keys = ["parse", "tab", "best", "rep", "slot", "h1", "h2", "h3",
            "ext_calls", "ext_bytes"]
    print("input\tsel\t" + "\t".join(keys) + "\tout", flush=True)
    arms = []
    for nn in [0, 1, 22, 1000]:
        arms.append((f"zeros-n{nn}", bytes(nn)))
    arms.append(("textpre-1000", text[:1000]))
    arms.append(("textpre-22", text[:22]))
    for nm, d in arms:
        for sel in ["e00", "e01", "e05", "e09"]:
            cf = os.path.join(HERE, "count.tmp")
            if os.path.exists(cf):
                os.remove(cf)
            b = run([PROBE, "enc", sel], d, env={"LZMESH_COUNT": cf})
            assert b.returncode == 0, (nm, sel)
            got = dict(l.split() for l in open(cf))
            print(nm + f"\t{sel}\t" + "\t".join(got[k] for k in keys)
                  + f"\t{len(b.stdout)}", flush=True)
    # scratch closed form
    S = {"e00": 323468, "e01": 1372044, "e05": 1388428, "e09": 8728460}
    BIG = {"e00": 0, "e01": 1 << 20, "e05": 1 << 20, "e09": 8 << 20}
    print("== scratch closed form ==", flush=True)
    for s in ["e00", "e01", "e05", "e09"]:
        r = S[s] - BIG[s]
        print(f"{s}: scratch={S[s]} big={BIG[s]} residue={r} "
              f"res-323468={r - 323468}", flush=True)


if __name__ == "__main__":
    sys.exit(main())
