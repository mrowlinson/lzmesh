"""run.py: execute 32 e05 + 32 e01 cells. First encoder contact. Deterministic inputs."""
import hashlib
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from c6lib import SEEDS, SIZES, P, gen_input

HERE = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(HERE, "compraw6_enc")
WORK = os.path.join(HERE, "work")
os.makedirs(WORK, exist_ok=True)


def sha8(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]


def run_cell(seed, S, algo):
    base = f"s{seed}_{S}"
    ipath = os.path.join(WORK, base + ".bin")
    opath = os.path.join(WORK, f"{base}.{algo}.lz")
    if not os.path.exists(ipath):
        open(ipath, "wb").write(gen_input(seed, S))
    r = subprocess.run([ENC, algo, ipath, opath], capture_output=True, text=True)
    if r.returncode != 0:
        return f"seed={seed} S={S} algo={algo} ERROR rc={r.returncode} err={r.stderr.strip()}"
    line = r.stdout.strip()
    tag = "?"
    if os.path.exists(opath):
        tag = f"sha={sha8(opath)}"
    return f"seed={seed} S={S} {line} {tag}"


out = []
for seed in SEEDS:
    for S in SIZES:
        out.append(run_cell(seed, S, "E05"))
        out.append(run_cell(seed, S, "E01"))
open(os.path.join(HERE, "RUNLOG.txt"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
