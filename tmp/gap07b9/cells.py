# GAP07B9 cells — deterministic input constructors. No Apple contact.
# 64 cells: P01-16 periodic/lattice, V01-16 insert-at-visited, S01-16 skip-parity, C01-16 compraw.
import hashlib

def u32le(x): return bytes([x&255,(x>>8)&255,(x>>16)&255,(x>>24)&255])

def rand_stream(n, seed):
    # own LCG, deterministic, incompressible-ish
    x = seed & 0xFFFFFFFF or 1
    out = bytearray()
    for _ in range(n):
        x = (x*1664525+1013904223)&0xFFFFFFFF
        out.append((x>>24)&255)
    return bytes(out)

def cells():
    C = {}
    # G1 periodic: period x total
    for i,(per,tot) in enumerate([(1,5000),(2,5000),(4,5000),(8,5000),
                                  (1,20000),(8,20000),(64,20000),(16,60000),
                                  (1,60000),(8,60000),(3,60000),(64,60000),
                                  (1,200000),(8,200000),(64,200000),(5,200000)]):
        base = bytes([(65+j)%256 for j in range(per)])  # ABC.. period
        data = (base*((tot//per)+1))[:tot]
        C[f"P{i+1:02d}"] = {"data":data,"kind":"periodic","period":per,"total":tot}
    # G2 insert-at-visited DISTANCE discriminator (hash-independent: exact-copy probes).
    # Layout disc: R + T1 + T2 + gg + probe, R = A(12B) + pad4012(LCG), T1=T2=R copy.
    # Takes: T1 new-dist |R|; T2 rep (dist just used). A copies at p1=0 (visited),
    # p2 (T1 interior, skipped), p3 (T2 interior, skipped).
    # Predictor (visited-only): probe HIT dist = probe-p1 (far, sb~10).
    # Insert-all alternative: HIT dist = probe-p3 (near, sb~8). Read via dist-symbol sb.
    # Layout ctrl: R + gg + probe (no takes): probe HIT dist = |R|+2 (sb~9). Validates readout.
    anchors = [b"ANCHOR01XY12", b"BRIDGE02ZW34", b"CIPHER03QW56", b"DELTA404RS78",
               b"ECHO05TUVWXYZ", b"FOXTROT06GH1", b"GOLF07IJKLMN", b"HOTEL08OPQRS"]
    for i in range(8):
        a = anchors[i]
        pad = rand_stream(4012, 1000+i)
        R = a + pad
        if i < 4:
            data = R + R + R + b"gg" + a
            C[f"V{i*2+1:02d}"] = {"data": data, "kind":"disc-far", "anchor":a.hex()}
            data2 = R + b"gg" + a
            C[f"V{i*2+2:02d}"] = {"data": data2, "kind":"ctrl-mid", "anchor":a.hex()}
        else:
            # second quartet: shorter R (pad 1004) -> nearer distances, different sb band
            pad2 = rand_stream(1004, 2000+i)
            R2 = a + pad2
            data = R2 + R2 + R2 + b"gg" + a
            C[f"V{i*2+1:02d}"] = {"data": data, "kind":"disc-far-s", "anchor":a.hex()}
            data2 = R2 + b"gg" + a
            C[f"V{i*2+2:02d}"] = {"data": data2, "kind":"ctrl-mid-s", "anchor":a.hex()}
    # G3 skip-parity SP1 discriminator (hash-independent).
    # Layout: a(12B) + padN + M(12B unique LCG) + gg + probe2(=M copy).
    # Take1 = pad run at p=13, len N-1, end E=12+N = M start.
    # SP1: odd take skips insert at E -> probe2 MISS (M unique); even take -> HIT dist~14.
    # N=20 (take19 odd->MISS) vs N=21 (take20 even->HIT). Validate via footer lic/tc + enc size.
    for i in range(8):
        a = anchors[i]
        M = rand_stream(12, 3000+i)
        # uniqueness guard: M 12B must occur exactly 2x (M + probe2); repair on clash
        for j in range(3):
            d_even = a + bytes([80+i])*21 + M + b"gg" + M
            d_odd  = a + bytes([80+i])*20 + M + b"gg" + M
            if d_even.count(M)==2 and d_odd.count(M)==2: break
            M = rand_stream(12, 3100+i*10+j)
        C[f"S{i*2+1:02d}"] = {"data": a + bytes([80+i])*21 + M + b"gg" + M,
                              "kind":"parity-even-HIT", "anchor":a.hex(), "M":M.hex()}
        C[f"S{i*2+2:02d}"] = {"data": a + bytes([80+i])*20 + M + b"gg" + M,
                              "kind":"parity-odd-MISS", "anchor":a.hex(), "M":M.hex()}
    # G4 compraw/lattice
    C["C01"] = {"data": b"A", "kind":"degen-1"}
    C["C02"] = {"data": b"AB", "kind":"degen-2"}
    C["C03"] = {"data": b"A"*21, "kind":"thresh-21"}
    C["C04"] = {"data": b"A"*22, "kind":"thresh-22"}
    C["C05"] = {"data": rand_stream(1000, 11), "kind":"random-1k"}
    C["C06"] = {"data": rand_stream(20000, 12), "kind":"random-20k"}
    C["C07"] = {"data": rand_stream(60000, 13), "kind":"random-60k"}
    C["C08"] = {"data": b"B"*9503, "kind":"budget-b1"}
    C["C09"] = {"data": b"C"*22028, "kind":"budget-b2"}
    C["C10"] = {"data": b"D"*53000, "kind":"budget-steady"}
    C["C11"] = {"data": rand_stream(9000,14)+b"E"*20000, "kind":"mixed-raw-comp"}
    C["C12"] = {"data": b"F"*20000+rand_stream(9000,15), "kind":"mixed-comp-raw"}
    C["C13"] = {"data": rand_stream(500,16)+b"G"*60+rand_stream(500,17), "kind":"island"}
    C["C14"] = {"data": (b"HELLO WORLD "*4000)[:44000], "kind":"text-44k"}
    C["C15"] = {"data": rand_stream(100000,18), "kind":"random-100k"}
    C["C16"] = {"data": (bytes(range(256))*400)[:102400], "kind":"seq-100k"}
    # ADDENDUM K: skip ladder. R=A+padL, data=R+R+gg+A. Pred (H-model): T1 at |R|
    # (delay 0), probe take far (p1). Meas: T1 delay via litrun, probe dist via dsym.
    for j,L in enumerate([100,300,700,1500,3000,6000,12000,24000]):
        a=b"SKIPLAD%02d" % j
        R=a+rand_stream(L,4000+j)
        C[f"K{j+1:02d}"]={"data":R+R+b"gg"+a,"kind":f"skip-L{L}","L":L}
    # ADDENDUM M: rep-min. P=period8 x75 (600B) + run B*(k+1), k=1..4.
    # recent after T0(new,8): [8,1,1,1]; run matches only d=1. Take iff k>=minrep.
    for k in range(1,5):
        P=(b"QWERTYUI"*75)[:600]
        B=bytes([66])  # 'B' not in period alphabet tail... 'I' is P[-1]; B novel
        C[f"M{k:02d}"]={"data":P+B*(k+1),"kind":f"repmin-k{k}","k":k}
    assert len(C)==76, len(C)
    return C

if __name__=="__main__":
    C=cells()
    for k in sorted(C):
        d=C[k]["data"]
        print(k, len(d), hashlib.sha256(d).hexdigest()[:16], C[k]["kind"])
