import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/m0")
from m0_common import oenc, all_takes, lcp
V = open(R + "/tmp/verify-w/m7-full/vectors/s03-n16384-alphabet-0xe09.bin", "rb").read()
d = bytearray(V); d[1459] ^= 0xFF; K = bytes(d)
ot = all_takes(oenc(V, "e09"), "O")
kt = all_takes(oenc(K, "e09"), "K")
def poskey(t): return (t[0], t[1], t[2], t[3])
oset, kset = set(map(poskey, ot)), set(map(poskey, kt))
print("extras (in KO, not in clean):")
for j, t in enumerate(kt):
    if poskey(t) not in oset:
        print(f"  k#{j}: m={t[0]} run={t[1]} len={t[2]} d={t[3]} Q={t[0]+t[1]} S={t[0]+t[1]-t[3]}")
print(f"lcp(1459,2934)={lcp(V,1459,2934)} lcp(1459,2937)={lcp(V,1459,2937)}")
print(f"lcp(911,2934)={lcp(V,911,2934)} lcp(2803,2937)={lcp(V,2803,2937)}")
print(f"V[1459]={V[1459]} K[1459]={K[1459]} V[2934]={V[2934]} V[911]={V[911]}")
# created-match scan: heads s with lcp(s,.)>=3 in K but not V near 1459?
for (s,q) in [(911,2934),(2803,2937)]:
    print(f"lcpK({s},{q})={lcp(K,s,q)} lcpV({s},{q})={lcp(V,s,q)}")
