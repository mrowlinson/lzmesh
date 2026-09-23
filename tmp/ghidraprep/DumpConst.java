// DumpConst.java — Ghidra script: export __const bytes by memory block.
// Headless-safe (no PyGhidra needed). Output dir from $GHIDRA_OUT_DIR.
// Writes const-layout-ghidra.txt + const-<block>.bin per matching block.
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.mem.Memory;
import ghidra.program.model.mem.MemoryBlock;

import java.io.File;
import java.io.FileOutputStream;
import java.io.PrintWriter;

public class DumpConst extends GhidraScript {

    static String safe(String name) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < name.length(); i++) {
            char ch = name.charAt(i);
            if (Character.isLetterOrDigit(ch) || ch == '-' || ch == '_' || ch == '.') {
                sb.append(ch);
            }
            else {
                sb.append('_');
            }
        }
        return sb.toString();
    }

    @Override
    public void run() throws Exception {
        String outdir = System.getenv("GHIDRA_OUT_DIR");
        if (outdir == null || outdir.isEmpty()) {
            printerr("DumpConst: GHIDRA_OUT_DIR not set");
            return;
        }
        Memory mem = currentProgram.getMemory();
        File layoutFile = new File(outdir, "const-layout-ghidra.txt");
        PrintWriter layout = new PrintWriter(layoutFile, "UTF-8");
        int nblocks = 0;
        long total = 0;
        try {
            layout.println("# addr-range size name init");
            for (MemoryBlock b : mem.getBlocks()) {
                String name = b.getName();
                if (name.indexOf("__const") < 0 && name.indexOf("__cstring") < 0 &&
                        name.indexOf("CONST") < 0) {
                    continue;
                }
                Address start = b.getStart();
                long size = b.getSize();
                nblocks++;
                layout.println(start + "-" + b.getEnd() + " " + size + " " + name +
                        " init=" + b.isInitialized());
                if (!b.isInitialized() || size <= 0 || size > (1L << 31)) {
                    continue;
                }
                File bin = new File(outdir, "const-" + safe(name) + ".bin");
                FileOutputStream f = new FileOutputStream(bin);
                try {
                    byte[] buf = new byte[65536];
                    long off = 0;
                    long written = 0;
                    while (off < size) {
                        int want = (int) Math.min(buf.length, size - off);
                        int got = mem.getBytes(start.add(off), buf, 0, want);
                        if (got <= 0) {
                            break;
                        }
                        f.write(buf, 0, got);
                        off += got;
                        written += got;
                    }
                    total += written;
                    layout.println("#   -> " + bin.getName() + " (" + written + " bytes)");
                }
                catch (Exception e) {
                    layout.println("#   READ-FAIL " + e);
                }
                finally {
                    f.close();
                }
            }
        }
        finally {
            layout.close();
        }
        println("DumpConst: " + nblocks + " const blocks, " + total + " bytes -> " +
                layoutFile.getAbsolutePath());
    }
}
