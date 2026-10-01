#!/usr/bin/env python3
"""p23-memo Q1: lazy-cutoff trap grid (oracle vs port, decode-census read).

Trap: prefix P=65536 rand; at p=P a match of EXACT len L_now at dist 2000;
at p+1 a match of EXACT len L_next=L_now+delta at dist 2000 (same source
region R, same dist, shared suffix tail). Encode e09 both sides (black-box),
decode-dump takes via p23probe (LZMESH_DUMP), classify at p/p+1:
  HOLD (M@p len==L_now) / FLIP (no M@p, M@p+1 len==L_next, p uncovered)
  / LIT2 (neither, p uncovered) / R-ROUTE (p inside stored block)
  / INVALID (p covered by earlier take, or take len off-design).
Retry prefix seeds until port side controlled (max K). Oracle side read as-is.
Rep-row: primer match at dist 2000 sets recent=2000 (verified in dump).
"""
import os, random, struct, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PORT_CLI = os.path.join(HERE, "port_cli")
ORACLE = os.path.join(HERE, "oracle_probe")
PROBE = os.path.join(HERE, "p23probe")
OUT = os.path.join(HERE, "trap.tsv")

P0 = 131072  # trap base position (mid-text); scanned by k*37
D = 2000
K = 24
TEXT = None


def gettext():
    global TEXT
    if TEXT is None:
        with open(os.path.join(HERE, "..", "..", "port", "bench",
                               "corpus", "text-256k.bin"), "rb") as f:
            TEXT = f.read()
    return TEXT


def run(cmd, data, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, env=e)
    return p


def walk(buf):
    """Return list of (tag, ds, start_out, len_out)."""
    blocks = []
    pos = 0
    n = len(buf)
    while True:
        assert pos < n, "trunc"
        t = buf[pos]
        if t == 0xFF:
            assert pos + 1 == n, "trailing"
            return blocks
        if t == 0x00:
            ds = struct.unpack("<I", buf[pos+1:pos+5])[0]
            blocks.append(("R", ds, pos, 5 + ds))
            pos += 5 + ds
        elif t == 0x01:
            ds, bo, fo = struct.unpack("<IHH", buf[pos+1:pos+9])
            blocks.append(("C", ds, pos, fo + 10))
            pos += fo + 10
        else:
            raise AssertionError(f"badtag {t:02x}")


def block_at(blocks, p):
    off = 0
    for tag, ds, _, _ in blocks:
        if off <= p < off + ds:
            return tag
        off += ds
    return "?"


def dump_takes(blob, tag):
    df = os.path.join(HERE, f"dump-{tag}.tmp")
    c = run([PROBE, "dec", "e09"], blob, env={"LZMESH_DUMP": df})
    assert c.returncode == 0, f"dump-dec {tag} rc={c.returncode}"
    ms = []
    for line in open(df):
        if line.startswith("M "):
            _, wtot, wpre, d, take, sel = line.split()
            ms.append((int(wtot) + int(wpre), int(d), int(take), int(sel)))
    os.remove(df)
    return c.stdout, ms


D0 = 2000  # p-match dist; D1 below same sb class (1024,2048]
D1 = 1500  # p+1-match dist


def build_trap(k, lnow, delta, rep_primer=False):
    base = gettext()
    p = P0 + k * 37
    rng = random.Random(1000 + k)
    lnext = lnow + delta
    # S0/S1: independent random sources; overlap forces S1[0:lnow-1]=S0[1:lnow]
    S0 = bytearray(rng.randrange(256) for _ in range(lnow + 1))
    S1 = bytearray(lnow + delta + 1)
    S1[0:lnow - 1] = S0[1:lnow]
    S1[lnow - 1] = (S0[lnow] + 1) & 0xFF  # p breaker: inside p+1 span, != S0 cont
    for j in range(lnow, lnext + 1):
        S1[j] = rng.randrange(256)
    buf = bytearray(base)
    buf[p - D0:p - D0 + lnow + 1] = S0
    buf[p + 1 - D1:p + 1 - D1 + lnext + 1] = S1
    buf[p:p + lnow] = S0[0:lnow]
    buf[p + 1:p + 1 + lnext] = S1[0:lnext]
    buf[p + 1 + lnext] = (S1[lnext] + 1) & 0xFF  # p+1 breaker
    assert buf[p + lnow] == S1[lnow - 1] and buf[p + lnow] != S0[lnow]
    # implant-integrity: matches present and capped vs their sources
    assert bytes(buf[p:p + lnow]) == bytes(buf[p - D0:p - D0 + lnow])
    assert bytes(buf[p + 1:p + 1 + lnext]) == bytes(buf[p + 1 - D1:p + 1 - D1 + lnext])
    if rep_primer:
        # primer: 6B match at dist D1 ending at p-2 (sets recent=D1 if taken)
        psrc = p - 7 - D1
        buf[p - 7:p - 1] = bytes(buf[psrc:psrc + 6])
    data = bytes(buf)
    return data, p, lnext


def classify(ms, p, lnow, lnext):
    mat_p = [m for m in ms if m[0] == p]
    mat_p1 = [m for m in ms if m[0] == p + 1]
    cover = [m for m in ms if m[0] < p < m[0] + m[2]]
    if cover:
        m = cover[0]
        return f"INVALID-covered@{m[0]}+{m[2]}", ""
    if mat_p:
        m = mat_p[0]
        if m[1] == D0 and m[2] == lnow:
            return "HOLD", f"d={m[1]} take={m[2]} sel={m[3]}"
        return f"OTHER-M@{p}d{m[1]}t{m[2]}s{m[3]}", ""
    if mat_p1:
        m = mat_p1[0]
        if m[1] == D1 and m[2] == lnext:
            return "FLIP", f"d={m[1]} take={m[2]} sel={m[3]}"
        return f"OTHER-M@{p+1}d{m[1]}t{m[2]}s{m[3]}", ""
    return "LIT2", ""


def enc_side(cli, data):
    p = run([cli, "enc", "e09"], data)
    assert p.returncode == 0, f"enc rc={p.returncode}"
    return p.stdout


def run_cell(lnow, delta, rep=False):
    lnext = lnow + delta
    for k in range(K):
        data, p, _ = build_trap(k, lnow, delta, rep)
        po = enc_side(PORT_CLI, data)
        pdec, pms = dump_takes(po, "p")
        assert pdec == data, "port roundtrip"
        pv, pdet = classify(pms, p, lnow, lnext)
        if pv.startswith("INVALID") or pv.startswith("OTHER"):
            continue
        pt = block_at(walk(po), p)
        if pt == "R":
            continue  # want parsed region; retry
        # port controlled in C; confirm oracle side
        oo = enc_side(ORACLE, data)
        odec, oms = dump_takes(oo, "o")
        assert odec == data, "oracle roundtrip"
        ot = block_at(walk(oo), p)
        ov, odet = classify(oms, p, lnow, lnext)
        if ot == "R" and not ov.startswith("INVALID"):
            ov = "R-ROUTE"
        repnote = ""
        if rep:
            prior = [m for m in pms if m[0] + m[2] <= p]
            plast = prior[-1] if prior else None
            repnote = ("recent-dist=%s" % plast[1]) if plast else "recent-none"
        return {"seed": k, "tries": k + 1, "pos": p, "port": pv,
                "pdet": pdet, "or": ov, "odet": odet, "ptag": pt,
                "otag": ot, "plen": len(po), "olen": len(oo), "rep": repnote}
    return {"seed": -1, "tries": K, "pos": -1, "port": "NO-CONTROL",
            "pdet": "", "or": "?", "odet": "", "ptag": "?", "otag": "?",
            "plen": 0, "olen": 0, "rep": ""}


def main():
    grid_l = [3, 4, 5, 6, 8, 12, 16, 24, 32, 48, 64]
    grid_d = [2, 8, 32]
    fh = open(OUT, "w")
    fh.write("lnow\tdelta\trep\ttries\tseed\tpos\tport\tpdet\torac\todet\tptag\totag\tplen\tolen\trepnote\n")
    print("lnow delta rep tries seed pos port orac ptag otag", flush=True)
    for lnow in grid_l:
        for delta in grid_d:
            r = run_cell(lnow, delta, False)
            fh.write(f"{lnow}\t{delta}\t0\t{r['tries']}\t{r['seed']}\t{r['pos']}\t{r['port']}\t{r['pdet']}\t{r['or']}\t{r['odet']}\t{r['ptag']}\t{r['otag']}\t{r['plen']}\t{r['olen']}\t{r['rep']}\n")
            fh.flush()
            print(f"{lnow} {delta} 0 {r['tries']} {r['seed']} {r['pos']} {r['port']} {r['or']} {r['ptag']} {r['otag']} {r['pdet']} {r['odet']}", flush=True)
    for lnow in [4, 8, 16, 32]:
        r = run_cell(lnow, 8, True)
        fh.write(f"{lnow}\t8\t1\t{r['tries']}\t{r['seed']}\t{r['pos']}\t{r['port']}\t{r['pdet']}\t{r['or']}\t{r['odet']}\t{r['ptag']}\t{r['otag']}\t{r['plen']}\t{r['olen']}\t{r['rep']}\n")
        fh.flush()
        print(f"{lnow} 8 1 {r['tries']} {r['seed']} {r['pos']} {r['port']} {r['or']} {r['ptag']} {r['otag']} {r['pdet']} {r['odet']} {r['rep']}", flush=True)
    fh.close()
    print("WROTE " + OUT, flush=True)


if __name__ == "__main__":
    sys.exit(main())
