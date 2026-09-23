#!/usr/bin/env python3
"""Mock DUT: byte-pipe CLI implementing the battery contract for selftest.

  mock_dut.py [--sabotage MODE ...] enc|dec <selector-hex>

enc: stdout = MAGIC + stdin. dec: strip MAGIC else exit 10.
Exit 0 ok / 10 refused. Honors DECODE_SIZE for dec. Deterministic.

Sabotage modes (prove each fuzzer/crash bucket fires):
  enc-diff   enc output differs (appends b'!' on odd-length input)
  dec-diff   dec output differs (flips low bit of first payload byte)
  segv       SIGSEGV when input contains b'CRASH'
  timeout    sleep 30s when input contains b'SLOW'
  refuse-enc always refuse enc (exit 10)
  refuse-dec always refuse dec (exit 10)

Zero codec. Selftest only — never a verdict reference.
"""

import os
import signal
import sys
import time

MAGIC = b"MOCK1:"
EXIT_REFUSED = 10


def main():
    args = sys.argv[1:]
    sabotage = set()
    while len(args) > 2 and args[0] == "--sabotage":
        sabotage.add(args[1])
        args = args[2:]
    if len(args) != 2 or args[0] not in ("enc", "dec"):
        sys.stderr.write("usage: mock_dut.py [--sabotage M] enc|dec <sel-hex>\n")
        return 2
    op, _sel = args
    data = sys.stdin.buffer.read()

    if "segv" in sabotage and b"CRASH" in data:
        os.kill(os.getpid(), signal.SIGSEGV)
        time.sleep(5)
        return 3  # unreachable if signal delivered
    if "timeout" in sabotage and b"SLOW" in data:
        time.sleep(30)
        return 3

    if op == "enc":
        if "refuse-enc" in sabotage:
            return EXIT_REFUSED
        out = MAGIC + data
        if "enc-diff" in sabotage and len(data) % 2 == 1:
            out += b"!"
        sys.stdout.buffer.write(out)
        return 0

    # dec
    if "refuse-dec" in sabotage:
        return EXIT_REFUSED
    if not data.startswith(MAGIC):
        return EXIT_REFUSED
    out = data[len(MAGIC):]
    if "dec-diff" in sabotage and out:
        out = bytes([out[0] ^ 1]) + out[1:]
    # Honor DECODE_SIZE destination sizing like a real buffer-API CLI:
    # truncate to capacity (mirrors lzmesh_decode prefix-on-small-dst).
    ds = os.environ.get("DECODE_SIZE")
    if ds is not None:
        try:
            cap = max(0, int(ds) - 1024)  # strip harness slack
        except ValueError:
            cap = len(out)
        out = out[:cap]
    sys.stdout.buffer.write(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
