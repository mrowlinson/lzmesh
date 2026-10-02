#!/usr/bin/env python3
"""FULL L1 arm+census via count9 (r9-mix1). Aggregate Q9 over e01 cells."""
import concurrent.futures, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'port', 'tests', 'battery'))
import battery as B  # noqa: E402

COUNT9 = "/tmp/r9mix1-count9"
Q9RE = re.compile(r"Q9 (\S+) ((?:\S+=\S+ ?)+)")

def one(seed, iid, data):
    import tempfile
    with tempfile.NamedTemporaryFile(delete=False) as f:
        f.write(data); inp = f.name
    out = inp + ".o"
    try:
        p = subprocess.run([COUNT9, f"s{seed}-{iid}", "1", inp, out],
                           capture_output=True, timeout=120, text=True)
        return (seed, iid, len(data), p.returncode, p.stdout, p.stderr[-200:] if p.returncode else "")
    except subprocess.TimeoutExpired:
        return (seed, iid, len(data), "TIMEOUT", "", "")
    finally:
        for x in (inp, out):
            try: os.unlink(x)
            except OSError: pass

def main():
    seeds = int(sys.argv[1]) if len(sys.argv) > 1 else 17
    off = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    jobs = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    cells = []
    for seed in range(off, off + seeds):
        for iid, data in B.corpus_for_seed(seed, 'full'):
            cells.append((seed, iid, data))
    print(f"cells={len(cells)} seeds={off}..{off+seeds-1}", flush=True)
    agg = {}
    arms = {}
    f6rows = []  # (n, hitj or -1)
    bad = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=jobs) as ex:
        futs = {ex.submit(one, s, i, d): (s, i) for s, i, d in cells}
        for n, fut in enumerate(concurrent.futures.as_completed(futs)):
            s, i = futs[fut]
            seed, iid, nbytes, rc, stdout, err = fut.result()
            if rc != 0:
                bad.append((seed, iid, nbytes, rc, err)); continue
            d = {}
            for m in Q9RE.finditer(stdout):
                for kv in m.group(2).split():
                    k, v = kv.split("=")
                    d[k] = int(v)
            for k, v in d.items():
                agg[k] = agg.get(k, 0) + v
            arm = "NONE"
            for a in ("a12 a18 a19 a38 a21 a23 a27 a29 a30 a32 a33 at5 at19 am6 am a35 arest").split():
                if d.get(a, 0):
                    arm = a; break
            arms[arm] = arms.get(arm, 0) + 1
            if d.get("f6calls", 0):
                f6rows.append((d.get("f6n", 0), d.get("f6hitj", 0) if d.get("f6hit") else -1, d.get("f6slots", 0)))
            if (n + 1) % 500 == 0:
                print(f"  done={n+1}", flush=True)
    print("AGG " + " ".join(f"{k}={v}" for k, v in sorted(agg.items())))
    print("ARMS " + " ".join(f"{k}={v}" for k, v in sorted(arms.items())))
    print(f"F6CELLS={len(f6rows)}")
    if f6rows:
        import statistics
        hits = [j for _, j, _ in f6rows if j >= 0]
        fulls = sum(1 for _, j, _ in f6rows if j < 0)
        print(f"F6HIT={len(hits)} F6FULL={fulls} hitj_med={statistics.median(hits) if hits else -1} hitj_max={max(hits) if hits else -1}")
        slots = sum(s for _, _, s in f6rows)
        print(f"F6SLOTS_SUM={slots} (~{slots*8/1e6:.1f}MB malloc-total)")
        # j distribution buckets
        bk = [0]*6
        for j in hits:
            bk[0 if j < 64 else 1 if j < 512 else 2 if j < 4096 else 3 if j < 32768 else 4 if j < 262144 else 5] += 1
        print(f"HITJ_BK_lt64={bk[0]} lt512={bk[1]} lt4k={bk[2]} lt32k={bk[3]} lt256k={bk[4]} ge={bk[5]}")
    print(f"BAD={len(bad)}")
    for b in bad[:10]:
        print("  BAD", b)

if __name__ == "__main__":
    main()
