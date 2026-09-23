#!/usr/bin/env python3
"""SANITIZER-R2 corpus: NEW-code-focused (M35 DUT = enc-u32 TC2 + dec-c19 B2).

Black-box only: drives build/port_cli (ASan+UBSan build), never reads sources.
Shapes synthesized from allowed shape DESCRIPTIONS only:
 - TC2: k-run rep-chain, EXACTLY ONE interior r==2 + trailing R in [1,9]
   (M35 DECISIONS text) + FLIP [A14,X2,B14,Y1] n31 (M35-T5/R19 certain input)
   + D1-D5 n/R pins (n45/R1 n46/R2 n47/R5 n68/R5 n65/R1) + R19 sweep shape
   (L-classes x R1..9 x 2 patterns x e01/e05/e09).
 - B2: 5B over-long (FF + u32le u, u<=254) forged from port-emitted COMP with
   bo==fo RAW-len layout (S2.3/S2.5 framing), twinned vs 1B short form.
 - R10-47 valids: sizes x sparse/period/alphabet textures (added_r10.log rows).
 - R6 E1: zeros-43, runs-24 + edges + multi-block + 8-op mutants + trunc/garbage.
Bar: 0 crashes, 0 ASan/UBSan hits. Refusals (rc=10) are fail-closed, not bad.
"""
import os, struct, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CLI = os.path.join(HERE, "build", "port_cli")
CORPUS = os.path.join(HERE, "corpus")
LOG = os.path.join(HERE, "logs", "03-corpus-run.log")

SEL = ["e00", "e01", "e05", "e09"]
ENV = dict(os.environ, ASAN_OPTIONS="detect_leaks=0",
           UBSAN_OPTIONS="halt_on_error=1:print_stacktrace=1")

stats = {"enc_ok": 0, "enc_bad": 0, "dec_ok": 0, "dec_refuse": 0,
         "dec_bad": 0, "crash": 0, "san": 0, "rt_mismatch": 0}
san_samples = []

def run_cli(args, data, decode_size=None):
    env = dict(ENV)
    if decode_size is not None:
        env["DECODE_SIZE"] = str(decode_size)
    try:
        p = subprocess.run([CLI] + args, input=data, capture_output=True,
                           env=env, timeout=60)
    except subprocess.TimeoutExpired:
        stats["crash"] += 1
        return ("TIMEOUT", b"", b"timeout")
    err = p.stdout and b"" or p.stderr
    blob = p.stderr.decode("latin1", "replace")
    if "ERROR" in blob and ("AddressSanitizer" in blob or "runtime error" in blob
                            or "SEGV" in blob or "heap-buffer" in blob
                            or "stack-buffer" in blob or "UBSan" in blob
                            or "undefined-behavior" in blob):
        stats["san"] += 1
        if len(san_samples) < 5:
            san_samples.append((args, blob[:2000]))
        return ("SAN", p.stdout, p.stderr)
    if p.returncode is None or p.returncode < 0:
        stats["crash"] += 1
        return ("CRASH", p.stdout, p.stderr)
    if p.returncode not in (0, 10):
        stats["crash"] += 1
        return ("CRASHRC%d" % p.returncode, p.stdout, p.stderr)
    return (p.returncode, p.stdout, p.stderr)

def enc(raw, sel):
    rc, out, _ = run_cli(["enc", sel], raw)
    if rc == 0:
        stats["enc_ok"] += 1
        return out
    if rc in (10,):
        stats["enc_bad"] += 1
        return None
    stats["enc_bad"] += 1
    return None

def dec(stream, expect=None):
    rc, out, _ = run_cli(["dec", "e05"], stream,
                         decode_size=(len(expect) + 1024) if expect is not None else 65536)
    if rc == 0:
        stats["dec_ok"] += 1
        if expect is not None and out != expect:
            stats["rt_mismatch"] += 1
            return ("MISMATCH", out)
        return ("OK", out)
    if rc == 10:
        stats["dec_refuse"] += 1
        return ("REFUSE", b"")
    stats["dec_bad"] += 1
    return ("BAD", b"")

def sparse(n, seed):
    b = bytearray(n)
    x = seed * 2654435761 & 0xFFFFFFFF
    for i in range(0, n, max(1, n // 17)):
        x = (x * 1103515245 + 12345) & 0xFFFFFFFF
        b[i] = (x >> 16) & 0xFF
    return bytes(b)

def period(n, p, seed):
    pat = bytes(((seed * 31 + i * 37) & 0xFF) for i in range(p))
    return (pat * ((n + p - 1) // p))[:n]

def alphabet(n, a, seed):
    x = seed * 97 + 13
    out = bytearray()
    for _ in range(n):
        x = (x * 1103515245 + 12345) & 0xFFFFFFFF
        out.append((x >> 16) % a)
    return bytes(out)

def krun(parts):
    return b"".join(bytes([v]) * c for v, c in parts)

# ---- TC2 family ----
PATS = [(0x41, 0x58, 0x42, 0x59), (0x23, 0xAA, 0xBB, 0xCC)]
tc2_raws = []
# FLIP certain input
tc2_raws.append(("FLIP-n31", krun([(0x41, 14), (0x58, 2), (0x42, 14), (0x59, 1)])))
# D1-D5 proxies: [A x a, X x 2, B x b, Y x R] at pinned n/R
for name, n, R in [("D1", 45, 1), ("D2", 46, 2), ("D3", 47, 5),
                   ("D4", 68, 5), ("D5", 65, 1)]:
    for pi, (A, X, B, Y) in enumerate(PATS):
        a = 14
        b = n - 2 - R - a
        tc2_raws.append(("%s-p%d" % (name, pi),
                         krun([(A, a), (X, 2), (B, b), (Y, R)])))
# Sweep: lead-class x R1..9 x 2 patterns (lead lens stand in for L1-L4
# live-lit classes; exact lane splits out-of-wall, family matches D1 lit)
for La, Lb in [(9, 9), (12, 12), (14, 14), (14, 28)]:
    for R in range(1, 10):
        for pi, (A, X, B, Y) in enumerate(PATS):
            tc2_raws.append(("SW-%d-%d-R%d-p%d" % (La, Lb, R, pi),
                             krun([(A, La), (X, 2), (B, Lb), (Y, R)])))
# Veto-direction shapes (multi-r2 / adjacent / no-trail): must not crash either
tc2_raws.append(("V-multi-r2", krun([(0x41, 9), (0x58, 2), (0x42, 9), (0x59, 2), (0x43, 9)])))
tc2_raws.append(("V-no-trail", krun([(0x41, 14), (0x58, 2), (0x42, 14)])))
tc2_raws.append(("V-adj", krun([(0x41, 1), (0x58, 1), (0x42, 12), (0x59, 2), (0x43, 12)])))

# ---- R10-47 valid proxies + R6 E1 + edges + multiblock ----
r10_sizes = [31, 32, 33, 63, 64, 65, 100, 127, 128, 129, 255, 256, 257, 512, 513]
r10_raws = []
for n in r10_sizes:
    r10_raws.append(("sparse-%d" % n, sparse(n, n)))
    r10_raws.append(("period-%d" % n, period(n, 7 if n < 200 else 13, n)))
    r10_raws.append(("alpha-%d" % n, alphabet(n, 48, n)))
r10_raws.append(("E1-zeros-43", bytes(43)))
r10_raws.append(("E1-runs-24", krun([(0x41, 12), (0x42, 12)])))
for n in [0, 1, 2, 21, 22, 24, 25]:
    r10_raws.append(("edge-%d" % n, bytes((i * 7 + 1) & 0xFF for i in range(n))))
for n in [4096, 16384, 62880, 62881, 65536]:
    r10_raws.append(("multi-%d" % n, period(n, 512, 3)))

def parse_comp1(stream):
    """Parse single-COMP-block stream (tag01 + END). Returns dict or None.
    Framing per S2.3/S2.5 (spec-allowed): tag@0, ds u32le@1, bo u16le@5,
    fo u16le@7, footer 5xu16 @fo, block len fo+10, END 0xFF."""
    if len(stream) < 12 or stream[0] != 0x01 or stream[-1] != 0xFF:
        return None
    ds = struct.unpack_from("<I", stream, 1)[0]
    bo = struct.unpack_from("<H", stream, 5)[0]
    fo = struct.unpack_from("<H", stream, 7)[0]
    if fo + 10 + 1 != len(stream):
        return None
    modes, tokc, lenc, litc, distc = struct.unpack_from("<HHHHH", stream, fo)
    m = [(modes >> 0) & 7, (modes >> 3) & 7, (modes >> 6) & 7, (modes >> 9) & 7]
    return {"ds": ds, "bo": bo, "fo": fo, "modes": modes, "m": m,
            "tokc": tokc, "lenc": lenc, "litc": litc, "distc": distc}

def substream_size(mode, count):
    if count == 0:
        return 0
    return 1 if mode == 1 else count

def forge_overlong(stream, raw):
    """Forge B2 over-long twins from bo==fo RAW-len COMP. Yields streams."""
    p = parse_comp1(stream)
    if p is None or p["bo"] != p["fo"]:
        return
    m = p["m"]
    if m[2] != 0 or p["lenc"] == 0:
        return  # len not RAW or empty
    if any(x > 2 for x in m):
        return
    litn = substream_size(m[0], p["litc"])
    tokn = substream_size(m[1], p["tokc"])
    lenn = substream_size(m[2], p["lenc"])
    distn = substream_size(m[3], p["distc"])
    if 9 + litn + tokn + lenn + distn != p["bo"]:
        return
    lenoff = 9 + litn + tokn
    lenbytes = stream[lenoff:lenoff + lenn]
    # forge each len byte u<=254 at a few positions (first, mid, last + u=254 if present)
    positions = sorted(set([0, lenn // 2, lenn - 1] +
                           [i for i, b in enumerate(lenbytes) if b == 254]))
    for i in positions:
        u = lenbytes[i]
        if u > 254:
            continue
        over = b"\xff" + struct.pack("<I", u)
        new = (stream[:lenoff + i] + over + stream[lenoff + i + 1:])
        # shift bo/fo by +4; lenc counts BYTES (proven black-box: lenc+4
        # accepts byte-exact, lenc-same refuses). Footer moves +4: lenc @ fo+8.
        new = bytearray(new)
        struct.pack_into("<H", new, 5, p["bo"] + 4)
        struct.pack_into("<H", new, 7, p["fo"] + 4)
        struct.pack_into("<H", new, p["fo"] + 4 + 4, p["lenc"] + 4)
        yield ("overlong-pos%d-u%d" % (i, u), bytes(new))
    # naive FF-flip (no size fixup): exercises bounds, must fail closed
    for i in sorted(set([0, lenn - 1])):
        mut = bytearray(stream)
        mut[lenoff + i] = 0xFF
        yield ("ffflip-pos%d" % i, bytes(mut))

def mutants(stream, seed):
    out = []
    if len(stream) >= 2:
        out.append(("append_garbage", stream + b"\x00\xffgarbage"))
        out.append(("dup_concat", stream + stream))
        b = bytearray(stream); b[1] ^= 0xFF
        out.append(("byte1", bytes(b)))
        if len(stream) >= 4:
            b = bytearray(stream); b[2], b[3] = b[3], b[2]
            out.append(("swap2", bytes(b)))
        b = bytearray(stream); b[len(stream)//2] ^= 0x01
        out.append(("bit1", bytes(b)))
        b = bytearray(stream); b[len(stream)//2] ^= 0x07
        out.append(("bit3", bytes(b)))
        if len(stream) >= 8:
            b = bytearray(stream)
            for k in range(4):
                b[4+k] ^= 0xA5
            out.append(("byte4", bytes(b)))
        out.append(("splice_ins", stream[:len(stream)//2] + b"\xde\xad" + stream[len(stream)//2:]))
        out.append(("trunc-half", stream[:len(stream)//2]))
        out.append(("trunc-1", stream[:-1] if len(stream) > 1 else stream))
    return out

def main():
    os.makedirs(CORPUS, exist_ok=True)
    log = open(LOG, "w")
    def emit(s):
        log.write(s + "\n"); log.flush()
    emit("=== R2 corpus run (M35, ASan+UBSan port_cli) ===")
    comp_streams = []  # (name, sel, raw, stream)
    # Phase A: TC2 enc + self-dec
    emit("--- Phase A: TC2 family ---")
    for name, raw in tc2_raws:
        for sel in ["e01", "e05", "e09"]:
            s = enc(raw, sel)
            if s is None:
                emit("ENC-REFUSE %s %s n=%d" % (name, sel, len(raw)))
                continue
            st, _ = dec(s, expect=raw)
            if st == "MISMATCH":
                emit("RT-MISMATCH %s %s n=%d slen=%d" % (name, sel, len(raw), len(s)))
            if s[:1] == b"\x01":
                comp_streams.append((name, sel, raw, s))
    # e00 RAW controls for a TC2 subset
    for name, raw in tc2_raws[:12]:
        s = enc(raw, "e00")
        if s is not None:
            dec(s, expect=raw)
    emit("phaseA comp_collected=%d" % len(comp_streams))
    # Phase B: B2 over-long twins + FF flips
    emit("--- Phase B: B2 over-long ---")
    nb2 = 0; nb2acc = 0; nb2equiv = 0
    for name, sel, raw, s in comp_streams:
        for fname, f in forge_overlong(s, raw):
            nb2 += 1
            st, out = dec(f, expect=None)
            if st == "OK":
                nb2acc += 1
                if out == raw:
                    nb2equiv += 1
                else:
                    # over-long decoded to different bytes than short form:
                    # functional note (oracle decides), sanitizer bar unaffected
                    emit("B2-DIFF %s %s %s: olen=%d" % (name, sel, fname, len(out)))
    emit("phaseB forged=%d accept=%d equiv=%d" % (nb2, nb2acc, nb2equiv))
    # Phase C: R10-valid proxies + E1 + edges + multiblock
    emit("--- Phase C: R10/E1/edges/multiblock ---")
    c_streams = []
    for name, raw in r10_raws:
        for sel in SEL:
            if name.startswith("multi-") and sel not in ("e00", "e05"):
                continue  # bound runtime on huge raws
            s = enc(raw, sel)
            if s is None:
                continue
            st, _ = dec(s, expect=raw)
            if st == "MISMATCH":
                emit("RT-MISMATCH %s %s n=%d" % (name, sel, len(raw)))
            if s[:1] == b"\x01" and len(c_streams) < 120:
                c_streams.append((name, sel, raw, s))
    # Phase D: mutants + garbage + truncations over sampled COMPs
    emit("--- Phase D: mutants ---")
    sample = (comp_streams[:40] + c_streams[:40])
    for name, sel, raw, s in sample:
        for mname, m in mutants(s, len(raw)):
            dec(m, expect=None)
    for g in [b"", b"\x00", b"\xff", b"\x01\x02\x03", bytes(64), bytes(range(256))]:
        dec(g, expect=None)
    emit("=== totals ===")
    emit(str(stats))
    emit("san_samples=%d" % len(san_samples))
    for args, blob in san_samples:
        emit("SAN %r :: %s" % (args, blob[:500].replace("\n", " | ")))
    log.close()
    print(str(stats))
    print("san_samples=%d" % len(san_samples))

if __name__ == "__main__":
    sys.exit(main())
