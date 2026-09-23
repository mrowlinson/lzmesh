#!/usr/bin/env python3
"""lvlrun — lvlparity driver. generates 64 cells, runs lvlprobe L0..L9 + selector sweep.
writes only under tmp/lvlparity. deterministic. no repo reads.
usage: python3 lvlrun.py  (cwd anywhere; paths absolute below)
"""
import os, subprocess, struct, sys, time, json

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lvlparity"
CELLS = ROOT + "/cells"
ENC = ROOT + "/enc"
DEC = ROOT + "/dec"
PROBE = ROOT + "/lvlprobe"
LOG = ROOT + "/runs.log"
os.makedirs(CELLS, exist_ok=True); os.makedirs(ENC, exist_ok=True); os.makedirs(DEC, exist_ok=True)

def xs_bytes(seed, n):
    x = seed & 0xFFFFFFFF
    if x == 0: x = 0x12345678
    out = bytearray()
    for _ in range(n):
        x ^= (x << 13) & 0xFFFFFFFF; x &= 0xFFFFFFFF
        x ^= (x >> 17); x ^= (x << 5) & 0xFFFFFFFF; x &= 0xFFFFFFFF
        out.append((x >> 9) & 0xFF)
    return bytes(out)

def xs_alpha(seed, n, alpha):
    raw = xs_bytes(seed, n)
    if alpha >= 256: return raw
    return bytes(b % alpha for b in raw)

def guard_byte(forbid):
    for c in (0xA5, 0x5A, 0x00, 0xFF, 0x33):
        if c not in forbid: return c
    return 0x77

def place(buf, off, data):
    buf[off:off+len(data)] = data

def gen_cells():
    C = {}
    # LIT
    C["LIT-01"] = b""
    C["LIT-02"] = b"A"
    C["LIT-03"] = b"AB"
    C["LIT-04"] = b"A"*21
    C["LIT-05"] = b"A"*22
    C["LIT-06"] = xs_bytes(1, 64)
    C["LIT-07"] = xs_bytes(2, 256)
    C["LIT-08"] = xs_alpha(3, 1024, 4)
    C["LIT-09"] = bytes(range(100))
    C["LIT-10"] = b"XYZ"
    C["LIT-11"] = ("the quick brown fox jumps "*15)[:512].encode()
    C["LIT-12"] = xs_bytes(4, 4096)
    # MATCH length sweep: prefix 512 seed10 + copy prefix[0:LL] + suffix 64 seed11
    pre = xs_bytes(10, 512); suf = xs_bytes(11, 64)
    for LL in range(2, 13):
        C[f"M-{LL:02d}"] = pre + pre[:LL] + suf
    # MATCH distance sweep
    # D-01 run
    C["D-01"] = b"A"*512 + b"A"*64 + xs_bytes(12, 64)
    # D-02 period2
    C["D-02"] = b"AB"*288
    # D-03..05: prefix 512 seed20 + 64B overlap-copy from pos-D + suffix
    for did, D in (("D-03",8),("D-04",64),("D-05",512)):
        p = bytearray(xs_bytes(20, 512))
        pos = len(p)
        for i in range(64): p.append(p[pos-D+i])
        p += xs_bytes(13, 64)
        C[did] = bytes(p)
    # D-06 D=4096
    p = bytearray(xs_bytes(21, 4096)); pos=len(p)
    for i in range(64): p.append(p[pos-4096+i])
    p += xs_bytes(13, 64); C["D-06"] = bytes(p)
    # D-07 D=16384 large
    p = bytearray(xs_bytes(22, 16384)); pos=len(p)
    for i in range(64): p.append(p[pos-16384+i])
    p += xs_bytes(13, 64); C["D-07"] = bytes(p)
    # D-08 D=8 L=600 overlap
    p = bytearray(xs_bytes(23, 512)); pos=len(p)
    for i in range(600): p.append(p[pos-8+i])
    p += xs_bytes(13, 64); C["D-08"] = bytes(p)
    # REP
    # R-01 same D=16 x8: dict 256 seed30, then 8x(16 lit + 32B match from pos-16)
    def rep_chain(seed_dict, seed_lit, dists, lit_len, match_len, rounds):
        b = bytearray(xs_bytes(seed_dict, 256))
        lb = 0
        for r in range(rounds):
            D = dists[r % len(dists)]
            lit = xs_bytes(seed_lit+r, lit_len); b += lit
            pos = len(b)
            for i in range(match_len): b.append(b[pos-D+i])
        b += xs_bytes(32, 32)
        return bytes(b)
    C["R-01"] = rep_chain(30, 31, [16], 16, 32, 8)
    C["R-02"] = rep_chain(30, 31, [16,32], 16, 32, 8)
    C["R-03"] = rep_chain(30, 31, [16,32,48,64], 16, 32, 6)
    C["R-04"] = rep_chain(30, 31, [16,32,48,64,80], 16, 32, 5)
    C["R-05"] = rep_chain(30, 31, [32], 5, 32, 8)
    # R-06 rep0 2B chain D=2
    b = bytearray(b"XY")
    for _ in range(16): b += b"XY"
    b += xs_bytes(32, 32); C["R-06"] = bytes(b)
    C["R-07"] = rep_chain(30, 33, [24], 8, 9, 8)
    C["R-08"] = rep_chain(30, 33, [24], 8, 16, 8)
    C["R-09"] = rep_chain(30, 33, [24], 8, 40, 4)
    # R-10 mixed rep+fresh: alternate rep D16 L20 and fresh D1000 L20
    b = bytearray(xs_bytes(34, 1200))
    for r in range(6):
        # rep leg
        b += xs_bytes(35+r, 8); pos=len(b)
        for i in range(20): b.append(b[pos-16+i])
        # fresh leg: copy from fixed far spot (offset 100) to force new dist ~ (pos-100)
        b += xs_bytes(45+r, 8); pos=len(b)
        src = 100
        for i in range(20): b.append(b[src+i])
    b += xs_bytes(32, 32); C["R-10"] = bytes(b)
    # T1
    pre40 = xs_bytes(40, 512); suf40 = xs_bytes(41, 64)
    C["T-01"] = pre40 + pre40[:8] + suf40
    C["T-02"] = pre40 + pre40[:9] + suf40
    # T-03: L=39 at p D=256 + rival L=45 at p+1 D=100. T len 46.
    T = xs_bytes(50, 46)
    base = bytearray(xs_bytes(51, 512))
    p = len(base)
    # place T[0:39] at p-256, guard after
    place(base, p-256, T[:39])
    base[p-256+39] = guard_byte({T[39] if 39 < len(T) else 0})
    # place T[1:46] at (p+1)-100, guard after
    place(base, (p+1)-100, T[1:46])
    base[(p+1)-100+45] = guard_byte({0})
    fork = T[:39] + bytes([guard_byte({T[39] if 39 < len(T) else 0})]) + xs_bytes(52, 64)
    # fix overlap: fork[1:46] must equal T[1:46] for rival len45; fork[:39]=T[:39] ok since T consistent
    fork = bytearray(T[:1] + T[1:46]) + xs_bytes(52, 64)  # = T[0:46] then suffix; p-match len>=39, p+1 len 45
    C["T-03"] = bytes(base) + bytes(fork)
    # T-04: L=40 at p + rival 45 (rule3 take-immediately). same but T len 46, p-match 40.
    T = xs_bytes(53, 46)
    base = bytearray(xs_bytes(54, 512)); p=len(base)
    place(base, p-256, T[:40]); base[p-256+40] = guard_byte({T[40]})
    place(base, (p+1)-100, T[1:46]); base[(p+1)-100+45] = guard_byte({0})
    fork = bytearray(T[:46]) + xs_bytes(52, 64)
    C["T-04"] = bytes(base) + bytes(fork)
    # T-05 backward-ext 7: X(7)+S(16) at p-D, X+S at p with X = 7B before p.
    X = xs_bytes(55, 7); S = xs_bytes(56, 16)
    base = bytearray(xs_bytes(57, 512)); p = len(base)+7  # p after X
    D = 128
    place(base, p-D-7, X+S)  # candidate X+S at p-D-7..p-D+16
    base[p-D-7-1] = guard_byte(set(base[p-D-7-1:p-D-7]))
    cell = bytes(base) + X + S + bytes([guard_byte({S[-1]})]) + xs_bytes(58, 64)
    C["T-05"] = cell
    # T-06 backward-ext 8
    X = xs_bytes(55, 8); S = xs_bytes(56, 16)
    base = bytearray(xs_bytes(57, 512)); p = len(base)+8
    place(base, p-D-8, X+S)
    cell = bytes(base) + X + S + bytes([guard_byte({S[-1]})]) + xs_bytes(58, 64)
    C["T-06"] = cell
    # T-07 tiny-count: 11 distinct + repeats
    C["T-07"] = bytes(range(11))*4
    # T-08 AB*11
    C["T-08"] = b"AB"*11
    # T-09 rep0 L=2 D=1: 64B seed + 2B from pos-1
    b = bytearray(xs_bytes(59, 64)); pos=len(b)
    for i in range(2): b.append(b[pos-1+i])
    b += xs_bytes(60, 32); C["T-09"] = bytes(b)
    # T-10 rep L=9 D=8
    b = bytearray(xs_bytes(61, 256)); pos=len(b)
    for i in range(9): b.append(b[pos-8+i])
    b += xs_bytes(60, 32); C["T-10"] = bytes(b)
    # T-11 fresh L=33 D=300
    b = bytearray(xs_bytes(62, 512)); pos=len(b)
    for i in range(33): b.append(b[pos-300+i])
    b += xs_bytes(60, 32); C["T-11"] = bytes(b)
    # T-12 fresh L=34 D=300
    b = bytearray(xs_bytes(62, 512)); pos=len(b)
    for i in range(34): b.append(b[pos-300+i])
    b += xs_bytes(60, 32); C["T-12"] = bytes(b)
    # CHB fork helper: T random len Lf, place T[0:Lp] at p-Dp (guard), T[1:1+Lp1] at (p+1)-Dp1 (guard)
    def fork_cell(seed_base, base_len, Tseed, Tlen, legs, suffix_seed):
        # legs: list of (rel, L, D) rel=0 for p, 1 for p+1, 2 for p+2
        T = xs_bytes(Tseed, Tlen)
        base = bytearray(xs_bytes(seed_base, base_len)); p=len(base)
        for (rel, L, D) in legs:
            start = (p+rel)-D
            seg = T[rel:rel+L]
            place(base, start, seg)
            if start+L < len(base):
                base[start+L] = guard_byte({T[rel+L] if rel+L < len(T) else 0})
            if start > 0:
                base[start-1] = guard_byte({T[rel-1] if rel > 0 else seg[0]})
        fork = bytes(T[:max(rel+L for rel,L,D in legs)]) + xs_bytes(suffix_seed, 64)
        return bytes(base) + fork
    C["C-01"] = fork_cell(70, 512, 71, 24, [(0,20,200),(1,20,300)], 72)
    C["C-02"] = fork_cell(73, 512, 74, 24, [(0,20,200),(1,21,300)], 75)
    C["C-03"] = fork_cell(76, 512, 77, 28, [(0,20,200),(1,25,300)], 78)
    # C-04: p fresh costly D=2000 L=20; p+1 rep0 L=15. need recent0=16: prepend rep-establisher.
    pre = bytearray(xs_bytes(79, 2100))
    # establisher: 20B match D=16 at pos=len(pre) (append 20B from pos-16)
    pos=len(pre)
    for i in range(20): pre.append(pre[pos-16+i])
    pre += xs_bytes(80, 3)  # gap
    p = len(pre)
    T = xs_bytes(81, 22)
    # p leg D=2000
    place(pre, p-2000, T[:20])
    # p+1 leg D=16 (rep0)
    place(pre, (p+1)-16, T[1:16])
    fork = bytes(T[:22]) + xs_bytes(82, 64)
    C["C-04"] = bytes(pre) + fork
    C["C-05"] = fork_cell(83, 512, 84, 64, [(0,50,200),(1,60,300)], 85)
    # C-06: p rep D=16 L=12 + p+1 better L=30. establisher first.
    pre = bytearray(xs_bytes(86, 512))
    pos=len(pre)
    for i in range(20): pre.append(pre[pos-16+i])
    pre += xs_bytes(87, 2)
    p=len(pre); T=xs_bytes(88, 33)
    place(pre, p-16, T[:12])
    place(pre, (p+1)-300, T[1:31])
    C["C-06"] = bytes(pre) + bytes(T[:33]) + xs_bytes(89, 64)
    # C-07: p L=15 D=200; p+2 rep0 L=20 D=16. establisher.
    pre = bytearray(xs_bytes(90, 512))
    pos=len(pre)
    for i in range(20): pre.append(pre[pos-16+i])
    pre += xs_bytes(91, 2)
    p=len(pre); T=xs_bytes(92, 24)
    place(pre, p-200, T[:15])
    place(pre, (p+2)-16, T[2:22])
    C["C-07"] = bytes(pre) + bytes(T[:24]) + xs_bytes(93, 64)
    # C-08: p L=12 D=100; p+1 L=30 D=8000 far (single-probe-miss candidate)
    pre = bytearray(xs_bytes(94, 8200))
    p=len(pre); T=xs_bytes(95, 33)
    place(pre, p-100, T[:12])
    place(pre, (p+1)-8000, T[1:31])
    C["C-08"] = bytes(pre) + bytes(T[:33]) + xs_bytes(96, 64)
    C["C-09"] = fork_cell(97, 512, 98, 20, [(0,10,100),(1,14,100)], 99)
    C["C-10"] = fork_cell(100, 5200, 101, 30, [(0,25,5000),(1,26,16)], 102)
    # C-11: p no match (fresh random), p+1 L=20 D=200
    pre = bytearray(xs_bytes(103, 512)); p=len(pre)
    T = xs_bytes(104, 22)
    # only p+1 leg placed; p byte random mismatch vs anything
    place(pre, (p+1)-200, T[1:21])
    fork = bytes([guard_byte(set(pre))]) + bytes(T[1:21]) + xs_bytes(105, 64)
    # ensure fork[0] != T[0]-path: fork[0] random guard, fork[1:21]=T[1:21]
    C["C-11"] = bytes(pre) + fork
    return C

def run_probe(alg_hex, in_path, enc_path, dec_path):
    r = subprocess.run([PROBE, alg_hex, in_path, enc_path, dec_path],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=60)
    if r.returncode != 0:
        return None, r.stderr.strip()
    return r.stdout.strip(), ""

def main():
    t0 = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    C = gen_cells()
    print(f"cells: {len(C)} start={t0}")
    for cid, data in sorted(C.items()):
        open(f"{CELLS}/{cid}.bin","wb").write(data)
    levels = [f"E0{i:X}" for i in range(10)]  # E00..E09
    with open(LOG, "w") as log:
        log.write(f"# lvlparity runs start={t0} cells={len(C)} levels={','.join(levels)}\n")
        log.write("cell\tlevel\tin_len\tenc_len\tdec_len\tmok\tfnv_in\tfnv_enc\tfnv_dec\tenc_scratch\tdec_scratch\n")
        n = 0
        for cid in sorted(C.keys()):
            for lv in levels:
                alg = lv
                inp = f"{CELLS}/{cid}.bin"; enc = f"{ENC}/{cid}_{lv}.bin"; decp = f"{DEC}/{cid}_{lv}.bin"
                out, err = run_probe(alg, inp, enc, decp)
                if out is None:
                    log.write(f"{cid}\t{lv}\tERR\t{err}\n"); log.flush()
                    print(f"ERR {cid} {lv}: {err}"); continue
                log.write(f"{cid}\t{lv}\t{out}\n"); log.flush()
                n += 1
            print(f"done {cid} ({n} runs)")
        # selector sweep E0A..E0F on 3 cells
        log.write("# selector sweep E0A..E0F\n")
        for cid in ("LIT-07","M-09","C-03"):
            for lv in ("E0A","E0B","E0C","E0D","E0E","E0F"):
                inp = f"{CELLS}/{cid}.bin"; enc = f"{ENC}/{cid}_{lv}.bin"; decp = f"{DEC}/{cid}_{lv}.bin"
                out, err = run_probe(lv, inp, enc, decp)
                if out is None:
                    log.write(f"{cid}\t{lv}\tERR\t{err}\n")
                else:
                    log.write(f"{cid}\t{lv}\t{out}\n")
                log.flush()
    t1 = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    print(f"finished end={t1}. log={LOG}")
    open(ROOT+"/CHECKPOINT-runs.done","w").write(f"runs done {t1}\n")

if __name__ == "__main__":
    main()
