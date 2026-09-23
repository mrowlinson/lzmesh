#!/usr/bin/env python3
"""run_baseline.py own — batch + dump + walk + determinism. all under idxhist3."""
import os, subprocess, hashlib, sys
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/idxhist3"
P = os.path.join(D, "idx3_probe")
def run(args):
    r = subprocess.run(args, capture_output=True, text=True, cwd=D)
    return r.stdout.strip() + ("\n" + r.stderr.strip() if r.stderr.strip() else "")
def batch(man, sel="E05"):
    return run([P, "batch", os.path.join(D, man), os.path.join(D, "encX"), sel])
def dump_walk(man, sel, outsub):
    manp = os.path.join(D, man)
    files = [l.strip() for l in open(manp) if l.strip()]
    encd = os.path.join(D, outsub)
    os.makedirs(encd, exist_ok=True)
    clean = dirty = 0
    details = []
    for f in files:
        base = os.path.basename(f) + ".lz"
        o = os.path.join(encd, base)
        run([P, "dump", sel, f, o])
        orig = os.path.getsize(f)
        # empty input: enc should be 1 byte ff, walk with orig 0
        import importlib.util
        spec = importlib.util.spec_from_file_location("walk", os.path.join(D, "walk.py"))
        wm = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(wm)
        try:
            ok, msg, total, nb = wm.walk(o, orig)
        except Exception as e:
            ok, msg = False, f"exc {e}"
        if ok: clean += 1
        else: dirty += 1; details.append(f"{base}: {msg}")
    return clean, dirty, details
def sha_file(p):
    return hashlib.sha256(open(p,'rb').read()).hexdigest()[:16]
if __name__ == "__main__":
    print("batchA", batch("manifestA.txt"))
    print("batchB", batch("manifestB.txt"))
    for sel in ["E00","E01","E05","E09"]:
        print(f"selC {sel}", batch("manifest_selC.txt", sel))
        print(f"selD {sel}", batch("manifest_selD.txt", sel))
    print("selA E05", batch("manifest_selA.txt", "E05"))
    print("selB E05", batch("manifest_selB.txt", "E05"))
    for man, sub in [("manifestA.txt","encA"),("manifestB.txt","encB"),("manifest_tiny2.txt","enc_tiny2")]:
        c, d, det = dump_walk(man, "E05", sub)
        print(f"walk {man} clean={c} dirty={d}")
        for x in det[:10]: print("  DIRTY", x)
    for man, sub in [("manifest_selC.txt","encC_E05"),("manifest_selD.txt","encD_E05")]:
        c, d, det = dump_walk(man, "E05", sub)
        print(f"walk {man} E05 clean={c} dirty={d}")
        for x in det[:10]: print("  DIRTY", x)
    # determinism: 3 hashes
    import glob
    for f in [os.path.join(D,"corpA","per16_16384"), os.path.join(D,"corpA","alpha16_32768")]:
        pass
    # pick 3 real files
    cands = [os.path.join(D,"corpA","per16_16384") if os.path.exists(os.path.join(D,"corpA","per16_16384")) else None]
    # list actual
    for f in [os.path.join(D,"corpA","per16_4096"), os.path.join(D,"sel1M_C","C0")]:
        if os.path.exists(f):
            hs = []
            for i in range(3):
                o = os.path.join(D, f"det_{os.path.basename(f)}_{i}.lz")
                run([P, "dump", "E05", f, o])
                hs.append(sha_file(o))
            print(f"det {os.path.basename(f)} {' '.join(hs)} match={len(set(hs))==1}")
