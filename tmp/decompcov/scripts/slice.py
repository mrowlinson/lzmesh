#!/usr/bin/env python3
# slice.py — codec-range slicing of isa-*.json + owner attribution + BL classification.
import json, subprocess, re, sys

D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/decompcov"
H = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/hwaccel"
H2 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/hwaccel2"
SLIDE = 0x4BBC000

def otool_secs(path):
    out = subprocess.run(["otool", "-l", path], capture_output=True, text=True).stdout
    secs = {}
    for m in re.finditer(r"sectname (__\w+)\s+segname (__\w+)\s+addr (0x[0-9a-f]+)\s+size (0x[0-9a-f]+)", out):
        secs[m.group(1) + "@" + m.group(2)] = (int(m.group(3), 16), int(m.group(4), 16))
    return secs

def nm_code(path):
    out = subprocess.run(["nm", "-an", path], capture_output=True, text=True).stdout.splitlines()
    syms = []
    for ln in out:
        p = ln.split()
        if len(p) >= 3 and p[1] in ("t", "T"):
            syms.append((int(p[0], 16), p[2]))
    syms.sort()
    return syms

def host_starts():
    starts = []
    infs = False
    for ln in open(H2 + "/logs/host-inspect.txt", errors="replace"):
        if "FUNCTION STARTS" in ln:
            infs = True
            continue
        if infs:
            m = re.search(r"0x[0-9a-fA-F]+", ln)
            if m:
                starts.append(int(m.group(0), 16) + SLIDE)
            elif starts:
                break
    starts.sort()
    return starts

HOST_CODEC_UNSLID = (0x191751BD8, 0x191755500)  # scratch_size .. AppendStream end (next=HuffEncIO)

TARGETS = {
    "270sim": (H + "/libcomp-270-sim.dylib", ["msh_", "Msh"], None),
    "265sim": (H + "/libcomp-265-sim.dylib", ["pal_", "Pal"], None),
    "2651dev": (H + "/libcomp-2651-device.dylib", ["pal_", "Pal"], None),
    "host": (None, None, "host"),
}

for tag, (path, needles, ishost) in TARGETS.items():
    J = json.load(open(f"{D}/logs/isa-{tag}.json"))
    base, size = J["base"], J["size"]
    print(f"===== {tag} base={base:#x} size={size} =====")
    if ishost:
        starts = host_starts()
        cstart, cend = HOST_CODEC_UNSLID[0] + SLIDE, HOST_CODEC_UNSLID[1] + SLIDE
        codec_ranges = [(cstart, cend, "HOST-MSH-SPAN")]
        def owner(a):
            best = starts[0]
            for s in starts:
                if s <= a:
                    best = s
                else:
                    break
            return f"sub_{best:#x}"
        secs = {"__stubs@__TEXT": (0, 0)}
    else:
        syms = nm_code(path)
        secs = otool_secs(path)
        # ranges
        ranges = []
        for i, (a, n) in enumerate(syms):
            if not (base <= a < base + size):
                continue
            end = syms[i+1][0] if i + 1 < len(syms) and syms[i+1][0] <= base + size else base + size
            ranges.append((a, end, n))
        codec_ranges = [(s, e, n) for s, e, n in ranges if any(nd in n for nd in needles)]
        amap = {s: n for s, e, n in ranges}
        def owner(a):
            best = None
            for s, e, n in ranges:
                if s <= a < e:
                    return f"{n}+{a-s:#x}"
            return "?"
    cspan = (min(s for s, e, n in codec_ranges), max(e for s, e, n in codec_ranges))
    ctot = sum(e - s for s, e, n in codec_ranges)
    print(f"codec span {cspan[0]:#x}..{cspan[1]:#x} total={ctot}B nranges={len(codec_ranges)}")
    def incodec(a):
        return any(s <= a < e for s, e, n in codec_ranges)
    # per-set codec slices
    for k, v in J["hits"].items():
        cv = [(pc, t) for pc, t in v if incodec(pc)]
        print(f"  codec-{k}: {len(cv)}/{len(v)}")
        for pc, t in cv[:40]:
            print(f"    {pc:#x} {owner(pc)} :: {t[:80]}")
    # blr in codec
    cb = [(pc, t) for pc, t in J["blr"] if incodec(pc)]
    print(f"  codec-BLR: {len(cb)}/{len(J['blr'])}")
    for pc, t in cb:
        print(f"    {pc:#x} {owner(pc)} :: blr {t[:60]}")
    # bl-external in codec
    ce = [(pc, t) for pc, t in J["bl_external"] if incodec(pc)]
    print(f"  codec-BLexternal: {len(ce)}/{len(J['bl_external'])}")
    from collections import Counter
    tc = Counter(t for _, t in ce)
    for t, c in tc.most_common():
        # classify: which section?
        where = "?"
        if not ishost:
            for sn, (sa, ss) in secs.items():
                if sa <= t < sa + ss:
                    where = sn
        ex = [pc for pc, tt in ce if tt == t][:6]
        print(f"    tgt={t:#x} n={c} in:{where} e.g.callers={[hex(x) for x in ex]}")
    # fails in codec (must be 0 for files)
    cf = [a for a in J["fails"] if incodec(a)]
    print(f"  codec-FAILS: {len(cf)}/{len(J['fails'])} {[hex(a) for a in cf[:10]]}")
    # full-text TRAP breakdown
    print(f"  full-TRAP breakdown:")
    tc2 = Counter(t.split()[1] if len(t.split()) > 1 else t for _, t in J["hits"]["TRAP"])
    for k2, c2 in tc2.most_common():
        print(f"    {k2}: {c2}")
    # full-text HINT/PAC counts + codec already shown
    print(f"  full PAC={len(J['hits']['PAC'])} HINT={len(J['hits']['HINT'])} BLR={len(J['blr'])} BLext={len(J['bl_external'])}")
    print()
