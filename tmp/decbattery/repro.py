#!/usr/bin/env python3
"""repro.py — regenerate smallest-per-bucket repros + transcripts (decbattery).

Reads: manifest (batterycorpus), oracle_probe + port_cli (this dir).
Writes: repros/ only. No framework edits.
"""
import hashlib
import json
import os
import subprocess
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/batterycorpus")
import corpus_adapter as ca

HERE = os.path.dirname(os.path.abspath(__file__))
ORACLE = os.path.join(HERE, "oracle_probe")
PORT = os.path.join(HERE, "port_cli")
REPROS = os.path.join(HERE, "repros")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def run_cli(argv, data, dec_size=None):
    env = None
    if dec_size is not None:
        env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024))
    p = subprocess.run(argv, input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, env=env, timeout=120)
    return p.returncode, p.stdout, p.stderr[:200]


def hexdump(b, n=64):
    return " ".join(f"{x:02x}" for x in b[:n]) + (" ..." if len(b) > n else "")


def main():
    os.makedirs(REPROS, exist_ok=True)
    man = ca.load_manifest()
    out = {}

    # R1: smallest enc-tier DEC_ZERO_ASYM — s00-n000022-mixed @ e05.
    rec = next(r for r in man["inputs"] if r["id"] == "s00-n000022-mixed")
    data = ca.regen(rec)
    assert len(data) == 22 and sha(data) == rec["sha256"]
    rc, A, err = run_cli([ORACLE, "enc", "e05"], data)
    assert rc == 0, (rc, err)
    rc_o, o_dec, _ = run_cli([ORACLE, "dec", "e05"], A, dec_size=len(data))
    rc_p, p_dec, _ = run_cli([PORT, "dec", "e05"], A, dec_size=len(data))
    with open(os.path.join(REPROS, "R1-input.bin"), "wb") as f:
        f.write(data)
    with open(os.path.join(REPROS, "R1-apple-e05.bin"), "wb") as f:
        f.write(A)
    out["R1-enc-DEC_ZERO_ASYM"] = {
        "input": rec["id"], "seed": 0, "size": 22,
        "family": rec["family"], "selector": "0xe05",
        "input_sha256": sha(data), "input_hex": hexdump(data),
        "apple_len": len(A), "apple_sha256": sha(A),
        "apple_hex": hexdump(A),
        "oracle_dec": {"exit": rc_o, "len": len(o_dec),
                       "sha256": sha(o_dec) if rc_o == 0 else None,
                       "equals_input": bool(rc_o == 0 and o_dec == data)},
        "port_dec": {"exit": rc_p, "len": len(p_dec)},
        "bucket": "DEC_ZERO_ASYM",
        "replay": ["./oracle_probe enc e05 < R1-input.bin > a.bin",
                   "DECODE_SIZE=1046 ./oracle_probe dec e05 < a.bin | sha256sum",
                   "DECODE_SIZE=1046 ./port_cli dec e05 < a.bin; echo $?  # 10"],
    }

    # R2: adv-tier DEC_ZERO_ASYM control — dec-s313-control @ e05.
    rec2 = next(r for r in man["adversarial"] if r["id"] == "dec-s313-control")
    blob = ca.load_adv(rec2)
    assert sha(blob) == rec2["sha256"]
    rc_o, o_dec, _ = run_cli([ORACLE, "dec", "e05"], blob,
                             dec_size=16777216)
    rc_p, p_dec, _ = run_cli([PORT, "dec", "e05"], blob, dec_size=16777216)
    with open(os.path.join(REPROS, "R2-s313-control.bin"), "wb") as f:
        f.write(blob)
    out["R2-adv-DEC_ZERO_ASYM-control"] = {
        "input": rec2["id"], "size": len(blob), "selector": "0xe05",
        "expect": rec2["expect"], "blob_sha256": sha(blob),
        "blob_hex": hexdump(blob),
        "oracle_dec": {"exit": rc_o, "len": len(o_dec),
                       "sha16": sha(o_dec)[:16] if rc_o == 0 else None,
                       "is_A_run_16M": bool(rc_o == 0 and
                                            o_dec == b"A" * 16777216)},
        "port_dec": {"exit": rc_p, "len": len(p_dec)},
        "bucket": "DEC_ZERO_ASYM",
        "replay": ["DECODE_SIZE=16778240 ./oracle_probe dec e05 "
                   "< R2-s313-control.bin | sha256sum  # A-run 16M",
                   "DECODE_SIZE=16778240 ./port_cli dec e05 "
                   "< R2-s313-control.bin; echo $?  # 10"],
    }

    # R3: adv agreed-refusal sample — dec-raw-size0 @ e05 (both refuse).
    rec3 = next(r for r in man["adversarial"] if r["id"] == "dec-raw-size0")
    blob3 = ca.load_adv(rec3)
    rc_o, _, _ = run_cli([ORACLE, "dec", "e05"], blob3, dec_size=1024)
    rc_p, _, _ = run_cli([PORT, "dec", "e05"], blob3, dec_size=1024)
    out["R3-adv-agree-refused-sample"] = {
        "input": rec3["id"], "size": len(blob3), "selector": "0xe05",
        "expect": rec3["expect"], "blob_hex": hexdump(blob3),
        "oracle_exit": rc_o, "port_exit": rc_p, "bucket": "(agree)",
    }

    with open(os.path.join(REPROS, "REPROS.json"), "w") as f:
        json.dump(out, f, indent=2)
    print(json.dumps(out, indent=2)[:3000])
    print("repros written to", REPROS)


if __name__ == "__main__":
    main()
