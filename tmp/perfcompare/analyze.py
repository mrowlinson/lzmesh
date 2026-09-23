#!/usr/bin/env python3
"""Analyze port_compare.json -> ratio tables, slowest cells, parity stats."""
import json, statistics

D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/perfcompare/"
res = json.load(open(D + "port_compare.json"))
cells = res["cells"]
print("meta:", json.dumps(res["meta"], indent=1)[:1500])
print("verdict:", res["verdict"])

def ok(c):
    return c["status"] == "OK" and c.get("port", {}).get("status") == "OK"

both = [c for c in cells if ok(c)]
print("cells total=%d both-OK=%d" % (len(cells), len(both)))
print("apple-bad:", [c["id"] for c in cells if c["status"] != "OK"][:10])
print("port-bad:", [(c["id"], c["port"]["status"]) for c in cells if c.get("port") and c["port"]["status"] != "OK"][:10])

# nondet counts
print("apple nondet:", sum(1 for c in cells if c["nondet"]),
      "port nondet:", sum(1 for c in cells if c.get("port") and c["port"]["nondet"]))

# parity breakdown
mm = [c for c in cells if c.get("cmp") and c["cmp"]["enc_parity"] is False]
print("enc_mismatch total:", len(mm))
import collections
by_lv = collections.Counter(c["level"] for c in mm)
print("mismatch by level:", dict(by_lv))
cross = [c for c in cells if c.get("cmp")]
cross_ok = sum(1 for c in cross if c["cmp"]["apple_dec_port"] is True)
cross_no = sum(1 for c in cross if c["cmp"]["apple_dec_port"] is False)
cross_na = sum(1 for c in cross if c["cmp"]["apple_dec_port"] is None)
print("apple_dec_port: ok=%d bad=%d na=%d" % (cross_ok, cross_no, cross_na))
print("cross-bad sample:", [c["id"] for c in cross if c["cmp"]["apple_dec_port"] is False][:15])
# mismatch: which sizes?
sizes = sorted(set(c["size"] for c in mm))
print("mismatch sizes n=%d min=%s max=%s" % (len(sizes), min(sizes) if sizes else None, max(sizes) if sizes else None))
small_mm = [c["id"] for c in mm if c["size"] < 22]
print("mismatch size<22:", len(small_mm), small_mm[:10])

# ratio stats: port/Apple MB/s = apple_med/port_med
def ratios(op, pred):
    rs = []
    for c in cells:
        p = c.get("port")
        if not p or c["size"] == 0:
            continue
        if c["status"] != "OK" or p["status"] != "OK":
            continue
        if not pred(c):
            continue
        a, b = c[op + "_med_ns"], p[op + "_med_ns"]
        if a > 0 and b > 0:
            rs.append((a / b, c["id"]))
    return rs

for op in ("enc", "dec"):
    for lv in (0, 1, 5, 9):
        rs = ratios(op, lambda c, lv=lv: c["level"] == lv)
        vs = sorted(r[0] for r in rs)
        if vs:
            print("%s L%d n=%d med=%.3f p10=%.3f min=%.3f worst=%s" % (
                op, lv, len(vs), statistics.median(vs), vs[len(vs)//10], vs[0],
                min(rs)[1]))
    rs = ratios(op, lambda c: True)
    vs = sorted(r[0] for r in rs)
    print("%s ALL n=%d med=%.3f p10=%.3f min=%.3f" % (op, len(vs), statistics.median(vs), vs[len(vs)//10], vs[0]))

# all sub-0.5x cells
print("--- sub-0.5x cells ---")
for op in ("enc", "dec"):
    for r, cid in sorted(ratios(op, lambda c: True)):
        if r < 0.5:
            c = next(x for x in cells if x["id"] == cid)
            p = c["port"]
            print("%s %s ratio=%.4f size=%d fam=%s apple_%s_ns=%d port_%s_ns=%d" % (
                op, cid, r, c["size"], c["family"], op, c[op+"_med_ns"], op, p[op+"_med_ns"]))

# slowest absolute port cells
print("--- slowest port cells (absolute med ns) ---")
for op in ("enc", "dec"):
    ranked = sorted(
        (c for c in cells if c.get("port") and c["port"]["status"] == "OK"),
        key=lambda c: c["port"][op + "_med_ns"], reverse=True)[:8]
    for c in ranked:
        p = c["port"]
        print("%s %s size=%d fam=%s L%d port_ns=%d apple_ns=%d ratio=%.3f" % (
            op, c["id"], c["size"], c["family"], c["level"], p[op+"_med_ns"],
            c[op+"_med_ns"], c[op+"_med_ns"]/p[op+"_med_ns"] if p[op+"_med_ns"] else 0))

# slowest Apple cells for contrast
print("--- slowest apple cells (absolute med ns) ---")
for op in ("enc", "dec"):
    ranked = sorted((c for c in cells if c["status"] == "OK"),
                    key=lambda c: c[op + "_med_ns"], reverse=True)[:4]
    for c in ranked:
        print("%s %s size=%d fam=%s L%d apple_ns=%d" % (
            op, c["id"], c["size"], c["family"], c["level"], c[op+"_med_ns"]))
