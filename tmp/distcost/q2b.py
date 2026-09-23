#!/usr/bin/env python3
"""Q2b: controls. (a) 2-plant far-in-isolation: is far findable alone?
(b) extreme dL: Ln=12 vs Lf up to 200. (c) input self-check of planted lengths."""
import subprocess, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from walk import walk, parse_footer
from extract import extract_stream
from q1 import make_P

D = os.path.dirname(__file__) or "."

def check_plant(base, p0, p1, p2, Ln, Lf):
    """Direct byte verification. Returns (far_len, near_len)."""
    fl = 0
    while base[p2+fl] == base[p0+fl]:
        fl += 1
    nl = 0
    if p1 is not None:
        while base[p2+nl] == base[p1+nl]:
            nl += 1
    return fl, nl

def enc_extract(fn, base):
    open(os.path.join(D, fn + ".bin"), "wb").write(bytes(base))
    r = subprocess.run(["./enc", fn + ".bin", fn + ".lz", "0xE05", "enc"],
                       capture_output=True, text=True, cwd=D)
    if "out=0" in r.stderr:
        return None, "encode-fail"
    enc = open(os.path.join(D, fn + ".lz"), "rb").read()
    blocks, tpos, ok, msg = walk(enc)
    if not ok or len(blocks) != 1 or blocks[0]['tag'] != 1:
        return None, f"walk:{msg}:nblocks={len(blocks)}"
    f = parse_footer(enc, blocks[0])
    if any(m == 2 for m in f['modes']):
        return None, f"huffman:{f['modes']}"
    try:
        allinfos, gout, recent = extract_stream(os.path.join(D, fn + ".lz"))
    except Exception as e:
        return None, f"extract:{e}"
    b, f2, infos, dbg = allinfos[0]
    if dbg['out'] != dbg['expect']:
        return None, f"imbalance:{dbg}"
    return (infos, f), None

print("== (a) far in isolation (2 plants, no competitor)")
for far in [1000, 2000, 5000, 20000, 100000]:
    p0, Lf, seed = 1000, 20, 31
    p2 = p0 + far
    N = p2 + Lf + 1 + 200
    base = bytearray(N)
    P = make_P(seed, Lf)
    base[p0:p0+Lf] = P; base[p0+Lf] = 0x11
    base[p2:p2+Lf] = P; base[p2+Lf] = 0x33
    fl, _ = check_plant(base, p0, None, p2, 0, Lf)
    infos_f, err = enc_extract(f"q2b_iso{far}", base)
    if err:
        print(f"  far={far}: input_farlen={fl} ERROR {err}")
        continue
    infos, f = infos_f
    q = [i for i in infos if i['match_pos'] == p2]
    if len(q) == 1:
        print(f"  far={far}: input_farlen={fl} -> mpos={p2} taken={q[0]['distance']} mlen={q[0]['match_len']} newd={q[0]['new_dist']} (expect {far})")
    else:
        print(f"  far={far}: input_farlen={fl} NOMPOS-{len(q)} all={[(i['match_pos'],i['match_len'],i['distance']) for i in infos]}")

print("== (b) extreme dL, Ln=12")
for Lf in [20, 32, 64, 100, 200]:
    near, far, Ln = 1000, 5000, 12
    p0 = 1000; p2 = p0 + far; p1 = p2 - near
    Plong = make_P(33, Lf + 4)
    N = p2 + Lf + 1 + 200
    base = bytearray(N)
    termB = (Plong[Ln] + 0x51) % 256 or 0x7E
    base[p0:p0+Lf] = Plong[:Lf]; base[p0+Lf] = 0x11
    base[p1:p1+Ln] = Plong[:Ln]; base[p1+Ln] = termB
    base[p2:p2+Lf] = Plong[:Lf]; base[p2+Lf] = 0x33
    fl, nl = check_plant(base, p0, p1, p2, Ln, Lf)
    infos_f, err = enc_extract(f"q2b_ext{far}-{Lf}", base)
    if err:
        print(f"  Lf={Lf}: infl={fl} innl={nl} ERROR {err}")
        continue
    infos, f = infos_f
    q = [i for i in infos if i['match_pos'] == p2]
    if len(q) == 1:
        v = "NEAR" if q[0]['distance'] == near else ("FAR" if q[0]['distance'] == far else q[0]['distance'])
        print(f"  Lf={Lf} dL={Lf-Ln}: infl={fl} innl={nl} -> {v} taken={q[0]['distance']} mlen={q[0]['match_len']}")
    else:
        print(f"  Lf={Lf} dL={Lf-Ln}: infl={fl} innl={nl} NOMPOS-{len(q)}")

print("== (c) fixed d1bit replacement (1900,2100), Ln=20")
sys.path.insert(0, D)
from q2 import run_case
for Lf in [20, 22, 26, 32, 44, 64]:
    r = run_case(1000, 1000+2100-1900, 1000+2100, 20, Lf, 21, f"fix1900-Lf{Lf}")
    if "err" in r:
        print(f"  Lf={Lf}: ERROR {r['err']} {r.get('detail')}")
    else:
        print(f"  Lf={Lf}: {r['verdict']} taken={r['taken']} mlen={r['mlen']} p1[{r['p1tok']}]")
