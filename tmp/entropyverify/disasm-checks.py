#!/usr/bin/env python3
"""Part 2: text-pattern + call-graph + adrp checks over OWN otool -tv output."""
import re
from pathlib import Path

HERE = Path("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/entropyverify")
RE = Path("/Users/mrowlinson/Projects/LZMESH/tmp/re/entropy")
OUT = []


def emit(s=""):
    OUT.append(s)
    print(s, flush=True)


# code symbol ranges from nm-270.txt
TEXT_BASE, TEXT_END = 0x25D29F000, 0x25D29F000 + 888832
code = []
for line in open(RE / "nm-270.txt"):
    p = line.split()
    if len(p) < 3 or p[1] not in ("t", "T"):
        continue
    a = int(p[0], 16)
    if TEXT_BASE <= a < TEXT_END:
        code.append((a, p[2]))
code.sort()
cranges = {n: (a, code[i + 1][0] if i + 1 < len(code) else TEXT_END)
           for i, (a, n) in enumerate(code)}

MSH = ["_msh_decode_buffer", "_msh_decode_scratch_size", "_MshDecoderFetchStream",
       "_msh_encode_buffer", "_msh_encode_scratch_size", "_MshEncoderFlush",
       "_MshEncoderAppendStream"]
mranges = {n: cranges[n] for n in MSH}


def in_msh(a):
    for n, (lo, hi) in mranges.items():
        if lo <= a < hi:
            return n
    return None


def owner(a):
    for n, (lo, hi) in cranges.items():
        if lo <= a < hi:
            return n
    if 0x25D377D70 <= a < 0x25D377D70 + 0x168:
        return "__stubs"
    return "NONE"


emit("=== VERIFY part 2: disassembly checks (own otool -tv) ===")
emit("--- Msh function bounds (next-sym) ---")
for n in MSH:
    lo, hi = mranges[n]
    emit(f"  {n}: {lo:#x}..{hi:#x} size={hi-lo}")
emit("  sibling: decode_buffer+3612 FetchStream+224 encode_buffer+7908 Flush+2344 AppendStream+184")
emit()

# parse disassembly
insns = []  # (addr, text)
for line in open(HERE / "disasm-full.txt"):
    m = re.match(r"^([0-9a-f]{16})\t(\S+)\t(.*)$", line.rstrip("\n"))
    if m:
        insns.append((int(m.group(1), 16), m.group(2), m.group(3)))
emit(f"  parsed insns={len(insns)}")
emit()

# --- S6.8 text patterns ---
emit("--- S6.8 text patterns (whole-text vs Msh) ---")
pats = {
    "lsr#11": (re.compile(r"\blsr\b"), re.compile(r"#11\b")),
    "lsr|asr #5": (re.compile(r"\b(lsr|asr)\b"), re.compile(r"#5\b")),
    "#0x800": (None, re.compile(r"#0x800\b")),
    "#0x1000000": (None, re.compile(r"#0x1000000\b")),
}
for name, (rm, ri) in pats.items():
    tot = msh = 0
    mshits = []
    for a, mn, op in insns:
        if rm and not rm.search(mn + " " + op):
            continue
        if not ri.search(op):
            continue
        tot += 1
        f = in_msh(a)
        if f:
            msh += 1
            mshits.append((a, f, mn, op))
    emit(f"  {name}: text={tot} msh={msh} (sibling: 72/0, 209/0, 44/0, 4/0)")
    for a, f, mn, op in mshits[:10]:
        emit(f"    MSH-HIT {a:#x} {f} {mn} {op}")
emit()

# --- S6.8 movk lsl#16 in Msh ---
emit("--- S6.8 Msh movk lsl#16 + per-register reconstruction ---")
movks = [(a, mn, op) for a, mn, op in insns
         if in_msh(a) and mn == "movk" and "lsl #16" in op]
emit(f"  Msh movk-lsl#16 count={len(movks)} (sibling: 9)")
byaddr = {a: (mn, op) for a, mn, op in insns}
for a, mn, op in movks:
    # look back up to 6 insns for movz/movk/orr on same reg
    m = re.match(r"([xw]\d+),\s*#([^,]+)(,\s*lsl #(\d+))?", op)
    reg = m.group(1) if m else "?"
    ctx = []
    for b in range(a - 24, a + 8, 4):
        if b in byaddr:
            ctx.append(f"{b:#x}:{byaddr[b][0]} {byaddr[b][1]}")
    emit(f"  {a:#x} {in_msh(a)} {mn} {op}   [reg={reg}]")
    for c in ctx:
        emit(f"      {c}")
emit("  sibling reconstruction: {0x4EF8C(+0x100000 orr), 0x2156C, 0x97CB4C1DB100, 0x3779B100}, none=1<<24")
emit()

# --- S6.8 memset_pattern16 call sites ---
emit("--- S6.8 memset_pattern16 call sites ---")
mp16 = [(a, op) for a, mn, op in insns if "_memset_pattern16" in op]
emit(f"  sites={len(mp16)} (sibling: 11)")
for a, op in mp16:
    f = in_msh(a)
    emit(f"  {a:#x} caller={owner(a)} msh={f}")
emit()

# --- extras: call graph ---
emit("--- extras: Msh call graph (all bl in Msh ranges) ---")
bls = [(a, op) for a, mn, op in insns if in_msh(a) and mn == "bl"]
emit(f"  bl count={len(bls)} (sibling: 29)")
from collections import Counter
tg = Counter()
for a, op in bls:
    f = in_msh(a)
    m = re.search(r"symbol stub for: (\S+)", op)
    if m:
        t = "import:" + m.group(1)
    else:
        m2 = re.search(r"(_[A-Za-z0-9_.]+)", op)
        if m2:
            t = "direct:" + m2.group(1)
        else:
            m3 = re.search(r"0x[0-9a-f]+", op)
            t = "addr:" + (owner(int(m3.group(0), 16)) if m3 else op)
    tg[t] += 1
    emit(f"  {a:#x} {f} -> {t}")
emit(f"  distinct targets={len(tg)}")
for t, c in sorted(tg.items()):
    emit(f"    {c:3d}x {t}")
emit("  sibling: Msh-internal + memcpy/memmove/memset/bzero/stack_chk_fail + "
     "HuffmanBufferDecodeIO x1 (FetchStream) + HuffmanBufferEncodeIO x1 (AppendStream); zero FSE/ANS/range/cosmix")
emit()

# --- extras: adrp resolution ---
emit("--- extras: Msh adrp -> const targets ---")
ad = [(a, op) for a, mn, op in insns if in_msh(a) and mn == "adrp"]
emit(f"  Msh adrp count={len(ad)} (sibling: 19)")
targets = Counter()
for a, op in ad:
    m = re.match(r"([xw]\d+),\s*\d+\s*;\s*(0x[0-9a-f]+)", op)
    if not m:
        emit(f"  {a:#x} UNPARSED {op}")
        continue
    reg, page = m.group(1), int(m.group(2), 16)
    # scan forward <=8 insns for add/ldr*/str using reg as base
    tgt = None
    for b in range(a + 4, a + 36, 4):
        if b not in byaddr:
            continue
        mn2, op2 = byaddr[b]
        m2 = re.match(rf".*\b{reg}\b.*#([^,\]]+)", op2)
        if mn2 in ("add", "ldr", "ldrb", "ldrh", "ldrsw", "ldp", "str", "adr") and m2:
            try:
                imm = int(m2.group(1), 0)
            except ValueError:
                continue
            tgt = page + imm
            break
        if mn2 == "adrp" and op2.startswith(reg + ","):
            break
    targets[tgt] += 1
    emit(f"  {a:#x} {in_msh(a)} {op} -> {tgt:#x}" if tgt else f"  {a:#x} {in_msh(a)} {op} -> UNRESOLVED")
emit("  target histogram:")
for t, c in sorted(targets.items(), key=lambda kv: (kv[0] is None, kv[0] or 0)):
    emit(f"    {c}x {t:#x}" if t else f"    {c}x UNRESOLVED")
emit("  sibling: 16 -> {0x318,0x33c,0x34c,0x35c,0x370,0x380,0x3a4}(+TC_BASE) + 3 off-image 0x2618d7000")
emit()

# --- extras: const-referencing loads in Msh ---
emit("--- extras: Msh loads referencing __const ---")
TC_BASE = 0x25D300310
const_refs = Counter()
for a, mn, op in insns:
    if not in_msh(a):
        continue
    if mn not in ("ldrb", "ldrh", "ldr", "ldp", "ldur", "ld1", "ld2"):
        continue
    # resolve via preceding adrp on same base reg within 8 insns
    mb = re.search(r"\[(x\d+)", op)
    if not mb:
        continue
    base = mb.group(1)
    for b in range(a - 32, a, 4):
        if b in byaddr and byaddr[b][0] == "adrp" and byaddr[b][1].startswith(base + ","):
            mp = re.search(r";\s*(0x[0-9a-f]+)", byaddr[b][1])
            mi = re.search(r"#([^,\]]+)", op)
            if mp and mi:
                try:
                    t = int(mp.group(1), 16) + int(mi.group(1), 0)
                except ValueError:
                    continue
                if TC_BASE <= t < TC_BASE + 486961:
                    const_refs[(in_msh(a), mn, t)] += 1
            break
for (f, mn, t), c in sorted(const_refs.items(), key=lambda kv: (kv[0][0], kv[0][2])):
    emit(f"  {c}x {f} {mn} -> {t:#x} (const+{(t-TC_BASE):#x})")
emit("  sibling: Decode ldrb x6 + ldp32B@0x318(ones); Encode maxDistance indexed-u32 x6 + vector @0x370/@0x380")
emit()

# --- Msh data needle fix ---
emit("--- Msh data symbols (needle fix) ---")
nmlines = open(RE / "nm-270.txt").read().splitlines()
for nm in ["MshCopyFirst16Phj.rep_distance", "MshCopyFirst16Phj.rep_distance4",
           "MshCopyFirst16Phj.rep_distance8", "MshFilterMatchjj.maxDistance"]:
    hits = [ln for ln in nmlines if ln.rsplit(None, 1)[-1].endswith(nm)
            and not ln.rsplit(None, 1)[-1][:-len(nm) or None]]
    exact = [ln for ln in nmlines if ln.split()[-1].split(".")[-1] in
             ("rep_distance", "rep_distance4", "rep_distance8", "maxDistance")
             and nm in ln.split()[-1]]
    emit(f"  {nm}: {len(exact)} {[ln.split()[0] for ln in exact]}")
emit()
emit("=== END verify part 2 ===")
(HERE / "verify-results2.txt").write_text("\n".join(OUT) + "\n")
emit("wrote verify-results2.txt")
