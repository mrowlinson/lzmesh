#!/usr/bin/env python3
# run12a.py — 13 cells P-grid S40 TOTAL8192. Minimal. Checkpoint every 3 cells.
import os, random, struct, subprocess, sys, csv
BASE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(BASE, "work")
os.makedirs(WORK, exist_ok=True)
ENC = os.path.join(BASE, "enc")
LOG = os.path.join(BASE, "RUN12A.log")
CSV = os.path.join(BASE, "MEASURED12A.csv")
PS = [100,400,600,900,1250,1750,2250,2750,3250,3750,4500,5500,6500]
S, TOTAL = 40, 8192
PRED = {100:(1,8222,8182,"COMP"),400:(2,8227,8187,"COMP"),600:(2,8227,8187,"COMP"),
 900:(4,8229,8189,"COMP"),1250:(5,8230,8190,"COMP"),1750:(7,8232,8192,"COMP"),
 2250:(9,8234,8194,"RAW"),2750:(11,8236,8196,"RAW"),3250:(13,8238,8198,"RAW"),
 3750:(15,8240,8200,"RAW"),4500:(18,8243,8203,"RAW"),5500:(22,8247,8207,"RAW"),
 6500:(26,8251,8211,"RAW")}
def walk(b):
    pos, dec, nblk, first = 0, 0, 0, None
    n = len(b)
    while True:
        if pos >= n: return ("TRUNC", dec, nblk, first)
        tag = b[pos]
        if tag == 0xFF:
            ok = (pos == n-1)
            return ("OK" if ok else "TRAIL", dec, nblk, first)
        if first is None: first = tag
        nblk += 1
        if tag == 0x00:
            if pos+5 > n: return ("TRUNC", dec, nblk, first)
            rs = struct.unpack_from("<I", b, pos+1)[0]
            dec += rs; pos += 5+rs
        elif tag == 0x01:
            if pos+9 > n: return ("TRUNC", dec, nblk, first)
            rs = struct.unpack_from("<I", b, pos+1)[0]
            fo = struct.unpack_from("<H", b, pos+7)[0]
            dec += rs; pos += fo+10
        else: return ("BADTAG", dec, nblk, first)
        if nblk > 32: return ("MANY", dec, nblk, first)
log = open(LOG, "w")
log.write("run12a start TOTAL8192 S40 E05 seed400 fresh/cell\n"); log.flush()
rows = []
for i, P in enumerate(PS, 1):
    rng = random.Random(400)
    sea = bytes(rng.getrandbits(8) for _ in range(TOTAL))
    a = bytearray(sea); a[P:P+S] = b"\x41"*S
    binp = os.path.join(WORK, f"p{P}.bin"); lzp = os.path.join(WORK, f"p{P}.lz")
    open(binp, "wb").write(bytes(a))
    r = subprocess.run([ENC, binp, lzp], capture_output=True, text=True)
    if r.returncode != 0:
        log.write(f"P{P} ENC-FAIL rc={r.returncode} err={r.stderr.strip()}\n"); log.flush()
        rows.append((P, -1, "FAIL", 0, "", "")); continue
    elen = int(r.stdout.strip()); flen = os.path.getsize(lzp)
    assert elen == flen, (elen, flen)
    b = open(lzp, "rb").read()
    st, dec, nblk, first = walk(b)
    vok = "walkOK" if (st=="OK" and dec==TOTAL) else f"walk{st}/dec{dec}"
    verdict = "COMP" if first==0x01 else ("RAW" if first==0x00 else f"TAG{first}")
    Cmeas = elen+S if verdict=="COMP" else ""
    ppre, pC, pT2, pver = PRED[P]
    match = "HIT" if verdict==pver and (verdict=="RAW" or Cmeas==pC) else ("VERDIT-HIT" if verdict==pver else "MISS")
    # infer pre for COMP
    infe = ""
    if verdict=="COMP":
        if P >= 400: infe = f"pre{Cmeas-8225}"  # ln11 forced
        else:
            for ln in (7,11):
                pr = Cmeas-8214-ln
                if (ln==7 and P+pr<259) or (ln==11 and P+pr>=259): infe += f"pre{pr}/ln{ln} "
    log.write(f"P{P} len{elen} {verdict} C{Cmeas} nblk{nblk} {vok} pred{pver}/C{pC} {match} {infe}\n"); log.flush()
    rows.append((P, elen, verdict, Cmeas, vok, match))
    if i % 3 == 0:
        log.write(f"CHECKPOINT {i}/13 flushed\n"); log.flush()
with open(CSV, "w", newline="") as f:
    w = csv.writer(f); w.writerow(["P","len","verdict","Cmeas","walk","match"])
    w.writerows(rows)
log.write("run12a done 13/13\n"); log.close()
print(f"done 13 cells, log {LOG}")
for r in rows: print(r)
