#!/usr/bin/env python3
"""verify_round1.py — check output bytes for round1 ACCEPTs."""
import subprocess
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffmin"
def expected(lit, ds=100):
    return bytes(lit)+bytes([lit[-1]])*(ds-len(lit))
def full(name):
    r=subprocess.run([f"{D}/huffmin_probe",f"{D}/mut/{name}.lz","1048576","--hex","200"],capture_output=True,text=True)
    for line in r.stdout.splitlines():
        if line.startswith("full_hex="): return bytes.fromhex(line[9:])
        if line.startswith("ret="): pass
    # parse ret
    ret=None
    for line in r.stdout.splitlines():
        if line.startswith("file="):
            for tok in line.split():
                if tok.startswith("ret="): ret=int(tok[4:])
    return f"NO-FULL ret={ret}"
cases={
 "a_k2_min1_valid": bytes([0x41,0x42]*10),
 "a_k3_min1_valid": bytes(([0x41,0x42,0x43]*7)[:20]),
 "b_k4_min1": bytes(([0x41,0x42,0x43,0x44]*5)),
 "b_k4_min2": bytes(([0x41,0x42,0x43,0x44]*5)),
 "b_k8_min3": bytes(([0x40,0x41,0x42,0x43,0x44,0x45,0x46,0x47]*3)[:20]),
 "b_k8_min2_valid": bytes(([0x40,0x41,0x42,0x43,0x44,0x45,0x46,0x47]*3)[:20]),
 "d_extra_empty_group": bytes([0x41,0x42]*10),
}
for n,lit in cases.items():
    f=full(n)
    e=expected(lit)
    print(f"{n}: {'MATCH' if f==e else 'MISMATCH'} len={len(f) if isinstance(f,bytes) else f}")
    if f!=e and isinstance(f,bytes):
        print(" exp",e[:64].hex()); print(" got",f[:64].hex())
# d_len0 special: intended has len0 sym, expect substitution all-41
f=full("d_len0_payload")
print("d_len0_payload full:", f[:64].hex() if isinstance(f,bytes) else f, "len", len(f) if isinstance(f,bytes) else "")
print("d_len0 all-41?", f==bytes([0x41]*100) if isinstance(f,bytes) else False)
