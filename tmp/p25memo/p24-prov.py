#!/usr/bin/env python3
"""p24-memo provenance bed: run p24probe, byte-gate vs port_cli, join takes.

Outputs: prov.tsv (per-arm counters), prov.sum (human tables),
         prov-takes.tsv (takes x provenance).
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
CORPUS = os.path.join(WT, "port", "bench", "corpus")
PROBE = os.path.join(HERE, "p24probe")
CLI = os.path.join(HERE, "port_cli")

CLS = {0: "NONE", 1: "D_POS0", 2: "D_LAZYPRE", 3: "D_N2LIT", 4: "D_PEEK",
       5: "D_SKIP", 6: "D_TAKEM", 7: "D_DRAINPM", 8: "SPAN", 9: "FLOOD",
       10: "SKIPBACK", 11: "WIN2", 12: "G6DIR", 13: "G6SPAN", 14: "G6WIN",
       15: "G6PM"}

SEL = {"e00": "e00", "e01": "e01", "e05": "e05", "e09": "e09"}


def run(cmd, data, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    return subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, env=e)


def build_aux():
    INC = os.path.join(WT, "port", "include")
    cmd = ["cc", "-O2", "-std=c11", "-Wall", "-I", INC, "-o", CLI,
           os.path.join(WT, "port", "src", "lzmesh_enc.c"),
           os.path.join(WT, "port", "src", "lzmesh_dec.c"),
           os.path.join(WT, "port", "src", "port_cli.c")]
    print("CC port_cli", flush=True)
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode != 0:
        sys.exit("port_cli BUILD FAIL:\n" + p.stderr.decode()[-3000:])
    print("BUILT port_cli", flush=True)


def parse_count(path):
    st, hit, sfail, scan, duel, rd = {}, {}, {}, {}, None, {}
    for ln in open(path):
        f = ln.split()
        if f[0] == "st":
            st[int(f[1])] = int(f[2])
        elif f[0] == "rd":
            rd[int(f[1])] = int(f[2])
        elif f[0] == "hit":
            hit[(int(f[1]), int(f[2]))] = int(f[3])
        elif f[0] == "sfail":
            sfail[int(f[1])] = int(f[2])
        elif f[0] == "scan":
            scan[int(f[1])] = (int(f[2]), int(f[3]))
        elif f[0] == "duel":
            duel = tuple(int(x) for x in f[1:])
    return st, hit, sfail, scan, duel, rd


def parse_wins(path):
    # W pos leg cls q len dist relax -> dict pos -> list
    d = {}
    n = 0
    with open(path) as f:
        for ln in f:
            if not ln.startswith("W "):
                continue
            f_ = ln.split()
            pos = int(f_[1])
            d.setdefault(pos, []).append(
                (int(f_[2]), int(f_[3]), int(f_[4]), int(f_[5]),
                 int(f_[6]), int(f_[7])))
            n += 1
    return d, n


def join_liveness(path, takes):
    """Exact per-store liveness: stream S/R/C lines in log order.

    Returns (live, dead) dicts by class + span offset-bucket table.
    Span store at ins attributed to take with m <= ins < m+take.
    Buckets: off0, off1, off2-3, off4-7, off8-15, off16+, noroom(no take).
    """
    import bisect
    starts = sorted(m for (m, t, d, s) in takes)
    by_m = {m: t for (m, t, d, s) in takes}
    live = {}
    dead = {}
    spanbuck = {}
    pend = {}
    nS = nR = 0

    def settle(key, rec):
        cls = rec[0]
        if rec[2]:
            live[cls] = live.get(cls, 0) + 1
        else:
            dead[cls] = dead.get(cls, 0) + 1
        if cls in (8, 13):
            ins = rec[1]
            i = bisect.bisect_right(starts, ins) - 1
            b = "noroom"
            if i >= 0:
                m = starts[i]
                if ins < m + by_m[m]:
                    o = ins - m
                    b = ("off0" if o == 0 else "off1" if o == 1
                         else "off2-3" if o <= 3 else "off4-7" if o <= 7
                         else "off8-15" if o <= 15 else "off16+")
            k = (cls, b, "live" if rec[2] else "dead")
            spanbuck[k] = spanbuck.get(k, 0) + 1

    with open(path) as f:
        for ln in f:
            c = ln[0]
            if c == "S":
                # S table slot cls ins
                _, t, s, cls, ins = ln.split()
                key = (t, s)
                nS += 1
                if key in pend:
                    settle(key, pend[key])
                pend[key] = (int(cls), int(ins), False)
            elif c == "R":
                _, t, s = ln.split()
                nR += 1
                key = (t, s)
                if key in pend:
                    cls, ins, _ = pend[key]
                    pend[key] = (cls, ins, True)
            elif c == "C":
                for key, rec in pend.items():
                    settle(key, rec)
                pend = {}
    for key, rec in pend.items():
        settle(key, rec)
    return live, dead, spanbuck, nS, nR


def parse_takes(path):
    # M wtot wpre dist take sel -> list of (m, take, dist, sel)
    out = []
    for ln in open(path):
        f = ln.split()
        if f[0] == "M":
            wtot, wpre = int(f[1]), int(f[2])
            out.append((wtot + wpre, int(f[4]), int(f[3]), int(f[5])))
    return out


def one_arm(name, data, sel):
    tag = f"{name}-{sel}"
    cnt = os.path.join(HERE, f"cnt-{tag}.tsv")
    prv = os.path.join(HERE, f"prov-{tag}.tsv")
    dmp = os.path.join(HERE, f"dump-{tag}.tsv")
    for p in (cnt, prv, dmp):
        if os.path.exists(p):
            os.remove(p)
    a = run([CLI, "enc", SEL[sel]], data)
    assert a.returncode == 0, (tag, "cli", a.returncode,
                               a.stderr[:300])
    b = run([PROBE, "enc", SEL[sel]], data,
            env={"LZMESH_COUNT": cnt, "LZMESH_PROV": prv})
    assert b.returncode == 0, (tag, "probe", b.returncode,
                               b.stderr[:300])
    ident = (a.stdout == b.stdout)
    # takes via probe decoder dump
    d = run([PROBE, "dec", SEL[sel]], b.stdout,
            env={"LZMESH_DUMP": dmp})
    assert d.returncode == 0, (tag, "dec", d.returncode, d.stderr[:300])
    assert d.stdout == data, (tag, "roundtrip")
    st, hit, sfail, scan, duel, rd = parse_count(cnt)
    wins, nwin = parse_wins(prv)
    takes = parse_takes(dmp)
    live, dead, spanbuck, nS, nR = join_liveness(prv, takes)
    return {"tag": tag, "out": len(b.stdout), "ident": ident,
            "st": st, "hit": hit, "sfail": sfail, "scan": scan,
            "duel": duel, "wins": wins, "nwin": nwin, "takes": takes,
            "rd": rd, "live": live, "dead": dead, "spanbuck": spanbuck,
            "nS": nS, "nR": nR}


def main():
    build_aux()
    text = open(os.path.join(CORPUS, "text-256k.bin"), "rb").read()
    mixed = open(os.path.join(CORPUS, "mixed-128k.bin"), "rb").read()
    zeros = open(os.path.join(CORPUS, "zeros-64k.bin"), "rb").read()
    arms = [("text256k", text, "e09"), ("mixed128k", mixed, "e09"),
            ("zeros64k", zeros, "e09"), ("text256k", text, "e05"),
            ("mixed128k", mixed, "e05")]
    res = []
    for name, data, sel in arms:
        r = one_arm(name, data, sel)
        res.append(r)
        print(f"{r['tag']}: out={r['out']} ident={r['ident']} "
              f"wins={r['nwin']} takes={len(r['takes'])} duel={r['duel']}",
              flush=True)
    # ---- summary tables ----
    L = []
    L.append("GATE: p24probe==port_cli bytes " +
             "/".join("IDENT" if r["ident"] else "SPLIT"
                      for r in res))
    for r in res:
        L.append(f"===== {r['tag']} out={r['out']} =====")
        st, hit = r["st"], r["hit"]
        tot_st = sum(st.values())
        tot_hit = sum(hit.values())
        L.append(f"stores={tot_st} slotwins={tot_hit} "
                 f"w9={(r['duel'] or (0,) * 8)[6]}")
        L.append("cls stresses: " + " ".join(
            f"{CLS[c]}={st.get(c, 0)}" for c in range(16)
            if st.get(c, 0)))
        L.append("cls hits(h1/h2/h3): " + " | ".join(
            f"{CLS[c]}=" + "/".join(str(hit.get((c, l), 0))
                                    for l in (1, 2, 3))
            for c in range(16)
            if sum(hit.get((c, l), 0) for l in (1, 2, 3))))
        L.append(f"sfail h1/h2/h3 = "
                 f"{r['sfail'].get(1, 0)}/{r['sfail'].get(2, 0)}/{r['sfail'].get(3, 0)}")
        L.append("scan(last-block slots/ever-read): " + " | ".join(
            f"{CLS[c]}={s}/{rd}" for c, (s, rd) in sorted(r["scan"].items())
            if s))
        if r["duel"]:
            L.append("duel lazy/r0h/hh/r0w/hw/n2w/w9/skip = " +
                     "/".join(str(x) for x in r["duel"]))
        # takes x provenance
        tk = r["takes"]
        prov = {}
        rep_noslot = 0
        peek_served = 0
        cur_served = 0
        for (m, take, dist, sel_) in tk:
            wl = r["wins"].get(m, [])
            cur = [w for w in wl if w[5] == 0]
            if cur:
                # cur-query win decides (take first; dup queries rare)
                c = cur[0][1]
                prov[c] = prov.get(c, 0) + 1
                cur_served += 1
            elif wl:
                c = wl[0][1]
                prov[c] = prov.get(c, 0) + 1
                peek_served += 1
            else:
                rep_noslot += 1
        L.append(f"takes={len(tk)} cur-served={cur_served} "
                 f"peek-served={peek_served} no-slotwin(rep?)={rep_noslot}")
        L.append("takes-by-class: " + " ".join(
            f"{CLS[c]}={n}" for c, n in sorted(prov.items())))
        L.append(f"log S={r['nS']} R={r['nR']} (join-selfcheck vs "
                 f"stores={sum(r['st'].values())} reads={sum(r['rd'].values())})")
        L.append("reads-by-class: " + " ".join(
            f"{CLS[c]}={r['rd'].get(c, 0)}" for c in range(16)
            if r['rd'].get(c, 0)))
        L.append("LIVE/DEAD-by-class: " + " | ".join(
            f"{CLS[c]}={r['live'].get(c, 0)}/"
            f"{r['dead'].get(c, 0)}="
            f"{100.0 * r['live'].get(c, 0) / max(1, r['live'].get(c, 0) + r['dead'].get(c, 0)):.1f}%live"
            for c in range(16)
            if r['live'].get(c, 0) + r['dead'].get(c, 0)))
        sb = r["spanbuck"]
        if sb:
            L.append("span-live-by-offset: " + " | ".join(
                f"{CLS[c]}:{b}={sb.get((c, b, 'live'), 0)}/"
                f"{sb.get((c, b, 'dead'), 0)}"
                for c in (8, 13) for b in
                ("off0", "off1", "off2-3", "off4-7", "off8-15", "off16+",
                 "noroom")
                if sb.get((c, b, "live"), 0) + sb.get((c, b, "dead"), 0)))
    open(os.path.join(HERE, "prov.sum"), "w").write("\n".join(L) + "\n")
    print("\n".join(L), flush=True)


if __name__ == "__main__":
    sys.exit(main())
