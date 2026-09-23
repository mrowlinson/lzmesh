#!/usr/bin/env python3
"""probe_q1_track — count-vs-inherent, bitmap tracking, L7, s07p-L1, s11 actives (oracle-only)."""
import sys, json, hashlib, random
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict

R8 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round8/'
QP = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/'
b01 = open(QP + 'R8R1-base.bin', 'rb').read()
_, _, OUT01 = verdict(b01, 0xe00, 100)

def t(b, raw=100, ref=OUT01):
    st, ret, out = verdict(bytes(b), 0xe00, raw)
    extra = '' if st == 'refused' else (' SAME' if out == ref else ' DIFF')
    return f"{st}/{ret}{extra}"

def seed_rng(i, s, x):
    h = hashlib.sha256(("%s|%s|%d" % (i, s, x)).encode()).digest()
    return random.Random(int.from_bytes(h[:8], "big"))

def rev_base(want):
    for sh in range(8):
        for line in open(f"{R8}shard{sh:02d}/findings.jsonl"):
            r = json.loads(line)
            if r.get("bucket") == "REVERSE_ASYM" and r["input"] == want:
                m = bytearray(open(f"{R8}shard{sh:02d}/vectors/{r['vector']}", 'rb').read())
                rng = seed_rng(r["input"], r["selector"], r["mut_idx"])
                b = bytearray(m)
                if r["mut"] == "swap2":
                    i = rng.randrange(len(m) - 1); b[i], b[i + 1] = b[i + 1], b[i]
                elif r["mut"] == "bit3":
                    for s in sorted(rng.sample(range(len(m) * 8), 3)):
                        b[s // 8] ^= (1 << (s % 8))
                return bytes(b), r["raw_len"]

print("== count-vs-inherent + L7 + outputs")
base = bytearray(b01)
tests = {
    'move-active->L7(L5=00,L7=02)': {29: 0x00, 33: 0x02},
    'swap-active(L4=02,L5=00)': {27: 0x02, 29: 0x00},
    'move-active->L2(L5=00,L2=02)': {29: 0x00, 23: 0x02},
    'two-act+pop2 (L4=01,L5=02,L0[4]=06)': {27: 0x01, 15: 0x06},
    'two-act+pop2b(L4=02,L5=01,L0[4]=06)': {27: 0x02, 29: 0x01, 15: 0x06},
    'no-act+zero (L5=00,L0[4]=00)': {29: 0x00, 15: 0x00},
    'three-act+pop3(L1=02,L4=01,L5=02,L0[4]=07)': {21: 0x02, 27: 0x01, 15: 0x07},
}
for name, ch in tests.items():
    m = bytearray(base)
    for k, v in ch.items():
        m[k] = v
    print(f"  {name}: {t(m)}")

print("\n== L0[4] tracking: active@L5 vs active@L2 (rows=bitmap, expect same-7 if no track)")
for lact, setup in (('L5', {}), ('L2', {29: 0x00, 23: 0x02})):
    row = []
    for v in (0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80, 0x06):
        m = bytearray(base)
        for k, x in setup.items():
            m[k] = x
        m[15] = v
        st, _, _ = verdict(bytes(m), 0xe00, 100)
        row.append('OK' if st == 'ok' else '..')
    print(f"  active@{lact}: {row} (cols 01,02,04,08,10,20,40,80,06)")

print("\n== L0[6] tracking: active@L5 vs active@L2")
for lact, setup in (('L5', {}), ('L2', {29: 0x00, 23: 0x02})):
    row = []
    for v in (0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80):
        m = bytearray(base)
        for k, x in setup.items():
            m[k] = x
        m[17] = v
        st, _, _ = verdict(bytes(m), 0xe00, 100)
        row.append('OK' if st == 'ok' else '..')
    print(f"  active@{lact}: {row}")

print("\n== s07p L1 tests + L0[4] sweep")
b07, r07 = rev_base('s07-n128-period')
_, _, OUT07 = verdict(b07, 0xe00, r07)
m = bytearray(b07); m[22] = 0x00
print(f"  L1[0]=00: {t(m, r07, OUT07)}")
m = bytearray(b07); m[22] = 0x01
print(f"  L1[0]=01: {t(m, r07, OUT07)}")
m = bytearray(b07); m[22] = 0x03
print(f"  L1[0]=03: {t(m, r07, OUT07)}")
acc = []
for v in range(256):
    m = bytearray(b07); m[15] = v
    st, _, _ = verdict(bytes(m), 0xe00, r07)
    if st == 'ok':
        acc.append(v)
print(f"  s07p @15 base=0x{b07[15]:02x} n={len(acc)} vals:{' '.join('0x%02x' % v for v in acc[:30])}")

print("\n== s11 L2[0]/L7[0] sweeps (find actives)")
b11, r11 = rev_base('s11-n256-alphabet')
for pos, nm in ((29, 'L2[0]'), (54, 'L7[0]')):
    acc = []
    for v in range(256):
        m = bytearray(b11); m[pos] = v
        st, _, _ = verdict(bytes(m), 0xe00, r11)
        if st == 'ok':
            acc.append(v)
    h = [sum(1 for v in acc if (v & 3) == k) for k in range(4)]
    print(f"  s11 {nm}@{pos} base=0x{b11[pos]:02x} n={len(acc)} hist={h}")
