#!/usr/bin/env python3
"""u7 Task2 TRACE step1: parse 29 R7R1 blobs + accepted-51B pool, simulate Q1/B1 gates.
Lane mirror fns copied from u6x_redrive/analyze.py (allowed u6x record)."""
import zipfile, os

CR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/"
R7 = CR + "tmp/fullbattery/round7/"
W = CR + "tmp/impldec/u7_work/"

def rd32(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)
def rd16(b, o): return b[o] | (b[o+1] << 8)

def walk_blocks(s):
    blocks, pos, n = [], 0, len(s)
    while True:
        if pos >= n: return None
        tag = s[pos]
        if tag == 0xFF: return blocks, pos
        if tag == 0x00:
            if n - pos < 5: return None
            ds = rd32(s, pos+1)
            blocks.append(("RAW", pos, ds, None, None))
            pos += 5 + ds
        elif tag == 0x01:
            if n - pos < 9: return None
            ds, bo, fo = rd32(s, pos+1), rd16(s, pos+5), rd16(s, pos+7)
            blocks.append(("COMP", pos, ds, bo, fo))
            pos += fo + 10
        else:
            return None

def lane_parse(bs):
    if len(bs) == 0: return None
    ib = bs[-1] >> 3
    if not (1 <= ib <= 23): return None
    idx_size = max(4, (7*ib + 12) >> 3)
    if not (len(bs) > idx_size): return None
    payload = len(bs) - idx_size
    index = bs[payload:]
    fields = []
    for f in range(7):
        v = 0
        for b in range(ib):
            bit_idx = f*ib + b
            if bit_idx // 8 >= idx_size: return None
            bv = (index[bit_idx // 8] >> (bit_idx % 8)) & 1
            v |= bv << b
        fields.append(v)
    starts, acc = [], 0
    for f in fields:
        if acc > payload: return None
        starts.append(acc); acc += f
    if acc > payload: return None
    starts.append(acc)
    if any(s > payload for s in starts): return None
    lanes = [(starts[i], fields[i]) for i in range(7)]
    lanes.append((starts[7], payload - starts[7]))
    return lanes, ib

def q1_shape(lanes):
    l0 = lanes[0][1]; rest = [l for _, l in lanes[1:]]
    if l0 == 10 and all(r == 2 for r in rest): return "51B"
    if l0 == 11 and all(r == 3 for r in rest): return "59B"
    if l0 == 13 and all(r == 5 for r in rest): return "75B"
    return None

def pow2(x): return x != 0 and (x & (x-1)) == 0

def sim_q1(lanes, bs, dc, any_huf):
    """Mirror lz_u6v_q1_gate L495-734. Returns (verdict, leg)."""
    if any_huf == 0 or dc != 0: return ("SKIP", "nohuf/dc")
    L = [ln for _, ln in lanes]
    is51 = (L[0] == 10 and all(r == 2 for r in L[1:]))
    is59 = (not is51 and L[0] == 11 and all(r == 3 for r in L[1:]))
    is75 = (not is51 and not is59 and L[0] == 13 and all(r == 5 for r in L[1:]))
    if not (is51 or is59 or is75): return ("SKIP", "noshape")
    P = [bytes(bs[st:st+ln]) for st, ln in lanes]
    if is51:
        if len(P[0]) < 7: return ("SKIP", "51-short")
        b4, b5, b6 = P[0][4], P[0][5], P[0][6]
        sig = (b4 != 0 and b4 % 2 == 0) and b5 == 0 and pow2(b6)
        if not sig:
            if len(P[0]) < 9: return ("SKIP", "51-key-short")
            b0, b8 = P[0][0], P[0][8]
            inkey = (b0 == 0x09 and b4 == 0x02 and b6 == 0x00 and b8 == 0x02
                     and b5 in (0x00, 0x04, 0x08))
            if not inkey: return ("SKIP", "51-outofkey")
            nn = 0
            for k in range(1, 8):
                if len(P[k]) == 0: return ("SKIP", "51-key-empty")
                tag = P[k][0] & 3
                if tag == 3: return ("FAIL", "51-key-tag11")
                if tag in (1, 2): nn += 1
            return ("FAIL", "51-key-N!=1") if nn != 1 else ("OK", "51-key-N1")
    if is59:
        if len(P[0]) < 7: return ("SKIP", "59-short")
        if not (P[0][4] == 0x04 and P[0][5] == 0x02 and P[0][6] == 0x00):
            return ("SKIP", "59-ctx")
    if is75:
        if len(P[0]) < 7: return ("SKIP", "75-short")
        if not (P[0][4] == 0x12 and P[0][5] == 0x00 and P[0][6] == 0x00):
            return ("SKIP", "75-ctx")
    want = 1 if is51 else 2
    tags = {}
    nact = 0
    for k in range(1, 8):
        if len(P[k]) == 0: return ("FAIL", "N-empty")
        tag = P[k][0] & 3
        tags[k] = tag
        if tag == 3: return ("FAIL", "N-tag11")
        if tag in (1, 2): nact += 1
    if nact != want: return ("FAIL", f"N-{nact}-want{want}")
    if not is51: return ("OK", "59/75-Nok")
    tflag = 0
    for k in range(1, 8):
        if tags[k] != 0: continue
        if (P[k][0] & 4) != 0:
            tflag = 1
            break
    if len(P[0]) != 10: return ("FAIL", "L0-len")
    b0, b1, b2, b3, b4, b5, b6, b7, b8 = P[0][0], P[0][1], P[0][2], P[0][3], P[0][4], P[0][5], P[0][6], P[0][7], P[0][8]
    if b0 not in (0x09, 0x91): return ("FAIL", "A-b0")
    if not (b1 == 0 and b2 == 0 and b3 == 0 and b5 == 0 and b7 == 0): return ("FAIL", "A-zero")
    if not pow2(b6): return ("FAIL", "A-b6")
    if b4 == 0 or b4 % 2 == 1: return ("FAIL", "A-b4")
    if tflag and not pow2(b4): return ("FAIL", "A-b4T")
    if b8 == 0: return ("FAIL", "A-b8z")
    lo8 = b8 & 0x0F
    if tflag:
        if lo8 not in (0x1, 0x2, 0x4, 0xA, 0xC): return ("FAIL", "A-lo8T")
    else:
        if lo8 not in (0x2, 0x3, 0x4, 0x5, 0x9, 0xA, 0xC): return ("FAIL", "A-lo8")
    return ("OK", "full-ok")

def sim_b1(ds, blk, bo, fo, modes, cnt):
    """Mirror lz_u6v_b1_gate L747-822 (is_first=1). Returns (verdict, leg)."""
    if fo != bo or bo < 9: return ("SKIP", "shape")
    for i in range(4):
        if ((modes >> (3*i)) & 7) == 2: return ("SKIP", "huf")
    if cnt[3] != 0: return ("SKIP", "dc")
    for i in range(4):
        if ((modes >> (3*i)) & 7) != 0: return ("SKIP", "modes")
    if cnt[0] != 1: return ("SKIP", "tc")
    br_len = bo - 9
    if br_len < 3 or ds < 4: return ("SKIP", "br")
    tok = blk[10]
    if (tok & 0xE0) != 0xC0 or (tok & 7) == 7: return ("SKIP", "tok")
    if blk[11] != 0xFF: lval = blk[11]
    else:
        if br_len < 5: return ("FAIL", "L-ffshort")
        lval = blk[12] | (blk[13] << 8)
    lo = ds - 4
    hi = ((ds + 31) & ~31) - 4
    if lval < lo or lval > hi: return ("FAIL", f"L-{lval}-out[{lo},{hi}]")
    return ("OK", "L-in")

def parse_blob(blob):
    w = walk_blocks(blob)
    if w is None: return {"walk": "FAIL"}
    blocks, end = w
    comp = [b for b in blocks if b[0] == "COMP"]
    if len(comp) != 1: return {"walk": "multi", "blocks": blocks}
    _, pos, ds, bo, fo = comp[0]
    blk = blob[pos:pos+fo+10]
    modes = rd16(blk, fo); cnt = [rd16(blk, fo+2+2*i) for i in range(4)]
    dc = cnt[3]
    any_huf = any(((modes >> (3*i)) & 7) == 2 for i in range(4))
    bs = blk[bo:fo]
    lp = lane_parse(bs)
    if lp is None:
        return {"ds": ds, "bo": bo, "fo": fo, "modes": modes, "cnt": cnt,
                "lanes": "PARSE-FAIL"}
    lanes, ib = lp
    shape = q1_shape(lanes)
    q1 = sim_q1(lanes, bs, dc, any_huf)
    b1 = sim_b1(ds, blk, bo, fo, modes, cnt)
    P0 = bytes(bs[lanes[0][0]:lanes[0][0]+lanes[0][1]])
    heads = [bs[st] if ln > 0 else None for st, ln in lanes]
    tags = [(h & 3) if h is not None else None for h in heads[1:]]
    nact = sum(1 for t in tags if t in (1, 2))
    return {"ds": ds, "bo": bo, "fo": fo, "modes": modes, "cnt": cnt, "dc": dc,
            "huf": any_huf, "shape": shape, "q1": q1, "b1": b1, "L0": P0.hex(),
            "N": nact, "tags": tags, "ib": ib,
            "hdr12": blob[:12].hex()}

if __name__ == "__main__":
  rows = []
  for ln in open(R7 + "dec_triage.log"):
    p = ln.split()
    if len(p) >= 7 and p[1] == "0xe00" and p[2].startswith("n="):
        rows.append((p[0], int(p[2][2:])))
  refused_ids = set(r[0] for r in rows)

  print("=== 29 REFUSED ===")
  for iid, n in rows:
    blob = open(W + f"r7r1/{iid}.bin", "rb").read()
    d = parse_blob(blob)
    print(f"{iid} n={n} ds={d.get('ds')} bo={d.get('bo')} fo={d.get('fo')} "
          f"modes={d.get('modes'):#06x} cnt={d.get('cnt')} huf={d.get('huf')} "
          f"shape={d.get('shape')} N={d.get('N')} tags={d.get('tags')} "
          f"L0={d.get('L0')} Q1={d.get('q1')} B1={d.get('b1')}")

  # accepted pool: all e00.zip entries with uncompressed size 51, tag 01, minus 29
  z = zipfile.ZipFile(CR + "tmp/oraclecache/e00.zip")
  acc = []
  for zi in z.infolist():
    if zi.file_size != 51: continue
    iid = zi.filename.replace(".e00.bin", "")
    if iid in refused_ids: continue
    blob = z.read(zi.filename)
    if blob[:1] != b"\x01": continue
    acc.append((iid, blob))
  print(f"=== ACCEPTED 51B-COMP pool: {len(acc)} (expect 352) ===")
  os.makedirs(W + "acc51", exist_ok=True)
  from collections import Counter
  c = Counter()
  for iid, blob in acc:
    open(W + f"acc51/{iid}.bin", "wb").write(blob)
    d = parse_blob(blob)
    c[(d.get("shape"), d.get("q1"), d.get("b1"))] += 1
  for k, v in sorted(c.items(), key=lambda kv: -kv[1])[:15]:
    print(f"  {v}x shape={k[0]} Q1={k[1]} B1={k[2]}")
