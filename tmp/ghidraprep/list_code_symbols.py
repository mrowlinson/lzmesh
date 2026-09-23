# list_code_symbols.py — Ghidra post-script: export code symbols sorted by address.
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


def _is_code(sym, code_addrs):
    try:
        st = str(sym.getSymbolType())
    except Exception:
        return False
    if st in ("Function", "FunctionTag"):
        return True
    if st == "Label":
        try:
            return code_addrs.contains(sym.getAddress())
        except Exception:
            return False
    return False


def main():
    prog = _get_program()
    if prog is None:
        print("list_code_symbols: no Ghidra program (stub syntax-check mode)")
        return 0
    outdir = os.getenv("GHIDRA_OUT_DIR")
    if not outdir:
        print("list_code_symbols: GHIDRA_OUT_DIR not set", file=sys.stderr)
        return 1
    symtab = prog.getSymbolTable()
    mem = prog.getMemory()
    codeset = None
    try:
        from ghidra.program.model.address import AddressSet  # noqa
        codeset = AddressSet()
        for block in mem.getBlocks():
            try:
                if block.isExecute():
                    codeset.add(block.getAddressRange())
            except Exception:
                pass
    except Exception:
        codeset = None

    rows = []
    it = symtab.getAllSymbols(True)
    while True:
        try:
            sym = it.next()
        except Exception:
            break
        if sym is None:
            break
        try:
            addr = sym.getAddress()
            off = addr.getOffset()
            st = str(sym.getSymbolType())
            name = sym.getName()
            src = str(sym.getSource())
        except Exception:
            continue
        code = False
        if codeset is not None:
            try:
                code = (st in ("Function", "FunctionTag")) or (
                    st == "Label" and codeset.contains(addr))
            except Exception:
                code = False
        rows.append((off, "T" if code else "?", st, name, src))
    rows.sort(key=lambda r: r[0])
    outpath = os.path.join(outdir, "symbols-ghidra.txt")
    with open(outpath, "w") as f:
        for off, flag, st, name, src in rows:
            f.write("%08x %s %-12s %s [%s]\n" % (off, flag, st, name, src))
    ncode = sum(1 for r in rows if r[1] == "T")
    print("list_code_symbols: %d symbols (%d code) -> %s" % (len(rows), ncode, outpath))
    return 0


main()
