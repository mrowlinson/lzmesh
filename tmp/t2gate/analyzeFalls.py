# analyze Falls — OWN log analyzer. usage: python3 analyzeFalls.py expG2A.log
import re, sys
log = open(sys.argv[1]).read().splitlines()
hits = []
cur = {}
for ln in log:
    m = re.match(r"\s+(w28|w10|w9|w3|cpsr) = 0x([0-9a-fA-F]+)", ln)
    if m:
        cur[m.group(1)] = int(m.group(2), 16)
        if m.group(1) == "cpsr":
            if "w28" in cur and "w10" in cur:
                hits.append(cur)
            cur = {}
print("total hits:", len(hits))
nt = 0
falls = []
for i, h in enumerate(hits):
    c, z = (h["cpsr"] >> 29) & 1, (h["cpsr"] >> 30) & 1
    taken_ls = (c == 0 or z == 1)
    if not taken_ls:
        nt += 1
        falls.append((i, h["w28"], h["w10"], h["w9"], h["w3"], "%08x" % h["cpsr"]))
print("NOT-taken (falls):", nt)
for f in falls:
    print("fall idx=%d pos=%d cut=%d pos9=%d len=%d cpsr=%s" % f)
print("first3:", [(h["w28"], h["w10"], h["w9"], h["w3"]) for h in hits[:3]])
print("last3:", [(h["w28"], h["w10"], h["w9"], h["w3"]) for h in hits[-3:]])
