// ListCodeSymbols.java — Ghidra script: export code symbols sorted by address.
// Headless-safe (no PyGhidra needed). Output dir from $GHIDRA_OUT_DIR.
// Writes symbols-ghidra.txt: <addr-hex> <T|?> <type> <name> [source]
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.address.AddressSet;
import ghidra.program.model.mem.Memory;
import ghidra.program.model.mem.MemoryBlock;
import ghidra.program.model.symbol.Symbol;
import ghidra.program.model.symbol.SymbolIterator;
import ghidra.program.model.symbol.SymbolType;

import java.io.File;
import java.io.PrintWriter;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;

public class ListCodeSymbols extends GhidraScript {

    static class Row {
        long off;
        boolean code;
        String type;
        String name;
        String src;
    }

    @Override
    public void run() throws Exception {
        String outdir = System.getenv("GHIDRA_OUT_DIR");
        if (outdir == null || outdir.isEmpty()) {
            printerr("ListCodeSymbols: GHIDRA_OUT_DIR not set");
            return;
        }
        AddressSet exec = new AddressSet();
        Memory mem = currentProgram.getMemory();
        for (MemoryBlock b : mem.getBlocks()) {
            if (b.isExecute()) {
                exec.add(b.getAddressRange());
            }
        }
        List<Row> rows = new ArrayList<Row>();
        SymbolIterator it = currentProgram.getSymbolTable().getAllSymbols(true);
        while (it.hasNext()) {
            Symbol s = it.next();
            Address a = s.getAddress();
            if (a == null) {
                continue;
            }
            Row r = new Row();
            r.off = a.getOffset();
            SymbolType st = s.getSymbolType();
            r.type = st.toString();
            r.name = s.getName();
            r.src = s.getSource().toString();
            r.code = (st == SymbolType.FUNCTION) ||
                    (st == SymbolType.LABEL && exec.contains(a));
            rows.add(r);
        }
        Collections.sort(rows, new Comparator<Row>() {
            @Override
            public int compare(Row x, Row y) {
                return Long.compare(x.off, y.off);
            }
        });
        File out = new File(outdir, "symbols-ghidra.txt");
        PrintWriter w = new PrintWriter(out, "UTF-8");
        int ncode = 0;
        try {
            for (Row r : rows) {
                w.printf("%08x %s %-12s %s [%s]%n",
                        r.off, r.code ? "T" : "?", r.type, r.name, r.src);
                if (r.code) {
                    ncode++;
                }
            }
        }
        finally {
            w.close();
        }
        println("ListCodeSymbols: " + rows.size() + " symbols (" + ncode +
                " code) -> " + out.getAbsolutePath());
    }
}
