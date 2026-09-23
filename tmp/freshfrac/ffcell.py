#!/usr/bin/env python3
"""ffcell.py — single (L,d) fresh-match cell driver. Local tmp only."""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FFENC = os.path.join(HERE, "ffenc")
sys.path.insert(0, HERE)
import ffparse as P

K = 400  # 'A' run prefix


def mkcell(L, d):
    assert 1 <= d <= 256
    assert 1 <= L <= 64
    head = bytes(0x80 + (i % 64) for i in range(d))
    match = bytes(head[i % d] for i in range(L))
    a = b"A" * K + bytes([0x00]) + head + match + bytes([0x01]) + b"B" * 10
    # control: match region replaced by distinct bytes 0xC0..
    ctl = bytes(0xC0 + (i % 32) for i in range(L))
    b = b"A" * K + bytes([0x00]) + head + ctl + bytes([0x01]) + b"B" * 10
    test_p = K + 1 + d
    return a, b, test_p


def run_enc(sel, data, tag):
    inp = os.path.join(HERE, f"_t_{tag}.bin")
    outp = os.path.join(HERE, f"_t_{tag}.lz")
    open(inp, "wb").write(data)
    r = subprocess.run([FFENC, "auto", "enc", sel, inp, outp],
                       capture_output=True, text=True)
    enc = open(outp, "rb").read() if os.path.exists(outp) else b""
    return r.stdout.strip(), enc


def run_dec(sel, enc, cap, tag):
    inp = os.path.join(HERE, f"_t_{tag}.lz")
    outp = os.path.join(HERE, f"_t_{tag}.dec")
    open(inp, "wb").write(enc)
    r = subprocess.run([FFENC, "auto", "dec", sel, inp, outp, str(cap)],
                       capture_output=True, text=True)
    dec = open(outp, "rb").read() if os.path.exists(outp) else b""
    return r.stdout.strip(), dec


def analyze(sel, L, d):
    a, b, test_p = mkcell(L, d)
    sa, ea = run_enc(sel, a, f"a_{L}_{d}")
    sb, eb = run_enc(sel, b, f"b_{L}_{d}")
    # roundtrip checks
    _, da = run_dec(sel, ea, len(a), f"a_{L}_{d}")
    _, db = run_dec(sel, eb, len(b), f"b_{L}_{d}")
    oka = (da == a)
    okb = (db == b)
    out = {"sel": sel, "L": L, "d": d, "n": len(a), "test_p": test_p,
           "enca": len(ea), "encb": len(eb), "delta": len(ea) - len(eb),
           "rt_a": oka, "rt_b": okb}
    for key, enc in (("a", ea), ("b", eb)):
        blocks, epos, err = P.walk(enc)
        j = {"walk_err": err, "end": epos, "nblocks": len(blocks),
             "tags": [x["tag"] for x in blocks]}
        if err is None and len(blocks) == 1 and blocks[0]["tag"] == 1:
            pb = P.parse_comp(enc, blocks[0])
            j["pb"] = {k: pb[k] for k in
                       ("flags", "tokc", "lenc", "litc", "distc", "modes",
                        "br_used", "br_len", "ok", "err")}
            j["bs_len"] = len(pb["bitstream"])
            for nm in ("tok", "len", "dist", "lit"):
                v = pb["streams"].get(nm)
                j[nm] = None if v is None else bytes(v).hex(" ")
            rows, info = P.replay_tokens(pb, 0)
            j["replay_ok"] = info.get("ok")
            j["replay_err"] = info.get("err")
            j["replay_info"] = {k: info.get(k) for k in
                                ("lit_used", "len_used", "len_total",
                                 "dist_used", "distc", "litc", "out_end",
                                 "expect_end")}
            j["rows"] = rows
        out[key] = j
    # verdict for A: does any token match_start==test_p?
    va = out["a"]
    verdict = "OPEN"
    det = ""
    if va.get("walk_err") is None and va.get("rows"):
        hit = [r for r in va["rows"] if r["match_start"] == test_p]
        cov = [r for r in va["rows"]
               if r["lit_start"] <= test_p < r["lit_start"] + r["lit_run"]]
        if hit:
            r0 = hit[0]
            verdict = ("MATCH" if r0["match_len"] == L
                       else f"MATCH-LEN{r0['match_len']}")
            det = (f"tok{i}:byte{r0['tok']:02x}" for i in [r0["i"]])
            det = ";".join(
                [f"tok{r0['i']}={r0['tok']:02x} new={r0['new']} "
                 f"rep={r0['rep']} lr={r0['lit_run']} ml={r0['match_len']}"])
        elif cov:
            r0 = cov[0]
            verdict = "LITERALS"
            det = (f"tok{r0['i']}={r0['tok']:02x} covers test_p in lit_run "
                   f"{r0['lit_run']}")
        else:
            # test_p inside a match body (not at start)?
            for r0 in va["rows"]:
                if r0["match_start"] < test_p < r0["match_start"] + r0[
                        "match_len"]:
                    verdict = f"IN-MATCH-tok{r0['i']}"
                    det = f"ml={r0['match_len']}"
                    break
    elif va.get("tags") == [0]:
        verdict = "RAW-BLOCK"
    out["verdict"] = verdict
    out["detail"] = det
    return out


def fmt_cell(o):
    a = o["a"]
    lines = []
    lines.append(
        f"L={o['L']} d={o['d']} sel={o['sel']} n={o['n']} test_p={o['test_p']} "
        f"enca={o['enca']} encb={o['encb']} delta={o['delta']:+d} "
        f"rt={int(o['rt_a'])}{int(o['rt_b'])} verdict={o['verdict']} "
        f"{o['detail']}")
    if "pb" in a:
        lines.append(
            f"  A: flags=0x{a['pb']['flags']:04x} modes={a['pb']['modes']} "
            f"tok={a['pb']['tokc']} len={a['pb']['lenc']} lit={a['pb']['litc']} "
            f"dist={a['pb']['distc']} bs={a['bs_len']} "
            f"replay={a['replay_ok']}/{a['replay_err']} info={a['replay_info']}")
        lines.append(f"  A toks: {a['tok']}")
        lines.append(f"  A lens: {a['len']}")
        lines.append(f"  A dists: {a['dist']}")
        if a["rows"]:
            for r in a["rows"]:
                lines.append(
                    f"    tok{r['i']}={r['tok']:02x} new={r['new']} "
                    f"rep={r['rep']} lr={r['lit_run']} ml={r['match_len']} "
                    f"lit@{r['lit_start']} mat@{r['match_start']}")
    else:
        lines.append(f"  A: tags={a.get('tags')} walk={a.get('walk_err')}")
    b = o["b"]
    if "pb" in b:
        lines.append(
            f"  B: flags=0x{b['pb']['flags']:04x} modes={b['pb']['modes']} "
            f"tok={b['pb']['tokc']} len={b['pb']['lenc']} lit={b['pb']['litc']} "
            f"dist={b['pb']['distc']} bs={b['bs_len']}")
        lines.append(f"  B toks: {b['tok']}")
    return "\n".join(lines)


if __name__ == "__main__":
    sel = sys.argv[1] if len(sys.argv) > 1 else "0xE05"
    L = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    d = int(sys.argv[3]) if len(sys.argv) > 3 else 32
    o = analyze(sel, L, d)
    print(fmt_cell(o))
