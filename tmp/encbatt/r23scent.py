#!/usr/bin/env python3
"""R23 scent: no-head litonly disagree. Repro 2 cells + instrumented-copy gate
trace (cert/layout/decline/keep) + n-sweep + distribution sweep + L5/L9.
Out: r23work/scent.log. Offline-first: copies only; enc.c untouched."""
import subprocess, os, sys

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = ROOT + "/tmp/portrepo"
WORK = ROOT + "/tmp/encbatt/r23work"
INC = PORT + "/include"
SRC = PORT + "/src/lzmesh_enc.c"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"
os.makedirs(WORK, exist_ok=True)

def enc(probe, sel, data):
    p = subprocess.run([probe, "enc", sel], input=data,
                       capture_output=True, timeout=60)
    return p.stdout if p.returncode == 0 else None

def blocks(buf):
    blks = []; pos = 0; n = len(buf)
    while True:
        tag = buf[pos]
        if tag == 0xFF:
            return blks, (pos + 1 == n)
        if tag == 0x00:
            ds = int.from_bytes(buf[pos+1:pos+5], "little")
            blks.append({"tag": "RAW", "ds": ds}); pos += 5 + ds
        elif tag == 0x01:
            ds = int.from_bytes(buf[pos+1:pos+5], "little")
            bo = int.from_bytes(buf[pos+5:pos+7], "little")
            fo = int.from_bytes(buf[pos+7:pos+9], "little")
            f = buf[pos+fo:pos+fo+10]
            blks.append({"tag": "COMP", "ds": ds, "bo": bo, "fo": fo,
                         "modes": int.from_bytes(f[0:2], "little"),
                         "tok": int.from_bytes(f[2:4], "little"),
                         "len": int.from_bytes(f[4:6], "little"),
                         "lit": int.from_bytes(f[6:8], "little"),
                         "dist": int.from_bytes(f[8:10], "little")})
            pos += fo + 10
        else:
            return blks, False

def no_fresh6(s):
    n = len(s)
    if n < 7: return True
    for j in range(2, n):
        for i in range(0, j - 1):
            ml = 0
            while ml < 6 and j + ml < n and s[i+ml] == s[j+ml]:
                ml += 1
            if ml >= 6:
                return False
    return True

def rep_heads(s):
    n = len(s); out = []
    for p in range(1, n - 1):
        if s[p-1] == s[p] == s[p+1] and p <= 257:
            out.append(p)
    return out

ALPHA = [0x53, 0xB4, 0xA1, 0x34]
RUNV = 0xA1

def synth(P, r, t, seed=0x51, alpha=ALPHA):
    for attempt in range(200):
        x = (seed + attempt * 7919) & 0x7fffffff
        def nxt():
            nonlocal x
            x = (x * 1103515245 + 12345) & 0x7fffffff
            return alpha[(x >> 16) % len(alpha)]
        pre = bytearray()
        while len(pre) < P:
            b = nxt()
            if len(pre) < 2 or not (pre[-1] == b and pre[-2] == b):
                pre.append(b)
        tail = bytearray()
        while len(tail) < t:
            b = nxt()
            if len(tail) < 2 or not (tail[-1] == b and tail[-2] == b):
                tail.append(b)
        if P >= 1 and pre[-1] == RUNV:
            pre[-1] = alpha[0] if RUNV != alpha[0] else alpha[1]
        if t >= 1 and tail[0] == RUNV:
            tail[0] = alpha[-1] if RUNV != alpha[-1] else alpha[0]
        d = bytes(pre) + bytes([RUNV]) * r + bytes(tail)
        if not no_fresh6(d):
            continue
        if not rep_heads(d):
            return d
    raise AssertionError(("no-clean-synth", P, r, t))

# --- instrumented copy: stderr gate trace in u35_want ---
A_INCL = '#include <string.h> /* memmove for RAW copy (u1-owned include; hoist at merge) */'
A_CERT = """    if (!lzmesh_u35_cert(src, size))
        return 0;"""
A_LEN = """    (void)used;
    (void)ctot;
    if (!lzmesh_u35_layout(size, bitc, &lenB, &lenC, &modes, &bo, &fo,
                           laneb, idxbuf, (unsigned)sizeof idxbuf, lenb5,
                           &idxsz, 1))
        return 0;
    (void)lenB;
    (void)lenC;
    (void)modes;
    (void)idxbuf;"""
A_TAIL = """    if (lzmesh_u35_bprime_decline(src, size, lens, bitc, laneb))
        return 0;
    return lzmesh_u7_comp_keep((uint32_t)size, fo, (size_t)fo + 10u,
                               size, (uint32_t)size, bo, (uint32_t)size,
                               1);"""

def build_dbg():
    txt = open(SRC).read()
    assert txt.count(A_INCL) == 1, "incl anchor"
    txt = txt.replace(A_INCL, A_INCL + "\n#include <stdio.h> /* R23 scent dbg */", 1)
    assert txt.count(A_CERT) == 1, f"cert anchor x{txt.count(A_CERT)}"
    txt = txt.replace(A_CERT,
        '    { int c=lzmesh_u35_cert(src,size); fprintf(stderr,"U35 cert=%d n=%zu\\n",c,size); if(!c) return 0; }', 1)
    assert txt.count(A_LEN) == 1, f"layout anchor x{txt.count(A_LEN)}"
    txt = txt.replace(A_LEN,
        """    (void)used;
    (void)ctot;
    { int L=lzmesh_u35_layout(size, bitc, &lenB, &lenC, &modes, &bo, &fo,
                           laneb, idxbuf, (unsigned)sizeof idxbuf, lenb5,
                           &idxsz, 1);
      fprintf(stderr,"U35 layout=%d fo=%u bo=%u modes=%u\\n",L,fo,bo,modes);
      if(!L) return 0; }
    (void)lenB;
    (void)lenC;
    (void)modes;
    (void)idxbuf;""", 1)
    # dispatch trace: log claiming rung in want_comp
    for rung in ["u12", "u15", "u18", "u19", "u21", "u23", "u27", "u29", "u30", "u32", "u33"]:
        pass
    # patch each frozen-rung claim line (unique comments)
    claims = {
        "return 1; /* u12 SHAPE-P (frozen). */": "u12",
        "return 1; /* u15 SHAPE-P-LONG (frozen). */": "u15",
        "return 1; /* u18 P-SUF (frozen). */": "u18",
        "return 1; /* u19 SHAPE-R (frozen). */": "u19",
        "return 1; /* u21 SHAPE-R12 (frozen). */": "u21",
        "return 1; /* u23 SHAPE-R12B (frozen). */": "u23",
        "return 1; /* u27 SHAPE-R12CD (frozen). */": "u27",
        "return 1; /* u29 SHAPE-R-TRAIL (frozen). */": "u29",
        "return 1; /* u30 SHAPE-R-TC1 (frozen). */": "u30",
        "return 1; /* u32 SHAPE-R-TC2 (frozen). */": "u32",
        "return 1; /* u33 SHAPE-E5 (pack9). */": "u33",
    }
    for line, rung in claims.items():
        assert txt.count(line) == 1, f"claim anchor {rung} x{txt.count(line)}"
        txt = txt.replace(line, '{ fprintf(stderr,"WANT ' + rung + '\\n"); return 1; }', 1)
    A_U35ENTRY = """    if (level != 1)
        return 0; /* L1-only: fresh floor + rep0-only + VIS (S5.7c) */
    if (lzmesh_u9_is_run(src, size))
        return 0;
    if (lzmesh_u12_period(src, size) != 0)
        return 0; /* single-periodic owned by u12/u15/u18 */"""
    assert txt.count(A_U35ENTRY) == 1, f"u35entry anchor x{txt.count(A_U35ENTRY)}"
    txt = txt.replace(A_U35ENTRY, """    if (level != 1)
        return 0; /* L1-only: fresh floor + rep0-only + VIS (S5.7c) */
    { int r9=lzmesh_u9_is_run(src,size);
      int p12=lzmesh_u12_period(src,size), p18=lzmesh_u18_period(src,size);
      fprintf(stderr,"U35 entry run=%d p12=%d p18=%d n=%zu\\n",r9,p12,p18,size); }
    if (lzmesh_u9_is_run(src, size))
        return 0;
    if (lzmesh_u12_period(src, size) != 0)
        return 0; /* single-periodic owned by u12/u15/u18 */""", 1)
    AU35RET = "    return lzmesh_u35_want(src, size, level); /* u35 SHAPE-H1 or 0. */"
    assert txt.count(AU35RET) == 1, "u35ret anchor"
    txt = txt.replace(AU35RET, '    { int w=lzmesh_u35_want(src,size,level); fprintf(stderr,"WANT u35=%d\\n",w); return w; }', 1)
    assert txt.count(A_TAIL) == 1, f"tail anchor x{txt.count(A_TAIL)}"
    txt = txt.replace(A_TAIL,
        """    { int dd=lzmesh_u35_bprime_decline(src, size, lens, bitc, laneb);
      int kk=lzmesh_u7_comp_keep((uint32_t)size, fo, (size_t)fo + 10u,
                               size, (uint32_t)size, bo, (uint32_t)size, 1);
      fprintf(stderr,"U35 decline=%d keep=%d fo=%u\\n",dd,kk,fo);
      if(dd) return 0;
      return kk; }""", 1)
    open(WORK + "/enc-scentdbg.c", "w").write(txt)
    r = subprocess.run(["cc", "-O2", "-std=c11", "-I" + INC,
                        "-o", WORK + "/r23scent-cli",
                        WORK + "/enc-scentdbg.c",
                        PORT + "/src/lzmesh_dec.c",
                        PORT + "/src/port_cli.c"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print("COMPILE FAIL", r.stderr[:2000]); sys.exit(1)
    print("built r23scent-cli" + (" WARNINGS: " + r.stderr[:300] if r.stderr else " (clean)"), flush=True)

def shape(buf):
    b, ok = blocks(buf)
    if not ok or len(b) != 1:
        return f"MULTI({len(b)},ok={ok})"
    x = b[0]
    if x["tag"] == "RAW":
        return f"RAW ds={x['ds']}"
    return f"COMP tok={x['tok']} fo={x['fo']} bo={x['bo']} modes={x['modes']} len={x['len']} lit={x['lit']} dist={x['dist']}"

def trace(data, sel="0xe01"):
    p = subprocess.run([WORK + "/r23scent-cli", "enc", sel], input=data,
                       capture_output=True, timeout=60)
    return p.returncode, len(p.stdout), p.stderr.decode(errors="replace")

def main():
    global log
    log = open(WORK + "/scent.log", "w")
    def say(s):
        log.write(s + "\n"); print(s, flush=True)

    build_dbg()
    # 1. repro
    for (P, t) in [(55, 7), (51, 11)]:
        d = synth(P, 2, t)
        o = enc(ORACLE, "0xe01", d); p = enc(PCLI, "0xe01", d)
        say(f"REPRO P={P} t={t} n={len(d)} o={len(o)} {shape(o)} | p={len(p)} {shape(p)} | {'AGREE' if o==p else 'DIFF'}")
        rc, cl, err = trace(d)
        say(f"  TRACE rc={rc} clen={cl} :: {err.strip()!r}")
    # 2. L5/L9 on same cells
    for (P, t) in [(55, 7), (51, 11)]:
        d = synth(P, 2, t)
        for sel in ("0xe05", "0xe09"):
            o = enc(ORACLE, sel, d); p = enc(PCLI, sel, d)
            say(f"LVL {sel} P={P} t={t} o={len(o)} {shape(o)} | p={len(p)} {shape(p)} | {'AGREE' if o==p else 'DIFF'}")
    # 3. n-sweep: r=2 no-head, t=7, P varies -> n varies (keep-margin axis)
    say("NSWEEP r=2 t=7 P=20..80 (n=P+9): o/p lens + verdict")
    for P in range(20, 81, 5):
        d = synth(P, 2, 7)
        o = enc(ORACLE, "0xe01", d); p = enc(PCLI, "0xe01", d)
        say(f"  P={P} n={len(d)} o={len(o)} p={len(p)} {'AGREE' if o==p else 'DIFF'}")
    # 4. distribution sweep: 2-sym / 3-sym / skewed (BTAB/lengths axis)
    say("DISTSWEEP n=64 r=2 no-head, alphabets:")
    for name, alpha in [("2sym", [0x53, 0xB4]), ("3sym", [0x53, 0xB4, 0xA1]),
                        ("4sym", ALPHA), ("8sym", [0x53,0xB4,0xA1,0x34,0x11,0x22,0x77,0x99])]:
        try:
            d = synth(55, 2, 7, alpha=alpha)
        except AssertionError:
            say(f"  {name}: no-clean-synth"); continue
        o = enc(ORACLE, "0xe01", d); p = enc(PCLI, "0xe01", d)
        rc, cl, err = trace(d)
        say(f"  {name} n={len(d)} o={len(o)} {shape(o)} | p={len(p)} {shape(p)} | {'AGREE' if o==p else 'DIFF'} :: {err.strip()!r}")
    log.close()
    print("wrote", WORK + "/scent.log", flush=True)

if __name__ == "__main__":
    main()
