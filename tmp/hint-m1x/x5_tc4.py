import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/m0")
from m0_common import oenc, enc, all_takes, sha8
TRIAL = [R + "/tmp/wt-x-tc2rework/port/port_cli", "enc", "e09"]
VDIR = R + "/tmp/verify-w/m7-full/vectors"
T4 = {"LZMESH_VEB_TC": "4"}
# s07big #78 adjudication
V = open(f"{VDIR}/s07-n65535-alphabet-0xe09.bin", "rb").read()
ot = all_takes(oenc(V, "e09"), "O")
c4 = all_takes(enc(TRIAL, V, extra=T4), "C")
print(f"s07big TC4 @m942: {[t for j, t in enumerate(c4) if t[0]==942]} (oracle #78: {ot[78]})")
print(f"s07big TC4 bytes: {len(enc(TRIAL, V, extra=T4))} vs o38107 (gap {len(enc(TRIAL, V, extra=T4))-38107})")
# V-lit heals
for fn, m in [("s03-n16384", 1027), ("s04-n100000", 607), ("s07-n4095", 1263)]:
    Vv = open(f"{VDIR}/{fn}-alphabet-0xe09.bin", "rb").read()
    oo = all_takes(oenc(Vv, "e09"), "O")
    cc = all_takes(enc(TRIAL, Vv, extra=T4), "C")
    co = [t for t in oo if t[0] == m]
    ct = [t for t in cc if t[0] == m]
    print(f"{fn} @m{m}: oracle={co} TC4={ct} heal={co == ct}")
# s07 IDENT?
V7 = open(f"{VDIR}/s07-n4095-alphabet-0xe09.bin", "rb").read()
ob, c4b = oenc(V7, "e09"), enc(TRIAL, V7, extra=T4)
print(f"s07 TC4 bytes-ident={ob == c4b} sha={sha8(c4b)}")
