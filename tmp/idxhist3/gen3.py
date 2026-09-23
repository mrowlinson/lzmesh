#!/usr/bin/env python3
"""gen3.py own deterministic corpora. FamA/B ~ n=15/18 B-family + sel1M C/D + tiny2."""
import os, random, sys
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/idxhist3"
def w(sub, name, data):
    d = os.path.join(D, sub)
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, name)
    open(p, 'wb').write(data)
    return p
def alpha(n, a, seed):
    r = random.Random(seed)
    return bytes(r.randrange(a) for _ in range(n))
def periodic(n, per):
    return bytes((i % per) for i in range(n))
def planted(n, dist, ln, seed=1):
    r = random.Random(seed)
    b = bytearray(r.randrange(256) for _ in range(n))
    # plant match: copy ln bytes from pos p-dist to p
    p = dist + (n // 3)
    if p + ln > n: p = n - ln - 1
    if p < dist: return bytes(b)
    b[p:p+ln] = b[p-dist:p-dist+ln]
    return bytes(b)
manA, manB = [], []
# degenerate
for nm, dd in [("empty", b""), ("oneA", b"A"), ("twoAB", b"AB")]:
    manA.append(w("corpA", nm, dd)); manB.append(w("corpB", nm, dd))
# runs
for n in [21, 22, 55, 256, 1024, 4096, 16384, 32768]:
    manA.append(w("corpA", f"runA_{n}", b"A"*n))
    manB.append(w("corpB", f"runB_{n}", b"B"*n))
# periodic
for per in [2, 3, 4, 8, 16, 64]:
    for n in [256, 4096, 16384]:
        manA.append(w("corpA", f"per{per}_{n}", periodic(n, per)))
        manB.append(w("corpB", f"per{per}_{n}B", bytes(((i*7+3) % per) for i in range(n))))
# alpha
for a in [2, 4, 8, 16, 32, 64, 128, 256]:
    for n in [1024, 8192]:
        manA.append(w("corpA", f"alpha{a}_{n}", alpha(n, a, 1000+a)))
        manB.append(w("corpB", f"alpha{a}_{n}B", alpha(n, a, 2000+a)))
# planted DxL sweep (aim B coverage: varied D/L)
plants = [(1,9),(1,100),(8,9),(64,64),(256,256),(1024,100),(4096,500),(16384,600),
          (10,10),(100,50),(1000,9),(5000,300),(300,9),(9,9),(2,9),(15,15),
          (7,20),(12,12),(5,30),(3,9)]
for i,(dd,ll) in enumerate(plants):
    manA.append(w("corpA", f"plant_{dd}x{ll}", planted(8192, dd, ll, seed=10+i)))
    manB.append(w("corpB", f"plant_{dd}x{ll}B", planted(16384, dd, ll, seed=50+i)))
# bigD
for dd in [1<<20, 1<<22, 1<<24]:
    n = min(dd+8192, 1<<24)
    # cap file size: use 64K with far repeat simulated via periodic? keep small: plant at max possible
    manA.append(w("corpA", f"bigD_{dd}", planted(65536, min(dd, 60000), 600)))
manB.append(w("corpB", "bigD_1M", planted(1<<20, 500000, 600)))
# sel sweep small (encode selector sweep uses same files; just add few sizes)
for n in [100, 1000, 10000]:
    manA.append(w("corpA", f"sel_{n}", alpha(n, 16, 77)))
# tiny2: 3 compressible (own analog)
tiny = []
tiny.append(w("tiny2", "t1", periodic(4096, 16)))
tiny.append(w("tiny2", "t2", alpha(8192, 16, 42)))
tiny.append(w("tiny2", "t3", planted(16384, 256, 300, seed=9)))
# sel1M random A/B (incompressible) + compressible C/D
selA, selB, selC, selD = [], [], [], []
for i in range(4):
    selA.append(w("sel1M_A", f"A{i}", alpha(1<<20, 256, 500+i)))
    selB.append(w("sel1M_B", f"B{i}", alpha(1<<20, 256, 600+i)))
for i in range(4):
    # C: period+alpha+plants
    b = bytearray(periodic(1<<20, 64))
    r = random.Random(700+i)
    for k in range(200):
        p = r.randrange(1<<20)
        b[p] = r.randrange(256)
    # plants
    for (dd,ll) in [(1000,500),(50000,600),(100,100)]:
        p = r.randrange(dd, (1<<20)-ll)
        b[p:p+ll] = b[p-dd:p-dd+ll]
    selC.append(w("sel1M_C", f"C{i}", bytes(b)))
    b2 = bytearray(alpha(1<<20, 32, 800+i))
    for (dd,ll) in [(300,300),(20000,500)]:
        p = r.randrange(dd, (1<<20)-ll)
        b2[p:p+ll] = b2[p-dd:p-dd+ll]
    selD.append(w("sel1M_D", f"D{i}", bytes(b2)))
def dump(lst, name):
    open(os.path.join(D, name), 'w').write("\n".join(lst) + "\n")
    print(name, len(lst))
dump(manA, "manifestA.txt"); dump(manB, "manifestB.txt")
dump(tiny, "manifest_tiny2.txt")
dump(selA, "manifest_selA.txt"); dump(selB, "manifest_selB.txt")
dump(selC, "manifest_selC.txt"); dump(selD, "manifest_selD.txt")
print("done")
