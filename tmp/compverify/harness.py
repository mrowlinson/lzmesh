#!/usr/bin/env python3
"""COMP-byte verifier harness: port COMP rate + self-roundtrip + oracle cross-check."""
import json, os, subprocess, sys, time

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
OUTDIR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify"

def run_cli(cli, op, sel, data, decode_size=None, timeout=60):
    env = dict(os.environ)
    if decode_size is not None:
        env["DECODE_SIZE"] = str(decode_size)
    t0 = time.time()
    p = subprocess.run([cli, op, sel], input=data, capture_output=True,
                       env=env, timeout=timeout)
    return p.returncode, p.stdout, p.stderr[:200], time.time() - t0

def tagname(b):
    if not b: return "EMPTY"
    t = b[0]
    return {0x00: "RAW", 0x01: "COMP", 0xFF: "END"} .get(t, "UNK:%02x" % t)

def build_corpus():
    cells = []
    for n in [0,1,2,9,10,11,15,21,22,23,64,100,264,265,300,1000,4096,5000]:
        for sel in ["e00","e01","e05","e09"]:
            cells.append(("run41_%d" % n, b"A"*n, sel))
    for n in [22,64,300,4096]:
        for sel in ["e00","e01","e05","e09"]:
            cells.append(("run00_%d" % n, b"\x00"*n, sel))
    for n in [22,300]:
        for sel in ["e00","e01","e05","e09"]:
            cells.append(("runFF_%d" % n, b"\xff"*n, sel))
    import random
    r = random.Random(1)
    cells.append(("periodAB_300", b"AB"*150, "e05"))
    cells.append(("periodABCD_300", b"ABCD"*75, "e05"))
    cells.append(("alphabet_512", bytes(range(256))*2, "e05"))
    cells.append(("random_300", bytes(r.randrange(256) for _ in range(300)), "e05"))
    cells.append(("textlike_570", b"the quick brown fox jump! " * 30, "e05"))
    return cells

def main():
    rows = []
    for name, data, sel in build_corpus():
        ds = len(data) + 1024
        pexc, penc, perr, _ = run_cli(PORT, "enc", sel, data)
        oexc, oenc, oerr, _ = run_cli(ORACLE, "enc", sel, data)
        row = {"cell": name, "n": len(data), "sel": sel,
               "p_enc_exit": pexc, "p_enc_len": len(penc), "p_tag": tagname(penc),
               "o_enc_exit": oexc, "o_enc_len": len(oenc), "o_tag": tagname(oenc),
               "enc_byte_ident": (pexc == 0 and oexc == 0 and penc == oenc)}
        if pexc == 0 and penc:
            dxc, pdec, _, _ = run_cli(PORT, "dec", sel, penc, ds)
            row["self_rt"] = (dxc == 0 and pdec == data)
            row["self_rt_exit"] = dxc
            oxc, odec, _, _ = run_cli(ORACLE, "dec", sel, penc, ds)
            row["oracle_dec_port"] = (oxc == 0 and odec == data)
            row["oracle_dec_port_exit"] = oxc
        else:
            row["self_rt"] = None; row["oracle_dec_port"] = None
        if oexc == 0 and oenc:
            dxc, pdec, _, _ = run_cli(PORT, "dec", sel, oenc, ds)
            row["port_dec_oracle"] = (dxc == 0 and pdec == data)
            row["port_dec_oracle_exit"] = dxc
        else:
            row["port_dec_oracle"] = None
        rows.append(row)
    with open(os.path.join(OUTDIR, "results.jsonl"), "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    # summary
    def cnt(pred): return sum(1 for r in rows if pred(r))
    n = len(rows)
    print("cells=%d" % n)
    print("port COMP=%d RAW=%d END=%d other=%d enc_fail=%d" % (
        cnt(lambda r: r["p_tag"]=="COMP"), cnt(lambda r: r["p_tag"]=="RAW"),
        cnt(lambda r: r["p_tag"]=="END"),
        cnt(lambda r: r["p_tag"] not in ("COMP","RAW","END") and r["p_enc_exit"]==0),
        cnt(lambda r: r["p_enc_exit"]!=0)))
    print("oracle COMP=%d RAW=%d END=%d other=%d enc_fail=%d" % (
        cnt(lambda r: r["o_tag"]=="COMP"), cnt(lambda r: r["o_tag"]=="RAW"),
        cnt(lambda r: r["o_tag"]=="END"),
        cnt(lambda r: r["o_tag"] not in ("COMP","RAW","END") and r["o_enc_exit"]==0),
        cnt(lambda r: r["o_enc_exit"]!=0)))
    print("enc byte-ident=%d/%d" % (cnt(lambda r: r["enc_byte_ident"]), n))
    print("self_rt pass=%d fail=%d n/a=%d" % (
        cnt(lambda r: r["self_rt"] is True), cnt(lambda r: r["self_rt"] is False),
        cnt(lambda r: r["self_rt"] is None)))
    print("oracle_dec(port) pass=%d fail=%d n/a=%d" % (
        cnt(lambda r: r["oracle_dec_port"] is True), cnt(lambda r: r["oracle_dec_port"] is False),
        cnt(lambda r: r["oracle_dec_port"] is None)))
    print("port_dec(oracle) pass=%d fail=%d n/a=%d" % (
        cnt(lambda r: r["port_dec_oracle"] is True), cnt(lambda r: r["port_dec_oracle"] is False),
        cnt(lambda r: r["port_dec_oracle"] is None)))
    # COMP-only slices
    pc = [r for r in rows if r["p_tag"]=="COMP"]
    print("port-COMP cells=%d self_rt=%d oracle_dec=%d" % (
        len(pc), sum(1 for r in pc if r["self_rt"] is True),
        sum(1 for r in pc if r["oracle_dec_port"] is True)))
    oc = [r for r in rows if r["o_tag"]=="COMP"]
    print("oracle-COMP cells=%d port_dec=%d" % (
        len(oc), sum(1 for r in oc if r["port_dec_oracle"] is True)))
    # per-selector port tag histogram (runs only)
    for sel in ["e00","e01","e05","e09"]:
        sub = [r for r in rows if r["sel"]==sel and r["cell"].startswith("run")]
        print("runs sel=%s n=%d COMP=%d RAW=%d END=%d fail=%d" % (sel, len(sub),
            cnt(lambda r: r["sel"]==sel and r["cell"].startswith("run") and r["p_tag"]=="COMP"),
            cnt(lambda r: r["sel"]==sel and r["cell"].startswith("run") and r["p_tag"]=="RAW"),
            cnt(lambda r: r["sel"]==sel and r["cell"].startswith("run") and r["p_tag"]=="END"),
            cnt(lambda r: r["sel"]==sel and r["cell"].startswith("run") and r["p_enc_exit"]!=0)))

if __name__ == "__main__":
    main()
