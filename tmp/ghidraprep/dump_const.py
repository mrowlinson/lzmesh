# dump_const.py — Ghidra post-script: export __const bytes by memory block.
# Runs inside analyzeHeadless (-postScript). Output dir from $GHIDRA_OUT_DIR.
# Outside Ghidra this file only needs to compile (py_compile); main() no-ops.
# Jython-compatible: no f-strings, no py3-only syntax.
import os
import sys


def _get_program():
    try:
        prog = getProgram()  # noqa: F821 - provided by Ghidra runtime
        return prog
    except Exception:
        return None


def _safe(name):
    out = []
    for ch in name:
        if ch.isalnum() or ch in ("-", "_", "."):
            out.append(ch)
        else:
            out.append("_")
    return "".join(out)


def _read_block(mem, start, size, chunk=65536):
    # Returns str(bytes). Prefers bulk getBytes via jarray, falls back to getByte.
    parts = []
    off = 0
    try:
        from jarray import zeros
        while off < size:
            n = chunk if off + chunk <= size else size - off
            buf = zeros(n, "b")
            got = mem.getBytes(start.add(off), buf, 0, n)
            if got <= 0:
                break
            parts.append(buf.tostring()[:got])
            off += got
        return "".join(parts)
    except Exception:
        pass
    # Fallback: single-byte reads.
    vals = []
    for i in range(size):
        try:
            vals.append(chr(mem.getByte(start.add(i)) & 0xFF))
        except Exception:
            break
        if len(vals) >= chunk:
            parts.append("".join(vals))
            vals = []
    if vals:
        parts.append("".join(vals))
    return "".join(parts)


def main():
    prog = _get_program()
    if prog is None:
        print("dump_const: no Ghidra program (stub syntax-check mode)")
        return 0
    outdir = os.getenv("GHIDRA_OUT_DIR")
    if not outdir:
        print("dump_const: GHIDRA_OUT_DIR not set", file=sys.stderr)
        return 1
    mem = prog.getMemory()
    layout_path = os.path.join(outdir, "const-layout-ghidra.txt")
    total = 0
    nblocks = 0
    with open(layout_path, "w") as layout:
        layout.write("# addr-range size name init\n")
        for block in mem.getBlocks():
            try:
                name = block.getName()
            except Exception:
                continue
            if "__const" not in name and "__cstring" not in name and "CONST" not in name:
                continue
            try:
                start = block.getStart()
                size = int(block.getSize())
                end = block.getEnd()
                init = block.isInitialized()
            except Exception:
                continue
            nblocks += 1
            layout.write("%s-%s %d %s init=%s\n" % (start, end, size, name, init))
            if not init or size <= 0:
                continue
            fname = "const-%s.bin" % _safe(name)
            fpath = os.path.join(outdir, fname)
            try:
                data = _read_block(mem, start, size)
                with open(fpath, "wb") as f:
                    f.write(data)
                total += len(data)
                layout.write("#   -> %s (%d bytes)\n" % (fname, len(data)))
            except Exception as e:
                layout.write("#   READ-FAIL %s\n" % e)
    print("dump_const: %d const blocks, %d bytes -> %s" % (nblocks, total, layout_path))
    return 0


main()
