#!/usr/bin/env python3
# isacensus.py — FULL-ISA census over 100% of __text. capstone word decode + HW sets.
# Usage: isacensus.py <dylib|rawbin> <basehex> <offhex|auto> <lenhex|auto> <tag>
# For rawbin (host-text.bin): base=slid __text addr, off=0, len=filesize.
import subprocess, struct, sys, re
from capstone import Cs, CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN

PATH, BASE, OFF, LEN, TAG = sys.argv[1], int(sys.argv[2], 16), sys.argv[3], sys.argv[4], sys.argv[5]
FULL = len(sys.argv) > 6 and sys.argv[6] == "full"
import json as _json, os as _os

def otool_text_info(path):
    out = subprocess.run(["otool", "-l", path], capture_output=True, text=True).stdout
    m = re.search(r"sectname __text\s+segname __TEXT\s+addr (0x[0-9a-f]+)\s+size (0x[0-9a-f]+)\s+offset (\d+)", out)
    return int(m.group(1), 16), int(m.group(2), 16), int(m.group(3))

if OFF == "auto":
    base, size, off = otool_text_info(PATH)
else:
    base, off, size = BASE, int(OFF, 16), int(LEN, 16)
raw = open(PATH, "rb").read()
text = raw[off:off + size]
nwords = size // 4
print(f"[{TAG}] base={base:#x} size={size} words={nwords}")

# HW mnemonic sets (capstone mnemonics, lowercase, base form before '.' split)
SVE = """ptrue pfalse pfirst pnext rdffr wrffr whilelo whilehi whilels whilehs
whilege whilelt whilegt setffr rdvl addvl addpl cntb cnth cntw cntd incb inch incw incd
decb dech decw decd sqincb uqincb ld1b ld1h ld1w ld1d st1b st1h st1w st1d ldff1b ldff1h
ldff1w ldff1d ld1rob ld1rqb gather load scatter store ptest
movprfx punpklo punpkhi splice revb revh revw revd compact clasta clastb faddv fmaxv fminv
eorv orv andv sdot udot usdot mla mls index adr fcpy fexpa cmpeq cmpne cmpge cmpgt cmplo cmphi
brka brkb brkn brkpa brkpb brkpn sel splice tbl tmad fmla fmls ptrue punpk zip1 zip2 uzp1 uzp2 trn1 trn2 rev""".split()
SVE_EXTRA = "cdot bfmaxnm bfminnm bfmla bfmlalb sra xar fclamp fmaxqv fminqv".split()
SME = """smstart smstop zero smopa smops umopa umops sumopa sumops usmopa usmops
fmopa fmops bfmopa bfmops bmopa bmops
ldrzt strzt addha addva cvtn cntm ld1q st1q write""".split()
# note: SME ld1q/st1q share ld1/st1 base; handled via operand text (za regs) + explicit mops below
CRYPTO = """aese aesd aesmc aesimc sha1c sha1p sha1m sha1h sha1su0 sha1su1 sha256h sha256h2
sha256su0 sha256su1 sha512h sha512h2 sha512su0 sha512su1 pmull pmull2 eor3 bcax rax1
sm3partw1 sm3partw2 sm3ss1 sm3tt1a sm3tt1b sm3tt2a sm3tt2b sm4e sm4ekey""".split()
MOPS = """cpyp cpym cpyf cpyfp cpyfm cpyfe setp setm sete""".split()
SYSREG = """mrs msr sys sysl""".split()
TRAP = """svc hvc smc brk hlt dcps1 dcps2 dcps3""".split()
EVENT = """wfe wfi sev sevl yield""".split()
BARRIER = """dmb dsb isb ssbb pssbb csdb dmb ish""".split()
CACHE = """dc ic at tlbi""".split()
PAC = """pacia pacib pacda pacdb paciza pacizb pacnb pacnzb autia autib autda autdb autiza autizb
braa braaz brab brabz blraa blraaz blrab blrabz retaa retab ldraa ldrab xpaci xpaclri pacia1716
paciaz paciasp paciaz pacnbiasp hint""".split()  # hint tracked separately too
NEON_MEM = ("ld1", "ld2", "ld3", "ld4", "st1", "st2", "st3", "st4")

SETS = {"SME": set(SME), "CRYPTO": set(CRYPTO),
        "MOPS": set(MOPS), "SYSREG": set(SYSREG), "TRAP": set(TRAP),
        "EVENT": set(EVENT), "BARRIER": set(BARRIER), "CACHE": set(CACHE)}
# SVE handled separately: operand-gated (z/p regs) to exclude NEON/scalar overlap
SVE_EXCLUSIVE = set((SVE + SVE_EXTRA)) - {"tbl", "tbx", "zip1", "zip2", "uzp1", "uzp2",
    "trn1", "trn2", "adr", "rev", "index", "sel", "mov", "dup", "mla", "mls", "eor3",
    "add", "sub", "mul", "orr", "eor", "and", "bic", "lsl", "lsr", "asr", "splice",
    "compact", "fmla", "fmls", "sdot", "udot"}
ZPRE = re.compile(r"\b[zp]\d{1,2}\b")

md = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN)
md.detail = True
hits = {k: [] for k in SETS}
hits["SVE"] = []
hits["NEON_ldst"] = []
hits["TBL"] = []
hits["PAC"] = []
hits["HINT"] = []
fails = []
blr = []
bl_external = []  # (pc, target) computed later with text bounds
import capstone as C
ok = 0
for i in range(nwords):
    pc = base + i * 4
    ins = list(md.disasm(text[i*4:i*4+4], pc, count=1))
    if not ins:
        fails.append(pc)
        continue
    ok += 1
    mn = ins[0].mnemonic.split(".")[0]
    ops = ins[0].op_str
    w = struct.unpack_from("<I", text, i*4)[0]
    if mn in SVE_EXCLUSIVE or (ZPRE.search(ops) and mn not in ("bl", "b")):
        # exclude bl/b (target addrs can't match z/p anyway; belt+suspenders)
        hits["SVE"].append((pc, f"{w:#010x} " + ins[0].mnemonic + " " + ops))
    for sname, sset in SETS.items():
        if mn in sset:
            # disambiguate: SME 'movt/strt/ldr' etc only count with za regs; skip bare
            if sname == "SME" and mn in ("ldrzt", "strzt", "addha", "addva", "cvtn", "cntm", "ld1q", "st1q", "write"):
                if "za" not in ops and "zt0" not in ops:
                    continue
            hits[sname].append((pc, f"{w:#010x} " + ins[0].mnemonic + " " + ops))
            break
    if mn in NEON_MEM:
        hits["NEON_ldst"].append((pc, ins[0].mnemonic + " " + ops))
    if mn in ("tbl", "tbx"):
        hits["TBL"].append((pc, ins[0].mnemonic + " " + ops))
    if mn in ("pacibsp", "pacia", "pacib", "autibsp", "retab", "braa", "blraa", "blrab", "autia", "autib", "paciza", "autiza", "xpacd", "pacda", "autda") or mn.startswith("pac") or mn.startswith("aut") or mn in ("braa", "blraa", "retab"):
        hits["PAC"].append((pc, ins[0].mnemonic + " " + ops))
    if mn == "hint":
        hits["HINT"].append((pc, ops))
    if mn == "blr":
        blr.append((pc, ops))
    if mn == "bl":
        # decode target from word
        w = struct.unpack_from("<I", text, i*4)[0]
        imm = w & 0x3FFFFFF
        if imm & 0x2000000:
            imm -= 0x4000000
        tgt = (pc + imm * 4) & 0xFFFFFFFFFFFF
        if not (base <= tgt < base + size):
            bl_external.append((pc, tgt))

print(f"decoded={ok} fails={len(fails)}")
for k in ["SVE"] + list(SETS) + ["NEON_ldst", "TBL", "PAC", "HINT"]:
    v = hits[k]
    print(f"{k}: {len(v)}")
    show = v if FULL else v[:15]
    for pc, t in show:
        print(f"  {pc:#x} {t[:90]}")
    if not FULL and len(v) > 15:
        print(f"  ... +{len(v)-15} more")
print(f"BLR: {len(blr)}")
for pc, t in (blr if FULL else blr[:10]):
    print(f"  {pc:#x} blr {t[:60]}")
print(f"BL-external: {len(bl_external)}")
from collections import Counter
tc = Counter(t for _, t in bl_external)
for t, c in tc.most_common(20):
    print(f"  tgt={t:#x} n={c}")
print(f"FAILS: {len(fails)}")
print(" ".join(f"{a:#x}" for a in (fails if FULL else fails[:30])))
if FULL:
    out = {"tag": TAG, "base": base, "size": size,
           "hits": {k: [[pc, t] for pc, t in v] for k, v in hits.items()},
           "blr": blr, "bl_external": bl_external, "fails": fails}
    jp = f"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/decompcov/logs/isa-{TAG}.json"
    _json.dump(out, open(jp, "w"))
    print(f"wrote {jp}")
