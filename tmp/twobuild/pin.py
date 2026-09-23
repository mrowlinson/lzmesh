#!/usr/bin/env python3
"""Two-build CLI pin vectors: compare port_cli bytes across TC-A / TC-B.

Pin set (deterministic, recorded):
  P1  e05 + bytes(range(10))            ("e05-10B" literal reading)
  P2  e05 + 22-byte run-pattern input   ("run22")
  P3  smoke corpus seeds 0..2 x selectors e05,e09,e00,e01
  SELF dec(enc(x)) == x on EACH build, every pin input

For every cell: enc status+bytes must match A==B; dec status+bytes must
match A==B (dec run over each build's own enc output). Any mismatch,
any crash/timeout asymmetry, or any SELF failure -> exit 1.

Usage: pin.py <cliA> <cliB> <battery_dir>
"""
import os
import subprocess
import sys

sys.path.insert(0, sys.argv[3])
import battery  # noqa: E402  (reuse seeded corpus: corpus_for_seed/gen_input)

CLI_A, CLI_B = sys.argv[1], sys.argv[2]
SELECTORS = (0xE05, 0xE09, 0xE00, 0xE01)
SEEDS = (0, 1, 2)
TIMEOUT = 30


def run(cli, op, selector, data, dec_size=None):
    cmd = [cli, op, format(selector, "x")]
    env = None
    if op == "dec":
        env = dict(os.environ, DECODE_SIZE=str((dec_size or 0) + 1024))
    try:
        p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE, timeout=TIMEOUT, env=env)
    except subprocess.TimeoutExpired:
        return ("timeout", b"")
    if p.returncode == 0:
        return ("ok", p.stdout)
    if p.returncode == battery.EXIT_REFUSED:
        return ("refused", b"")
    return ("crash", p.stderr[:64])


def main():
    import random
    cells = []
    # P1 / P2 explicit pins
    cells.append(("pin-e05-10B", 0xE05, bytes(range(10))))
    cells.append(("pin-e05-run22", 0xE05,
                  battery.gen_input(random.Random(0), 22, "run")))
    # P3 smoke matrix
    for seed in SEEDS:
        for input_id, data in battery.corpus_for_seed(seed, "smoke"):
            for sel in SELECTORS:
                cells.append((f"s{seed:02d}-{input_id}-sel{sel:x}", sel, data))

    n_cell = n_enc = n_dec = n_self = 0
    fails = []
    for cid, sel, data in cells:
        n_cell += 1
        sa, ea = run(CLI_A, "enc", sel, data)
        sb, eb = run(CLI_B, "enc", sel, data)
        if (sa, ea) != (sb, eb):
            fails.append(f"{cid}: ENC_DIFF A={sa}/{len(ea)} B={sb}/{len(eb)}")
            continue
        n_enc += 1
        if sa != "ok":
            continue  # both refused/crashed identically; nothing to decode
        da_s, da = run(CLI_A, "dec", sel, ea, dec_size=len(data))
        db_s, db = run(CLI_B, "dec", sel, eb, dec_size=len(data))
        if (da_s, da) != (db_s, db):
            fails.append(f"{cid}: DEC_DIFF A={da_s}/{len(da)} B={db_s}/{len(db)}")
            continue
        n_dec += 1
        # SELF: roundtrip holds on each build
        if da_s == "ok" and da != data:
            fails.append(f"{cid}: SELF_A dec(enc(x))!=x")
        elif db_s == "ok" and db != data:
            fails.append(f"{cid}: SELF_B dec(enc(x))!=x")
        else:
            n_self += 1

    print(f"cells={n_cell} enc_match={n_enc} dec_match={n_dec} "
          f"self_ok={n_self} fails={len(fails)}")
    for f in fails[:40]:
        print("FAIL", f)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
