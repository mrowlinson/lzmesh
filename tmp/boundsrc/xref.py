import re, sys
path, lo, hi, tpage = sys.argv[1], int(sys.argv[2],16), int(sys.argv[3],16), sys.argv[4]
lines = open(path, errors="replace").read().splitlines()
cur = "?"
for i, line in enumerate(lines):
    m = re.match(r"^([0-9a-fA-F]+) <([^>]+)>:$", line.strip())
    if m: cur = m.group(2); continue
    m = re.match(r"^([0-9a-fA-F]+):\s+([0-9a-fA-F ]+?)\s{2,}(.*)$", line.rstrip("\n"))
    if not m: continue
    addr = int(m.group(1),16)
    if not (lo <= addr < hi): continue
    asm = m.group(3)
    if tpage in asm and re.search(r"\b(adrp?|ldr|add)\b", asm):
        print(f"--- ctx @{addr:#x} <{cur}> ---")
        for j in range(max(0,i-2), min(len(lines),i+7)):
            print(f"  {lines[j][:110]}")
