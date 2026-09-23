"""repro — validate sea/island/encode vs COMPRAW3."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw5")
import c5lib as C

print("head orig:", C.head_hex(C.ORIG))
print("expect   : f5 95 9e 2c 04 1f a9 6d 30 4c c4")
print("head alt :", C.head_hex(C.ALT))
orig = C.gen_sea(C.ORIG)
alt = C.gen_sea(C.ALT)
print("orig2649:", orig[2649:2681].hex(" "))
print("expect  : 6a 8f 4b 28 e4 bf 4d d1 f8 31 49 83 5d 2b d0 45 c3 66 c7 e0 25 56 41 60 49 b1 40 2a 27 13 e6 99")
print("alt2649 :", alt[2649:2681].hex(" "))
print("expect  : ac 89 8b 12 ed 3d d9 61 23 49 33 a9 b8 fc 65 5b bf d6 2d 39 4c b5 24 59 7d 89 4a 16 83 d3 4c 35")
print("match2649:", orig[2649:2681].hex() == "6a8f4b28e4bf4dd1f83149835d2bd045c366c7e02556416049b1402a2713e699")

# repro P2000 e05 sizes
expect = {
    38: ("R", 8198, "11689d5630fcc4db"),
    39: ("C", 8193, "104e8831f2ecf3f3"),
    40: ("C", 8192, "9c0d918e2b8c0442"),
    41: ("R", 8198, "50ea3bd9af820d0d"),
    42: ("C", 8190, "51b33882e4a7fc37"),
    46: ("C", 8186, "eab9b2f9a3ec3dcc"),
    47: ("R", 8198, "ff263a6ec94ec8e6"),
    48: ("C", 8184, "cb2b1d873038f545"),
}
ok = True
for S, (ev, ee, esha) in sorted(expect.items()):
    buf = C.base_input(2000, S)
    r = C.encode(buf, 0xE05, tag="repro")
    v = C.verdict(r["enc"])
    good = (v == ev and r["enc"] == ee and r["sha8"] == esha and r["match"] == 1)
    ok = ok and good
    flag = "OK" if good else "FAIL"
    print(f"S{S:2d} {flag} v={v}/{ev} enc={r['enc']}/{ee} sha8={r['sha8']}/{esha} match={r['match']} es={r['enc_scratch']} ds={r['dec_scratch']}")
    if v == "C":
        pc = C.summarize_comp(r["lz"])
        print(f"  fo={pc.get('fo')} bo={pc.get('bo')} flags={pc.get('flags'):#x} t={pc.get('t')} l={pc.get('l')} L={pc.get('L')} d={pc.get('d')} l0={pc.get('l0')} m0={pc.get('m0')}")
print("REPRO_ALL_OK" if ok else "REPRO_FAIL")
