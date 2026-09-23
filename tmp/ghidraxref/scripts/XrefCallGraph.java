// XrefCallGraph.java — call-graph + xref audit of the 7 LZMESH funcs.
// Ghidra Java postScript (headless-safe). Writes 20-xref-<prog>.txt + println mirror.
// Finds targets by name suffix so it works on both Msh (27.0) and Pal (26.5) builds.
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.*;
import ghidra.program.model.listing.*;
import ghidra.program.model.symbol.*;
import ghidra.program.model.mem.*;
import java.io.*;
import java.util.*;

public class XrefCallGraph extends GhidraScript {
    PrintWriter out;
    static final String[] SUF = {
        "msh_decode_buffer", "msh_encode_buffer",
        "msh_decode_scratch_size", "msh_encode_scratch_size",
        "MshDecoderFetchStream", "MshEncoderAppendStream", "MshEncoderFlush",
        "pal_decode_buffer", "pal_encode_buffer",
        "pal_decode_scratch_size", "pal_encode_scratch_size",
        "PalDecoderFetchStream", "PalEncoderAppendStream", "PalEncoderFlush"
    };

    void emit(String s) {
        println(s);
        if (out != null) out.println(s);
    }

    static String hex(byte[] b) {
        StringBuilder sb = new StringBuilder();
        for (byte x : b) sb.append(String.format("%02x", x & 0xff));
        return sb.toString();
    }

    static boolean isTarget(String n) {
        for (String s : SUF) if (n.endsWith(s)) return true;
        return false;
    }

    static String fname(Function f) {
        if (f == null) return "-";
        return f.getName() + "@" + f.getEntryPoint() + (f.isExternal() ? "[EXT]" : "")
            + (f.isThunk() ? "[THUNK]" : "");
    }

    @Override
    public void run() throws Exception {
        String[] args = getScriptArgs();
        String dir = args.length > 0 ? args[0]
            : "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ghidraxref";
        String prog = currentProgram.getName().replaceAll("[^A-Za-z0-9_.-]", "_");
        out = new PrintWriter(new FileWriter(dir + "/20-xref-" + prog + ".txt"));
        try {
            dump();
        }
        finally {
            out.close();
        }
    }

    void dump() throws Exception {
        FunctionManager fm = currentProgram.getFunctionManager();
        ReferenceManager rm = currentProgram.getReferenceManager();
        Listing listing = currentProgram.getListing();
        Memory mem = currentProgram.getMemory();

        // collect targets + span
        List<Function> targets = new ArrayList<Function>();
        FunctionIterator fit = fm.getFunctions(true);
        while (fit.hasNext()) {
            Function f = fit.next();
            if (isTarget(f.getName())) targets.add(f);
        }
        emit("TARGETS " + targets.size());
        AddressSet span = new AddressSet();
        long totalBody = 0;
        Collections.sort(targets, new Comparator<Function>() {
            public int compare(Function a, Function b) {
                return a.getEntryPoint().compareTo(b.getEntryPoint());
            }
        });
        for (Function f : targets) {
            long n = f.getBody().getNumAddresses();
            totalBody += n;
            span.add(f.getBody());
            emit(String.format("FUNC %s entry=%s body=%d min=%s max=%s thunk=%b ext=%b",
                f.getName(), f.getEntryPoint(), n,
                f.getBody().getMinAddress(), f.getBody().getMaxAddress(),
                f.isThunk(), f.isExternal()));
        }
        emit("SPAN min=" + span.getMinAddress() + " max=" + span.getMaxAddress()
            + " totalBody=" + totalBody);

        // other Msh/Pal-named functions (bogus table-funcs etc.)
        fit = fm.getFunctions(true);
        while (fit.hasNext()) {
            Function f = fit.next();
            String n = f.getName();
            if ((n.contains("Msh") || n.contains("msh") || n.contains("Pal") || n.contains("pal_"))
                && !isTarget(n)) {
                emit(String.format("MSH-OTHER %s entry=%s body=%d", n, f.getEntryPoint(),
                    f.getBody().getNumAddresses()));
            }
        }

        // call graph: callees + callers per target
        for (Function f : targets) {
            Set<Function> called = f.getCalledFunctions(monitor);
            emit("CALLEES-OF " + f.getName() + " n=" + called.size());
            List<Function> cl = new ArrayList<Function>(called);
            Collections.sort(cl, new Comparator<Function>() {
                public int compare(Function a, Function b) {
                    return a.getEntryPoint().compareTo(b.getEntryPoint());
                }
            });
            for (Function c : cl) emit("  CALLEE " + fname(c));
            Set<Function> callers = f.getCallingFunctions(monitor);
            emit("CALLERS-OF " + f.getName() + " n=" + callers.size());
            List<Function> cr = new ArrayList<Function>(callers);
            Collections.sort(cr, new Comparator<Function>() {
                public int compare(Function a, Function b) {
                    return a.getEntryPoint().compareTo(b.getEntryPoint());
                }
            });
            for (Function c : cr) emit("  CALLER " + fname(c));
        }

        // 2nd level: callees of unnamed callees (characterize FUN_ helpers)
        Set<String> done2 = new HashSet<String>();
        for (Function f : targets) {
            for (Function c : f.getCalledFunctions(monitor)) {
                String cn = c.getName();
                if ((cn.startsWith("FUN_") || cn.startsWith("SUB_") || cn.startsWith("LAB_"))
                    && !done2.contains(cn)) {
                    done2.add(cn);
                    emit("L2-UNNAMED " + fname(c) + " body="
                        + c.getBody().getNumAddresses());
                    for (Function g : c.getCalledFunctions(monitor))
                        emit("  L2-CALLEE " + fname(g));
                    // every caller of this unnamed helper (is it LZMESH-private?)
                    for (Function g : c.getCallingFunctions(monitor))
                        emit("  L2-CALLER " + fname(g));
                }
            }
        }

        // XREF AUDIT: every reference to every address in span
        long nExt = 0, nInt = 0;
        AddressIterator ait = span.getAddresses(true);
        while (ait.hasNext()) {
            Address to = ait.next();
            List<Reference> refs = new ArrayList<Reference>();
            { ReferenceIterator _it = rm.getReferencesTo(to);
              while (_it.hasNext()) refs.add(_it.next()); }
            for (Reference r : refs) {
                Address from = r.getFromAddress();
                boolean ext = !span.contains(from);
                Function ff = fm.getFunctionContaining(from);
                MemoryBlock blk = null;
                try { blk = mem.getBlock(from); } catch (Exception e) { }
                String line = String.format("XREF%s to=%s from=%s fromFunc=%s fromBlk=%s type=%s",
                    ext ? "-EXT" : "-INT", to, from, fname(ff),
                    blk == null ? "-" : blk.getName(), r.getReferenceType());
                if (ext) { emit(line); nExt++; }
                else nInt++;
            }
        }
        emit("XREF-SUMMARY ext=" + nExt + " int=" + nInt);

        // INDIRECT call/jump census inside span
        long nInd = 0, nIndNoFlow = 0;
        InstructionIterator insns = listing.getInstructions(span, true);
        while (insns.hasNext()) {
            Instruction ins = insns.next();
            if (ins.getFlowType().isIndirect()) {
                nInd++;
                Address[] flows = ins.getFlows();
                List<Reference> rf = java.util.Arrays.asList(rm.getReferencesFrom(ins.getAddress()));
                StringBuilder sb = new StringBuilder();
                for (Address a : flows) sb.append(a).append(" ");
                StringBuilder rb = new StringBuilder();
                for (Reference r : rf)
                    rb.append(r.getToAddress()).append("(").append(r.getReferenceType()).append(") ");
                if (flows.length == 0) nIndNoFlow++;
                emit(String.format("INDIRECT %s %s bytes=%s flows=[%s] refs=[%s]",
                    ins.getAddress(), ins.getMnemonicString(), hex(ins.getBytes()),
                    sb.toString().trim(), rb.toString().trim()));
            }
        }
        emit("INDIRECT-SUMMARY total=" + nInd + " noflow=" + nIndNoFlow);
        emit("DONE-XREF");
    }
}
