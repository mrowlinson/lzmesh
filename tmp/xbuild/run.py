#!/usr/bin/env python3
"""run.py — own xbuild battery orchestrator. Drives xharness-sim per build via
DYLD_ROOT_PATH, checks verdicts, writes per-build logs + RESULTS.txt.
Cells: (a)kraft (b)copy (c)cliff (d)bothesc (e)litrun (f)census (g)scratch."""
import hashlib
import os
import subprocess
import sys

XB = os.path.dirname(os.path.abspath(__file__))
VEC = os.path.join(XB, "vec")
XH = os.path.join(XB, "xharness-sim")
R265 = "/Library/Developer/CoreSimulator/Volumes/iOS_23F77/Library/Developer/CoreSimulator/Profiles/Runtimes/iOS 26.5.simruntime/Contents/Resources/RuntimeRoot"
M270 = "/private/var/run/com.apple.security.cryptexd/mnt/com.apple.iPhoneOS.SimulatorRuntime-v24.1.434.0.OkI0pG"
R270 = M270 + "/Library/Developer/CoreSimulator/Profiles/Runtimes/iOS 27.0.simruntime/Contents/Resources/RuntimeRoot"

BUILDS = {
    "265": (R265, os.path.join(XB, "libcompression-sim265.dylib")),
    "270": (R270, "/usr/lib/libcompression.dylib"),
}

ACCEPT = ["a_k2_11", "b_d1l64", "b_d8l16", "b_d103", "d_050c", "e_r2", "e_r40"]
REJECT = ["a_k2_12", "a_k1_1", "d_0c05"]


def run_harness(root, dylib, args, log):
    env = dict(os.environ)
    env["DYLD_ROOT_PATH"] = root
    env.pop("DYLD_PRINT_LIBRARIES", None)
    cmd = [XH, dylib] + args
    log.write("$ " + " ".join(cmd) + f"  [ROOT={root[-24:]}]\n")
    p = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=120)
    log.write(p.stdout)
    if p.stderr:
        log.write("STDERR: " + p.stderr)
    if p.returncode != 0:
        log.write(f"HARNESS-EXIT={p.returncode}\n")
    return p.stdout.strip(), p.returncode


def parse_result(out):
    d = {}
    for tok in out.split():
        if "=" in tok:
            k, v = tok.split("=", 1)
            d[k] = v
    return d


def sha_file(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    results = []  # (build, cell, check, observed, verdict)
    outdir = os.path.join(XB, "out")
    os.makedirs(outdir, exist_ok=True)
    enc_bytes = {}  # (build, sel) -> bytes
    for b, (root, dylib) in BUILDS.items():
        log = open(os.path.join(XB, f"log-{b}.txt"), "w")
        log.write(f"# xbuild log build={b} root={root} dylib={dylib}\n")
        # (a)(b)(d)(e) decode ACCEPT, exact + big cap
        for name in ACCEPT:
            exp = open(os.path.join(VEC, name + ".expected"), "rb").read()
            expsha = hashlib.sha256(exp).hexdigest()
            for cap in (len(exp), len(exp) + 64):
                of = os.path.join(outdir, f"{b}.{name}.c{cap}.out")
                out, rc = run_harness(root, dylib,
                                      ["dec", "0xE05", os.path.join(VEC, name + ".bin"),
                                       str(cap), of], log)
                d = parse_result(out)
                ok = (rc == 0 and d.get("ret") == str(len(exp)) and
                      d.get("sha") == expsha)
                results.append((b, name, f"cap{cap}",
                                f"ret={d.get('ret')} sha={d.get('sha', '-')[:16]}..",
                                "SAME" if ok else "DIFF"))
        # decode REJECT, big cap
        for name in REJECT:
            of = os.path.join(outdir, f"{b}.{name}.out")
            out, rc = run_harness(root, dylib,
                                  ["dec", "0xE05", os.path.join(VEC, name + ".bin"),
                                   "256", of], log)
            d = parse_result(out)
            ok = (rc == 0 and d.get("ret") == "0")
            results.append((b, name, "cap256",
                            f"ret={d.get('ret')}",
                            "SAME" if ok else "DIFF"))
        # (c) encoder cliff text100 E05
        t100 = os.path.join(VEC, "c_text100.bin")
        of = os.path.join(outdir, f"{b}.c_enc_ample.out")
        out, rc = run_harness(root, dylib, ["enc", "0xE05", t100, "4096", of], log)
        d = parse_result(out)
        need = int(d.get("ret", "0"))
        c_sha = d.get("sha", "-")
        results.append((b, "c_cliff", "ample", f"need={need} sha={c_sha[:16]}..",
                        "SAME" if (rc == 0 and need > 0) else "DIFF"))
        if need > 0:
            for cap, want in ((need, need), (need - 1, 0)):
                of2 = os.path.join(outdir, f"{b}.c_enc_{cap}.out")
                out2, rc2 = run_harness(root, dylib,
                                        ["enc", "0xE05", t100, str(cap), of2], log)
                d2 = parse_result(out2)
                ok = (rc2 == 0 and d2.get("ret") == str(want))
                results.append((b, "c_cliff", f"cap{cap}",
                                f"ret={d2.get('ret')}", "SAME" if ok else "DIFF"))
        # (f) level census E00/E01/E05/E09 on text100
        for sel in ("0xE00", "0xE01", "0xE05", "0xE09"):
            of = os.path.join(outdir, f"{b}.f_{sel}.out")
            out, rc = run_harness(root, dylib, ["enc", sel, t100, "4096", of], log)
            d = parse_result(out)
            n = int(d.get("ret", "0"))
            valid = rc == 0 and n > 0
            if valid:
                enc_bytes[(b, sel)] = open(of, "rb").read()
                # roundtrip under E05
                rt = os.path.join(outdir, f"{b}.f_{sel}.rt")
                outr, rcr = run_harness(root, dylib,
                                        ["dec", "0xE05", of, "4096", rt], log)
                dr = parse_result(outr)
                rt_ok = (rcr == 0 and dr.get("ret") == "100" and
                         dr.get("sha") == sha_file(t100))
                # determinism: 2nd encode identical
                of2 = os.path.join(outdir, f"{b}.f_{sel}.b.out")
                outd, rcd = run_harness(root, dylib,
                                        ["enc", sel, t100, "4096", of2], log)
                dd = parse_result(outd)
                det_ok = (rcd == 0 and dd.get("sha") == d.get("sha"))
                obs = f"n={n} sha={d.get('sha','-')} rt={'ok' if rt_ok else 'FAIL'} det={'ok' if det_ok else 'FAIL'}"
                ok = rt_ok and det_ok
            else:
                obs = f"ret={n} INVALID"
                ok = False
            results.append((b, f"f_census_{sel}", "valid+rt+det", obs,
                            "SAME" if ok else "DIFF"))
        # (g) scratch sizes
        for fn in ("enc", "dec"):
            for sel in ("0xE00", "0xE01", "0xE05", "0xE09"):
                out, rc = run_harness(root, dylib, ["scratch", fn, sel], log)
                d = parse_result(out)
                results.append((b, f"g_scratch_{fn}_{sel}", "size",
                                f"size={d.get('size')}", "SAME" if rc == 0 else "DIFF"))
        log.close()
    # cross-build identical checks (f)
    for sel in ("0xE00", "0xE01", "0xE05", "0xE09"):
        a, c = enc_bytes.get(("265", sel)), enc_bytes.get(("270", sel))
        if a is not None and c is not None:
            same = a == c
            results.append(("265v270", f"f_ident_{sel}", "bytes",
                            f"len={len(a)} sha={hashlib.sha256(a).hexdigest()[:16]}..",
                            "SAME" if same else "DIFF"))
        else:
            results.append(("265v270", f"f_ident_{sel}", "bytes",
                            f"265={'Y' if a is not None else 'N'} 270={'Y' if c is not None else 'N'}",
                            "DIFF"))
    # cliff cross-build
    with open(os.path.join(XB, "RESULTS.txt"), "w") as f:
        for r in results:
            f.write("\t".join(r) + "\n")
    # summary to stdout
    n_same = sum(1 for r in results if r[4] == "SAME")
    print(f"{n_same}/{len(results)} SAME")
    for r in results:
        if r[4] != "SAME":
            print("DIFF:", "\t".join(r))
    for r in results:
        print("\t".join(r))


if __name__ == "__main__":
    main()
