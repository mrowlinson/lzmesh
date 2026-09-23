#!/usr/bin/env python3
"""walk all corpora — own code"""
import subprocess, os, glob
D="/Users/mrowlinson/Projects/LZMESH/tmp/re/container"
CRE=f"{D}/cre"
C=f"{D}/corpora"
E=f"{D}/encoded"
os.makedirs(E, exist_ok=True)
log=open(f"{D}/walk_all.log","w")
ok=0; total=0
for inp in sorted(glob.glob(f"{C}/*.bin")):
    base=os.path.basename(inp)
    enc=f"{E}/{base}.lzmesh"
    r1=subprocess.run([CRE,"enc",inp,enc],capture_output=True,text=True)
    log.write(f"=== {base} ===\n{r1.stdout}{r1.stderr}\n")
    print(f"=== {base} === {r1.stdout.strip()}")
    # orig len
    orig=os.path.getsize(inp)
    # walk (if enc exists; empty input -> enc may be 1 byte ff, still walk)
    import pathlib
    if not pathlib.Path(enc).exists():
        # encode returned 0? check: empty input should produce 1 byte ff, not 0
        log.write(f"NO ENC FILE\n")
        print("  NO ENC FILE")
        continue
    r2=subprocess.run([CRE,"walk",enc,str(orig)],capture_output=True,text=True)
    log.write(r2.stdout+r2.stderr+f"exit={r2.returncode}\n")
    print(r2.stdout.strip().splitlines()[-1] if r2.stdout.strip() else f"walk exit {r2.returncode}")
    # head hex
    data=open(enc,"rb").read()
    log.write(f"enc_len={len(data)} head={data[:32].hex(' ')} tail={data[-16:].hex(' ') if len(data)>16 else ''}\n")
    total+=1
    if r2.returncode==0:
        # also check sum_match if orig known
        if f"sum_match=yes" in r2.stdout or orig==0:
            ok+=1
        else:
            # for empty, sum=0 orig=0 -> match yes; our harness prints sum_match
            if "sum_match=yes" in r2.stdout:
                ok+=1
    else:
        log.write("WALK FAIL\n")
log.close()
print(f"WALK_OK={ok}/{total}")
