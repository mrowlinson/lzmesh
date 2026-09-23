# sum4.py — compact hist summary. Bound. Usage: sum4.py <globprefix> <files...>
import sys, glob, os, re
def parse(p):
    d = {}
    with open(p) as f:
        for line in f:
            line = line.strip()
            if line.startswith("ret="):
                m = re.search(r"ret=(-?\d+).*timeout=(\d+).*cap=(\d+).*elapsed=([\d.]+)", line)
                if m: d["ret"], d["t/o"], d["cap"], d["el"] = m.groups()
            elif "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                d[k] = v
    return d
def main():
    files = []
    for a in sys.argv[1:]:
        files.extend(sorted(glob.glob(a)))
    if len(files) > 200: files = files[:200]
    print("file ret t/o cap el A_c15 A_T3 A_T2 B_c15 B_T3 B_T2 B_c15d B_T3d B_T2d")
    for p in files:
        d = parse(p)
        b = os.path.basename(p)
        print("%s %s %s %s %s %s %s %s %s %s %s %s %s %s" % (
            b, d.get("ret","?"), d.get("t/o","?"), d.get("cap","?"), d.get("el","?"),
            d.get("A_c15","?"), d.get("A_T3","?"), d.get("A_T2","?"),
            d.get("B_c15","?"), d.get("B_T3","?"), d.get("B_T2","?"),
            d.get("B_c15_dist","?"), d.get("B_T3_dist","?"), d.get("B_T2_dist","?")))
if __name__ == "__main__":
    main()
