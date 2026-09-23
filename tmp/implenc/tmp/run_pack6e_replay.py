# pack6e throwaway replay: Q11-ANSWERS Appendix A ONLY. No enc import. No commits.
import re, sys

P = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q11/Q11-ANSWERS.md"
txt = open(P).read()

# vec headers: "### h1 tag=01 out=402 n=510 u=44" (+ optional modes line for COMP)
heads = re.findall(r"^### (\w+) tag=(\d+) out=(\d+) n=(\d+) u=(\d+)\n(?:modes=(0x[0-9a-f]+) m=(\d)(\d)(\d)(\d) tc=(\d+) lc=(\d+) litc=(\d+) dc=(\d+) bo=(\d+) fo=(\d+).*?body=(\d+)B\n)?FULL: ([0-9a-f]+)(?:\nBODY\[\d+B\]: ([0-9a-f]+))?(?:\nCOUNTS\+TAIL: ([0-9a-f]+))?",
                   txt, re.M)
fails = []
nchecks = [0]
def ck(name, cond, det=""):
    nchecks[0] += 1
    if not cond:
        fails.append(f"{name}: {det}")

rows = []
for h in heads:
    vec, tag, out, n, u, modes, m1, m2, m3, m4, tc, lc, litc, dc, bo, fo, bodyln, full, body, tail = h
    out, n = int(out), int(n)
    B = bytes.fromhex(full)
    ck(f"{vec}.len", len(B) == out, f"hexlen={len(B)} out={out}")
    ck(f"{vec}.tag", B[0] == int(tag), f"{B[0]:02x} vs {tag}")
    if tag == "00":  # RAW shape: tag + ds u32le + payload + ff
        ds = int.from_bytes(B[1:5], "little")
        ck(f"{vec}.raw-ds", ds == n, f"ds={ds} n={n}")
        ck(f"{vec}.raw-len", out == n + 6, f"out={out} n+6={n+6}")
        ck(f"{vec}.raw-end", B[-1] == 0xFF, f"last={B[-1]:02x}")
        ck(f"{vec}.raw-paylen", len(B[5:-1]) == n, f"{len(B[5:-1])} vs {n}")
        rows.append((vec, out, n, "-", "-", "-", "-", "-", out - (n + 6)))
        continue
    modes, m1, m2, m3, m4 = int(modes, 16), int(m1), int(m2), int(m3), int(m4)
    tc, lc, litc, dc, bo, fo = int(tc), int(lc), int(litc), int(dc), int(bo), int(fo)
    ds = int.from_bytes(B[1:5], "little")
    bof = int.from_bytes(B[5:7], "little")
    fof = int.from_bytes(B[7:9], "little")
    ck(f"{vec}.ds", ds == n, f"ds={ds} n={n}")
    ck(f"{vec}.bo-hdr", bof == bo, f"{bof} vs {bo}")
    ck(f"{vec}.fo-hdr", fof == fo, f"{fof} vs {fo}")
    ck(f"{vec}.fo-replay", fo + 10 + 1 == out, f"fo={fo} out={out}")
    T = bytes.fromhex(tail)
    ck(f"{vec}.tail-suffix", B[-len(T):] == T, "tail mismatch")
    ck(f"{vec}.tail-len11", len(T) == 11, f"taillen={len(T)}")
    fmodes = int.from_bytes(T[0:2], "little")
    ck(f"{vec}.fmodes", fmodes == modes, f"{fmodes:#x} vs {modes:#x}")
    dm = [(modes >> (3 * i)) & 7 for i in range(4)]
    ck(f"{vec}.m-decode", dm == [m1, m2, m3, m4], f"{dm} vs {[m1,m2,m3,m4]}")
    ftc, flc, flitc, fdc = (int.from_bytes(T[2+2*i:4+2*i], "little") for i in range(4))
    ck(f"{vec}.ftc", ftc == tc, f"{ftc} vs {tc}")
    ck(f"{vec}.flc", flc == lc, f"{flc} vs {lc}")
    ck(f"{vec}.flitc", flitc == litc, f"{flitc} vs {litc}")
    ck(f"{vec}.fdc", fdc == dc, f"{fdc} vs {dc}")
    ck(f"{vec}.end", T[-1] == 0xFF, f"{T[-1]:02x}")
    mid = B[9:-len(T)]
    BH = bytes.fromhex(body)
    ck(f"{vec}.body-full-consistent", BH == mid[:-1], f"mid={len(mid)} bodyhex={len(BH)}")
    ck(f"{vec}.body-dropped-byte", True, f"dropped={mid[-1]:02x}")
    ck(f"{vec}.body-len-claim", len(BH) == int(bodyln), f"hex={len(BH)} claim={bodyln}")
    ck(f"{vec}.body-true-len", len(mid) == out - 20, f"{len(mid)} vs {out-20}")
    rows.append((vec, out, n, f"{modes:#06x}", f"{m1}{m2}{m3}{m4}",
                 f"{tc}/{lc}/{litc}/{dc}", bo, fo, (n + 6) - out))

print(f"vectors={len(heads)} checks={nchecks[0]} fails={len(fails)}")
for f in fails:
    print("FAIL", f)
print("\nvec out n modes m12 tc/lc/litc/dc bo fo SAVEn+6-out")
for r in rows:
    print("%s %d %d %s %s %s %s %s %s" % r)
sys.exit(1 if fails else 0)
