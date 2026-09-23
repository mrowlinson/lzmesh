#!/usr/bin/env python3
"""R4 M12 proof: 62881 multi-block 4 legs + general/65535/32768 + U15 pins. Black-box only."""
import subprocess, os, json
PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round11/bin-freeze/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
OUT = os.path.dirname(os.path.abspath(__file__))

def run(cli, op, sel, data, dec_size=None):
    env = dict(os.environ)
    if dec_size is not None:
        env["DECODE_SIZE"] = str(dec_size)
    p = subprocess.run([cli, op, sel], input=data, capture_output=True, env=env, timeout=120)
    return p.returncode, p.stdout

def hexhead(b, n=16):
    return b[:n].hex()

out = {}
# L0 62881 e00
d81 = b"A" * 62881
prc, penc = run(PORT, "enc", "e00", d81)
orc, oenc = run(ORACLE, "enc", "e00", d81)
out["port_enc_62881"] = {"rc": prc, "len": len(penc) if prc == 0 else -1, "head": hexhead(penc) if prc == 0 else ""}
out["oracle_enc_62881"] = {"rc": orc, "len": len(oenc) if orc == 0 else -1, "head": hexhead(oenc) if orc == 0 else ""}
slack = 62881 + 1024
if prc == 0:
    l1rc, l1out = run(PORT, "dec", "e00", penc, slack)
    out["leg1_port_dec_port"] = {"rc": l1rc, "len": len(l1out), "exact": (l1out == d81)}
    l2rc, l2out = run(ORACLE, "dec", "e00", penc, slack)
    out["leg2_oracle_dec_port"] = {"rc": l2rc, "len": len(l2out), "exact": (l2out == d81)}
if orc == 0:
    l3rc, l3out = run(PORT, "dec", "e00", oenc, slack)
    out["leg3_port_dec_oracle"] = {"rc": l3rc, "len": len(l3out), "exact": (l3out == d81)}
# leg4 control 62880
d80 = b"A" * 62880
p4rc, p4enc = run(PORT, "enc", "e00", d80)
out["port_enc_62880"] = {"rc": p4rc, "len": len(p4enc) if p4rc == 0 else -1}
if p4rc == 0:
    l4rc, l4out = run(PORT, "dec", "e00", p4enc, 62880 + 1024)
    out["leg4_port_62880"] = {"rc": l4rc, "exact": (l4out == d80)}
    o4rc, o4out = run(ORACLE, "dec", "e00", p4enc, 62880 + 1024)
    out["leg4_oracle_dec_port62880"] = {"rc": o4rc, "exact": (o4out == d80)}
# general 62881
for sel in ("e01", "e05", "e09"):
    grc, genc = run(PORT, "enc", sel, d81)
    r = {"rc": grc, "len": len(genc) if grc == 0 else -1}
    if grc == 0:
        drc, dout = run(PORT, "dec", sel, genc, slack)
        xrc, xout = run(ORACLE, "dec", sel, genc, slack)
        r["self"] = "PASS" if (drc == 0 and dout == d81) else f"exit-{drc}"
        r["o_dec_p"] = "PASS" if (xrc == 0 and xout == d81) else f"exit-{xrc}"
    out[f"gen62881_{sel}"] = r
# L0 sizes
for n in (32768, 65535, 65536, 100000):
    d = b"A" * n
    grc, genc = run(PORT, "enc", "e00", d)
    qrc, qenc = run(ORACLE, "enc", "e00", d)
    r = {"prc": grc, "plen": len(genc) if grc == 0 else -1,
         "orc": qrc, "olen": len(qenc) if qrc == 0 else -1}
    if grc == 0:
        drc, dout = run(PORT, "dec", "e00", genc, n + 1024)
        xrc, xout = run(ORACLE, "dec", "e00", genc, n + 1024)
        r["self"] = "PASS" if (drc == 0 and dout == d) else f"exit-{drc}"
        r["o_dec_p"] = "PASS" if (xrc == 0 and xout == d) else f"exit-{xrc}"
    if qrc == 0:
        yrc, yout = run(PORT, "dec", "e00", qenc, n + 1024)
        r["p_dec_o"] = "PASS" if (yrc == 0 and yout == d) else f"exit-{yrc}"
    out[f"L0_{n}"] = r
# U15 pins
for cid, pat, n, sel in (("aaba100-e05", b"AABA", 100, "e05"),
                         ("aaba400-g4neg-e05", b"AABA", 400, "e05"),
                         ("aaba100-e01", b"AABA", 100, "e01")):
    d = (pat * ((n // len(pat)) + 1))[:n]
    grc, genc = run(PORT, "enc", sel, d)
    qrc, qenc = run(ORACLE, "enc", sel, d)
    r = {"prc": grc, "plen": len(genc) if grc == 0 else -1,
         "orc": qrc, "olen": len(qenc) if qrc == 0 else -1,
         "ident": (grc == 0 and qrc == 0 and genc == qenc)}
    if grc == 0:
        drc, dout = run(PORT, "dec", sel, genc, n + 1024)
        xrc, xout = run(ORACLE, "dec", sel, genc, n + 1024)
        r["self"] = "PASS" if (drc == 0 and dout == d) else f"exit-{drc}"
        r["o_dec_p"] = "PASS" if (xrc == 0 and xout == d) else f"exit-{xrc}"
    out[cid] = r

with open(os.path.join(OUT, "m12proof.json"), "w") as f:
    json.dump(out, f, indent=1)
for k, v in out.items():
    print(f"{k}: {json.dumps(v)}")
