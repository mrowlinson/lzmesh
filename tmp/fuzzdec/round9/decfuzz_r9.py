#!/usr/bin/env python3
"""R2 decode differential fuzz: pool-load rerun vs frozen HEAD pair.

Self-contained (no fuzzharness imports — forbidden lane). Same pools,
same 18-op rotation (reconstructed from R1 in-lane findings), muts=48,
layers=1, DECODE_SIZE=raw_len+1024, timeout=60.

Op semantics: R2 best-effort black-box reimplementation (length
relationships verified against R1 finding samples); mutant BYTES differ
from R1, rotation names/slots match. Seeding is stable:
sha256("input|sel|idx") -> rng (R1 used salted hash(); R2 is
run-reproducible; vectors still saved per finding).

Usage: decfuzz_r2.py --shard 00 --pool-dir <fuzzdec> --out <sharddir>
  --oracle <bin> --port <bin> --workers 8 [--limit-rows N]
"""
import argparse, base64, hashlib, json, os, random, subprocess, sys, time
from multiprocessing import Pool

OPS = ["append_garbage", "bit1", "bit3", "byte1", "byte4", "dup_concat",
       "empty", "ff_fill", "head_cut", "onebyte", "prepend_garbage",
       "splice_del", "splice_ins", "swap2", "trunc1", "truncN",
       "trunc_half", "zeros"]
assert len(OPS) == 18

TIMEOUT = 60
_oracle = _port = None

def init_worker(oracle, port):
    global _oracle, _port
    _oracle = [oracle] if isinstance(oracle, str) else oracle
    _port = [port] if isinstance(port, str) else port

def seed_rng(input_id, sel, idx):
    h = hashlib.sha256(("%s|%s|%d" % (input_id, sel, idx)).encode()).digest()
    return random.Random(int.from_bytes(h[:8], "big"))

def mutate(op, rng, stream):
    n = len(stream)
    if op == "append_garbage":
        return stream + bytes(rng.randrange(256) for _ in range(1 + rng.randrange(64)))
    if op == "prepend_garbage":
        return bytes(rng.randrange(256) for _ in range(1 + rng.randrange(64))) + stream
    if op == "dup_concat":
        return stream + stream
    if op == "empty":
        return b""
    if op == "onebyte":
        return bytes([rng.randrange(256)])
    if op == "zeros":
        return b"\x00" * n
    if op == "ff_fill":
        return b"\xff" * n
    if op == "trunc1":
        return stream[:-1] if n else b""
    if op == "trunc_half":
        return stream[:n // 2]
    if op == "truncN":
        return stream[:rng.randrange(n)] if n else b""
    if op == "head_cut":
        if not n:
            return b""
        return stream[1 + rng.randrange(n):]
    if op == "splice_del":
        if not n:
            return b""
        a = rng.randrange(n)
        b = a + 1 + rng.randrange(n - a)
        return stream[:a] + stream[b:]
    if op == "splice_ins":
        ins = bytes(rng.randrange(256) for _ in range(1 + rng.randrange(64)))
        at = rng.randrange(n + 1)
        return stream[:at] + ins + stream[at:]
    if op == "bit1" or op == "bit3":
        if not n:
            return stream
        b = bytearray(stream)
        for pos in rng.sample(range(n * 8), min(n * 8, 1 if op == "bit1" else 3)):
            b[pos // 8] ^= (1 << (pos % 8))
        return bytes(b)
    if op == "byte1" or op == "byte4":
        if not n:
            return stream
        b = bytearray(stream)
        for i in rng.sample(range(n), min(n, 1 if op == "byte1" else 4)):
            b[i] = rng.randrange(256)
        return bytes(b)
    if op == "swap2":
        if n < 2:
            return stream
        b = bytearray(stream)
        i = rng.randrange(n - 1)
        b[i], b[i + 1] = b[i + 1], b[i]
        return bytes(b)
    raise ValueError(op)

def run_case(argv, sel_hex, data, decode_size):
    env = dict(os.environ, DECODE_SIZE=str(decode_size))
    try:
        p = subprocess.run(argv + ["dec", sel_hex], input=data,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                           timeout=TIMEOUT, env=env)
        if p.returncode == 0:
            return ("ok", p.stdout, "")
        if p.returncode == 10:
            return ("refused", b"", "")
        return ("crash", b"", "rc=%d stderr=%.120s" % (p.returncode, p.stderr[:120]))
    except subprocess.TimeoutExpired:
        return ("timeout", b"", "timeout=%ds" % TIMEOUT)
    except Exception as e:
        return ("crash", b"", "spawn-fail: %r" % e)

def sha16(b):
    return hashlib.sha256(b).hexdigest()[:16]

def classify(o_st, o_out, p_st, p_out):
    """ -> (bucket-or-None-if-agree, detail). No rechecks here. """
    if o_st in ("crash", "timeout") or p_st in ("crash", "timeout"):
        return ("CRASH", None)
    if o_st == "refused" and p_st == "refused":
        return (None, "both_refused")
    if o_st == "ok" and p_st == "refused":
        return ("DEC_ZERO_ASYM", None)
    if o_st == "refused" and p_st == "ok":
        return ("REVERSE_ASYM", None)
    if o_out != p_out:
        return ("DEC_DIFF", None)
    return (None, "both_ok_equal")

def process_row(args):
    (input_id, sel_hex, sel_int_ignored, raw_len, stream) = args
    ds = raw_len + 1024
    out = {"agree": {"both_ok_equal": 0, "both_refused": 0},
           "findings": [], "vectors": {}, "rechecks": 0}
    # normalize: "0xe05" -> "e05" (CLI contract: lowercase hex, no 0x)
    cli_sel = sel_hex.split("x")[-1] if "x" in sel_hex else sel_hex

    def check(data, mut, mut_idx, mut_len, mut_sha):
        o_st, o_out, o_det = run_case(_oracle, cli_sel, data, ds)
        p_st, p_out, p_det = run_case(_port, cli_sel, data, ds)
        bucket, agree = classify(o_st, o_out, p_st, p_out)
        if bucket is None:
            out["agree"][agree] += 1
            return
        # determinism recheck before filing
        out["rechecks"] += 1
        if bucket == "DEC_DIFF":
            o2, oo2, _ = run_case(_oracle, cli_sel, data, ds)
            p2, po2, _ = run_case(_port, cli_sel, data, ds)
            if not (o2 == "ok" and p2 == "ok" and oo2 != po2):
                bucket = "NONDET"
            o_out, p_out = oo2, po2
        elif bucket == "CRASH":
            if o_st in ("crash", "timeout"):
                o2, oo2, od2 = run_case(_oracle, cli_sel, data, ds)
                if o2 not in ("crash", "timeout"):
                    bucket = "NONDET"
                else:
                    o_det = od2
            if p_st in ("crash", "timeout") and bucket == "CRASH":
                p2, po2, pd2 = run_case(_port, cli_sel, data, ds)
                if p2 not in ("crash", "timeout"):
                    bucket = "NONDET"
                else:
                    p_det = pd2
        elif bucket == "DEC_ZERO_ASYM":
            p2, po2, _ = run_case(_port, cli_sel, data, ds)
            o2, oo2, _ = run_case(_oracle, cli_sel, data, ds)
            if not (o2 == "ok" and p2 == "refused"):
                bucket = "NONDET"
            p_out = po2
        elif bucket == "REVERSE_ASYM":
            o2, oo2, _ = run_case(_oracle, cli_sel, data, ds)
            p2, po2, _ = run_case(_port, cli_sel, data, ds)
            if not (o2 == "refused" and p2 == "ok"):
                bucket = "NONDET"
            p_out = po2
        row = {"input": input_id, "selector": sel_hex, "raw_len": raw_len,
               "stream_len": len(stream), "stream_sha": sha16(stream),
               "mut": mut, "check": "DEC_VALID" if mut == "valid" else "DEC_MUT",
               "bucket": bucket, "oracle": o_st if bucket != "NONDET" else o_st + "?",
               "port": p_st if bucket != "NONDET" else p_st + "?"}
        if mut != "valid":
            row.update({"mut_idx": mut_idx, "mut_len": mut_len, "mut_sha": mut_sha})
            vname = "%s-%s-m%d.bin" % (input_id, sel_hex, mut_idx)
            out["vectors"][vname] = data
            row["vector"] = vname
        else:
            row["stream_len"] = len(stream)
        if bucket in ("CRASH", "NONDET"):
            row["detail"] = "o=%s/%s p=%s/%s" % (o_st, o_det, p_st, p_det)
        if bucket == "DEC_DIFF":
            row["detail"] = "olen=%d plen=%d o_sha=%s p_sha=%s" % (
                len(o_out), len(p_out), sha16(o_out), sha16(p_out))
        out["findings"].append(row)

    check(stream, "valid", -1, len(stream), sha16(stream))
    for m in range(48):
        op = OPS[m % 18]
        rng = seed_rng(input_id, sel_hex, m)
        mutant = mutate(op, rng, stream)
        check(mutant, op, m, len(mutant), sha16(mutant))
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", required=True)
    ap.add_argument("--pool-dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--oracle", required=True)
    ap.add_argument("--port", required=True)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--limit-rows", type=int, default=0)
    a = ap.parse_args()
    t0 = time.time()
    os.makedirs(os.path.join(a.out, "vectors"), exist_ok=True)
    rows = []
    with open(os.path.join(a.pool_dir, "shard%s.pool.jsonl" % a.shard)) as f:
        for line in f:
            r = json.loads(line)
            rows.append((r["input"], r["selector"], 0, r["raw_len"],
                         base64.b64decode(r["stream_b64"])))
    if a.limit_rows:
        rows = rows[:a.limit_rows]
    mutants = len(rows) * 48
    buckets = {}
    agree = {"both_ok_equal": 0, "both_refused": 0}
    nfind = 0
    nre = 0
    ff = open(os.path.join(a.out, "findings.jsonl"), "w")
    with Pool(a.workers, initializer=init_worker, initargs=(a.oracle, a.port)) as pool:
        for i, res in enumerate(pool.imap_unordered(process_row, rows, chunksize=4)):
            for k, v in res["agree"].items():
                agree[k] += v
            nre += res["rechecks"]
            for vn, data in res["vectors"].items():
                with open(os.path.join(a.out, "vectors", vn), "wb") as vf:
                    vf.write(data)
            for row in res["findings"]:
                if "vector" in row:
                    json.dump(row, open(os.path.join(
                        a.out, "vectors", row["vector"] + ".meta"), "w"), indent=2)
                ff.write(json.dumps(row) + "\n")
                nfind += 1
                buckets[row["bucket"]] = buckets.get(row["bucket"], 0) + 1
            if (i + 1) % 70 == 0:
                ff.flush()
                print("shard%s: %d/%d rows find=%d %s (%.1fs)" % (
                    a.shard, i + 1, len(rows), nfind, buckets,
                    time.time() - t0), flush=True)
    ff.close()
    sec = time.time() - t0
    summary = {"pool_streams": len(rows), "mutants": mutants,
               "buckets": buckets, "agree": agree, "rechecks": nre,
               "seconds": round(sec, 1),
               "verdict": "PASS" if nfind == 0 else "FAIL"}
    json.dump(summary, open(os.path.join(a.out, "summary.json"), "w"), indent=2)
    print("shard%s DONE rows=%d mutants=%d find=%d %s agree=%s sec=%.1f %s" % (
        a.shard, len(rows), mutants, nfind, buckets, agree, sec,
        summary["verdict"]), flush=True)

if __name__ == "__main__":
    main()
