#!/usr/bin/env python3
# census-hw4.py — U-HW4 drift re-run. Same PATS + same per-range/full-text
# reporting as census-2b.py (kept pristine alongside). Two inputs:
#  265-sim: nm ranges + objdump text (same as original)
#  270-host: inspect starts + lldb live-disasm text (extraction malformed for nm/objdump)
import re, subprocess

RE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/hwaccel2"
SLIDE = 0x4BBC000

PATS = {
    "SVE_p_regs": re.compile(r"\bp[0-7]\b"),
    "SVE_z_regs": re.compile(r"\bz([0-9]|[12][0-9]|3[01])\b"),
    "SVE_sme_mnem": re.compile(r"\b(ptrue|pfalse|pfirst|pnext|whilelo|whilehi|whilels|whilehs|whilege|whilelt|ld1b|ld1h|ld1w|ld1d|st1b|st1h|st1w|st1d|ldff1b|ldff1h|ldff1w|ldff1d|cntb|cnth|cntw|cntd|incb|inch|incw|incd|decb|dech|decw|decd|movprfx|rdvl|addvl|addpl|smstart|smstop|fmopa|mopa|psmopa|smmopa|umopa|usmopa|zero|ldr|str)\b.*\b[zp]", re.I),
    "SVE_bare_mnem": re.compile(r"^\s*[0-9a-f]+\s+(ptrue|pfalse|pfirst|pnext|whilelo|whilehi|whilels|whilegt|whilege|movprfx|rdvl|addvl|addpl|smstart|smstop|fmopa|fmops|mopa|mops|psmopa|zero|ptrues|punpklo|punpkhi|uabd|sdot|udot)"),
    "CRYPTO": re.compile(r"\b(aese|aesd|aesmc|aesimc|sha1c|sha1p|sha1m|sha1h|sha1su0|sha1su1|sha256h|sha256h2|sha256su0|sha256su1|sha512h|sha512h2|sha512su0|sha512su1|pmull|pmull2|eor3|rax1|xar|sm3partw1|sm3partw2|sm3ss1|sm3tt1a|sm3tt1b|sm3tt2a|sm3tt2b|sm4e|sm4ekey|bcax)\b"),
    "PAC": re.compile(r"\b(pacia|pacib|pacda|pacdb|paciza|pacizb|paczb|pacnb|autia|autib|autda|autdb|autiza|autizb|braa|braaz|brab|brabz|blraa|blraaz|blrab|blrabz|retaa|retab|ldraa|ldrab|xpaci|xpaclri)\w*\b"),
    "BTI": re.compile(r"\bbti[csj]?\b"),
    "SYSREG": re.compile(r"\b(mrs|msr)\b"),
    "TRAP": re.compile(r"\b(smc|hvc|svc|brk|hlt|brk#)\b"),
    "EVENT": re.compile(r"\b(wfe|wfi|sev|sevl|yield)\b"),
    "BARRIER": re.compile(r"\b(dmb|dsb|isb)\b"),
    "CACHE": re.compile(r"^\s*[0-9a-f]+\s+(dc|ic)\b"),
    "UNKNOWN": re.compile(r"\b(udf|unallocated|\.long|unknown)\b"),
    "NEON_ldst": re.compile(r"\b(ld[1234]|st[1234])\.[1248]*[bhsdq]"),
    "HINT": re.compile(r"\bhint\b"),
}

def parse_objdump(path):
    rows = []
    for ln in open(path, errors="replace"):
        m = re.match(r"^\s*([0-9a-f]+):", ln)
        if m:
            rows.append((int(m.group(1), 16), ln.rstrip("\n")))
    return rows

def parse_lldb(path):
    rows = []
    for ln in open(path, errors="replace"):
        m = re.search(r"0x([0-9a-fA-F]+) <\+\d+>:", ln)
        if m:
            rows.append((int(m.group(1), 16), ln.rstrip("\n")))
    return rows

def nm_ranges(dylib):
    out = subprocess.run(["nm", "-an", dylib], capture_output=True, text=True).stdout.splitlines()
    syms = []
    for ln in out:
        p = ln.split()
        if len(p) >= 3 and p[1] in ("t", "T"):
            syms.append((int(p[0], 16), p[2]))
    syms.sort()
    return syms

def inspect_starts():
    syms = []
    infs = False
    for ln in open(RE + "/logs/host-inspect.txt", errors="replace"):
        if "FUNCTION STARTS" in ln: infs = True; continue
        if infs:
            m = re.search(r"0x([0-9a-fA-F]+)", ln)
            if m: syms.append(int(m.group(1), 16) + SLIDE)
            elif syms: break
    syms.sort()
    # name map from SYMBOLS section
    names = {}
    insym = False
    for ln in open(RE + "/logs/host-inspect.txt", errors="replace"):
        if re.match(r"SYMBOLS", ln.strip()): insym = True; continue
        if re.match(r"STRINGS", ln.strip()): break
        if insym:
            m = re.search(r"(0x[0-9a-fA-F]+).*?(__TEXT,__text).*?(_\S+)", ln)
            if m: names[int(m.group(1), 16) + SLIDE] = m.group(3).strip()
    return [(a, names.get(a, f"sub_{a:x}")) for a in syms]

def census(tag, code, rows, needles):
    print(f"=== {tag}: {len(rows)} insn lines, {len([s for s in code if needles[0] in s[1] or needles[1] in s[1]])} codec syms ===")
    full = {}
    for name, rx in PATS.items():
        full[name] = sum(1 for _, ln in rows if rx.search(ln))
    print("FULL-TEXT:", " ".join(f"{k}={v}" for k, v in full.items()))
    addrs = [a for a, _ in code]
    targets = [(a, n) for a, n in code if needles[0] in n or needles[1] in n]
    for a, n in targets:
        i = addrs.index(a)
        end = addrs[i + 1] if i + 1 < len(addrs) else a + 0x10000
        sub = [(x, ln) for x, ln in rows if a <= x < end]
        hits = {}
        for name, rx in PATS.items():
            hh = [(x, ln.strip()) for x, ln in sub if rx.search(ln)]
            if hh: hits[name] = hh
        print(f"-- {n} [{a:#x}..{end:#x}) n={len(sub)}")
        if not hits:
            print("   clean: no HW patterns")
        for name, hh in hits.items():
            print(f"   {name} x{len(hh)}:")
            for x, ln in hh[:12]:
                print(f"     {x:#x} {ln.strip()[:110]}")
            if len(hh) > 12:
                print(f"     ... +{len(hh)-12} more")
    print()

# 1. 265-sim via nm+objdump (identical method to census-2b.py)
code265 = nm_ranges(RE + "/libcomp-265-sim.dylib")
rows265 = parse_objdump(RE + "/logs/disasm-265-sim.txt")
census("libcomp-265-sim", code265, rows265, ("pal_", "Pal"))

# 2. 270-host via inspect-starts + lldb live disasm
codehost = inspect_starts()
rowshost = parse_lldb(RE + "/logs/host-disasm-full.txt")
census("libcomp-270-host", codehost, rowshost, ("msh_", "Msh"))
