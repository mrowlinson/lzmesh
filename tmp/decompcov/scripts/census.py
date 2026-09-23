#!/usr/bin/env python3
# census.py — function census per dylib: nm ranges + gap/prologue scan + codec bounds.
# stdlib + capstone. Usage: census.py <dylib> <tagneedle1,tagneedle2> ; prints report.
import subprocess, struct, sys, re

from capstone import Cs, CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN

DYLIB = sys.argv[1]
NEEDLES = sys.argv[2].split(",") if len(sys.argv) > 2 else ["msh_", "Msh"]

def otool_text_info(path):
    out = subprocess.run(["otool", "-l", path], capture_output=True, text=True).stdout
    # find sectname __text block
    m = re.search(r"sectname __text\s+segname __TEXT\s+addr (0x[0-9a-f]+)\s+size (0x[0-9a-f]+)\s+offset (\d+)", out)
    assert m, "no __text found"
    return int(m.group(1), 16), int(m.group(2), 16), int(m.group(3))

def nm_code_syms(path):
    out = subprocess.run(["nm", "-an", path], capture_output=True, text=True).stdout.splitlines()
    syms = []
    for ln in out:
        p = ln.split()
        if len(p) >= 3 and p[1] in ("t", "T"):
            syms.append((int(p[0], 16), p[1], p[2]))
    syms.sort()
    return syms

def nm_data_syms(path):
    out = subprocess.run(["nm", "-an", path], capture_output=True, text=True).stdout.splitlines()
    syms = []
    for ln in out:
        p = ln.split()
        if len(p) >= 3 and p[1] in ("s", "S", "d", "D", "b", "B"):
            syms.append((int(p[0], 16), p[1], p[2]))
    syms.sort()
    return syms

taddr, tsize, toff = otool_text_info(DYLIB)
raw = open(DYLIB, "rb").read()
text = raw[toff:toff + tsize]
nwords = tsize // 4
words = struct.unpack_from("<%dI" % nwords, text)
print(f"DYLIB={DYLIB}\n__text addr={taddr:#x} size={tsize} ({tsize//4} words) fileoff={toff}")

csyms = nm_code_syms(DYLIB)
print(f"nm code syms: {len(csyms)} (t={sum(1 for _,t,_ in csyms if t=='t')} T={sum(1 for _,t,_ in csyms if t=='T')})")

# ranges: end = next code sym addr, else text end; clip to text
ranges = []
for i, (a, ty, n) in enumerate(csyms):
    if not (taddr <= a < taddr + tsize):
        continue
    if i + 1 < len(csyms) and taddr <= csyms[i+1][0] <= taddr + tsize:
        end = csyms[i+1][0]
    else:
        end = taddr + tsize
    ranges.append((a, end, ty, n))
covered = sum(e - s for s, e, _, _ in ranges)
print(f"ranges in __text: {len(ranges)} covered={covered}B ({100.0*covered/tsize:.2f}%) uncovered={tsize-covered}B")

# gaps = text regions not covered by nm ranges
gaps = []
cur = taddr
for s, e, _, _ in ranges:
    if s > cur:
        gaps.append((cur, s))
    cur = max(cur, e)
if cur < taddr + tsize:
    gaps.append((cur, taddr + tsize))
print(f"gaps (unnamed regions): {len(gaps)} total={sum(e-s for s,e in gaps)}B")
for s, e in gaps[:40]:
    print(f"  gap {s:#x}..{e:#x} size={e-s}")

# capstone full-text decode: check every word decodes + prologue mnemonics at gap starts
md = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN)
md.detail = False
# decode word by word to get per-address mnemonic (slow-ish but exact); ~100k insns ok
url_fail = []
mn_at = {}
count = 0
for i in range(nwords):
    wbytes = text[i*4:i*4+4]
    ins = list(md.disasm(wbytes, taddr + i*4, count=1))
    count += 1
    if not ins:
        url_fail.append(taddr + i*4)
    else:
        mn_at[taddr + i*4] = (ins[0].mnemonic, ins[0].op_str)
print(f"capstone single-word decode: ok={len(mn_at)} fail={len(url_fail)}")
if url_fail:
    print(f"  first fails: {[hex(a) for a in url_fail[:20]]}")
    # check fails are zero pads
    from collections import Counter
    vals = Counter(words[(a - taddr)//4] for a in url_fail)
    print(f"  fail word values: {vals.most_common(10)}")

# prologue classification at gap starts
print("gap-start mnemonics (prologue scan):")
PROL = ("stp", "pacibsp", "pacib", "sub", "mov", "adrp", "b", "cbz", "cbnz", "cmp", "tbnz", "tbz", "ldp", "str", "stur")
for s, e in gaps[:40]:
    mn = mn_at.get(s, ("?", "?"))
    print(f"  {s:#x} size={e-s:5d} first={mn[0]} {mn[1][:40]}")

# codec ranges
codec = [(s, e, ty, n) for s, e, ty, n in ranges if any(nd in n for nd in NEEDLES)]
print(f"\ncodec syms ({','.join(NEEDLES)}): {len(codec)}")
ctot = 0
for s, e, ty, n in codec:
    ctot += e - s
    # count capstone fails inside
    fails = [a for a in url_fail if s <= a < e]
    print(f"  {n} [{s:#x}..{e:#x}) size={e-s} nwords={(e-s)//4} capstone-fail={len(fails)}")
print(f"codec total={ctot}B ({100.0*ctot/tsize:.2f}% of __text)")

# contiguity check
if codec:
    codec_sorted = sorted(codec)
    contig = all(codec_sorted[i][1] == codec_sorted[i+1][0] for i in range(len(codec_sorted)-1))
    print(f"codec contiguous: {contig} span=[{codec_sorted[0][0]:#x}..{codec_sorted[-1][1]:#x}) spanbytes={codec_sorted[-1][1]-codec_sorted[0][0]}")

# data syms: codec-owned tables
dsyms = nm_data_syms(DYLIB)
codec_data = [(a, t, n) for a, t, n in dsyms if any(nd in n for nd in NEEDLES)]
print(f"\ncodec data syms: {len(codec_data)}")
for a, t, n in codec_data:
    print(f"  {a:#x} {t} {n}")
