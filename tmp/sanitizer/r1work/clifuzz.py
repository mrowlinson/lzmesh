#!/usr/bin/env python3
# R1 CLI fuzz leg: port_cli_asan exit-discipline + sanitizer silence.
import glob, os, random, re, subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
CLI = os.path.abspath("port_cli_asan")
random.seed(0xC11)
SAN_RE = re.compile(r"AddressSanitizer|runtime error:|UndefinedBehaviorSanitizer|SUMMARY:")
env = dict(os.environ, ASAN_OPTIONS="abort_on_error=1:detect_leaks=0",
           UBSAN_OPTIONS="print_stacktrace=1:halt_on_error=1")

vecs = {}
for p in sorted(glob.glob("tests/unit/vectors/n*.bin")):
    vecs[p] = open(p, "rb").read()
Sall = list(vecs.values())

def mut(b):
    b = bytearray(b)
    for _ in range(random.randint(1, 4)):
        op = random.randrange(6)
        if not b: op = 4
        if op == 0: b[random.randrange(len(b))] = random.randrange(256)
        elif op == 1 and b: b[random.randrange(len(b))] ^= 1 << random.randrange(8)
        elif op == 2 and len(b) > 1: del b[random.randrange(len(b)):]
        elif op == 3 and b:
            o = random.choice(Sall); at = random.randrange(len(b))
            b[at:at+len(o)] = o[:max(0, len(b)-at)]
        elif op == 4: b += bytes(random.randrange(256) for _ in range(random.randint(1, 64)))
        elif op == 5 and len(b) > 1:
            a, c = random.randrange(len(b)), random.randrange(len(b)); b[a], b[c] = b[c], b[a]
    return bytes(b)

cases = []
for b in Sall:  # dec: clean vectors x env shapes
    for ds in (None, "0", "1", "64", "1536", "70000", "4294967295", "abc", "12x", ""):
        cases.append(("dec", b, ds))
for _ in range(120):  # dec: mutants x env sample
    cases.append(("dec", mut(random.choice(Sall)), random.choice([None, "64", "1536", "70000"])))
for _ in range(40):  # dec: garbage
    cases.append(("dec", bytes(random.randrange(256) for _ in range(random.randint(0, 300))), random.choice([None, "1536"])))
cases.append(("dec", b"", None))
for sel in ("e00", "e01", "e05", "e09", "0", "1", "5", "9", "e02", "zzz", "", "-1", "0xE05"):
    for inp in (b"", b"a", bytes(4096), bytes(random.randrange(256) for _ in range(1000))):
        cases.append(("enc", inp, sel))

bad = 0; to = 0; ex = {}
for i, (mode, data, arg) in enumerate(cases):
    e = dict(env)
    if mode == "dec":
        cmd = [CLI, "dec", "e05"]
        if arg is None: e.pop("DECODE_SIZE", None)
        else: e["DECODE_SIZE"] = arg
    else:
        cmd = [CLI, "enc", arg]
        e.pop("DECODE_SIZE", None)
    try:
        p = subprocess.run(cmd, input=data, capture_output=True, timeout=10, env=e)
        ex[p.returncode] = ex.get(p.returncode, 0) + 1
        if p.returncode not in (0, 10) or SAN_RE.search(p.stderr.decode("utf8", "replace")):
            bad += 1
            print(f"HIT case={i} {mode} arg={arg!r} len={len(data)} rc={p.returncode}")
            print(p.stderr.decode("utf8", "replace")[:2000])
            if bad >= 3: break
    except subprocess.TimeoutExpired:
        to += 1; print(f"TIMEOUT case={i} {mode} arg={arg!r} len={len(data)}")
print(f"cli-fuzz: {len(cases)} cases exit-hist={ex} bad={bad} timeouts={to}")
