#!/usr/bin/env python3
# R2 stage-1 runner: `leaks --atExit` over plain-debug unit binaries.
# Usage: run_leaks.py [half]  (half = 0|1 selects binary half; omit = all)
import glob, hashlib, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
os.makedirs("leak-logs", exist_ok=True)

PROC_RE = re.compile(r"Process \d+: (\d+) leaks? for (\d+) total")
STACK_RE = re.compile(
    r"STACK OF \d+ INSTANCE.*?OF '(.*?)':\n((?:\d+ +.*\n)+)", re.S)
FRAME_RE = re.compile(r"^\d+\s+(\S+)\s+\S+\s+(.*?)\s*$")
LIB_RE = re.compile(r"lzmesh|lz_u6h|lz_u3|lzmesh_dec\.c|lzmesh_enc\.c")

bins = sorted(p for p in glob.glob("plain/test_*")
              if os.path.isfile(p) and os.access(p, os.X_OK)
              and not p.endswith((".c", ".o", ".log")))
half = sys.argv[1] if len(sys.argv) > 1 else None
if half in ("0", "1"):
    bins = bins[int(half)::2]

print(f"{'binary':28} {'exit':>5} {'leaks':>6} {'bytes':>8}  lib/har  note")
tot_n = tot_b = 0
groups = {}  # stackhash -> dict(n_bins, class, sample_bin, trace)
for t in bins:
    name = os.path.basename(t)
    try:
        p = subprocess.run(["leaks", "--fullStacks", "--atExit", "--",
                            os.path.abspath(t)],
                           capture_output=True, text=True, timeout=100)
        out = p.stdout + p.stderr
        rc = p.returncode
        note = ""
    except subprocess.TimeoutExpired as e:
        out = ((e.stdout or "") + (e.stderr or "")
               + "\n*** TIMEOUT 100s ***\n")
        rc = "T/O"
        note = "TIMEOUT"
    with open(f"leak-logs/{name}.log", "w") as f:
        f.write(f"exit={rc}\n{out}")
    m = PROC_RE.search(out)
    n = int(m.group(1)) if m else -1
    b = int(m.group(2)) if m else -1
    if n > 0:
        tot_n += n
        tot_b += b
    cls = "-"
    for sm in STACK_RE.finditer(out):
        kind, frames_raw = sm.group(1), sm.group(2)
        frames = []
        for ln in frames_raw.strip().splitlines():
            fm = FRAME_RE.match(ln.strip())
            if fm:
                img, sym = fm.group(1), fm.group(2)
                sym = re.sub(r" \+ \d+.*$", "", sym)
                sym = re.sub(r"\s+\S+\.c:\d+$", "", sym)
                frames.append(f"{img}:{sym}")
        frames = [f for f in frames if "libsystem_malloc" not in f][:6]
        h = hashlib.md5(("|".join(frames)).encode()).hexdigest()[:12]
        is_lib = bool(LIB_RE.search(frames_raw))
        g = groups.setdefault(h, {"bins": set(), "lib": False,
                                  "sample": name, "trace": sm.group(0)[:1500],
                                  "frames": frames})
        g["bins"].add(name)
        g["lib"] = g["lib"] or is_lib
    nlib = sum(1 for g in groups.values() if g["lib"])
    if n > 0:
        cls = "LIB?" if any(groups[h]["lib"] for h in groups
                             if name in groups[h]["bins"]) else "har"
    print(f"{name:28} {str(rc):>5} {n:>6} {b:>8}  {cls:6}  {note}")
print(f"TOTAL bins={len(bins)} leaks={tot_n} bytes={tot_b}")
print(f"GROUPS total={len(groups)} lib={sum(1 for g in groups.values() if g['lib'])}")
for h, g in sorted(groups.items(), key=lambda kv: -len(kv[1]["bins"])):
    fr = "; ".join(g["frames"][:3])
    print(f"  {h} lib={int(g['lib'])} nbins={len(g['bins'])} "
          f"e.g={g['sample']} :: {fr}")
