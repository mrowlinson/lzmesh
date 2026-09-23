#!/usr/bin/env python3
"""R23 FIX-R: narrow u35 u18-period exclusion to take-possible (ml>=fresh
floor via u3_take_floor_ok, mirroring u18_want's own gate). Copy build +
failset contrast + chance-period synth sweep.
Usage: r23fixr.py [build|run|sweep|all]. Out: r23work/fixr*.log."""
import subprocess, sys, os, glob

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = ROOT + "/tmp/portrepo"
WORK = ROOT + "/tmp/encbatt/r23work"
INC = PORT + "/include"
SRC = PORT + "/src/lzmesh_enc.c"
os.makedirs(WORK, exist_ok=True)

OLD = """    if (lzmesh_u18_period(src, size) != 0)
        return 0;
    if (!lzmesh_u35_cert(src, size))"""

NEW = """    { /* R23-PEREXCL (FIX-R): u18_period tail-chance matches with
         * ml below the fresh floor can never take (u18_want's own
         * take_floor gate) yet excluded litonly COMP (31-cell e01
         * class, oracle COMP/port RAW). Exclude only when u18 could
         * fire: mirror u18_want's take floor exactly (no new
         * threshold). True periods (ml>=floor) still excluded. */
        int p18 = lzmesh_u18_period(src, size);
        if (p18 != 0
            && lzmesh_u3_take_floor_ok(level, 0,
                (uint32_t)((size_t)size - (size_t)p18)))
            return 0; }
    if (!lzmesh_u35_cert(src, size))"""

def build():
    txt = open(SRC).read()
    assert txt.count(OLD) == 1, f"anchor x{txt.count(OLD)}"
    open(WORK + "/enc-fixr.c", "w").write(txt.replace(OLD, NEW, 1))
    r = subprocess.run(["cc", "-O2", "-std=c11", "-Wall", "-Wextra",
                        "-I" + INC, "-o", WORK + "/r23fixr-cli",
                        WORK + "/enc-fixr.c",
                        PORT + "/src/lzmesh_dec.c",
                        PORT + "/src/port_cli.c"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print("COMPILE FAIL", r.stderr[:2000]); sys.exit(1)
    print("built r23fixr-cli" + (" WARNINGS: " + r.stderr[:500] if r.stderr else " (clean)"), flush=True)

def enc(probe, sel, data):
    p = subprocess.run([probe, "enc", sel], input=data,
                       capture_output=True, timeout=60)
    return p.stdout if p.returncode == 0 else None

def run():
    CLI = WORK + "/r23fixr-cli"
    ORACLE = PORT + "/oracle_probe"; PCLI = PORT + "/port_cli"
    log = open(WORK + "/fixr.log", "w")
    vecs = sorted(glob.glob(PORT + "/results/encbatt-r21/shard*/vectors/*.bin"))
    print(f"failset vectors: {len(vecs)}", flush=True)
    fix = reg = same = move = 0
    reglist = []
    for i, vf in enumerate(vecs):
        base = vf.split("/")[-1]
        sel = base.rsplit("-", 1)[1].split(".")[0]
        dd = open(vf, "rb").read()
        oo = enc(ORACLE, sel, dd); cc = enc(CLI, sel, dd); pp = enc(PCLI, sel, dd)
        oagree = (pp == oo); cagree = (cc == oo)
        if cagree and not oagree:
            fix += 1; log.write(f"  FIX {base} o={len(oo)} p={len(pp)}\n")
        elif oagree and not cagree:
            reg += 1; reglist.append(base); log.write(f"  REG {base}\n")
        else:
            same += 1
            if cc != pp:
                move += 1; log.write(f"  MOVE {base} plen {len(pp)}->{len(cc)}\n")
        if (i + 1) % 1000 == 0:
            print(f"  ...{i+1}/{len(vecs)} fix={fix} reg={reg} move={move}", flush=True)
    log.write(f"FAILSET: n={len(vecs)} FIX={fix} REG={reg} SAME={same} MOVE={move}\n")
    print(f"FAILSET: n={len(vecs)} FIX={fix} REG={reg} SAME={same} MOVE={move}", flush=True)
    for b in reglist[:20]:
        print("  REG", b, flush=True)
    log.close()

def sweep():
    # chance-period soup sweep: 4-symbol LCG streams n=40..96, r<=2 runs,
    # no fresh6; contrast copy vs oracle (expect: every copy/oracle DIFF
    # resolved or neutral; 0 copy REGRESS vs port-agree).
    from r23scent import synth, no_fresh6, rep_heads, ALPHA
    CLI = WORK + "/r23fixr-cli"
    ORACLE = PORT + "/oracle_probe"; PCLI = PORT + "/port_cli"
    log = open(WORK + "/fixr-sweep.log", "w")
    fix = reg = neut = 0
    for P in range(30, 90, 3):
        for t in (2, 5, 7, 11):
            for seed in (0x51, 0x77):
                try:
                    d = synth(P, 2, t, seed=seed)
                except AssertionError:
                    continue
                oo = enc(ORACLE, "0xe01", d); cc = enc(CLI, "0xe01", d); pp = enc(PCLI, "0xe01", d)
                oagree = (pp == oo); cagree = (cc == oo)
                if cagree and not oagree:
                    fix += 1; log.write(f"FIX P={P} t={t} seed={seed:#x} n={len(d)} o={len(oo)} p={len(pp)}\n")
                elif oagree and not cagree:
                    reg += 1; log.write(f"REG P={P} t={t} seed={seed:#x} n={len(d)}\n")
                else:
                    neut += 1
                    if cc != pp:
                        log.write(f"MOVE-neutral P={P} t={t} seed={seed:#x} n={len(d)} (copy==port? {cc==pp})\n")
    log.write(f"SWEEP: FIX={fix} REG={reg} NEUT={neut}\n")
    print(f"SWEEP: FIX={fix} REG={reg} NEUT={neut}", flush=True)
    log.close()

if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("build", "all"):
        build()
    if what in ("run", "all"):
        run()
    if what in ("sweep", "all"):
        sweep()
