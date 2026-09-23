#!/usr/bin/env python3
"""run_b.py — copysteps-B grid runner. Checkpoints every 16 cells.
Writes: MATRIX_B.tsv (append/flush), RAWLOG_B.txt, CHECKPOINT_B.txt
All under tmp/copystepsB/. No other writes.
"""
import os, subprocess, sys
import craft_b

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.join(HERE, "mesh_b_probe")
MATRIX = os.path.join(HERE, "MATRIX_B.tsv")
RAWLOG = os.path.join(HERE, "RAWLOG_B.txt")
CKPT = os.path.join(HERE, "CHECKPOINT_B.txt")

def run_decode(stream: bytes):
    inp = os.path.join(HERE, "_cell_in.bin")
    outp = os.path.join(HERE, "_cell_out.bin")
    with open(inp, "wb") as f: f.write(stream)
    # remove old out
    try: os.remove(outp)
    except: pass
    p = subprocess.run([PROBE, inp, outp], capture_output=True, text=True, timeout=20)
    stdout = (p.stdout or "").strip()
    stderr = (p.stderr or "").strip()
    dec = None
    # parse dec=N
    for tok in stdout.replace(",", " ").split():
        if tok.startswith("dec="):
            try: dec = int(tok[4:])
            except: pass
    out_bytes = b""
    if os.path.exists(outp):
        with open(outp, "rb") as f: out_bytes = f.read()
    return dec, out_bytes, stdout, stderr

def fmt_hex(b: bytes, n=16):
    return b[:n].hex(" ")

cells = []  # (group, label, raw, d, L, expect_accept)

# (a) distance sweep d=1..40 L=32 N=64 distinct
rawA = bytes(range(64))
for d in range(1, 41):
    cells.append(("A", f"A d={d} L=32 N=64", rawA, d, 32, True))

# (b) window-end
raw64 = bytes(range(64))
for d in range(57, 66):  # 57..65, 65 expect reject
    cells.append(("B1", f"B1 N=64 d={d} L=32 src={64-d}", raw64, d, 32, d <= 64))
raw16 = bytes(range(16))
for d in range(9, 18):  # 9..17, 17 reject
    cells.append(("B2", f"B2 N=16 d={d} L=32 src={16-d}", raw16, d, 32, d <= 16))
raw8 = bytes(range(8))
for d in range(1, 10):  # 1..9, 9 reject
    cells.append(("B3", f"B3 N=8 d={d} L=32 src={8-d}", raw8, d, 32, d <= 8))

# (c) periodic p=1..8, d=1..8, L=32, N=64
for p in range(1, 9):
    rawp = bytes([(i % p) + 0x41 for i in range(64)])
    for d in range(1, 9):
        cells.append(("C", f"C p={p} d={d} L=32", rawp, d, 32, True))

print(f"total cells={len(cells)}", flush=True)

# init files
with open(MATRIX, "w") as f:
    f.write("idx\tgroup\tlabel\td\tL\tN\tp\texpect_accept\tdec\taccept\tbytes_exact\tfirst_diff\tDETAIL\n")
with open(RAWLOG, "w") as f:
    f.write(f"# copysteps-B raw log cells={len(cells)}\n")
with open(CKPT, "w") as f:
    f.write(f"# checkpoints every 16 cells total={len(cells)}\n")

mismatch_cells = []
reject_mismatch = []
done = 0
for idx, (grp, label, raw, d, L, exp_acc) in enumerate(cells):
    N = len(raw)
    # p for C group
    pval = "-"
    if grp == "C":
        # parse p from label "C p=X d=Y L=32"
        try: pval = label.split()[1].split("=")[1]
        except: pval = "?"
    stream, meta = craft_b.build_stream(raw, d, L)
    # ground truth (only if d<=N, else no valid memmove — expect reject)
    if d <= N:
        try:
            match_gt = craft_b.memmove_match(raw, d, L)
            expected = raw + match_gt
        except AssertionError as e:
            expected = None
    else:
        expected = None
    dec, outb, so, se = run_decode(stream)
    accept = (dec == (N + L)) if expected is not None else False
    # for expect-reject: accept should be False, dec should be 0
    if expected is None:
        accept_flag = (dec == 0)
        # bytes_exact N/A
        bytes_exact = "-"
        first_diff = "-"
        detail = f"expectREJECT dec={dec} stdout={so}"
        ok = (dec == 0)
        if not ok:
            reject_mismatch.append((label, dec, len(outb)))
    else:
        bytes_exact = (outb == expected)
        if accept and bytes_exact:
            first_diff = "-"
            detail = f"PASS sb={meta['sb']} sym=0x{meta['sym']:02x} suf={meta['suf']}"
        elif accept and not bytes_exact:
            # find first diff in match region
            fd = "-"
            det = ""
            # compare outb vs expected
            Lexp = len(expected)
            if len(outb) != Lexp:
                fd = f"len {len(outb)} vs {Lexp}"
                det = f"LEN_MISMATCH"
            else:
                for i in range(Lexp):
                    if outb[i] != expected[i]:
                        fd = str(i)
                        # show context
                        s = max(0, i-4); e = min(Lexp, i+8)
                        det = f"off={i} got={outb[s:e].hex(' ')} exp={expected[s:e].hex(' ')}"
                        break
            first_diff = fd
            detail = f"MISMATCH {det} sb={meta['sb']} sym=0x{meta['sym']:02x} suf={meta['suf']}"
            mismatch_cells.append((label, fd, det))
        elif not accept:
            first_diff = "-"
            detail = f"REJECT_UNEXPECTED dec={dec} stdout={so} stderr={se} sb={meta['sb']}"
            mismatch_cells.append((label, "REJECT", detail))
        else:
            first_diff = "?"
            detail = f"?? dec={dec}"
    # write matrix line (flush each cell)
    with open(MATRIX, "a") as f:
        f.write(f"{idx}\t{grp}\t{label}\t{d}\t{L}\t{N}\t{pval}\t{exp_acc}\t{dec}\t{accept if expected is not None else (dec==0)}\t{bytes_exact}\t{first_diff}\t{detail}\n")
    with open(RAWLOG, "a") as f:
        f.write(f"[{idx}] {label} N={N} d={d} L={L} exp_acc={exp_acc} dec={dec} accept={accept if expected is not None else (dec==0)} exact={bytes_exact} {detail} | probe:{so}\n")
        if expected is not None and accept and bytes_exact is False:
            # dump match bytes
            try:
                f.write(f"  got_match={outb[N:N+L].hex(' ')}\n")
                f.write(f"  exp_match={expected[N:N+L].hex(' ')}\n")
            except: pass
    done += 1
    if done % 16 == 0 or done == len(cells):
        with open(CKPT, "a") as f:
            f.write(f"ckpt done={done}/{len(cells)} mismatches={len(mismatch_cells)} reject_mismatch={len(reject_mismatch)} last_idx={idx} last={label} dec={dec}\n")
        print(f"ckpt {done}/{len(cells)} mism={len(mismatch_cells)} rej_mism={len(reject_mismatch)}", flush=True)

print(f"DONE cells={done} mismatch={len(mismatch_cells)} reject_mismatch={len(reject_mismatch)}")
for m in mismatch_cells[:50]:
    print("MISMATCH", m)
for m in reject_mismatch[:20]:
    print("REJECT_MISMATCH", m)
