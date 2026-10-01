#!/usr/bin/env python3
"""p20-memo1 Q4 bed: C-SLOPE output half on p20ratio's FILED blobs + T4 O-COUNT.

1. Verify splice construction of cslope-w*.bin (OFF/len vs text-256k;
   window bytes vs rand-256k.bin head vs memo python-Random(12345) stream).
2. Walk THEIR filed .orc.e09/.port.e09 (framing tags + ds spans + sizes).
3. Re-encode their .bins with port_cli (byte-ident to their .port.e09?).
4. T4: ramp-94/95 (memo formula) outputs + O-COUNT (parse-then-discard?).
"""
import os, random, struct, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
Q4 = os.path.join(HERE, "q4")
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
CLI = os.path.join(WT, "port", "port_cli")
PROBE = os.path.join(HERE, "p20probe")
CORPUS = os.path.join(WT, "port", "bench", "corpus", "text-256k.bin")


def walk(buf):
    tags, spans = [], []
    pos, pre = 0, 0
    n = len(buf)
    while True:
        if pos >= n:
            return tags, spans, False, "trunc"
        t = buf[pos]
        if t == 0xFF:
            return tags, spans, (pos + 1 == n), \
                ("ok" if pos + 1 == n else "trailing")
        if t == 0x00:
            ds = struct.unpack("<I", buf[pos + 1:pos + 5])[0]
            tags.append("R")
            spans.append((pre, pre + ds))
            pre += ds
            pos += 5 + ds
        elif t == 0x01:
            ds, bo, fo = struct.unpack("<IHH", buf[pos + 1:pos + 9])
            tags.append("C")
            spans.append((pre, pre + ds))
            pre += ds
            pos += fo + 10
        else:
            return tags, spans, False, f"badtag-{t:02x}"


def run(cmd, data, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    return subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, env=e)


def main():
    text = open(CORPUS, "rb").read()
    randf = open(os.path.join(Q4, "rand-256k.bin"), "rb").read()
    assert len(randf) == 262144, len(randf)
    rng = random.Random(12345)
    randpy = bytes(rng.randrange(256) for _ in range(262144))
    print(f"rand-256k.bin == memo-py-Random(12345): {randf == randpy}",
          flush=True)

    print("== construction ==", flush=True)
    for w in [1024, 4096, 16384, 65536]:
        b = open(os.path.join(Q4, f"cslope-w{w}-rand.bin"), "rb").read()
        assert len(b) == 262144
        diffs = [i for i in range(262144) if b[i] != text[i]]
        # window may contain bytes that coincidentally equal text; find span
        lo, hi = min(diffs), max(diffs)
        # check outside-span identical
        clean = all(b[i] == text[i] for i in list(range(0, lo)) +
                    list(range(hi + 1, 262144)))
        win = b[98304:98304 + w]
        print(f"w={w} ndiff={len(diffs)} span=[{lo},{hi}] "
              f"outside-clean={clean} win==randhead={win == randf[:w]} "
              f"win==pyhead={win == randpy[:w]} "
              f"win==randoff={win == randf[98304:98304 + w]}", flush=True)

    print("== filed-output walk ==", flush=True)
    for w in [1024, 4096, 16384, 65536]:
        for side in ["orc", "port"]:
            blob = open(os.path.join(Q4, f"w{w}.{side}.e09"), "rb").read()
            t, s, ok, why = walk(blob)
            ds = sum(e - x for x, e in s)
            print(f"w={w} {side}: out={len(blob)} tags={''.join(t)} "
                  f"spans={s} ds={ds} walk={why}", flush=True)

    print("== port re-encode check ==", flush=True)
    for w in [1024, 4096, 16384, 65536]:
        b = open(os.path.join(Q4, f"cslope-w{w}-rand.bin"), "rb").read()
        mine = run([CLI, "enc", "e09"], b).stdout
        theirs = open(os.path.join(Q4, f"w{w}.port.e09"), "rb").read()
        print(f"w={w} re-enc={len(mine)} filed={len(theirs)} "
              f"ident={mine == theirs}", flush=True)

    print("== T4 ramp-94/95 + O-COUNT ==", flush=True)
    for pct in [94, 95]:
        mix = bytes(randpy[i] if (i * pct) % 100 < pct else text[i]
                      for i in range(262144))
        o = run([CLI, "enc", "e09"], mix).stdout
        t, s, ok, why = walk(o)
        print(f"ramp-{pct}: out={len(o)} tags={''.join(t)} walk={why}",
              flush=True)
        cf = os.path.join(HERE, "count.tmp")
        if os.path.exists(cf):
            os.remove(cf)
        run([PROBE, "enc", "e09"], mix, env={"LZMESH_COUNT": cf})
        got = dict(l.split() for l in open(cf))
        print("  " + " ".join(f"{k}={got[k]}" for k in
              ["parse", "tab", "best", "rep", "slot", "h1", "h2", "h3",
               "ext_calls", "ext_bytes", "per12c", "per12b", "per18c",
               "per18b"]), flush=True)
    # text anchor counts for scale (from ocount.tsv rerun? no: quick)
    cf = os.path.join(HERE, "count.tmp")
    if os.path.exists(cf):
        os.remove(cf)
    run([PROBE, "enc", "e09"], text, env={"LZMESH_COUNT": cf})
    got = dict(l.split() for l in open(cf))
    print("text-256k " + " ".join(f"{k}={got[k]}" for k in
          ["parse", "tab", "best", "rep", "slot", "h1", "h2", "h3",
           "ext_calls", "ext_bytes"]), flush=True)


if __name__ == "__main__":
    sys.exit(main())
