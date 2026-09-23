#!/usr/bin/env python3
"""COMP-VERIFY round6 e00-REV8 + ZA-417 spot-checks. Black-box wrap-mutant forges.
M-site: p9n400 COMP len-extra ff+u32 @20:25 (match_len consumer, ZA leg).
L-site: L0-62881-e00 blk1 ff+u32 @12:17 (lit_run consumer, REV leg).
Mutants decoded under port + oracle; check agreement + predicted direction.
Predictions (M21 post-fix): M1/M2/M3 both-accept byte-exact; L1/L2 both-refuse.
Exit 0 always; verdict in E00ZA.txt."""
import os, struct, subprocess

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
OUT = os.path.dirname(os.path.abspath(__file__))

def run_cli(cli, op, sel, data, dec_size=None, timeout=120):
    env = dict(os.environ)
    if dec_size is not None:
        env["DECODE_SIZE"] = str(dec_size)
    try:
        p = subprocess.run([cli, op, sel], input=data, capture_output=True,
                           env=env, timeout=timeout)
        return p.returncode, p.stdout
    except subprocess.TimeoutExpired:
        return ("TIMEOUT", b"")

def enc(cli, sel, data):
    return run_cli(cli, sel, data)

L = []
def check(cid, sel, frame, expect, orig=None):
    slack = (len(orig) + 1024) if orig is not None else 70000
    prc, pout = run_cli(PORT, "dec", sel, frame, slack)
    orc, oout = run_cli(ORACLE, "dec", sel, frame, slack)
    agree = (prc == orc and pout == oout)
    if expect == "accept":
        ok = (prc == 0 and pout == orig and orc == 0 and oout == orig)
    else:
        ok = (prc == 10 and orc == 10 and len(pout) == 0 and len(oout) == 0)
    L.append(f"{cid}: prc={prc} plen={len(pout)} orc={orc} olen={len(oout)} "
             f"agree={agree} expect={expect} -> {'PASS' if ok else 'CHECK'}")
    return ok

allok = True
# --- M-site base: p9n400 e05 (famA) ---
dM = (bytes(range(9)) * 45)[:400]
mrc, mbase = run_cli(PORT, "enc", "e05", dM)
L.append(f"M-base: enc rc={mrc} len={len(mbase)} off20:25={mbase[20:25].hex() if mrc==0 else '?'}")
assert mrc == 0 and mbase[20:25] == bytes.fromhex("ff66010000"), "M-site layout drift!"
allok &= check("M0-control", "e05", mbase, "accept", dM)
for cid, u32 in (("M1-wrap-FE", 0xFFFFFFFE), ("M2-mcMAX-1", 0xFFFFFFDF),
                 ("M3-wrap-FF", 0xFFFFFFFF)):
    mut = bytearray(mbase); mut[21:25] = struct.pack("<I", u32); mut = bytes(mut)
    allok &= check(cid, "e05", mut, "accept", dM)
# M-site e01 spread (same layout?)
dM1 = dM
qrc, qbase = run_cli(PORT, "enc", "e01", dM1)
L.append(f"M-base-e01: enc rc={qrc} len={len(qbase) if qrc==0 else -1} "
         f"off20:25={qbase[20:25].hex() if qrc==0 and len(qbase)>25 else '?'}")
if qrc == 0 and len(qbase) > 25 and qbase[20:25] == bytes.fromhex("ff66010000"):
    mut = bytearray(qbase); mut[21:25] = struct.pack("<I", 0xFFFFFFFE); mut = bytes(mut)
    allok &= check("M4-e01-wrap-FE", "e01", mut, "accept", dM1)
else:
    L.append("M4-e01-wrap-FE: SKIPPED (layout differs)")
# --- L-site base: L0-62881 e00 port frame ---
dL = b"A" * 62881
lrc, lbase = run_cli(PORT, "enc", "e00", dL)
L.append(f"L-base: enc rc={lrc} len={len(lbase) if lrc==0 else -1} "
         f"off11:16={lbase[11:16].hex() if lrc==0 else '?'}")
assert lrc == 0 and lbase[11:16] == bytes.fromhex("ffcd7a0000"), "L-site layout drift!"
allok &= check("L0-control", "e00", lbase, "accept", dL)
for cid, u32 in (("L1-litwrap-FF", 0xFFFFFFFF), ("L2-litwrap-FE", 0xFFFFFFFE)):
    mut = bytearray(lbase); mut[12:16] = struct.pack("<I", u32); mut = bytes(mut)
    allok &= check(cid, "e00", mut, "refuse", dL)
# Dok: same mutants must not crash oracle into TIMEOUT etc. (covered by agree field)
L.append(f"OVERALL: {'ALL-PASS' if allok else 'NEEDS-TRIAGE'}")
open(os.path.join(OUT, "E00ZA.txt"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
