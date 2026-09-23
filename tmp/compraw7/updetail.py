"""updetail.py — firing UP vs non-firing UP detail. Own code."""
import c7lib

def detail(seed):
    buf = c7lib.gen_input(seed, 41)
    cands = c7lib.scan_3mers(buf)
    shape = [c for c in cands if c["ml"] == 3 and c["backext"] == 0]
    print(f"\n== s{seed} S41 ==")
    for c in sorted(shape, key=lambda d: d["dst"]):
        pos = "UP" if c["dst"] < 2000 else ("DOWN" if c["dst"] >= 2041 else "ISLE")
        sb = (c["dist"] + 7).bit_length() - 1 - 3
        print(f"  {pos} {c['mer']} src={c['src']}(%6={c['src']%6},%8={c['src']%8}) "
              f"dst={c['dst']}(%6={c['dst']%6},%8={c['dst']%8}) d={c['dist']} sb={sb} "
              f"b4={c['b4s']:02x}/{c['b4d']:02x} bb={c['bbs']:02x}/{c['bbd']:02x}")

for s in (217, 207, 209):
    detail(s)
print("done")
