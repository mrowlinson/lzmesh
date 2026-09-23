#!/usr/bin/env python3
"""worst.py R4 — refined worst-case cells, paired r9/r4, min-of-15.
W1 F1 min2 27B->16M dec (bytewise-fill worst). W2 F2 T62912 accept (ceiling
max). W3 F3 T62913 refuse (just-over-ceiling reject speed). W4 F4 4000xRAW250
(block-setup scaling). W5 enc-16M edge/mixed e05/e09 (analysis worst?).
"""
import os, struct, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bench_ab import gen_input
R9 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/perfmust/round3/bin/port_cli.r9"
R4 = "bin/port_cli"
def run(cli, args, data, env=None):
    e = dict(os.environ); e.pop("DECODE_SIZE", None)
    if env: e.update(env)
    t0 = time.perf_counter_ns()
    p = subprocess.run([cli] + args, input=data, capture_output=True, env=e)
    return p.returncode, p.stdout, time.perf_counter_ns() - t0
def pair(cli_a, cli_b, args, pa, pb, ea, eb, reps=15):
    run(cli_a, args, pa, ea); run(cli_b, args, pb, eb)
    ta = []; tb = []; ra = rb = None; oa = ob = None
    for i in range(reps):
        if i % 2 == 0:
            ra, oa, da = run(cli_a, args, pa, ea); rb, ob, db = run(cli_b, args, pb, eb)
        else:
            rb, ob, db = run(cli_b, args, pb, eb); ra, oa, da = run(cli_a, args, pa, ea)
        ta.append(da); tb.append(db)
    ta.sort(); tb.sort()
    return ra, rb, len(oa or b""), len(ob or b""), ta[0]/1e6, tb[0]/1e6, (tb[0]/ta[0]) if ta[0] else 0

def comp_block(ds, bo, fo, region, modes, tokc, lenc, litc, distc):
    return b"\x01" + struct.pack("<IHH", ds, bo, fo) + region + struct.pack("<HHHHH", modes, tokc, lenc, litc, distc)

f1 = comp_block(16777216, 16, 16, b"\x41\x07" + bytes([0xFF, 0xF6, 0xFF, 0xFF, 0x00]), 0x0009, 1, 5, 1, 0) + b"\xff"
f2 = comp_block(2*62912+1, 11, 11, b"\x41\x00", 0x0009, 62912, 0, 1, 0) + b"\xff"
f3 = comp_block(2*62913+1, 11, 11, b"\x41\x00", 0x0009, 62913, 0, 1, 0) + b"\xff"
f4 = b"".join(b"\x00" + struct.pack("<I", 250) + bytes([(i*7+3) & 0xFF])*250 for i in range(4000)) + b"\xff"
print(f"shapes: F1={len(f1)} F2={len(f2)} F3={len(f3)} F4={len(f4)}")
for name, blob, ds in (("W1-min2-dec16M", f1, 16777216), ("W2-T62912-acc", f2, 125825),
                       ("W3-T62913-ref", f3, 125827), ("W4-4000blk", f4, 1000000)):
    env = {"DECODE_SIZE": str(ds + 1024)}
    ra, rb, oa, ob, ma, mb, pr = pair(R9, R4, ["dec", "e05"], blob, blob, env, env)
    extra = ""
    if ra == 0 and rb == 0 and oa == ds:
        extra = f" rate9={ds/(ma/1e3)/1e6:.0f}MB/s rate4={ds/(mb/1e3)/1e6:.0f}MB/s"
    print(f"{name}: rc9/4={ra}/{rb} out={oa}/{ob} min9={ma:.2f}ms min4={mb:.2f}ms prat={pr:.2f}{extra}")
for fam, lv in (("edge", "e05"), ("edge", "e09"), ("mixed", "e05"), ("mixed", "e09"), ("runs", "e09")):
    d = gen_input(16777216, fam, 0)
    ra, rb, oa, ob, ma, mb, pr = pair(R9, R4, ["enc", lv], d, d, None, None)
    print(f"W5-enc16M-{fam}-{lv}: rc={ra}/{rb} B={oa}/{ob} min9={ma:.1f}ms min4={mb:.1f}ms prat={pr:.2f} "
          f"rate4={16777216/(mb/1e3)/1e6:.0f}MB/s")
print("done")
