#!/usr/bin/env python3
"""probe_final — index-skip forges + SAME-swap nontriviality + ext-run sweeps + bit2 trigger (oracle-only)."""
import sys, json, hashlib, random, struct
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict, encode

R8 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round8/'
QP = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/'
ALG = {'0xe00': 0xe00, '0xe01': 0xe01, '0xe05': 0xe05, '0xe09': 0xe09}
b01 = open(QP + 'R8R1-base.bin', 'rb').read()
_, _, OUT01 = verdict(b01, 0xe00, 100)

def seed_rng(i, s, x):
    h = hashlib.sha256(("%s|%s|%d" % (i, s, x)).encode()).digest()
    return random.Random(int.from_bytes(h[:8], "big"))

print("== SAME-index-swap nontriviality (base bytes at sites)")
for want in (('s02-n4095-period', '0xe01'), ('s03-n257-period', '0xe09')):
    for sh in range(8):
        for line in open(f"{R8}shard{sh:02d}/findings.jsonl"):
            r = json.loads(line)
            if r.get("bucket") == "DEC_ZERO_ASYM" and (r["input"], r["selector"]) == want and r["mut"] == "swap2":
                m = open(f"{R8}shard{sh:02d}/vectors/{r['vector']}", 'rb').read()
                rng = seed_rng(r["input"], r["selector"], r["mut_idx"])
                i = rng.randrange(len(m) - 1)
                print(f"  {want} swap@{i}: mut[{i},{i + 1}]={m[i]:02x}{m[i + 1]:02x} "
                      f"base=[{m[i + 1]:02x}{m[i]:02x}] trivial={m[i] == m[i + 1]}")

print("\n== s01-base index corruption (S3.3.d skip? dc=0,m=2110)")
tests = {
    'idx[35..38]=FF keep-ib': {35: 0xFF, 36: 0xFF, 37: 0xFF, 38: 0xFF},
    'idx[35..39]=FF (ib->31)': {35: 0xFF, 36: 0xFF, 37: 0xFF, 38: 0xFF, 39: 0xFF},
    'idx-bit (35 ^= 0x01)': {35: b01[35] ^ 0x01},
    'idx-bit (39 ^= 0x04)': {39: b01[39] ^ 0x04},
}
for name, ch in tests.items():
    m = bytearray(b01)
    for k, v in ch.items():
        m[k] = v
    st, ret, out = verdict(bytes(m), 0xe00, 100)
    extra = '' if st == 'refused' else (' SAME' if out == OUT01 else ' DIFF')
    print(f"  {name}: {st}/{ret}{extra}")

print("\n== n=513 ext-run repbytes sweeps (bytes 12..15)")
e = encode(b'A' * 513, 0xe00)
ds, bo, fo = struct.unpack_from("<IHH", e, 1)
print(f"  ds={ds} bo={bo} fo={fo} rep={list(e[9:bo])}")
stb, retb, outb = verdict(e, 0xe00, 513)
for pos in range(9, bo):
    acc = []
    same = 0
    for v in range(256):
        m = bytearray(e); m[pos] = v
        st, ret, out = verdict(bytes(m), 0xe00, 513)
        if st == "ok":
            acc.append(v)
            if out == outb:
                same += 1
    lo, hi = (min(acc), max(acc)) if acc else (-1, -1)
    print(f"  @{pos} base=0x{e[pos]:02x} n={len(acc)} same-out={same} [{lo},{hi}]")

print("\n== s02-e01-bo==fo byte23 sweep (ignored-bit site)")
for sh in range(8):
    for line in open(f"{R8}shard{sh:02d}/findings.jsonl"):
        r = json.loads(line)
        if r.get("bucket") == "DEC_ZERO_ASYM" and r["input"] == 's02-n65-sparse' and r["selector"] == '0xe01':
            m = open(f"{R8}shard{sh:02d}/vectors/{r['vector']}", 'rb').read()
            rng = seed_rng(r["input"], r["selector"], r["mut_idx"])
            b = bytearray(m)
            s = rng.randrange(len(m) * 8); b[s // 8] ^= (1 << (s % 8))
            b = bytes(b)
            acc = []
            stb, retb, outb = verdict(b, 0xe01, 65)
            for v in range(256):
                m2 = bytearray(b); m2[23] = v
                st, _, out = verdict(bytes(m2), 0xe01, 65)
                if st == "ok":
                    acc.append((v, out == outb))
            print(f"  base23=0x{b[23]:02x} n={len(acc)} same={sum(1 for _, s in acc if s)}")
            print('  ' + ' '.join('0x%02x%s' % (v, '' if s else '*') for v, s in acc[:64]) + ('...' if len(acc) > 64 else ''))
            print('  (* = decodes-through with different output)')

print("\n== bit2-trigger confirm + s07-sparse-analog")
m = bytearray(b01); m[23] = 0x44; m[15] = 0x06
st, _, _ = verdict(bytes(m), 0xe00, 100)
print(f"  L2=0x44+L0[4]=06: {st} (predict refused: bit2 set)")
m = bytearray(b01); m[23] = 0x40; m[15] = 0x06
st, _, _ = verdict(bytes(m), 0xe00, 100)
print(f"  L2=0x40+L0[4]=06: {st} (predict ok: bit2 clear)")
m = bytearray(b01); m[29] = 0x00; m[25] = 0x02
st1, _, _ = verdict(bytes(m), 0xe00, 100)
m[25] = 0xD8
st2, _, _ = verdict(bytes(m), 0xe00, 100)
print(f"  active@L3: {st1}; active@L3+L3=d8: {st2} (predict ok/refused)")
