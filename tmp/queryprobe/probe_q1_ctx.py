#!/usr/bin/env python3
"""probe_q1_ctx — per-base b27 sweeps + transplant bisect + s11/s15 site isolation (oracle-only)."""
import sys, json, hashlib, random
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict

R8 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round8/'
QP = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/'

def seed_rng(i, s, x):
    h = hashlib.sha256(("%s|%s|%d" % (i, s, x)).encode()).digest()
    return random.Random(int.from_bytes(h[:8], "big"))

def base_of(want_input):
    for sh in range(8):
        for line in open(f"{R8}shard{sh:02d}/findings.jsonl"):
            r = json.loads(line)
            if r.get("bucket") == "REVERSE_ASYM" and r["input"] == want_input:
                v = f"{R8}shard{sh:02d}/vectors/{r['vector']}"
                m = bytearray(open(v, 'rb').read())
                rng = seed_rng(r["input"], r["selector"], r["mut_idx"])
                b = bytearray(m)
                if r["mut"] == "swap2":
                    i = rng.randrange(len(m) - 1)
                    b[i], b[i + 1] = b[i + 1], b[i]
                elif r["mut"] == "bit3":
                    for s in sorted(rng.sample(range(len(m) * 8), 3)):
                        b[s // 8] ^= (1 << (s % 8))
                return bytes(b), r["raw_len"], r
    raise KeyError(want_input)

def sweep(b, pos, raw):
    acc = []
    for v in range(256):
        m = bytearray(b); m[pos] = v
        st, _, _ = verdict(bytes(m), 0xe00, raw)
        if st == "ok":
            acc.append(v)
    return acc

def summ(acc):
    h = [sum(1 for v in acc if (v & 3) == k) for k in range(4)]
    return f"n={len(acc)} hist={h}"

b01, raw01, _ = base_of('s01-n100-sparse')
b02, raw02, _ = base_of('s02-n65-sparse')
b04, raw04, _ = base_of('s04-n63-sparse')
b09, raw09, _ = base_of('s09-n64-sparse')
b15, raw15, r15 = base_of('s15-n64-sparse')
b11, raw11, r11 = base_of('s11-n256-alphabet')
b07p, raw07p, _ = base_of('s07-n128-period')

print("== b27 (L4[0]) sweeps per 51B base")
for name, b, raw in (('s01', b01, 100), ('s02', b02, 65), ('s04', b04, 63),
                     ('s09', b09, 64), ('s15', b15, 64)):
    acc = sweep(b, 27, raw)
    print(f"{name} ds={raw} base27=0x{b[27]:02x} {summ(acc)} has02={0x02 in acc}")

print("\n== transplant: s01-base + s04 bytes -> b27 accept-has02?")
cands = {'L0[11:21)': (11, 21), 'lanes[21:35)': (21, 35), 'L0+Lanes[11:35)': (11, 35)}
for name, (a, e) in cands.items():
    t = bytearray(b01); t[a:e] = b04[a:e]
    st, _, _ = verdict(bytes(t), 0xe00, 100)
    t2 = bytearray(t); t2[27] = 0x02
    st2, _, _ = verdict(bytes(t2), 0xe00, 100)
    print(f"{name}: transplant-base={st} transplant+27=02:{st2}")
# single-byte bisect over lanes region
print("single-byte transplants (s01 + s04[i]) with 27=02:")
diffs = [i for i in range(11, 35) if b01[i] != b04[i]]
print("diffs:", [(i, f"{b01[i]:02x}->{b04[i]:02x}") for i in diffs])
for i in diffs:
    t = bytearray(b01); t[i] = b04[i]; t[27] = 0x02
    st, _, _ = verdict(bytes(t), 0xe00, 100)
    print(f"  +byte{i}={b04[i]:02x}: {st}")

print("\n== s15 site isolation (bits [233,279,314] -> bytes 29,34,39)")
mb15 = bytearray(b15)
sites15 = [233, 279, 314]
for k, s in enumerate(sites15):
    t = bytearray(b15); t[s // 8] ^= (1 << (s % 8))
    st, ret, _ = verdict(bytes(t), 0xe00, 64)
    print(f"  only-bit{s} (byte{s//8} 0x{b15[s//8]:02x}->0x{t[s//8]:02x}): {st} ret={ret}")
t = bytearray(b15)
for s in sites15:
    t[s // 8] ^= (1 << (s % 8))
st, _, _ = verdict(bytes(t), 0xe00, 64)
print(f"  all3 (orig mutant): {st}")

print("\n== s11 site isolation (bits [238,433,500] -> bytes 29,54,62)")
sites11 = [238, 433, 500]
for s in sites11:
    t = bytearray(b11); t[s // 8] ^= (1 << (s % 8))
    st, ret, _ = verdict(bytes(t), 0xe00, 256)
    print(f"  only-bit{s} (byte{s//8} 0x{b11[s//8]:02x}->0x{t[s//8]:02x}): {st} ret={ret}")

print("\n== s07-period L6[0]=0xfd context: sweep byte37 on s07p base")
acc = sweep(b07p, 37, 128)
print(f"s07p ds=128 base37=0x{b07p[37]:02x} {summ(acc)}")
