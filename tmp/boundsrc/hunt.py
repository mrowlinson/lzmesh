import re, sys
path, lo, hi = sys.argv[1], int(sys.argv[2],16), int(sys.argv[3],16)
cur = "?"
numpat = re.compile(r"#(0x[0-9a-fA-F]+|\d+)")
targets = {0xfff,0x1000,4095,4096,0xffff,0x10000,65535,65536,
           0xfffff,0x100000,1048575,1048576,0xff,255,0xff00,0xf000}
hits = []
for line in open(path, errors="replace"):
    m = re.match(r"^([0-9a-fA-F]+) <([^>]+)>:$", line.strip())
    if m:
        cur = m.group(2); continue
    m = re.match(r"^([0-9a-fA-F]+):\s+([0-9a-fA-F ]+?)\s{2,}(.*)$", line.rstrip("\n"))
    if not m: continue
    addr = int(m.group(1),16)
    if not (lo <= addr < hi): continue
    asm = m.group(3)
    nums = []
    for nm in numpat.findall(asm):
        try: nums.append(int(nm,0))
        except ValueError: pass
    tag = []
    for v in nums:
        if v in targets: tag.append(hex(v))
    low = asm.lower()
    if re.search(r"\btbz\b.*#(?:12|16|20)\b", low) or re.search(r"\btbnz\b.*#(?:12|16|20)\b", low):
        tag.append("TBZ/TBNZ-12/16/20")
    if "lsl #12" in low and any(v in (0x10,0x100,16,256) for v in nums):
        tag.append("SHL12-bound+1")
    if re.search(r"\bmovk?\b", low) and any(v in (0xffff,0xf,0xff,15,255) for v in nums):
        tag.append("MOVZ/K-frag")
    if tag:
        hits.append((addr, m.group(2).strip(), asm.strip(), cur, ",".join(tag)))
for addr, b, asm, fn, tag in hits:
    print(f"{addr:#x} {b} :: {asm} :: <{fn}> :: {tag}")
print(f"# hits={len(hits)} range={lo:#x}..{hi:#x}", file=sys.stderr)
