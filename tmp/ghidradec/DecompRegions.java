// Decompile Msh regions only (clean-room, scratch-local).
//@category Analysis
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.Instruction;
import ghidra.program.model.listing.InstructionIterator;
import ghidra.program.model.listing.Listing;
import ghidra.program.model.address.Address;
import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileResults;
import ghidra.app.decompiler.DecompiledFunction;
import java.io.File;
import java.io.PrintWriter;
import java.util.ArrayList;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Set;

public class DecompRegions extends GhidraScript {
    @Override
    public void run() throws Exception {
        String outDir = System.getenv("GHIDRA_OUT_DIR");
        if (outDir == null || outDir.isEmpty()) {
            printerr("GHIDRA_OUT_DIR unset");
            return;
        }
        File out = new File(outDir);
        out.mkdirs();
        long[] addrs = new long[] {
            0x25d2a2dc0L, 0x25d2a3040L, 0x25d2a305cL, 0x25d2a3404L, 0x25d2a3414L, 0x25d2a3424L,
            0x25d2a30e8L, 0x25d2a3100L, 0x25d2a311cL, 0x25d2a3134L,
            0x25d2a0938L, 0x25d2a093cL, 0x25d2a0bccL, 0x25d2a0bd0L,
            0x25d2a0bf0L, 0x25d2a0bf4L, 0x25d2a0bf8L, 0x25d2a0bfcL,
            0x25d2a0cb0L, 0x25d2a0cb4L, 0x25d2a0a30L, 0x25d2a0a34L,
            0x25d2a0aecL, 0x25d2a0af0L, 0x25d2a020cL, 0x25d2a0210L,
            0x25d2a0b48L, 0x25d2a0b4cL,
            0x25d2a125cL, 0x25d2a1328L, 0x25d2a1674L, 0x25d2a16c0L,
            0x25d2a1718L, 0x25d2a1894L, 0x25d2a1af0L, 0x25d2a1b34L,
            0x25d2a1c30L, 0x25d2a1cd4L, 0x25d2a1d94L, 0x25d2a2088L,
            0x25d2a23f8L, 0x25d2a2444L, 0x25d2a249cL, 0x25d2a2614L,
            0x25d2a2870L, 0x25d2a28b4L, 0x25d2a29b4L, 0x25d2a2ad8L,
            0x25d2a2b6cL, 0x25d2a2bb8L,
            0x25d2a0010L, 0x25d2a0fe8L,
            0x25d2a0e98L, 0x25d2a3718L, 0x25d2a2cbcL, 0x25d2a2ce4L,
            0x25d2a031cL, 0x25d2a033cL, 0x25d2a035cL, 0x25d2a037cL,
            0x25d2a0a14L, 0x25d2a0a20L, 0x25d2a0a40L,
            0x25d2a0b80L, 0x25d2a0b8cL, 0x25d2a0bacL,
            0x25d2a2e0cL, 0x25d2a2f38L, 0x25d2a2fd8L
        };
        Listing listing = currentProgram.getListing();
        Set<Function> funcs = new LinkedHashSet<Function>();
        PrintWriter map = new PrintWriter(new File(out, "regions-map.txt"));
        for (long a : addrs) {
            try {
                Address addr = toAddr(a);
                Function f = getFunctionContaining(addr);
                if (f == null) {
                    f = getFunctionAt(addr);
                }
                String fname = (f != null) ? (f.getName() + "@" + f.getEntryPoint()) : "NONFUNC";
                map.printf("0x%x %s%n", a, fname);
                if (f != null) {
                    funcs.add(f);
                }
            } catch (Exception e) {
                map.printf("0x%x ERROR %s%n", a, e.toString());
            }
        }
        map.close();
        DecompInterface decomp = new DecompInterface();
        decomp.openProgram(currentProgram);
        PrintWriter inv = new PrintWriter(new File(out, "decomp-inventory.txt"));
        for (Function f : funcs) {
            String safe = f.getName().replaceAll("[^A-Za-z0-9._-]", "_");
            Address entry = f.getEntryPoint();
            inv.printf("%s @%s size=%d%n", f.getName(), entry.toString(), (int) f.getBody().getNumAddresses());
            try {
                DecompileResults res = decomp.decompileFunction(f, 120, getMonitor());
                DecompiledFunction df = (res != null) ? res.getDecompiledFunction() : null;
                String c = null;
                if (df != null) {
                    c = df.getC();
                } else {
                    String err = (res != null) ? res.getErrorMessage() : "null-results";
                    c = "// DECOMPILE-FAILED " + f.getName() + " err=" + err + "\n";
                }
                PrintWriter pw = new PrintWriter(new File(out, safe + ".dec.c"));
                pw.printf("// %s @%s%n", f.getName(), entry.toString());
                pw.print(c);
                pw.print("\n");
                pw.close();
            } catch (Exception e) {
                PrintWriter pw = new PrintWriter(new File(out, safe + ".dec.c"));
                pw.printf("// EXC %s %s%n", f.getName(), e.toString());
                pw.close();
            }
            try {
                PrintWriter pw = new PrintWriter(new File(out, safe + ".asm.txt"));
                InstructionIterator it = listing.getInstructions(f.getBody(), true);
                while (it.hasNext()) {
                    Instruction ins = it.next();
                    pw.printf("%s %s | %s%n", ins.getAddress().toString(), ins.getMnemonicString(), ins.toString());
                }
                pw.close();
            } catch (Exception e) {
                PrintWriter pw = new PrintWriter(new File(out, safe + ".asm-ERR.txt"));
                pw.printf("%s%n", e.toString());
                pw.close();
            }
        }
        inv.close();
        for (long a : addrs) {
            try {
                Address addr = toAddr(a);
                Instruction center = listing.getInstructionAt(addr);
                if (center == null) {
                    center = listing.getInstructionContaining(addr);
                }
                if (center == null) {
                    continue;
                }
                List<Instruction> win = new ArrayList<Instruction>();
                List<Instruction> pre = new ArrayList<Instruction>();
                Instruction p = center.getPrevious();
                for (int i = 0; i < 30 && p != null; i++) {
                    pre.add(0, p);
                    p = p.getPrevious();
                }
                win.addAll(pre);
                win.add(center);
                Instruction n = center.getNext();
                for (int i = 0; i < 30 && n != null; i++) {
                    win.add(n);
                    n = n.getNext();
                }
                PrintWriter pw = new PrintWriter(new File(out, String.format("win-%x.txt", a)));
                for (Instruction ins : win) {
                    String mark = ins.getAddress().equals(center.getAddress()) ? "=>" : "  ";
                    pw.printf("%s %s %s | %s%n", mark, ins.getAddress().toString(), ins.getMnemonicString(), ins.toString());
                }
                pw.close();
            } catch (Exception e) {
                continue;
            }
        }
        decomp.dispose();
    }
}
