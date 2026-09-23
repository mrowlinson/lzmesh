#!/usr/bin/env python3
"""run.py — own xbuild3 battery. 3 builds x (a E00x3, b tie L1/L5, c E09 bound, d scratch)."""
import hashlib
import os
import random
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R265 = "/Library/Developer/CoreSimulator/Volumes/iOS_23F77/Library/Developer/CoreSimulator/Profiles/Runtimes/iOS 26.5.simruntime/Contents/Resources/RuntimeRoot"
R270 = "/private/var/run/com.apple.security.cryptexd/mnt/com.apple.iPhoneOS.SimulatorRuntime-v24.1.434.0.OkI0pG/Library/Developer/CoreSimulator/Profiles/Runtimes/iOS 27.0.simruntime/Contents/Resources/RuntimeRoot"

BUILDS = {
    "host": {"exe": HERE + "/xharness3-host", "lib": "LINKED", "root": None},
    "sim265": {"exe": HERE + "/xharness3-sim", "lib": "/usr/lib/libcompression.dylib", "root": R265},
    "sim270": {"exe": HERE + "/xharness3-sim", "lib": "/usr/lib/libcompression.dylib", "root": R270},
}

LOGS = {}


def log(build, line):
    LOGS.setdefault(build, []).append(line)
    print(f"[{build}] {line}", flush=True)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def run_h(build, *args):
    b = BUILDS[build]
    env = dict(os.environ)
    if b["root"]:
        env["DYLD_ROOT_PATH"] = b["root"]
    p = subprocess.run([b["exe"], b["lib"]] + list(args), capture_output=True, text=True, env=env, timeout=120)
    return p


def h_enc(build, algo, inf, outf):
    p = run_h(build, "enc", algo, inf, outf)
    if p.returncode != 0:
        raise RuntimeError(f"enc failed {build} {algo}: {p.stderr.strip()}")
    # parse n=
    n = int(p.stdout.strip().split("n=")[-1])
    with open(outf, "rb") as f:
        data = f.read()
    assert len(data) == n, (len(data), n)
    return n, data


def h_dec(build, algo, inf, outf, cap):
    p = run_h(build, "dec", algo, inf, outf, str(cap))
    if p.returncode != 0:
        raise RuntimeError(f"dec failed {build}: {p.stderr.strip()}")
    n = int(p.stdout.strip().split("n=")[-1])
    with open(outf, "rb") as f:
        data = f.read()
    assert len(data) == n, (len(data), n)
    return n, data


def h_scratch(build, algo):
    p = run_h(build, "scratch", algo)
    if p.returncode != 0:
        raise RuntimeError(f"scratch failed {build}: {p.stderr.strip()}")
    parts = p.stdout.strip().split()
    dec = int([x for x in parts if x.startswith("dec=")][0][4:])
    enc = int([x for x in parts if x.startswith("enc=")][0][4:])
    return dec, enc


def w(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    return path


def main():
    vec = HERE + "/vec"
    out = HERE + "/out"
    os.makedirs(vec, exist_ok=True)
    os.makedirs(out, exist_ok=True)
    for _b in ("host", "sim265", "sim270"):
        os.makedirs(f"{out}/{_b}", exist_ok=True)

    # --- inputs (own, deterministic) ---
    a_text100 = (b"Pack my box with five dozen liquor jugs! " * 3)[:100]
    a_zeros = bytes(65536)
    a_rand = random.Random(1234).randbytes(4096)
    b_tie = b"0123" * 256 + b"4567" * 256 + b"89AB" * 256 + b"CDEF" * 256 + b"0123" * 256
    assert len(a_text100) == 100 and len(a_zeros) == 65536 and len(a_rand) == 4096 and len(b_tie) == 5120

    def mkL3(D, seed):
        pre = random.Random(seed).randbytes(D)
        withm = pre + pre[0:3]
        nb = bytearray(random.Random(seed + 1).randbytes(3))
        if bytes(nb) == pre[0:3]:
            nb[0] ^= 0xFF
        nom = pre + bytes(nb)
        return withm, nom

    c4095_w, c4095_n = mkL3(4095, 4095)
    c4096_w, c4096_n = mkL3(4096, 4096)

    inputs = {
        "a_text100": a_text100,
        "a_zeros64k": a_zeros,
        "a_rand4k": a_rand,
        "b_tie": b_tie,
        "c_L3d4095_WITH": c4095_w,
        "c_L3d4095_WITHOUT": c4095_n,
        "c_L3d4096_WITH": c4096_w,
        "c_L3d4096_WITHOUT": c4096_n,
    }
    for name, data in inputs.items():
        w(f"{vec}/{name}.bin", data)
    with open(f"{vec}/MANIFEST.txt", "w") as f:
        for name, data in inputs.items():
            f.write(f"{name} len={len(data)} sha={sha(data)}\n")

    results = {}  # (cell,build) -> (n,sha)
    verdicts = []  # (cell, n_host,n_265,n_270, sha..., SAME/DIFF)

    def cell_enc(cell, algo, inname, do_rt=True):
        inpath = f"{vec}/{inname}.bin"
        ilen = os.path.getsize(inpath)
        for build in ("host", "sim265", "sim270"):
            o1 = f"{out}/{build}/{cell}.bin"
            o2 = f"{out}/{build}/{cell}.det2.bin"
            n1, d1 = h_enc(build, algo, inpath, o1)
            n2, d2 = h_enc(build, algo, inpath, o2)
            det = "det-ok" if d1 == d2 else "DET-FAIL"
            rt = "rt-?"
            if do_rt and n1 > 0:
                dn, dd = h_dec(build, "0xE05", o1, f"{out}/{build}/{cell}.dec", ilen)
                with open(inpath, "rb") as f:
                    orig = f.read()
                rt = "rt-ok" if (dn == ilen and dd == orig) else f"RT-FAIL(dec={dn})"
            elif n1 == 0:
                rt = "rt-na(n=0)"
            s = sha(d1)
            results[(cell, build)] = (n1, s)
            first = d1[:16].hex(" ") if d1 else "-"
            log(build, f"RESULT {cell} algo={algo} in={ilen} n={n1} sha={s[:16]} {det} {rt} head=[{first}]")
        ns = [results[(cell, b)][0] for b in ("host", "sim265", "sim270")]
        ss = [results[(cell, b)][1] for b in ("host", "sim265", "sim270")]
        v = "SAME" if (ns[0] == ns[1] == ns[2] and ss[0] == ss[1] == ss[2]) else "DIFF"
        verdicts.append((cell, ns, ss, v))

    # (a) E00 x3
    cell_enc("a_text100_E00", "0xE00", "a_text100")
    cell_enc("a_zeros64k_E00", "0xE00", "a_zeros64k")
    cell_enc("a_rand4k_E00", "0xE00", "a_rand4k")
    # (b) tie L1 + L5
    cell_enc("b_tie_E01", "0xE01", "b_tie")
    cell_enc("b_tie_E05", "0xE05", "b_tie")
    # (c) E09 bound: WITH + WITHOUT each D, plus E00 WITH baseline
    cell_enc("c_L3d4095_E09_WITH", "0xE09", "c_L3d4095_WITH")
    cell_enc("c_L3d4095_E09_WITHOUT", "0xE09", "c_L3d4095_WITHOUT")
    cell_enc("c_L3d4095_E00_WITH", "0xE00", "c_L3d4095_WITH")
    cell_enc("c_L3d4096_E09_WITH", "0xE09", "c_L3d4096_WITH")
    cell_enc("c_L3d4096_E09_WITHOUT", "0xE09", "c_L3d4096_WITHOUT")
    cell_enc("c_L3d4096_E00_WITH", "0xE00", "c_L3d4096_WITH")

    # (c) verdicts TAKE/SKIP per build: SKIP iff E09(WITH)==E00(WITH) bytes
    for D in ("4095", "4096"):
        for build in ("host", "sim265", "sim270"):
            with open(f"{out}/{build}/c_L3d{D}_E09_WITH.bin", "rb") as f:
                e09 = f.read()
            with open(f"{out}/{build}/c_L3d{D}_E00_WITH.bin", "rb") as f:
                e00 = f.read()
            with open(f"{out}/{build}/c_L3d{D}_E09_WITHOUT.bin", "rb") as f:
                wo = f.read()
            ilen = 4095 + 3 if D == "4095" else 4096 + 3
            raw = len(e09) == ilen + 6 and e09[:1] == b"\x00" and e09[-1:] == b"\xff"
            if e09 == e00:
                v = "SKIP(E09==E00)"
            elif len(e09) < len(e00):
                v = "TAKE(E09<E00)"
            else:
                v = "PARSE-DIFF"
            log(build, f"RESULT c_L3d{D}_verdict {v} E09W={len(e09)} E00W={len(e00)} E09WO={len(wo)} raw={raw}")

    # (d) scratch E00/E09
    for algo in ("0xE00", "0xE09"):
        for build in ("host", "sim265", "sim270"):
            dec, enc = h_scratch(build, algo)
            log(build, f"RESULT scratch_{algo} dec={dec} enc={enc}")

    # write logs
    for build, lines in LOGS.items():
        tag = {"host": "host", "sim265": "265", "sim270": "270"}[build]
        with open(f"{HERE}/log-{tag}.txt", "w") as f:
            f.write("\n".join(lines) + "\n")
    with open(f"{HERE}/RESULTS.txt", "w") as f:
        for cell, ns, ss, v in verdicts:
            f.write(f"{cell} host={ns[0]}/{ss[0][:16]} 265={ns[1]}/{ss[1][:16]} 270={ns[2]}/{ss[2][:16]} {v}\n")
    print("BATTERY DONE", flush=True)


if __name__ == "__main__":
    sys.exit(main())
