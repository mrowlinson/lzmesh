#!/usr/bin/env python3
"""Q9 runner (pack3, enc-pack3). Oracle: Apple libcompression 0xE01 via oq.py.

Usage: run_q9.py <leg>   # leg in {a,b,c}
Appends results to Q9-ANSWERS.md, logs every encode to enc.log (budget).
Decodes are roundtrip checks only (NOT budgeted encodes).
"""
import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))  # queryprobe/oq.py
sys.dont_write_bytecode = True
import oq  # noqa: E402

ALG = 0xE01
ANS = os.path.join(HERE, "Q9-ANSWERS.md")
ENCLOG = os.path.join(HERE, "enc.log")

TAGNAME = {0: "RAW(0)", 1: "REPEAT(1)", 2: "spec-HUF(2)"}


def v_a():
    vecs = []
    for n in range(1, 11):
        vecs.append(("a%02d" % n, bytes([0x41]) * n))
    vecs.append(("a11", bytes([0x00]) * 5))
    vecs.append(("c11", bytes([0x41]) * 11))
    vecs.append(("c05", bytes([0x41, 0x42, 0x43, 0x44, 0x45])))
    return vecs


def v_b():
    b1 = bytes(range(1, 45)) + bytes(range(1, 8))
    assert len(b1) == 51 and len(set(b1)) == 44
    b2 = bytes(range(7, 0, -1)) + bytes(range(44, 0, -1))
    assert len(b2) == 51 and sorted(b2) == sorted(b1)
    b3 = bytes(range(2, 45)) + bytes([1]) * 8
    assert len(b3) == 51 and len(set(b3)) == 44
    b4 = bytes([1]) * 8 + bytes(range(2, 45))
    assert len(b4) == 51 and sorted(b4) == sorted(b3)
    return [("b1", b1), ("b2", b2), ("b3", b3), ("b4", b4)]


def v_c():
    vecs = []
    for i, n in enumerate((11, 12, 13, 14), start=1):
        vecs.append(("c%d" % i, bytes(0x41 + j for j in range(n))))
    return vecs


def cont_parse(blob):
    """Container-level parse. Returns dict with kind + fields."""
    d = {"outlen": len(blob), "sha12": hashlib.sha256(blob).hexdigest()[:12]}
    t = blob[0]
    if t == 0x00:
        ds, = struct.unpack_from("<I", blob, 1)
        d.update({"kind": "raw", "ds": ds,
                  "end_ok": len(blob) == 5 + ds + 1 and blob[-1] == 0xFF,
                  "lit_ok": blob[5:5 + ds] is not None})
        return d
    if t == 0x01:
        p = oq.parse_comp(blob)
        if isinstance(p, str):
            d.update({"kind": "comp-PARSEFAIL", "err": p})
            return d
        d.update({"kind": "comp"})
        d.update(p)
        d["low2"] = p["modes"] & 3 if "modes" in p else None
        return d
    if t == 0xFF:
        d.update({"kind": "end-only"})
        return d
    d.update({"kind": "badtag-%02x" % t})
    return d


def mode_of(cp):
    if cp["kind"] == "raw":
        return 0
    if cp["kind"] == "comp" and cp.get("low2") is not None:
        return cp["low2"]
    return None


def run_leg(leg):
    vecs = {"a": v_a, "b": v_b, "c": v_c}[leg]()
    lines = []
    for vid, data in vecs:
        blob = oq.encode(data, ALG)
        with open(ENCLOG, "a") as f:
            f.write("%s alg=%#x n=%d outlen=%d\n"
                    % (vid, ALG, len(data), len(blob) if blob else -1))
        if blob is None:
            lines.append((vid, data, None, {"kind": "ENC-FAIL"}, None, ("FAIL", 0, b"")))
            continue
        st, ret, out = oq.verdict(blob, ALG, len(data))
        rt = "rt-ok" if (st == "ok" and out == data) else "RT-%s-%s" % (st, out != data)
        cp = cont_parse(blob)
        lines.append((vid, data, blob, cp, mode_of(cp), rt))
    return lines


def fmt_hex(b, per=16):
    hs = b.hex(" ")
    rows = []
    parts = hs.split(" ")
    for i in range(0, len(parts), per):
        rows.append(" ".join(parts[i:i + per]))
    return rows


def main():
    leg = sys.argv[1]
    if leg == "faultprobe":
        # suite-fault follow-up (c11 control miss): c11 x other levels
        data = bytes([0x41]) * 11
        with open(ANS, "a") as f:
            f.write("\n### Fault probe: c11 (n=11 alleq) x levels (suite-fault headroom)\n\n")
            for alg in (0xE00, 0xE05, 0xE09):
                blob = oq.encode(data, alg)
                with open(ENCLOG, "a") as e:
                    e.write("c11-fault alg=%#x n=11 outlen=%d\n"
                            % (alg, len(blob) if blob else -1))
                st, ret, out = oq.verdict(blob, alg, len(data))
                rt = "rt-ok" if (st == "ok" and out == data) else "RTBAD"
                cp = cont_parse(blob)
                f.write("- c11 @%#x: outlen=%d sha12=%s kind=%s ds=%s %s mode=%s hex=%s\n"
                        % (alg, len(blob), cp["sha12"], cp["kind"],
                           cp.get("ds", "-"), rt,
                           TAGNAME.get(mode_of(cp), "?"), blob.hex(" ")))
        nenc = sum(1 for _ in open(ENCLOG))
        print("faultprobe done budget_used=%d" % nenc)
        return
    assert leg in ("a", "b", "c")
    lines = run_leg(leg)
    with open(ANS, "a") as f:
        f.write("\n## Leg (%s) results (alg=0xE01)\n\n" % leg)
        f.write("| id | n | outlen | sha12 | kind | ds | bo | fo | modes | low2 | m1 m2 m3 m4 | hib | end_ok | rt | mode |\n")
        f.write("|----|---|--------|-------|------|----|----|----|-------|------|-------------|-----|--------|----|------|\n")
        for vid, data, blob, cp, mode, rt in lines:
            if blob is None:
                f.write("| %s | %d | ENC-FAIL |\n" % (vid, len(data)))
                continue
            f.write("| %s | %d | %d | %s | %s | %s | %s | %s | %s | %s | %s %s %s %s | %s | %s | %s | %s |\n" % (
                vid, len(data), cp["outlen"], cp["sha12"], cp["kind"],
                cp.get("ds", "-"), cp.get("bo", "-"), cp.get("fo", "-"),
                ("0x%04x" % cp["modes"]) if "modes" in cp else "-",
                cp.get("low2", "-"),
                cp.get("m1", "-"), cp.get("m2", "-"), cp.get("m3", "-"), cp.get("m4", "-"),
                ("0x%04x" % cp["hibits"]) if "hibits" in cp else "-",
                cp.get("end_ok", "-"), rt,
                TAGNAME.get(mode, "?-tag") if mode is not None else "UNK"))
        f.write("\n### Raw hex leg (%s)\n\n" % leg)
        for vid, data, blob, cp, mode, rt in lines:
            f.write("#### %s in[%d]: %s\n" % (vid, len(data), data.hex(" ")))
            if blob is None:
                f.write("ENC-FAIL\n\n")
                continue
            f.write("out[%d] sha12=%s kind=%s:\n```\n" % (len(blob), cp["sha12"], cp["kind"]))
            for r in fmt_hex(blob):
                f.write(r + "\n")
            f.write("```\n\n")
    nenc = sum(1 for _ in open(ENCLOG))
    print("leg %s done, vectors=%d budget_used=%d" % (leg, len(lines), nenc))


if __name__ == "__main__":
    main()
