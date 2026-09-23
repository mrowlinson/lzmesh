#!/usr/bin/env python3
"""walk_sel.py own — dump+walk sel C/D x 4 sels (32)."""
import os, subprocess, importlib.util
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/idxhist3"
P = os.path.join(D, "idx3_probe")
spec = importlib.util.spec_from_file_location("walk", os.path.join(D, "walk.py"))
wm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wm)
for sub, man in [("sel1M_C", "manifest_selC.txt"), ("sel1M_D", "manifest_selD.txt")]:
    files = [l.strip() for l in open(os.path.join(D, man)) if l.strip()]
    for sel in ["E00", "E01", "E05", "E09"]:
        encd = os.path.join(D, f"enc_{sub}_{sel}")
        os.makedirs(encd, exist_ok=True)
        clean = dirty = 0
        for f in files:
            o = os.path.join(encd, os.path.basename(f) + ".lz")
            subprocess.run([P, "dump", sel, f, o], capture_output=True, cwd=D)
            ok, msg, total, nb = wm.walk(o, os.path.getsize(f))
            if ok: clean += 1
            else: dirty += 1; print(f"DIRTY {sub} {sel} {os.path.basename(f)}: {msg}")
        print(f"walk {sub} {sel} clean={clean} dirty={dirty}", flush=True)
