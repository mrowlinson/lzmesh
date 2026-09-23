#!/usr/bin/env python3
# Phase 2b: HW-instruction census. Slices Msh/Pal ranges from objdump text,
# counts HW patterns per range + full-text controls. No decompiler. stdlib only.
import re, sys, subprocess

HW = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/hwaccel"
TARGETS = {
    "libcomp-265-sim": ("pal_", "Pal"),
    "libcomp-270-sim": ("msh_", "Msh"),
    "libcomp-2651-device": ("pal_", "Pal"),
}

PATS = {
    "SVE_p_regs": re.compile(r"\bp[0-7]\b"),
    "SVE_z_regs": re.compile(r"\bz([0-9]|[12][0-9]|3[01])\b"),
    "SVE_sme_mnem": re.compile(r"\b(ptrue|pfalse|pfirst|pnext|whilelo|whilehi|whilels|whilehs|whilege|whilelt|ld1b|ld1h|ld1w|ld1d|st1b|st1h|st1w|st1d|ldff1b|ldff1h|ldff1w|ldff1d|cntb|cnth|cntw|cntd|incb|inch|incw|incd|decb|dech|decw|decd|movprfx|rdvl|addvl|addpl|smstart|smstop|fmopa|mopa|psmopa|smmopa|umopa|usmopa|zero|ldr|str)\b.*\b[zp]", re.I),
    "SVE_bare_mnem": re.compile(r"^\s*[0-9a-f]+\s+(ptrue|pfalse|pfirst|pnext|whilelo|whilehi|whilels|whilehs|whilege|whilelt|whilegt|whilege|movprfx|rdvl|addvl|addpl|smstart|smstop|fmopa|fmops|mopa|mops|psmopa|zero|ptrues|punpklo|punpkhi|uabd|sdot|udot)"),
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

def nm_ranges(dylib):
    out = subprocess.run(["nm", "-an", dylib], capture_output=True, text=True).stdout.splitlines()
    syms = []
    for ln in out:
        p = ln.split()
        if len(p) >= 3 and p[1] in ("t", "T"):
            syms.append((int(p[0], 16), p[2]))
    syms.sort()
    return syms

def parse_disasm(path):
    # returns list of (addr, text-line)
    rows = []
    for ln in open(path, errors="replace"):
        m = re.match(r"^([0-9a-f]+):", ln.strip().lower().replace(" ", "", 0) if False else ln)
        m = re.match(r"^\s*([0-9a-f]+):", ln)
        if m:
            rows.append((int(m.group(1), 16), ln.rstrip("\n")))
    return rows

for T, needles in TARGETS.items():
    dylib = f"{HW}/{T}.dylib"
    syms = nm_ranges(dylib)
    code = [s for s in syms]
    amap = {a: n for a, n in code}
    targets = [(a, n) for a, n in code if needles[0] in n or needles[1] in n]
    # range end = next code symbol addr
    addrs = [a for a, _ in code]
    rows = parse_disasm(f"{HW}/logs/disasm-{T}.txt")
    print(f"=== {T}: {len(rows)} insn lines, {len(targets)} codec syms ===")
    # full-text control counts
    full = {}
    for name, rx in PATS.items():
        full[name] = sum(1 for _, ln in rows if rx.search(ln))
    print("FULL-TEXT:", " ".join(f"{k}={v}" for k, v in full.items()))
    # per-range
    for a, n in targets:
        i = addrs.index(a)
        end = addrs[i + 1] if i + 1 < len(addrs) else a + 0x10000
        sub = [(x, ln) for x, ln in rows if a <= x < end]
        hits = {}
        for name, rx in PATS.items():
            hh = [(x, ln.strip()) for x, ln in sub if rx.search(ln)]
            if hh:
                hits[name] = hh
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
