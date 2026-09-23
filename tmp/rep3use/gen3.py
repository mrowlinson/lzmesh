#!/usr/bin/env python3
"""gen3.py — build rep-buffer forcing inputs. Writes only in tmp/rep3use."""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.join(HERE, "probe3")

TAIL2 = bytes(range(0x50, 0x60))  # 16B 0x50-5F

def base_bytes(n, exclude=set(TAIL2) | {0x99}):
    out = []
    v = 0
    while len(out) < n and v < 256:
        if v not in exclude:
            out.append(v)
        v += 1
    if len(out) < n:
        # extend with two-byte unique combos? for now wrap with high range
        # use 0x100+? can't, bytes only 0-255. Reuse with offset to keep no 4-repeat?
        # fallback: continue cycling but avoid 4-runs by skipping
        v = 0
        while len(out) < n:
            if v not in exclude:
                out.append(v)
            v = (v + 1) % 256
            if len(out) > 500:
                break
    return bytes(out[:n])

def build_depth(Dt, setup_order, Ltest, base_len=100, Lsetup=12, sep=b"\x99", tail=TAIL2):
    """setup_order: list of 4 dists, first=oldest(slot3). Returns input bytes."""
    buf = bytearray(base_bytes(base_len))
    # setups
    for Di in setup_order:
        pos = len(buf)
        src = pos - Di
        assert src >= 0, f"Di {Di} beyond start pos {pos}"
        # copy Lsetup bytes (allow overlap: byte-by-byte like match copy)
        for k in range(Lsetup):
            buf.append(buf[src + k])
        buf.extend(sep[:1])  # 1 sep byte
    # test: 1 lit sep? Prior 2A used lit1. Add 1 unique sep before test copy? Use 0x98 (disjoint from base? base excludes 0x99 only, includes 0x98 — need disjoint)
    # For lit1, need 1 lit byte before match. Use 0x97 (check disjoint: base includes it, but single byte okay)
    # Actually to force lit1, place 1 byte that doesn't extend match backward. Use tail-adjacent? Use 0x9A.
    # Let's place 1 byte 0x9A before test.
    buf.append(0x9A)
    pos = len(buf)
    src = pos - Dt
    assert src >= 0
    for k in range(Ltest):
        # overlap-safe
        buf.append(buf[src + k])
    buf.extend(tail)
    return bytes(buf)

def enc_parse(data, alg=0xE05, tag="t"):
    inf = os.path.join(HERE, f"in_{tag}.bin")
    outf = os.path.join(HERE, f"enc_{tag}.bin")
    open(inf, "wb").write(data)
    r = subprocess.run([PROBE, "enc", hex(alg), inf, outf], capture_output=True, text=True)
    # print(r.stdout, r.stderr)
    import parse3 as P
    try:
        fdata, blocks, out, recent = P.replay_stream(outf)
    except Exception as e:
        return {"ok": False, "err": f"parse: {e}", "probe": r.stdout + r.stderr, "enc_len": 0}
    # verify round-trip
    rt = (out == data)
    return {"ok": True, "probe": r.stdout, "blocks": blocks, "out": out, "rt": rt, "enc_len": len(fdata), "fdata": fdata}

def describe(tag, res):
    if not res["ok"]:
        print(f"[{tag}] FAIL {res['err']} {res.get('probe','')}")
        return
    print(f"[{tag}] enc={res['enc_len']} rt={res['rt']} probe={res['probe'].strip()}")
    for i, b in enumerate(res["blocks"]):
        if b["type"] != "COMP":
            print(f"  blk{i} {b['type']}")
            continue
        print(f"  blk{i} COMP ds={b['ds']} modes={b['modes']} tc={b['tc']} lc={b['lc']} litc={b['litc']} dc={b['dc']}")
        if b["toks"] is None:
            print("   HUFFMAN, skip")
            continue
        print(f"   toks={' '.join(f'{x:02x}' for x in b['toks'])}")
        print(f"   dists={b['dists']} dsyms={b['dsyms']} sfx={b['suffixes']}")
        print(f"   replay={b.get('replay_ok')} {b.get('replay_msg')} trace={b.get('trace')}")

if __name__ == "__main__":
    # smoke: Dt=20 setup [20,24,28,32]? No, need slot3=Dt. For Dt=20, setup [20,24,28,32] -> recent [32,28,24,20] slot3=20. Try Ltest=4.
    for Dt, order in [
        (20, [20, 24, 28, 32]),
        (8, [8, 20, 24, 32]),
        (28, [28, 20, 24, 32]),
    ]:
        for L in [4, 8]:
            data = build_depth(Dt, order, L)
            res = enc_parse(data, tag=f"D{Dt}L{L}")
            describe(f"D{Dt}L{L} base100 Ls12", res)
