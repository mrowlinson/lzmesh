# w4 Census helper
import re
txt = open("logs/w4.log").read()
for cid in ["W4H1", "W4H2", "W4P1", "W4P2"]:
    m = re.search(r"### " + cid + r"\ncell[^\n]*\n(  b0[^\n]*)", txt)
    s = m.group(1)
    g = re.search(r"modes=\[([^\]]*)\].*tc=(\d+) lc=(\d+) litc=(\d+) dc=(\d+)", s)
    print(cid, g.groups())
    pat = r"n.: (\d+), .sha.: .([0-9a-f]+)., .u.: (\d+), .maxl.: (\d+), .gbpc.: (\d+)"
    for sm in re.finditer(pat, s):
        print("   sym n=%s sha=%s u=%s maxl=%s gbpc=%s" % sm.groups())
