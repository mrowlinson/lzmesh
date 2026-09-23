#!/usr/bin/env python3
"""run2b.py — run one cell: gen -> enc -> dec-check -> parse -> replay -> classify.
Usage: run2b.py <name> <slot> <L> <nfiller> <seed> [want_modes: huff|raw|any]
Prints CELL verdict line. Writes <name>.bin <name>.enc. Logs to raw_run2B.log (append).
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen2b import build, Retry
from parse2b import parse_stream, replay

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.join(HERE, "probe")
LOG = os.path.join(HERE, "raw_run2B.log")

def sh(*a):
    p = subprocess.run(a, capture_output=True, text=True, cwd=HERE)
    return p.returncode, p.stdout.strip(), p.stderr.strip()

def log(s):
    with open(LOG, "a") as f:
        f.write(s + "\n")
    print(s)

def run_cell(name, slot, L, nf, seed, want="any"):
    Dt_by_slot = [32, 28, 24, 20]
    Dt = Dt_by_slot[slot]
    for attempt in range(8):
        sd = seed + attempt * 100003
        try:
            blob, m = build(slot, L, nf, sd)
        except Retry as e:
            log(f"TRY {name} sd={sd} GEN-FAIL {e}")
            continue
        P_test = m["P_test"]
        open(os.path.join(HERE, name + ".bin"), "wb").write(blob)
        rc, out, err = sh(PROBE, "enc", "0xE05", name + ".bin", name + ".enc")
        if rc != 0 or " out=0" in out:
            log(f"TRY {name} sd={sd} ENC-FAIL {out} {err}")
            continue
        enc_len = int(out.split("out=")[1])
        # apple round-trip
        rc2, out2, err2 = sh(PROBE, "dec", "0xE05", name + ".enc", name + ".dec", str(len(blob)))
        try:
            dec = open(os.path.join(HERE, name + ".dec"), "rb").read()
            rt = (dec == blob)
        except OSError:
            rt = False
        if not rt:
            log(f"TRY {name} sd={sd} ROUNDTRIP-FAIL {out2}")
            continue
        try:
            r = parse_stream(os.path.join(HERE, name + ".enc"))
        except Exception as e:
            log(f"TRY {name} sd={sd} PARSE-FAIL {e}")
            continue
        bs = r["blocks"]
        if len(bs) != 1 or bs[0]["tag"] != 1:
            log(f"TRY {name} sd={sd} BLOCKS={[ (b['tag'], b.get('ds')) for b in bs]}")
            continue
        b0 = bs[0]
        modes = b0["modes"]
        if want == "huff" and modes[1] != 2:
            log(f"TRY {name} sd={sd} MODES={modes} want-tok-huff tc={b0['tc']}")
            continue
        if want == "raw" and modes[1] != 0:
            log(f"TRY {name} sd={sd} MODES={modes} want-tok-raw tc={b0['tc']}")
            continue
        try:
            rr = replay(bs)
        except Exception as e:
            log(f"TRY {name} sd={sd} REPLAY-FAIL {e}")
            continue
        if rr["out"] != blob:
            log(f"TRY {name} sd={sd} REPLAY-MISMATCH")
            continue
        # classify test token
        cand = [t for t in rr["toks"] if t["mstart"] == P_test]
        rb_ok = True
        if len(cand) == 1:
            t = cand[0]
            rb = t["recent_before"]
            if rb != [32, 28, 24, 20]:
                rb_ok = False
                verdict = f"RB-BAD rb={rb}"
            elif t["D"] != Dt:
                rb_ok = False
                verdict = f"STEAL Dobs={t['D']} want Dt={Dt} kind={t['kind']}"
            else:
                if t["kind"] == f"REP{slot}":
                    verdict = f"REP{slot} Lobs={t['L']} Dobs={t['D']}"
                elif t["kind"] == "NEW":
                    verdict = f"NEW Dobs={t['D']} Lobs={t['L']}"
                else:
                    verdict = f"{t['kind']} Dobs={t['D']} Lobs={t['L']}"
                if t["L"] != L:
                    verdict += f" (LPlaced={L} EXT?)"
                tokb = f"{t['tok']:02x}"
            if rb_ok:
                line = (f"CELL {name} slot={slot} Dt={Dt} L={L} tok={tokb} {verdict} "
                        f"modes={modes} tc={b0['tc']} dc={b0['dc']} litc={b0['litc']} lc={b0['lc']} "
                        f"enc={enc_len} in={len(blob)} sd={sd} maxcomp=L{m['maxcomp'][0]}@D{m['maxcomp'][1]} "
                        f"clamp={rr['clamps']}")
                log(line)
                return True, verdict
            else:
                log(f"TRY {name} sd={sd} {verdict} tok={t['tok']:02x} kind={t['kind']}")
                continue
        elif len(cand) == 0:
            # LIT or MERGED?
            cover = [t for t in rr["toks"] if t["pre"] <= P_test < t["pre"] + t["emitted"]]
            if cover:
                t = cover[0]
                if P_test < t["pre"] + t["lit"]:
                    verdict = f"LIT (test in lit-run of tok{t['idx']} {t['tok']:02x} {t['kind']})"
                else:
                    verdict = f"MERGED (test inside match of tok{t['idx']} {t['tok']:02x} {t['kind']} D={t['D']} L={t['L']})"
                    log(f"TRY {name} sd={sd} {verdict} rb={t['recent_before']}")
                    continue
            else:
                verdict = "LIT? (no covering token — clamp zone?)"
            # LIT is a valid outcome only if recent state sane: check nearest token rb
            line = (f"CELL {name} slot={slot} Dt={Dt} L={L} tok=-- {verdict} "
                    f"modes={modes} tc={b0['tc']} dc={b0['dc']} enc={enc_len} in={len(blob)} sd={sd} "
                    f"maxcomp=L{m['maxcomp'][0]}@D{m['maxcomp'][1]}")
            log(line)
            return True, verdict
        else:
            log(f"TRY {name} sd={sd} AMBIG {len(cand)} toks at P_test")
            continue
    log(f"CELL {name} slot={slot} Dt={Dt} L={L} UNRESOLVED after 8 seeds")
    return False, "UNRESOLVED"

def main():
    a = sys.argv[1:]
    name, slot, L, nf, seed = a[0], int(a[1]), int(a[2]), int(a[3]), int(a[4])
    want = a[5] if len(a) > 5 else "any"
    ok, v = run_cell(name, slot, L, nf, seed, want)
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    sys.exit(main())
