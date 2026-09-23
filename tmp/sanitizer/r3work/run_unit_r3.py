#!/usr/bin/env python3
# R1 stage-2 runner: each unit binary under ASan+UBSan, 120 s cap.
import glob, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
os.makedirs("unit-logs", exist_ok=True)
env = dict(os.environ,
    ASAN_OPTIONS="abort_on_error=1:detect_leaks=0",
    UBSAN_OPTIONS="print_stacktrace=1:halt_on_error=1")
SAN_RE = re.compile(r"AddressSanitizer|runtime error:|UndefinedBehaviorSanitizer|SUMMARY:")
SUM_RE = re.compile(r"pass=(\d+)\s+fail=(\d+)(?:\s+xfail=(\d+))?(?:\s+xpass=(\d+))?")
VERD_RE = re.compile(r"^(PASS|FAIL|XFAIL|XPASS)\b")

print(f"{'binary':32} {'exit':>5} {'pass':>5} {'fail':>5} {'xfail':>6} {'xpass':>6}  san  note")
tot = [0, 0, 0, 0]
for t in sorted(glob.glob("tests/unit/test_*")):
    if t.endswith(".c") or t.endswith(".dSYM") or os.path.isdir(t):
        continue
    name = os.path.basename(t)
    try:
        p = subprocess.run([os.path.abspath(t)], capture_output=True, text=True,
                           timeout=120, env=env)
        out = p.stdout + p.stderr
        rc = p.returncode
        note = ""
    except subprocess.TimeoutExpired as e:
        out = (e.stdout or "") + (e.stderr or "") + "\n*** TIMEOUT 120s ***\n"
        rc = "T/O"
        note = "TIMEOUT"
    with open(f"unit-logs/{name}.log", "w") as f:
        f.write(f"exit={rc}\n{out}")
    san = "YES" if SAN_RE.search(out) else "no"
    if san == "YES" and not note:
        note = "SANITIZER-HIT"
    if rc not in (0,) and not note:
        note = f"exit={rc}"
    m = SUM_RE.search(out)
    if m:
        c = [int(m.group(i) or 0) for i in (1, 2, 3, 4)]
    else:
        c = [0, 0, 0, 0]
        for ln in out.splitlines():
            v = VERD_RE.match(ln)
            if v:
                c[{"PASS": 0, "FAIL": 1, "XFAIL": 2, "XPASS": 3}[v.group(1)]] += 1
    for i in range(4):
        tot[i] += c[i]
    print(f"{name:32} {str(rc):>5} {c[0]:>5} {c[1]:>5} {c[2]:>6} {c[3]:>6}  {san:3}  {note}")
print(f"TOTAL                               {tot[0]:>5} {tot[1]:>5} {tot[2]:>6} {tot[3]:>6}")
