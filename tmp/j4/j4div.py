#!/usr/bin/env python3
"""J4: first-divergence on rescore-i e05 slice, merged-I base. black-box only."""
import json, struct, subprocess, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/lzmesh-cleanroom/tmp/i4")
from takedec2 import decode_takes
R = "/Users/mrowlinson/Projects/lzmesh-cleanroom"
OP = [R + "/tmp/portrepo/oracle_probe", "enc"]
PP = [R + "/tmp/wt-j4/port/port_cli", "enc"]
FIND = R + "/tmp/byteexact/rescore-i/findings.jsonl"
VDIR = R + "/tmp/byteexact/rescore-i/vectors"

def enc(cli, sel, data):
    p = subprocess.run(cli + [sel], input=data, capture_output=True, timeout=180)
    return p.returncode, p.stdout

def hdr(b):
    d = {"len": len(b), "tag": b[0] if b else None}
    if len(b) >= 9:
        d["ds"], d["bo"], d["fo"] = struct.unpack_from("<IHH", b, 1)
        try:
            if b[0] == 1:
                d["single"] = (d["fo"] + 11 == len(b))
            else:
                d["single"] = (len(b) == d["ds"] + 6)
        except Exception as e:
            d["decerr"] = str(e)
    return d

def abspos(takes):
    out = []
    cpos = 1
    for (run, mlen, d, is_new, slot) in takes:
        if is_new == 2:
            break
        cpos += run
        out.append((cpos, mlen, d, is_new, slot))
        cpos += mlen
    return out

def main():
    only = sys.argv[1] if len(sys.argv) > 1 else "all19"
    rows = [json.loads(l) for l in open(FIND)]
    e05 = [r for r in rows if r["selector"] == "0xe05" and r["bucket"] == "ENC_DIFF"]
    names19 = [
        # T3 8 known
        "s11-n57-alphabet", "s05-n16384-textlike", "s01-n127-alphabet",
        "s04-n9999-alphabet", "s06-n128-alphabet", "s10-n1000-alphabet",
        "s14-n4096-textlike", "s11-n513-alphabet",
        # R0 3
        "s05-n1025-sparse", "s07-n9999-sparse", "s09-n4096-sparse",
        # backext 2
        "s10-n63-alphabet", "s11-n4097-alphabet",
        # s12-shape 5
        "s01-n100000-sparse", "s04-n4095-sparse", "s12-n16384-sparse",
        "s13-n9999-sparse", "s14-n4097-sparse",
    ]
    if only == "all19":
        want = set(names19)
        rows2 = [r for r in e05 if r["input"] in want]
        print(f"want19 found {len(rows2)}/18", flush=True)
        miss = want - set(r["input"] for r in rows2)
        print(f"missing: {sorted(miss)}", flush=True)
    elif only == "alle05":
        rows2 = e05
        print(f"alle05 {len(rows2)}", flush=True)
    else:
        rows2 = [r for r in e05 if r["input"] == only]
        print(f"single {only} found {len(rows2)}", flush=True)
    from collections import Counter
    cls = Counter()
    for r in rows2:
        sel = r["selector"][2:]
        name = f"{r['input']}-0x{sel}.bin"
        data = open(f"{VDIR}/{name}", "rb").read()
        ro, o = enc(OP, sel, data)
        rp, p = enc(PP, sel, data)
        do, dp = hdr(o), hdr(p)
        same = (o == p)
        tag = f"o{do['tag']}/p{dp['tag']}"
        single = f"os={do.get('single')}/ps={dp.get('single')}"
        if same:
            print(f"{r['input']} SAME?! o_len={len(o)}", flush=True)
            cls["SAME"] += 1
            continue
        if do["tag"] != dp["tag"]:
            print(f"{r['input']} TAG {tag} olen={len(o)} plen={len(p)} {single}", flush=True)
            cls["TAG"] += 1
            continue
        if not do.get("single") or not dp.get("single"):
            print(f"{r['input']} MULTI {tag} {single} olen={len(o)} plen={len(p)}", flush=True)
            cls["MULTI"] += 1
            continue
        try:
            ot = decode_takes(o)["takes"]
        except Exception as e:
            print(f"{r['input']} ODEC-FAIL {e} olen={len(o)}", flush=True)
            cls["ODEC"] += 1
            continue
        try:
            pt = decode_takes(p)["takes"]
        except Exception as e:
            print(f"{r['input']} PDEC-FAIL {e} plen={len(p)}", flush=True)
            cls["PDEC"] += 1
            continue
        oa = abspos(ot)
        pa = abspos(pt)
        if oa == pa:
            print(f"{r['input']} IDENT nt={len(oa)} olen={len(o)} plen={len(p)}", flush=True)
            cls["IDENT"] += 1
            continue
        i = 0
        while i < min(len(oa), len(pa)) and oa[i] == pa[i]:
            i += 1
        if i >= min(len(oa), len(pa)):
            print(f"{r['input']} TAKECOUNT o={len(oa)} p={len(pa)} pre={oa[max(0,i-3):i]}", flush=True)
            cls["TAKECOUNT"] += 1
            continue
        (os_, ol, od, on, osl) = oa[i]
        (ps, pl, pd, pn, psl) = pa[i]
        pre = oa[max(0, i - 4):i]
        on_ = "N" if on == 1 else f"R{osl}"
        pn_ = "N" if pn == 1 else f"R{psl}"
        if os_ == ps and ol == pl and od != pd:
            c = "TIE"
        elif os_ == ps and ol == pl:
            c = "TIE-slot"
        elif os_ == ps:
            c = "LAZY"
        else:
            c = "SHIFT"
        print(f"{r['input']} {c} o@{os_}L{ol}d{od}{on_} p@{ps}L{pl}d{pd}{pn_} idx={i} pre={pre}", flush=True)
        cls[c] += 1
    print(f"CLS: {dict(cls)}", flush=True)

if __name__ == "__main__":
    main()
