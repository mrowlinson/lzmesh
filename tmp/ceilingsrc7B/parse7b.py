import re, sys
for path in sys.argv[1:]:
    t = open(path).read().splitlines()
    print("="*100); print("FILE", path)
    for l in t:
        if l.startswith("DRIVE7B host") or l.startswith("DRIVE7B P-") or l.startswith("DRIVE7B bpB") or l.startswith("n="):
            print(" ", l.strip())
    # ordered captures
    x19=[]; w8=[]; w9b2=[]; mem=[]; callers=[]; w9b0=None; spb0=None
    for i,l in enumerate(t):
        if l.strip()=="(lldb)  p/x $x19": x19.append(t[i+1].split()[-1])
        elif l.strip()=="(lldb)  p/x $w8": w8.append(t[i+1].split()[-1])
        elif l.strip()=="(lldb)  p/x $w9":
            v=t[i+1].split()[-1]
            (w9b2 if x19 else [None])  # w9 before any x19 => B0
            if not x19 and w9b0 is None: w9b0=v
            else: w9b2.append(v)
        elif l.strip()=="(lldb)  p/x $sp": spb0=t[i+1].split()[-1]
        elif re.match(r"0x[0-9a-f]+: 0x[0-9a-f]+ 0x[0-9a-f]+", l.strip()):
            mem.append(l.strip())
        elif "frame #1:" in l and "msh_encode_buffer" in l: callers.append(l.strip().split("msh_encode_buffer")[1].strip())
    print(f"  B0: w9={w9b0} sp={spb0}")
    for k in range(len(x19)):
        print(f"  B2hit{k+1}: x19={x19[k]} w8(new)={w8[k]} w9(2x)={w9b2[k]} mem={mem[k] if k<len(mem) else '?'} caller=enc{callers[k] if k<len(callers) else '?'}")
    for l in t:
        if "hit count" in l and ("2:" in l or "3:" in l or "2.1" in l or "3.1" in l): print("  ", l.strip())
