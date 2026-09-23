"""scan.py: scan 4 fresh seas x 8 sizes. Pure python. No encoder."""
from c6lib import SEEDS, SIZES, P, gen_input, scan_input

lines = []
for seed in SEEDS:
    for S in SIZES:
        d = gen_input(seed, S)
        end = P + S
        trig = (end % 6 == 1)
        down, up, wide = scan_input(d, S)
        lines.append(f"seed={seed} S={S} end={end} mod6={end % 6} TRIG={int(trig)} "
                     f"down={len(down)} up={len(up)} wide={len(wide)}")
        for (k, a, b, dist, ml, cnt) in down:
            side = "down" if a >= end else "up"
            lines.append(f"  DOWN mer={k.hex()} src={a}({side}) dst={b} dist={dist} ml={ml} cnt={cnt} lit1={b - end}")
        for (k, a, b, dist, ml, cnt) in wide:
            lines.append(f"  WIDE mer={k.hex()} src={a} dst={b} dist={dist} ml={ml} cnt={cnt}")
        for (k, a, b, dist, ml, cnt) in up:
            lines.append(f"  UP mer={k.hex()} src={a} dst={b} dist={dist} ml={ml} cnt={cnt}")
open("SCAN.txt", "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
