#!/usr/bin/env python3
"""R7 pre-probe: CLI-only sanity on frozen M36-close binary (no sources read)."""
import subprocess, os

R7 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fullbattery/round7"
R5 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fullbattery/round5"
PORT = R7 + "/bin-port-r7-1308-109720"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fullbattery/oracle_probe"

def run(cli, op, sel, data, dec_size=0):
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024)) if op == "dec" else None
    p = subprocess.run([cli, op, sel], input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, timeout=60, env=env)
    st = "ok" if p.returncode == 0 else ("refused" if p.returncode == 10 else "crash%d" % p.returncode)
    return st, p.stdout

def show(name, sel, data):
    ost, ob = run(ORACLE, "enc", sel, data)
    pst, pb = run(PORT, "enc", sel, data)
    line = "%s %s n=%d oracle=%s:%d/%s port=%s:%d/%s" % (
        name, sel, len(data), ost, len(ob), ob[:1].hex() if ob else "-",
        pst, len(pb), pb[:1].hex() if pb else "-")
    if ost == "ok" and pst == "ok":
        line += " IDENT" if ob == pb else " DIFF"
        # both decode legs on each side's bytes
        for tag, blob in (("o-bytes", ob), ("p-bytes", pb)):
            so, bo = run(ORACLE, "dec", sel, blob, len(data))
            sp, bp = run(PORT, "dec", sel, blob, len(data))
            ok = (so == "ok" and sp == "ok" and bo == data and bp == data)
            line += " %s legs=%s/%s%s" % (tag, so, sp, " OK" if ok else " ***")
    print(line, flush=True)

# F1 E2c witness (expect RAW35 both sides now, u26 veto)
show("F1-n29", "e01", b"\x35" * 10 + b"\x0d" * 10 + b"\x45" * 9)
# n39 M28 revert witness (expect port RAW45, oracle COMP32)
show("n39", "e05", b"\x23" * 32 + b"\xAA" * 3 + b"\xBB" * 4)
# E1 floor witnesses
show("zeros43", "e00", b"\x00" * 43)
show("s14shape", "e01", bytes(range(24)))
# adv s313-maxlen dec both sides (R5 vector, own lane)
adv = open(R5 + "/run/vectors/dec-s313-maxlen-e05.bin", "rb").read()
so, bo = run(ORACLE, "dec", "e05", adv, 16777216)
sp, bp = run(PORT, "dec", "e05", adv, 16777216)
print("s313-maxlen e05 len=%d oracle=%s:%d port=%s:%d" % (len(adv), so, len(bo), sp, len(bp)), flush=True)
print("PROBE-DONE", flush=True)
