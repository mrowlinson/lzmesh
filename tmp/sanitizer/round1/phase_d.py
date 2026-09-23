#!/usr/bin/env python3
"""Phase D: no-env (walk-sized) decode path on small mutants/truncs. Guards:
stdout to file, ulimit -f 100MB, 20s timeout. Any signal/sanitizer = finding."""
import os, subprocess, resource

R = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/sanitizer/round1"
CLI = f"{R}/build/port_cli"
MUT = f"{R}/corpus/mut"
OUT = f"{R}/corpus/phaseD.out"

def preexec():
    try: resource.setrlimit(resource.RLIMIT_FSIZE, (100 * 1024 * 1024, 100 * 1024 * 1024))
    except Exception: pass

files = sorted(f for f in os.listdir(MUT) if os.path.getsize(f"{MUT}/{f}") < 120)[:80]
env = dict(os.environ); env.pop("DECODE_SIZE", None)
env.update({"ASAN_OPTIONS": "abort_on_error=1", "UBSAN_OPTIONS": "print_stacktrace=1:halt_on_error=1"})
ok = ref = bad = 0; findings = []
for fn in files:
    data = open(f"{MUT}/{fn}", "rb").read()
    with open(OUT, "wb") as fo:
        try:
            p = subprocess.run([CLI, "dec", "e05"], input=data, stdout=fo,
                               stderr=subprocess.PIPE, timeout=20, env=env, preexec_fn=preexec)
            rc, err = p.returncode, p.stderr.decode("utf-8", "replace")
        except subprocess.TimeoutExpired:
            rc, err = "TIMEOUT", "TIMEOUT"
    hit = ("Sanitizer" in err or "runtime error" in err or "SUMMARY:" in err
           or rc not in (0, 10) or rc == "TIMEOUT")
    if hit: bad += 1; findings.append((fn, rc, err[:800]))
    elif rc == 0: ok += 1
    else: ref += 1
print(f"PHASE-D: files={len(files)} ok={ok} refuse={ref} bad={bad}")
for (fn, rc, err) in findings[:10]: print(f"--- {fn} rc={rc}\n{err}")
