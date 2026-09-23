#!/usr/bin/env python3
"""pack6f Task3 EMISSION check: build C runner, verify oracle + solver + header
seam vs theory + Q11 oracle bytes (throwaway). Exit 0 iff ALL green."""
import re, subprocess, sys

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
TMP = ROOT + "/tmp/implenc/tmp"
Q11 = ROOT + "/tmp/queryprobe/q11/Q11-ANSWERS.md"

# ---- build ----
b = subprocess.run(["cc", "-std=c11", "-Wall", "-Wextra", "-O2", "-I", TMP + "/shim",
                    ROOT + "/tmp/implenc/lzmesh_enc.c", TMP + "/run_pack6f_c.c",
                    "-o", TMP + "/run_pack6f_c"],
                   capture_output=True, text=True)
print("BUILD rc=", b.returncode)
if b.stdout:
    print(b.stdout)
if b.stderr:
    print(b.stderr)
fails = 0
if b.returncode != 0:
    print("BUILD FAIL")
    sys.exit(1)

# ---- run ----
r = subprocess.run([TMP + "/run_pack6f_c"], capture_output=True, text=True)
print(r.stdout)
if r.returncode != 0:
    print("RUNNER FAIL rc=", r.returncode)
    sys.exit(1)
out = r.stdout

def get(pat):
    m = re.search(pat, out)
    assert m, pat
    return m

def check(name, cond, detail=""):
    global fails
    print(f"{name}: {'OK' if cond else 'FAIL'} {detail}")
    if not cond:
        fails += 1

check("SELFTEST-oracle-regreen", get(r"SELFTEST (\d+)").group(1) == "0")

h6 = list(map(int, get(r"H6LEN ([\d,]+)").group(1).split(",")))
exp_h6 = [5]*7 + [6]*24 + [5]*13
check("H6LEN", h6 == exp_h6, f"cost-line: {get(r'H6 (ok=.*)').group(1)}")
check("H6COST279", "cost=279" in out and "H6 ok=1" in out)

u44 = list(map(int, get(r"U44LEN ([\d,]+)").group(1).split(",")))
exp_u = [6]*24 + [5]*20
check("U44LEN", u44 == exp_u, f"cost-line: {get(r'U44 (ok=.*)').group(1)}")
check("U44COST2684", "cost=2684" in out)

ml = list(map(int, get(r"METALEN ([\d,]+)").group(1).split(",")))
check("METALEN", ml == [2, 0, 0, 0, 0, 2, 1, 0, 0, 0, 0],
      get(r"META (ok=.*)").group(1))
check("EDGE0", get(r"EDGE0 (\d+)").group(1) == "0")
m = get(r"EDGE1 (\d+) len9=(\d+)")
check("EDGE1", m.group(1) == "1" and m.group(2) == "1")
check("EDGE257", get(r"EDGE257 (\d+)").group(1) == "0")
check("EDGE33", get(r"EDGE33 (\d+)").group(1) == "0")
check("HDR-ok", get(r"HDR ok=(\d+)").group(1) == "1")

# ---- theory header lanes (S3.7 canon + S3.8 deal), h1 lens ----
lens = [0]*256
for s in range(1, 8):
    lens[s] = 5
for s in range(8, 32):
    lens[s] = 6
for s in range(32, 45):
    lens[s] = 5

def rev(code, ln):
    r_ = 0
    for _ in range(ln):
        r_ = (r_ << 1) | (code & 1)
        code >>= 1
    return r_

def canon(mlens, nsym, maxlen):
    codes = [0]*nsym
    code = 0
    prev = 0
    for ln in range(1, maxlen+1):
        for s in range(nsym):
            if mlens[s] != ln:
                continue
            code <<= (ln - prev)
            prev = ln
            codes[s] = rev(code, ln)
            code += 1
    return codes

mlens = [2, 0, 0, 0, 0, 2, 1, 0, 0, 0, 0]
mcodes = canon(mlens, 11, 5)
assert [mcodes[v] for v in (0, 5, 6)] == [1, 3, 0], mcodes
bm = 0x3f
vals = lens[0:48]
assert len(vals) == 48
lanes = [[] for _ in range(8)]  # bit lists LSB-first
for i in range(11):
    v = mlens[i]
    for _ in range(3):
        lanes[0].append(v & 1)
        v >>= 1
for _ in range(32):
    lanes[0].append(bm & 1)
    bm >>= 1
for i, v in enumerate(vals):
    c = mcodes[v]
    for _ in range(mlens[v]):
        lanes[i & 7].append(c & 1)
        c >>= 1

def bits_to_hex(bits):
    nbytes = (len(bits) + 7) // 8
    val = 0
    for i, bit in enumerate(bits):
        val |= (bit << i)
    return val.to_bytes(nbytes, "little").hex(), len(bits)

for k in range(8):
    m = get(rf"LANE {k} nbits=(\d+) hex=([0-9a-f]*)")
    cn, chx = int(m.group(1)), m.group(2)
    thx, tn = bits_to_hex(lanes[k])
    check(f"LANE{k}-theory", cn == tn and chx == thx,
          f"C nbits={cn} hx={chx} theory nbits={tn} hx={thx}")

# ---- oracle: C header lanes must prefix-match observed h1 lanes ----
txt = open(Q11).read()
m = re.search(r"### h1.*?bo=(\d+)\s*fo=(\d+).*?\nFULL: ([0-9a-f]+)", txt, re.S)
bo, fo, full = int(m.group(1)), int(m.group(2)), bytes.fromhex(m.group(3))
region = full[bo:fo]
ib = region[-1] >> 3
size = max(4, (7*ib+12) >> 3)
payload = len(region) - size
iv = int.from_bytes(region[payload:], "little")
L = [(iv >> (f*ib)) & ((1 << ib) - 1) for f in range(7)]
L.append(payload - sum(L))
offs = [0]
for x in L:
    offs.append(offs[-1] + x)
for k in range(8):
    m = get(rf"LANE {k} nbits=(\d+) hex=([0-9a-f]*)")
    cn = int(m.group(1))
    cb = bytes.fromhex(m.group(2)) if m.group(2) else b""
    obs = region[offs[k]:offs[k]+L[k]]
    # compare first cn bits
    full_bytes = cn // 8
    rem = cn % 8
    ok = obs[:full_bytes] == cb[:full_bytes]
    if rem:
        mask = (1 << rem) - 1
        ok = ok and (obs[full_bytes] & mask) == (cb[full_bytes] & mask)
    check(f"LANE{k}-oracle-prefix", ok,
          f"nbits={cn} obs-head={obs[:10].hex()} C-head={cb[:10].hex()}")

print(f"fails={fails}")
sys.exit(1 if fails else 0)
