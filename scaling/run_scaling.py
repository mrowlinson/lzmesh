#!/usr/bin/env python3
"""run_scaling.py — drive th cells (scaling lane R2-4), one th invocation
per cell; th does 3 ABBA rounds internally. Size order interleaves
low/high so slow load drift on the shared Studio does not map
monotonically onto size. Append-safe resume via th header lines.
Usage: run_scaling.py <family> [more families...]
Output: ev/scaling-<family>.tsv
"""
import subprocess, sys, os, time

S = "/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/scaling/tmp-api-tmp/work"
TH = f"{S}/bin/th-rel2"
REPS = {1: 5, 4: 4, 16: 3, 64: 2, 256: 1}
ROUNDS = 3
ORDER = [1, 16, 256, 4, 64]

for fam in sys.argv[1:]:
    out_path = f"{S}/ev/scaling-{fam}.tsv"
    done = set()
    if os.path.exists(out_path):
        for line in open(out_path):
            if line.startswith("# th "):
                kv = dict(tok.split("=", 1) for tok in line.split()[2:] if "=" in tok)
                done.add((kv.get("level"), kv.get("mode"), kv.get("sizeMiB")))
    t0 = time.time()
    with open(out_path, "a") as out:
        for lev in (5, 9):
            for mode in ("ST", "MT"):
                for mib in ORDER:
                    k = (f"e{lev:02d}", mode, str(mib))
                    if k in done:
                        print(f"{fam} e{lev:02d} {mode} {mib}MiB SKIP(done)", flush=True)
                        continue
                    reps = REPS[mib]
                    t1 = time.time()
                    r = subprocess.run([TH, fam, str(lev), mode, str(mib),
                                        str(reps), str(ROUNDS)],
                                       capture_output=True, text=True)
                    out.write(r.stdout)
                    out.flush()
                    status = "OK" if r.returncode == 0 else f"FAIL rc={r.returncode}"
                    print(f"{fam} e{lev:02d} {mode} {mib}MiB reps={reps} {status} "
                          f"{time.time()-t1:.1f}s elapsed={time.time()-t0:.0f}s", flush=True)
                    if r.returncode != 0:
                        print(r.stderr[-800:], flush=True)
    print(f"{fam} ALL DONE elapsed={time.time()-t0:.0f}s -> {out_path}", flush=True)
