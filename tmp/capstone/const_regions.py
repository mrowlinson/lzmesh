#!/usr/bin/env python3
"""const_regions.py — nm data-syms + otool -l sections -> per-table file-offset map.

03 section 5 follow-up (table attribution before disassembly). Pure otool+nm;
no capstone, no awk hex (R3.22: int(x,16) only). Sizes are UPPER BOUNDS
until element counts confirm from structure (R3.21).

usage: const_regions.py <macho> [--out FILE] [--types sSdDbB]
columns: vmaddr fileoff size section segment zf type name
  zf=Z marks S_ZEROFILL sections (bss): fileoff nominal, no bytes stored.
"""
import argparse
import re
import subprocess
import sys

KV = re.compile(r"^(sectname|segname|addr|size|offset|flags)\s+(\S+)")
HEX = re.compile(r"[0-9a-fA-F]+")


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        sys.stderr.write("const_regions: %s failed:\n%s\n"
                         % (" ".join(cmd), p.stderr[:2000]))
        sys.exit(1)
    return p.stdout


def load_sections(path, otool):
    secs, cur = [], None

    def flush():
        if cur and all(k in cur for k in ("sect", "seg", "addr", "size", "off")):
            cur["end"] = cur["addr"] + cur["size"]
            secs.append(cur)

    for line in run([otool, "-l", path]).splitlines():
        s = line.strip()
        if s == "Section":
            flush()
            cur = {"flags": 0}
            continue
        if cur is None:
            continue
        m = KV.match(s)
        if not m:
            continue
        k, v = m.group(1), m.group(2)
        if k == "sectname":
            cur["sect"] = v
        elif k == "segname":
            cur["seg"] = v
        else:
            try:
                cur[{"addr": "addr", "size": "size",
                     "offset": "off", "flags": "flags"}[k]] = int(v, 0)
            except ValueError:
                pass
    flush()
    return secs


def load_syms(path, nm, types):
    rows = []
    for line in run([nm, "-an", path]).splitlines():
        p = line.split()
        if len(p) < 3 or len(p[1]) != 1 or p[1] not in types:
            continue
        if not HEX.fullmatch(p[0]):
            continue
        rows.append((int(p[0], 16), p[1], p[2]))
    rows.sort()
    return rows


def main():
    ap = argparse.ArgumentParser(description="per-table file-offset map")
    ap.add_argument("macho")
    ap.add_argument("--out", default=None)
    ap.add_argument("--types", default="sSdDbB")
    ap.add_argument("--tool-otool", default="otool")
    ap.add_argument("--tool-nm", default="nm")
    a = ap.parse_args()

    secs = load_sections(a.macho, a.tool_otool)
    rows = load_syms(a.macho, a.tool_nm, a.types)
    if not rows:
        sys.stderr.write("const_regions: zero data syms; "
                         "positive control: nm -an %s | head\n" % a.macho)

    out = ["# vmaddr fileoff size section segment zf type name "
           "(sizes=upper bounds)"]
    mapped = unmapped = attributed = 0
    for i, (addr, typ, name) in enumerate(rows):
        sec = None
        for s in secs:
            if s["addr"] <= addr < s["end"] and \
                    (sec is None or s["addr"] > sec["addr"]):
                sec = s
        nxt = rows[i + 1][0] if i + 1 < len(rows) else None
        if sec is None:
            size = (nxt - addr) if (nxt and nxt > addr) else 0
            out.append("0x%016x %12s %8d %10s %10s %s %s %s"
                       % (addr, "-", size, "?", "?", ".", typ, name))
            unmapped += 1
        else:
            hi = min(nxt, sec["end"]) if (nxt and nxt > addr) else sec["end"]
            size = max(0, hi - addr)
            zf = "Z" if (sec["flags"] & 0xFF) == 0x1 else "."
            fo = sec["off"] + (addr - sec["addr"])
            out.append("0x%016x 0x%010x %8d %10s %10s %s %s %s"
                       % (addr, fo, size, sec["sect"], sec["seg"],
                          zf, typ, name))
            mapped += 1
            attributed += size
    text = "\n".join(out) + "\n"
    if a.out:
        with open(a.out, "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)
    sys.stderr.write("const_regions: syms=%d mapped=%d unmapped=%d "
                     "attributed=%d sections=%d\n"
                     % (len(rows), mapped, unmapped, attributed, len(secs)))


if __name__ == "__main__":
    main()
