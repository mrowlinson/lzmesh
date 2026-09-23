#!/usr/bin/env python3
"""perfbench — encode+decode perf-comparison bench (Apple oracle vs port DUT).

User-space timers (perf_counter_ns), per-cell medians+mins, MB/s, ratios.
Modes:
  apple-only : time Apple oracle across the corpus size/family/level matrix.
  compare    : apple-only + port DUT (lzmesh_ via ctypes) + ratios/parity data.
Port parity is reported as INFO comparison-validity data, not a PERF-MUST.

PERF-MUST assertions implemented here derive SOLELY from SPECFINAL
Appendix B (PERF); anything else is INFO/STATIC by construction.
"""
import argparse
import ctypes
import datetime
import json
import os
import platform
import statistics
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/batterycorpus")
import gen_corpus as gc  # noqa: E402  (allowed lane file)

from apple_oracle import AppleOracle, encode_cap  # noqa: E402
from port_dut import PortDut, DutMissing  # noqa: E402

LEVELS = (0, 1, 5, 9)
M2_SIZES = (1024, 16384, 65536, 262144)
M2_SEEDS = (0, 38, 76)
FAMS = ("text", "random", "zeros", "runs", "mixed", "edge")

PM_D_STATIC = [
    ("PM-D1", "table-index Huffman decode <=1ns/symbol"),
    ("PM-D2", "batched bitstream refill"),
    ("PM-D3", "dual-path copy: wide for d>=len, bytewise ONLY for overlap"),
    ("PM-D4", "d==1 MAY use memset (beats Apple, output-identical)"),
    ("PM-D5", "raw blocks = memcpy"),
    ("PM-D6", "REPEAT = fill"),
    ("PM-D7", "sequential block processing"),
    ("PM-D8", "scratch buffers reused across calls"),
    ("PM-D9", "suffix decoded as separate pass"),
    ("PM-D10", "token loop <=6ns"),
    ("PM-D11", "64-bit LSB-first window handling"),
    ("PM-D12", "hot-path checks only (Kraft/block); no cold checks in loop"),
    ("PM-D13", "NO level input to decoder (selector-blind)"),
]


def mbps(nbytes, med_ns):
    if not med_ns or med_ns <= 0 or nbytes <= 0:
        return 0.0
    return (nbytes / (med_ns / 1e9)) / 1e6


def build_matrix(which):
    cells = []  # (tag, seed, size, fam, k, level)
    if which in ("m1", "all"):
        for (_iid, size, fam, k) in gc.plan_for_seed(0):
            for lv in LEVELS:
                cells.append(("m1", 0, size, fam, k, lv))
    if which in ("m2", "all"):
        for size in M2_SIZES:
            for fam in FAMS:
                for seed in M2_SEEDS:
                    for lv in LEVELS:
                        cells.append(("m2", seed, size, fam, 0, lv))
    if which == "tiny":
        for size in (0, 13, 1000):
            for fam in ("text", "zeros"):
                for lv in (0, 5):
                    cells.append(("tiny", 0, size, fam, 0, lv))
    return cells


def cell_id(tag, seed, size, fam, k, level):
    sfx = "" if k == 0 else "-v%d" % k
    return "%s-s%02d-n%06d-%s%s-L%d" % (tag, seed, size, fam, sfx, level)


def time_reps(fn, warmup, reps):
    for _ in range(warmup):
        fn()
    out = []
    for _ in range(reps):
        t0 = time.perf_counter_ns()
        r = fn()
        t1 = time.perf_counter_ns()
        out.append((t1 - t0, r))
    return out


def run_side(dut, data, level, warmup, reps):
    """Time one (dut, input, level) cell. Returns runtime dict (with blob)."""
    n0 = len(data)
    src_buf = ctypes.create_string_buffer(bytes(data), n0 or 1)
    cap = encode_cap(n0)
    enc_buf = ctypes.create_string_buffer(cap)
    enc_runs = time_reps(
        lambda: dut.encode_into(enc_buf, cap, src_buf, n0, level), warmup, reps)
    enc_ns = [t for t, _ in enc_runs]
    enc_ns_out = sorted(n for _, n in enc_runs)
    nondet = len(set(enc_ns_out)) > 1
    enc_n = enc_ns_out[len(enc_ns_out) // 2] if enc_ns_out else 0
    blob = bytes(enc_buf.raw[:enc_n])
    status = "OK"
    if n0 > 0 and enc_n == 0:
        status = "ENC_FAIL"
    # decode reps (decode the reference blob)
    blob_buf = ctypes.create_string_buffer(blob, len(blob) or 1)
    dec_buf = ctypes.create_string_buffer(max(n0, 1))
    dec_runs = time_reps(
        lambda: dut.decode_into(dec_buf, n0, blob_buf, len(blob)), warmup, reps)
    dec_ns = [t for t, _ in dec_runs]
    dec_ns_out = [n for _, n in dec_runs]
    if any(n != n0 for n in dec_ns_out):
        status = "DEC_SHORT" if status == "OK" else status + "+DEC_SHORT"
    # byte verification (outside timers)
    got = bytes(dec_buf.raw[:n0]) if n0 else b""
    if got != bytes(data):
        status = "ROUNDTRIP_BAD" if status == "OK" else status + "+ROUNDTRIP_BAD"
    return {
        "status": status, "nondet": nondet,
        "enc_bytes": enc_n, "blob": blob,
        "enc_med_ns": int(statistics.median(enc_ns)),
        "enc_min_ns": int(min(enc_ns)),
        "dec_med_ns": int(statistics.median(dec_ns)),
        "dec_min_ns": int(min(dec_ns)),
    }


def rig_info():
    def sh(cmd):
        try:
            return subprocess.run(cmd, capture_output=True, text=True,
                                  timeout=10).stdout.strip()
        except Exception:
            return "?"
    return {
        "uname": sh(["uname", "-a"]),
        "sw_vers": sh(["sw_vers"]).replace("\n", "; "),
        "cpu": sh(["sysctl", "-n", "machdep.cpu.brand_string"]),
        "ncpu": sh(["sysctl", "-n", "hw.ncpu"]),
        "python": platform.python_version(),
    }


# ------------------------------------------------------------- assertions --
def evaluate(cells_rt, strict_ratios=False, fail_on_port_mismatch=False):
    """cells_rt: list of runtime dicts incl. blobs + port data. Returns
    (assertions list, verdict). ONLY Appendix B grounds PASS/FAIL."""
    asserts = []

    def add(aid, basis, kind, verdict, detail):
        asserts.append({"id": aid, "basis": basis, "kind": kind,
                        "verdict": verdict, "detail": detail})

    apple_ok = [c for c in cells_rt if c["a"]["status"] == "OK"]
    # A6 oracle validity (harness gate, not a PERF-MUST)
    bad = [c for c in cells_rt if c["a"]["status"] != "OK"]
    add("A6-ORACLE-VALIDITY", "harness gate: Apple enc->dec must roundtrip",
        "GATE", "FAIL" if bad else "PASS",
        {"bad_cells": len(bad, ),
         "sample": [c["id"] + ":" + c["a"]["status"] for c in bad[:10]]})

    # group key for level-pair checks
    groups = {}
    for c in cells_rt:
        groups.setdefault(c["gkey"], {})[c["level"]] = c

    # A1 no-inversion-assert (MUST NOT assert E09<=E05 bytes)
    inv = eq = norm = 0
    max_inv = 0
    for g in groups.values():
        if 5 in g and 9 in g and g[5]["a"]["status"] == "OK" and g[9]["a"]["status"] == "OK":
            b5, b9 = g[5]["a"]["enc_bytes"], g[9]["a"]["enc_bytes"]
            if b9 > b5:
                inv += 1
                max_inv = max(max_inv, b9 - b5)
            elif b9 == b5:
                eq += 1
            else:
                norm += 1
    add("A1-ENC-NOINV",
        "App.B: Harness MUST NOT assert E09<=E05 bytes (inversion normal +1..+132)",
        "MUST-NOT", "PASS",
        {"pairs": inv + eq + norm, "inversions_E09_gt_E05": inv,
         "equal": eq, "normal_E09_lt_E05": norm, "max_inversion_bytes": max_inv,
         "note": "inversions recorded as INFO; never fail"})

    # A2 decode level-blind: identical streams decode identically (F-f).
    # Statistic is MIN time (noise floor = true cost of identical work);
    # medians are polluted by the appendix's own asymmetric heavy tails
    # (observed 7x max/median on identical blobs). Two floors: input
    # size>=1024 (App.B commits medians on 1K-16M) and min decode time
    # >=20us (~10x the G6 1-3us block-setup jitter in App.B); below the
    # floors equality is unmeasurable, not violated.
    checked = failed = below_floor = 0
    worst = None
    for gkey, g in groups.items():
        if gkey[2] < 1024:
            below_floor += 1
            continue
        by_blob = {}
        for lv, c in g.items():
            if c["a"]["status"] == "OK":
                by_blob.setdefault(c["a"]["blob"], []).append(c)
        for blob, cs in by_blob.items():
            if len(cs) < 2:
                continue
            ts = [c["a"]["dec_min_ns"] for c in cs]
            lo, hi = min(ts), max(ts)
            if lo < 20000:
                below_floor += 1
                continue
            checked += 1
            skew = (hi - lo) / lo
            if worst is None or skew > worst[0]:
                worst = (skew, gkey, sorted(c["level"] for c in cs))
            if skew > 0.25:
                failed += 1
    if checked == 0:
        add("A2-DEC-LEVELBLIND",
            "App.B F-f: level acts ONLY via stream content "
            "(min-time skew<=25%; floors size>=1024, t>=20us)",
            "MUST", "SKIP",
            {"identical_stream_sets": 0, "below_floor": below_floor})
    else:
        add("A2-DEC-LEVELBLIND",
            "App.B F-f: identical streams decode identically "
            "(min-time skew<=25%; floors size>=1024, t>=20us)",
            "MUST", "FAIL" if failed else "PASS",
            {"identical_stream_sets": checked, "failed": failed,
             "below_floor": below_floor,
             "worst": {"skew": round(worst[0], 4), "group": worst[1],
                       "levels": worst[2]} if worst else None})

    # A3 E00 slowest on text (INFO characterization)
    tot = hold = 0
    for gkey, g in groups.items():
        if len(g) < 4 or gkey[3] != "text":
            continue
        if any(g[lv]["a"]["status"] != "OK" for lv in LEVELS):
            continue
        tot += 1
        t = {lv: g[lv]["a"]["dec_med_ns"] for lv in LEVELS}
        if t[0] == max(t.values()) and t[0] > min(t.values()):
            hold += 1
    add("A3-DEC-E00-TEXT-SLOWEST",
        "App.B headline: E00 slowest on text all sizes (Apple observation)",
        "INFO", "INFO",
        {"text_groups": tot, "E00_slowest": hold,
         "hold_rate": round(hold / tot, 4) if tot else None})

    # A4 enc trat bands (INFO, mirrors ENCPERF2 small/mid/large)
    bands = {"small_1_1024": [], "mid_1025_65536": [], "large_65537p": []}
    for gkey, g in groups.items():
        size = gkey[2]
        if size == 0 or 5 not in g or 9 not in g:
            continue
        if g[5]["a"]["status"] != "OK" or g[9]["a"]["status"] != "OK":
            continue
        t5, t9 = g[5]["a"]["enc_med_ns"], g[9]["a"]["enc_med_ns"]
        b5, b9 = g[5]["a"]["enc_bytes"], g[9]["a"]["enc_bytes"]
        if t5 <= 0:
            continue
        band = ("small_1_1024" if size <= 1024 else
                "mid_1025_65536" if size <= 65536 else "large_65537p")
        bands[band].append((t9 / t5, (b9 / b5) if b5 else None))
    detail = {}
    for band, vals in bands.items():
        if vals:
            detail[band] = {
                "n": len(vals),
                "trat_time_med": round(statistics.median(v[0] for v in vals), 4),
                "byte_ratio_med": round(statistics.median(v[1] for v in vals
                                                          if v[1] is not None), 4),
            }
        else:
            detail[band] = {"n": 0}
    add("A4-ENC-TRAT-BANDS",
        "App.B ENCPERF2: E09/E05 trat small/mid/large (characterization)",
        "INFO", "INFO", detail)

    # compare-mode assertions
    have_port = any(c.get("p") for c in cells_rt)
    if not have_port:
        add("A5-RATIO", "no numeric ratio MUST committed (App.B); 0.5x warn band",
            "WARN", "SKIP", {"reason": "apple-only run"})
        add("A7-PORT-PARITY", "comparison-validity data (not a PERF-MUST)",
            "INFO", "SKIP", {"reason": "apple-only run"})
    else:
        worst_r = None
        n_warn = n_cells = 0
        for c in cells_rt:
            p = c.get("p")
            if not p or p["status"] != "OK" or c["a"]["status"] != "OK":
                continue
            for op in ("enc", "dec"):
                am, pm = c["a"][op + "_med_ns"], p[op + "_med_ns"]
                if am <= 0 or pm <= 0:
                    continue
                n_cells += 1
                size = c["gkey"][2]
                r = (am / pm) if size else None
                if r is None:
                    continue
                if worst_r is None or r < worst_r[0]:
                    worst_r = (r, c["id"], op)
                if r < 0.5:
                    n_warn += 1
        v = "PASS" if n_warn == 0 else ("FAIL" if strict_ratios else "WARN")
        add("A5-RATIO",
            "no numeric ratio MUST committed (App.B); 0.5x warn band%s"
            % ("; --strict-ratios" if strict_ratios else ""),
            "WARN", v,
            {"cells": n_cells, "below_0.5x": n_warn,
             "worst": {"ratio": round(worst_r[0], 4), "cell": worst_r[1],
                       "op": worst_r[2]} if worst_r else None})
        mm = [c["id"] for c in cells_rt
              if c.get("cmp") and not c["cmp"]["enc_parity"]]
        pm_bad = [c["id"] for c in cells_rt
                  if c.get("p") and c["p"]["status"] != "OK"]
        v7 = "FAIL" if (fail_on_port_mismatch and (mm or pm_bad)) else "INFO"
        add("A7-PORT-PARITY", "comparison-validity data (not a PERF-MUST)",
            "INFO", v7,
            {"enc_mismatch_cells": len(mm), "port_bad_cells": len(pm_bad),
             "sample_mismatch": mm[:10], "sample_bad": pm_bad[:10]})

    for pid, text in PM_D_STATIC:
        add(pid, "App.B PM-D design rule: %s" % text, "STATIC", "STATIC",
            {"note": "verified by code inspection at port landing, not by buffer timing"})

    verdict = "FAIL" if any(a["verdict"] == "FAIL" for a in asserts) else "PASS"
    return asserts, verdict


# ------------------------------------------------------------------ run --
def run(mode, matrix, warmup, reps, port_lib, strict_ratios,
        fail_on_port_mismatch):
    oracle = AppleOracle()
    dut = None
    if mode == "compare":
        dut = PortDut(port_lib)  # raises DutMissing
    plan = build_matrix(matrix)
    cache = {}  # (seed,size,fam,k) -> bytes
    cells_rt, cells_js = [], []
    t_start = time.time()
    for i, (tag, seed, size, fam, k, level) in enumerate(plan):
        key = (seed, size, fam, k)
        if key not in cache:
            cache[key] = gc.gen_input(seed, size, fam, k)
        data = cache[key]
        a = run_side(oracle, data, level, warmup, reps)
        gkey = (tag, seed, size, fam, k)
        rt = {"id": cell_id(tag, seed, size, fam, k, level), "gkey": gkey,
              "level": level, "a": a, "p": None, "cmp": None}
        js = {"id": rt["id"], "tag": tag, "seed": seed, "size": size,
              "family": fam, "k": k, "level": level,
              "status": a["status"], "nondet": a["nondet"],
              "enc_bytes": a["enc_bytes"],
              "enc_med_ns": a["enc_med_ns"], "enc_min_ns": a["enc_min_ns"],
              "enc_mbps": round(mbps(size, a["enc_med_ns"]), 2),
              "dec_med_ns": a["dec_med_ns"], "dec_min_ns": a["dec_min_ns"],
              "dec_mbps": round(mbps(size, a["dec_med_ns"]), 2)}
        if dut is not None:
            p = run_side(dut, data, level, warmup, reps)
            parity = (p["blob"] == a["blob"]) if a["status"] == "OK" else None
            # cross: apple decodes port blob
            cross = None
            if a["status"] == "OK" and p["status"] not in ("ENC_FAIL",):
                back = oracle.decode(p["blob"], size)
                cross = (back == bytes(data))
            rt["p"], rt["cmp"] = p, {"enc_parity": parity, "apple_dec_port": cross}
            js["port"] = {
                "status": p["status"], "nondet": p["nondet"],
                "enc_bytes": p["enc_bytes"],
                "enc_med_ns": p["enc_med_ns"], "enc_min_ns": p["enc_min_ns"],
                "enc_mbps": round(mbps(size, p["enc_med_ns"]), 2),
                "dec_med_ns": p["dec_med_ns"], "dec_min_ns": p["dec_min_ns"],
                "dec_mbps": round(mbps(size, p["dec_med_ns"]), 2),
                "enc_vs_apple": round(p["enc_med_ns"] / a["enc_med_ns"], 4)
                if a["enc_med_ns"] > 0 and p["enc_med_ns"] > 0 else None,
                "dec_vs_apple": round(p["dec_med_ns"] / a["dec_med_ns"], 4)
                if a["dec_med_ns"] > 0 and p["dec_med_ns"] > 0 else None,
            }
            js["cmp"] = rt["cmp"]
        cells_rt.append(rt)
        cells_js.append(js)
        if (i + 1) % 200 == 0:
            print("  ... %d/%d cells (%.0fs)" % (i + 1, len(plan), time.time() - t_start),
                  flush=True)
    asserts, verdict = evaluate(cells_rt, strict_ratios, fail_on_port_mismatch)
    meta = {
        "date": datetime.datetime.now().astimezone().isoformat(),
        "rig": rig_info(), "mode": mode, "matrix": matrix,
        "warmup": warmup, "reps": reps,
        "cells": len(cells_js), "elapsed_s": round(time.time() - t_start, 1),
        "oracle": oracle.meta(), "port": dut.meta() if dut else None,
        "strict_ratios": strict_ratios,
        "fail_on_port_mismatch": fail_on_port_mismatch,
    }
    return {"meta": meta, "cells": cells_js, "assertions": asserts,
            "verdict": verdict}


# --------------------------------------------------------------- render --
def med(vals):
    return statistics.median(vals) if vals else None


def render_md(res):
    L = []
    m = res["meta"]
    L.append("# perfbench baseline — Apple oracle")
    L.append("")
    L.append("- date: %s" % m["date"])
    L.append("- rig: %s" % m["rig"]["uname"])
    L.append("- os: %s" % m["rig"]["sw_vers"])
    L.append("- cpu: %s (%s cores)" % (m["rig"]["cpu"], m["rig"]["ncpu"]))
    L.append("- mode=%s matrix=%s warmup=%d reps=%d cells=%d elapsed=%.0fs" % (
        m["mode"], m["matrix"], m["warmup"], m["reps"], m["cells"], m["elapsed_s"]))
    L.append("- oracle algs: %s" % m["oracle"]["algorithms"])
    L.append("- oracle enc scratch: %s; dec scratch: %s" % (
        m["oracle"]["encode_scratch"], m["oracle"]["decode_scratch"]))
    L.append("- verdict: **%s**" % res["verdict"])
    L.append("")
    L.append("## Assertions (Appendix B only)")
    L.append("")
    L.append("| id | kind | verdict | detail |")
    L.append("|---|---|---|---|")
    for a in res["assertions"]:
        d = json.dumps(a["detail"], sort_keys=True)
        if len(d) > 160:
            d = d[:157] + "..."
        L.append("| %s | %s | %s | %s |" % (a["id"], a["kind"], a["verdict"], d))
    L.append("")
    cells = res["cells"]

    def sel(tag=None, fam=None, size=None, level=None):
        return [c for c in cells
                if (tag is None or c["tag"] == tag)
                and (fam is None or c["family"] == fam)
                and (size is None or c["size"] == size)
                and (level is None or c["level"] == level)
                and c["status"] == "OK"]

    L.append("## T1 decode MB/s (median-of-cell-medians, fam=text, m2 sizes x seeds)")
    L.append("")
    L.append("| size | E00 | E01 | E05 | E09 |")
    L.append("|---|---|---|---|---|")
    for s in M2_SIZES:
        row = [str(s)]
        for lv in LEVELS:
            v = med([c["dec_mbps"] for c in sel("m2", "text", s, lv)])
            row.append("-" if v is None else "%.0f" % v)
        L.append("| " + " | ".join(row) + " |")
    L.append("")
    L.append("## T2 encode MB/s (fam=text, m2)")
    L.append("")
    L.append("| size | E00 | E01 | E05 | E09 |")
    L.append("|---|---|---|---|---|")
    for s in M2_SIZES:
        row = [str(s)]
        for lv in LEVELS:
            v = med([c["enc_mbps"] for c in sel("m2", "text", s, lv)])
            row.append("-" if v is None else "%.0f" % v)
        L.append("| " + " | ".join(row) + " |")
    L.append("")
    L.append("## T3 decode MB/s @262144 by family (median over seeds)")
    L.append("")
    L.append("| fam | E00 | E01 | E05 | E09 |")
    L.append("|---|---|---|---|---|")
    for f in FAMS:
        row = [f]
        for lv in LEVELS:
            v = med([c["dec_mbps"] for c in sel("m2", f, 262144, lv)])
            row.append("-" if v is None else "%.0f" % v)
        L.append("| " + " | ".join(row) + " |")
    L.append("")
    L.append("## T4 encode MB/s @262144 by family (median over seeds)")
    L.append("")
    L.append("| fam | E00 | E01 | E05 | E09 |")
    L.append("|---|---|---|---|---|")
    for f in FAMS:
        row = [f]
        for lv in LEVELS:
            v = med([c["enc_mbps"] for c in sel("m2", f, 262144, lv)])
            row.append("-" if v is None else "%.0f" % v)
        L.append("| " + " | ".join(row) + " |")
    L.append("")
    L.append("## T5 enc/dec time ratio @262144 (median over seeds; <1 = enc faster)")
    L.append("")
    L.append("| fam | E00 | E01 | E05 | E09 |")
    L.append("|---|---|---|---|---|")
    for f in FAMS:
        row = [f]
        for lv in LEVELS:
            cs = sel("m2", f, 262144, lv)
            v = med([c["enc_med_ns"] / c["dec_med_ns"] for c in cs
                     if c["dec_med_ns"] > 0])
            row.append("-" if v is None else "%.2f" % v)
        L.append("| " + " | ".join(row) + " |")
    L.append("")
    L.append("## T6 fixed overhead (E05, m1 seed0; median ns over rotation fams)")
    L.append("")
    L.append("| size | enc med ns | dec med ns |")
    L.append("|---|---|---|")
    for s in (0, 1, 2, 4, 8, 16, 32, 64, 256, 1024):
        cs = sel("m1", None, s, 5)
        e = med([c["enc_med_ns"] for c in cs])
        d = med([c["dec_med_ns"] for c in cs])
        L.append("| %d | %s | %s |" % (
            s, "-" if e is None else "%d" % e, "-" if d is None else "%d" % d))
    L.append("")
    L.append("## T7 E09/E05 trat (median over groups; full data in JSON)")
    L.append("")
    a4 = next(a for a in res["assertions"] if a["id"] == "A4-ENC-TRAT-BANDS")
    L.append("| band | n | time ratio | byte ratio |")
    L.append("|---|---|---|---|")
    for band, v in a4["detail"].items():
        if v.get("n"):
            L.append("| %s | %d | %.3f | %.4f |" % (
                band, v["n"], v["trat_time_med"], v["byte_ratio_med"]))
        else:
            L.append("| %s | 0 | - | - |" % band)
    L.append("")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(description="LZMESH perf comparison bench")
    ap.add_argument("--mode", choices=["apple-only", "compare"],
                    default="apple-only")
    ap.add_argument("--matrix", choices=["m1", "m2", "all", "tiny"],
                    default="all")
    ap.add_argument("--warmup", type=int, default=5)
    ap.add_argument("--reps", type=int, default=15)
    ap.add_argument("--port-lib", default=None)
    ap.add_argument("--strict-ratios", action="store_true")
    ap.add_argument("--fail-on-port-mismatch", action="store_true")
    ap.add_argument("--out", default=HERE,
                    help="output dir for JSON + markdown")
    ap.add_argument("--tag", default="apple_baseline",
                    help="basename for outputs")
    a = ap.parse_args()
    print("perfbench: mode=%s matrix=%s warmup=%d reps=%d" % (
        a.mode, a.matrix, a.warmup, a.reps), flush=True)
    res = run(a.mode, a.matrix, a.warmup, a.reps, a.port_lib,
              a.strict_ratios, a.fail_on_port_mismatch)
    os.makedirs(a.out, exist_ok=True)
    jp = os.path.join(a.out, a.tag + ".json")
    with open(jp, "w") as f:
        json.dump(res, f, indent=1)
    md = render_md(res)
    mp = os.path.join(a.out, a.tag.upper() + ".md")
    with open(mp, "w") as f:
        f.write(md)
    print("wrote %s (%d bytes)" % (jp, os.path.getsize(jp)))
    print("wrote %s (%d bytes)" % (mp, os.path.getsize(mp)))
    print("verdict: %s" % res["verdict"])
    for x in res["assertions"]:
        if x["verdict"] in ("FAIL", "WARN"):
            print("  %s %s: %s" % (x["id"], x["verdict"],
                                   json.dumps(x["detail"], sort_keys=True)[:300]))
    return 0 if res["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
