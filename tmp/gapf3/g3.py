# g3.py - driver: corpus gen + probe runs + own block parser + cell log.
import os, struct, subprocess, hashlib, random

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.join(HERE, "gapf3_probe")
CELLS = os.path.join(HERE, "cells")
LOG = None  # set per wave via setlog()

def setlog(path):
    global LOG
    LOG = open(path, "a", buffering=1)

def emit(s):
    print(s, flush=True)
    if LOG: LOG.write(s + "\n")

def u32(b, o): return struct.unpack_from("<I", b, o)[0]
def u16(b, o): return struct.unpack_from("<H", b, o)[0]

def walk(enc):
    # own block parser per 02-S2. returns dict or {"err":...}
    n = len(enc); pos = 0; blocks = []; ds_sum = 0
    while True:
        if pos >= n: return {"err": "no-term", "blocks": blocks}
        t = enc[pos]
        if t == 0xFF:
            ok = (pos == n - 1)
            return {"nblocks": len(blocks), "blocks": blocks, "ds_sum": ds_sum,
                    "term_ok": ok, "trail": n - 1 - pos}
        if t == 0x00:
            if pos + 5 > n: return {"err": "trunc-raw-hdr", "blocks": blocks}
            ds = u32(enc, pos + 1)
            blocks.append(("R", ds)); ds_sum += ds
            pos += 5 + ds
        elif t == 0x01:
            if pos + 9 > n: return {"err": "trunc-comp-hdr", "blocks": blocks}
            ds = u32(enc, pos + 1); bo = u16(enc, pos + 5); fo = u16(enc, pos + 7)
            f = {}
            if pos + fo + 10 <= n:
                f = {"flags": u16(enc, pos + fo), "tok": u16(enc, pos + fo + 2),
                     "len": u16(enc, pos + fo + 4), "lit": u16(enc, pos + fo + 6),
                     "dis": u16(enc, pos + fo + 8)}
            blocks.append(("C", ds, bo, fo, f)); ds_sum += ds
            pos += fo + 10
        else:
            return {"err": f"badtag-{t:02x}@{pos}", "blocks": blocks}

def run(algo, data, tag, mode="enc"):
    ib = os.path.join(CELLS, tag + ".bin")
    ob = os.path.join(CELLS, tag + ".lz")
    with open(ib, "wb") as f: f.write(data)
    r = subprocess.run([PROBE, mode, hex(algo), ib, ob],
                       capture_output=True, text=True, timeout=300)
    if r.returncode != 0:
        emit(f"CELL {tag} algo={algo:#x} PROBE-FAIL rc={r.returncode} {r.stderr.strip()[:120]}")
        return None
    d = {}
    for tok in r.stdout.replace("\n", " ").split():
        if "=" in tok:
            k, v = tok.split("=", 1)
            try: d[k] = int(v, 0)
            except ValueError: d[k] = v
    enc = b""
    if d.get("enc", 0) > 0:
        try: enc = open(ob, "rb").read()
        except FileNotFoundError: enc = b""
    w = walk(enc) if enc else {"err": "empty-enc"}
    rec = {"tag": tag, "algo": algo, "in": len(data), "enc": d.get("enc", -1),
           "dec": d.get("dec", -1), "mok": d.get("mok", -1), "walk": w,
           "state": {k: d[k] for k in ("esz", "pre30", "prec0", "post30", "postc0") if k in d}}
    return rec

def fmt(rec):
    w = rec["walk"]
    if "err" in w: ws = "WERR:" + w["err"]
    else:
        kinds = "".join(k[0] for k in w["blocks"])
        ws = f'nb={w["nblocks"]} kinds={kinds} dssum={w["ds_sum"]} term={int(w["term_ok"])}'
        for k in w["blocks"]:
            if k[0] == "C":
                f = k[4]
                ws += f' |C ds={k[1]} bo={k[2]} fo={k[3]} fl={f.get("flags",-1):#x} t={f.get("tok",-1)}/l={f.get("len",-1)}/L={f.get("lit",-1)}/d={f.get("dis",-1)}'
    s = f'CELL {rec["tag"]} a={rec["algo"]:#x} in={rec["in"]} enc={rec["enc"]} dec={rec["dec"]} mok={rec["mok"]} {ws}'
    if rec["state"]: s += " ST " + " ".join(f"{k}={v:#x}" if isinstance(v,int) else f"{k}={v}" for k,v in rec["state"].items())
    return s

def cell(algo, data, tag, mode="enc"):
    rec = run(algo, data, tag, mode)
    if rec is None: return None
    emit(fmt(rec))
    return rec

# --- corpus helpers ---
def rnd(n, seed):
    r = random.Random(seed)
    return bytes(r.randrange(256) for _ in range(n))

def kill1(data, pos):
    b = bytearray(data); b[pos] ^= 0xFF
    return bytes(b)
