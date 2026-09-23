#!/usr/bin/env python3
"""R22 TAILVAL: build r+t-rule copy of enc.c, validate vs oracle.
Rule: u35 rep veto fires iff run+tail>=10 (tail=n-P). Predict: s02 FIX, 0 regress.
Usage: r22tailval.py [build|run|all]"""
import subprocess, sys, os, glob

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = ROOT + "/tmp/portrepo"
WORK = ROOT + "/tmp/encbatt/r22work"
INC = PORT + "/include"
SRC = PORT + "/src/lzmesh_enc.c"
os.makedirs(WORK, exist_ok=True)

OLD = """static int lzmesh_u35_no_rep_take(const uint8_t *s, size_t n) {
    size_t p;
    if (s == NULL)
        return 0;
    if (n < 3u)
        return 1;
    for (p = 1u; p + 1u < n; p++) {
        if (s[p - 1u] == s[p] && s[p] == s[p + 1u]) {
            if (p <= (size_t)LZMESH_U35_P1VIS_MAX)
                return 0;
        }
    }
    return 1;
}"""

NEW = """static int lzmesh_u35_no_rep_take(const uint8_t *s, size_t n) {
    size_t p;
    if (s == NULL)
        return 0;
    if (n < 3u)
        return 1;
    for (p = 1u; p + 1u < n; p++) {
        if (s[p - 1u] == s[p] && s[p] == s[p + 1u]) {
            if (p <= (size_t)LZMESH_U35_P1VIS_MAX) {
                /* R22-TAILREP: oracle L1 rep0 take fires iff run+tail>=10
                 * (tail=n-P; 60-cell FIXN64+P46 map + 8 disambig probes;
                 * r+t<=9 -> tok=1 no-take). Veto only firing heads. */
                size_t lo = p - 1u, hi = p + 1u, r;
                while (lo > 0u && s[lo - 1u] == s[p])
                    lo--;
                while (hi + 1u < n && s[hi + 1u] == s[p])
                    hi++;
                r = hi - lo + 1u;
                if (r + (n - p) >= 10u)
                    return 0;
            }
        }
    }
    return 1;
}"""

def build():
    txt = open(SRC).read()
    assert OLD in txt, "rep-take anchor missing (enc.c drifted?)"
    assert txt.count(OLD) == 1, "anchor not unique"
    txt = txt.replace(OLD, NEW, 1)
    open(WORK + "/enc-tailrep.c", "w").write(txt)
    r = subprocess.run(["cc", "-O2", "-std=c11", "-Wall", "-Wextra",
                        "-I" + INC, "-o", WORK + "/r22tailrep-cli",
                        WORK + "/enc-tailrep.c",
                        PORT + "/src/lzmesh_dec.c",
                        PORT + "/src/port_cli.c"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print("COMPILE FAIL", r.stderr[:2000]); sys.exit(1)
    print("built r22tailrep-cli" + (" WARNINGS: " + r.stderr[:500] if r.stderr else " (clean)"))

def enc(probe, sel, data):
    p = subprocess.run([probe, "enc", sel], input=data,
                       capture_output=True, timeout=60)
    return p.stdout if p.returncode == 0 else None

def run():
    CLI = WORK + "/r22tailrep-cli"
    ORACLE = PORT + "/oracle_probe"
    PCLI = PORT + "/port_cli"
    log = open(WORK + "/tailval.log", "w")
    # A. s02 byte check
    d = open(PORT + "/results/encbatt-r21/shard0/vectors/s02-n59-alphabet-0xe01.bin", "rb").read()
    o = enc(ORACLE, "0xe01", d); c = enc(CLI, "0xe01", d); p = enc(PCLI, "0xe01", d)
    a = "AGREE" if c == o else "DIFF"
    log.write(f"s02: o={len(o)} c={len(c)} p={len(p)} copy-vs-oracle={a}\n")
    print(f"s02: o={len(o)} c={len(c)} p={len(p)} copy-vs-oracle={a}", flush=True)
    # C. full failset contrast (all selectors)
    vecs = sorted(glob.glob(PORT + "/results/encbatt-r21/shard*/vectors/*.bin"))
    print(f"failset vectors: {len(vecs)}", flush=True)
    fix = reg = same = move = 0
    reglist = []
    for i, vf in enumerate(vecs):
        base = vf.split("/")[-1]  # sXX-nNN-fam-0xeYY.bin
        sel = base.rsplit("-", 1)[1].split(".")[0]
        assert sel in ("0xe00", "0xe01", "0xe05", "0xe09"), sel
        dd = open(vf, "rb").read()
        oo = enc(ORACLE, sel, dd); cc = enc(CLI, sel, dd); pp = enc(PCLI, sel, dd)
        oagree = (pp == oo); cagree = (cc == oo)
        if cagree and not oagree:
            fix += 1; log.write(f"  FIX {base}\n")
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

if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("build", "all"):
        build()
    if what in ("run", "all"):
        run()
