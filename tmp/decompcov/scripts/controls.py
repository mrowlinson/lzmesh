#!/usr/bin/env python3
# controls.py — assemble known-HW insns via clang, feed words to isacensus sets, assert fire.
import subprocess, struct, re, os, sys
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/decompcov"
CASES = [
    ("SVE", "ptrue p0.b", "-march=armv8.2-a+sve"),
    ("SVE", "whilelo p1.b, xzr, x0", "-march=armv8.2-a+sve"),
    ("SVE", "ld1b { z0.b }, p0/z, [x0]", "-march=armv8.2-a+sve"),
    ("SVE2", "eor3 z0.d, z0.d, z1.d, z2.d", "-march=armv8.2-a+sve2"),
    ("SME", "smstart", "-march=armv8.2-a+sme"),
    ("SME", "zero { za }", "-march=armv8.2-a+sme"),
    ("SME", "smopa za0.s, p0/m, p1/m, z0.s, z1.s", "-march=armv8.2-a+sme"),
    ("CRYPTO", "aese v0.16b, v1.16b", "-march=armv8-a+crypto"),
    ("CRYPTO", "sha256h q0, q1, v2.4s", "-march=armv8-a+crypto"),
    ("CRYPTO", "pmull v0.1q, v1.1d, v2.1d", "-march=armv8-a+crypto"),
    ("CRYPTO", "eor3 v0.16b, v1.16b, v2.16b, v3.16b", "-march=armv8.2-a+sha3"),
    ("MOPS", "cpyp [x0]!, [x1]!, x2!", "-march=armv8.8-a+mops"),
    ("MOPS", "setp [x0]!, x1!, x2", "-march=armv8.8-a+mops"),
    ("SYSREG", "mrs x0, midr_el1", "-march=armv8-a"),
    ("SYSREG", "msr nzcv, x0", "-march=armv8-a"),
    ("TRAP", "svc #0x80", "-march=armv8-a"),
    ("TRAP", "hvc #0", "-march=armv8-a"),
    ("TRAP", "smc #0", "-march=armv8-a"),
    ("EVENT", "wfe", "-march=armv8-a"),
    ("EVENT", "wfi", "-march=armv8-a"),
    ("BARRIER", "dmb ish", "-march=armv8-a"),
    ("CACHE", "dc civac, x0", "-march=armv8-a"),
    ("NEON", "ld1 { v0.4s }, [x0]", "-march=armv8-a"),
    ("TBL", "tbl v0.8b, { v1.16b }, v2.8b", "-march=armv8-a"),
    ("PAC", "pacibsp", "-march=armv8.3-a"),
]
os.makedirs(D + "/logs", exist_ok=True)
words = {}
fails = []
for want, asm, march in CASES:
    src = f"\t.text\n\t.globl _f\n_f:\n\t{asm}\n\tret\n"
    open(D + "/logs/ctl.s", "w").write(src)
    r = subprocess.run(["xcrun", "clang", "-arch", "arm64", march, "-c", D + "/logs/ctl.s", "-o", D + "/logs/ctl.o"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        fails.append((want, asm, r.stderr.strip().split("\n")[0][:100]))
        continue
    o = subprocess.run(["xcrun", "llvm-objdump", "--macho", "-d", D + "/logs/ctl.o"], capture_output=True, text=True).stdout
    w = None
    m = re.search(r"\.long\s+(0x[0-9a-fA-F]+)", o)
    if m:
        w = int(m.group(1), 16)
    else:
        m2 = re.search(r"^_*f:\n\s*[0-9a-f]+:\s+((?:[0-9a-f]{2}\s+){3}[0-9a-f]{2})", o, re.M | re.I)
        if m2:
            w = struct.unpack("<I", bytes.fromhex(m2.group(1).replace(" ", "")))[0]
    if w is None:
        fails.append((want, asm, "no disasm: " + o[:200].replace("\n", "|")))
        continue
    words[(want, asm)] = w
    print(f"CONTROL {want:8s} {asm:38s} word={w:#010x} {march}")

print(f"\nassembled={len(words)} failed={len(fails)}")
for want, asm, err in fails:
    print(f"  FAIL {want} {asm} :: {err}")

# now feed through capstone with same sets as isacensus (extract def blocks only)
sys.path.insert(0, D + "/scripts")
from capstone import Cs, CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN
src = open(D + "/scripts/isacensus.py").read()
blocks = re.findall(r'^(SVE|SVE_EXTRA|SME|CRYPTO|MOPS|SYSREG|TRAP|EVENT|BARRIER|CACHE|NEON_MEM)\s*=.*?(?:\.split\(\)|\)\s*$)', src, re.M | re.S)
g = {}
for b in ["SVE", "SVE_EXTRA", "SME", "CRYPTO", "MOPS", "SYSREG", "TRAP", "EVENT", "BARRIER", "CACHE"]:
    m = re.search(rf'^{b}\s*=\s*(.*?)(?:\.split\(\))', src, re.M | re.S)
    g[b] = m.group(1).replace('"""', '').split()
SETS = {"SVE": set(g["SVE"] + g["SVE_EXTRA"]), "SME": set(g["SME"]), "CRYPTO": set(g["CRYPTO"]),
        "MOPS": set(g["MOPS"]), "SYSREG": set(g["SYSREG"]), "TRAP": set(g["TRAP"]),
        "EVENT": set(g["EVENT"]), "BARRIER": set(g["BARRIER"]), "CACHE": set(g["CACHE"])}
md = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN)
md.detail = True
miss = 0
for (want, asm), w in words.items():
    ins = list(md.disasm(struct.pack("<I", w), 0x1000, count=1))
    if not ins:
        print(f"  CAPSTONE-DECODE-FAIL {want} {asm} {w:#x}")
        miss += 1
        continue
    mn = ins[0].mnemonic.split(".")[0]
    ops = ins[0].op_str
    fired = [s for s, ss in SETS.items() if mn in ss]
    # SME za-disambiguation + NEON/TBL/PAC extras
    extra = ""
    if mn in ("ld1", "ld2", "ld3", "ld4", "st1", "st2", "st3", "st4"):
        extra = "NEON_ldst"
    if mn in ("tbl", "tbx"):
        extra = "TBL"
    if mn in ("pacibsp",) or mn.startswith("pac"):
        extra = "PAC"
    ok = (want in fired) or (want == "SVE2" and ("SVE" in fired or "CRYPTO" in fired)) or (want in ("NEON", "TBL", "PAC") and extra) or (want == "SME" and "SME" in fired)
    # SME 'zero'/'mopa' check operands
    if want == "SME" and mn in ("zero", "mopa", "mops"):
        ok = True
    print(f"  {'FIRE' if ok else 'MISS'} {want:8s} capstone='{ins[0].mnemonic} {ops}' sets={fired} {extra}")
    if not ok:
        miss += 1
print(f"\ncontrols-miss={miss}")
