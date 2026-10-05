#!/usr/bin/env python3
"""r27-census.py: -S census for one symbol (memo dual-L0 bed, own convention).

Convention (documented; arm-vs-arm deltas are the verdict, absolute convention
is secondary): extract lines from `_SYM:` to the next section/symbol label or
.cfi_endproc-past-subsection end. Count by first-token family on arm64 macOS asm:
  ld  = token in {ldr,ldrb,ldrh,ldrsb,ldrsh,ldrsw,ldp,ldur,ldurb,ldurh,ldtr,ldxr,ldaxr,ldadd*}
  st  = token startswith 'st' (str,strb,strh,stp,stur,stxr,stlxr,...)
  cbr = token startswith 'b.' or in {tbz,tbnz,cbz,cbnz}
  bl  = token in {bl} (blr reported separately)
  mov = token startswith 'mov' (mov,movk,movz,movn)
  lines = total extracted lines (incl labels/directives)
Usage: r27-census.py <file.s> <symbol-without-underscore> ; prints TSV row.
"""
import re
import sys

LD = {"ldr", "ldrb", "ldrh", "ldrsb", "ldrsh", "ldrsw", "ldp", "ldpsw",
      "ldur", "ldurb", "ldurh", "ldursh", "ldursw", "ldtr", "ldtrb", "ldtrh",
      "ldxr", "ldxrb", "ldxrh", "ldaxr", "ldaxrb", "ldaxrh"}
CBR_EXTRA = {"tbz", "tbnz", "cbz", "cbnz"}


def main(path, sym):
    with open(path) as f:
        lines = f.readlines()
    start = None
    for i, ln in enumerate(lines):
        if re.match(rf"_{re.escape(sym)}:", ln):
            start = i
            break
    if start is None:
        raise SystemExit(f"symbol _{sym} not found")
    body = []
    for ln in lines[start + 1:]:
        s = ln.rstrip()
        if re.match(r"^_[A-Za-z][\w.$]*:$", s.split()[0] if s.split() else ""):
            break  # next global symbol (comment-tolerant: token before ';')
        if re.match(r"^[A-Za-z][\w.$]*:$", s) and not s.startswith("L"):
            break  # next plain-label symbol
        body.append(ln)
    # trim trailing cold-pad subsections belonging to others: cut at .section
    # only if a new symbol label follows; simpler: keep all, report raw.
    n_ld = n_st = n_cbr = n_bl = n_blr = n_mov = 0
    for ln in body:
        m = re.match(r"^\s*([a-z][a-z0-9.]*)", ln)
        if not m:
            continue
        tok = m.group(1)
        base = tok.split(".")[0]
        if tok in LD or base in LD:
            n_ld += 1
        elif tok.startswith("st"):
            n_st += 1
        elif tok.startswith("b.") or tok in CBR_EXTRA:
            n_cbr += 1
        elif tok == "bl":
            n_bl += 1
        elif tok == "blr":
            n_blr += 1
        elif tok.startswith("mov"):
            n_mov += 1
    print(f"{sym}\tlines={len(body)}\tld={n_ld}\tst={n_st}\t"
          f"cbr={n_cbr}\tbl={n_bl}\tblr={n_blr}\tmov={n_mov}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
