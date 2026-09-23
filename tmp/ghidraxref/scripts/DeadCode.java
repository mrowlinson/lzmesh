// DeadCode.java — dead-code census: unclaimed bytes in span, in-span entries,
// Msh/Pal-named extras, scoped zero-caller census. Writes 22-deadcode-<prog>.txt.
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.*;
import ghidra.program.model.listing.*;
import ghidra.program.model.symbol.*;
import ghidra.program.model.mem.*;
import java.io.*;
import java.util.*;

public class DeadCode extends GhidraScript {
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

    static String hex(byte[] b, int n) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n && i < b.length; i++)
            sb.append(String.format("%02x", b[i] & 0xff));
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
        out = new PrintWriter(new FileWriter(dir + "/22-deadcode-" + prog + ".txt"));
        try {
            dump();
        }
        finally {
            out.close();
        }
    }

    void dump() throws Exception {
        FunctionManager fm = currentProgram.getFunctionManager();
        Listing listing = currentProgram.getListing();
        Memory mem = currentProgram.getMemory();

        List<Function> targets = new ArrayList<Function>();
        FunctionIterator fit = fm.getFunctions(true);
        while (fit.hasNext()) {
            Function f = fit.next();
            if (isTarget(f.getName())) targets.add(f);
        }
        Address lo = null, hi = null;
        for (Function f : targets) {
            Address a = f.getBody().getMinAddress(), b = f.getBody().getMaxAddress();
            if (lo == null || a.compareTo(lo) < 0) lo = a;
            if (hi == null || b.compareTo(hi) > 0) hi = b;
        }
        emit("SPAN " + lo + ".." + hi);
        AddressSet range = new AddressSet(lo, hi);

        // functions with entry inside span
        int inSpan = 0;
        fit = fm.getFunctions(true);
        while (fit.hasNext()) {
            Function f = fit.next();
            if (range.contains(f.getEntryPoint())) {
                inSpan++;
                emit(String.format("INSPAN-FUNC %s entry=%s body=%d target=%b",
                    f.getName(), f.getEntryPoint(), f.getBody().getNumAddresses(),
                    isTarget(f.getName())));
            }
        }
        emit("INSPAN-COUNT " + inSpan);

        // unclaimed bytes: range minus every function body
        AddressSet unclaimed = new AddressSet(lo, hi);
        fit = fm.getFunctions(true);
        while (fit.hasNext()) unclaimed.delete(fit.next().getBody());
        long nUn = unclaimed.getNumAddresses();
        emit("UNCLAIMED-BYTES " + nUn);
        AddressRangeIterator rit = unclaimed.getAddressRanges();
        while (rit.hasNext()) {
            AddressRange r = rit.next();
            byte[] buf = new byte[32];
            String bhex = "-";
            try {
                int n = mem.getBytes(r.getMinAddress(), buf);
                bhex = hex(buf, Math.min(n, 32));
            } catch (Exception e) { }
            Instruction ins = listing.getInstructionAt(r.getMinAddress());
            Data dd = listing.getDefinedDataAt(r.getMinAddress());
            emit(String.format("UNCLAIMED-RUN %s len=%d ins=%s data=%s bytes=%s",
                r.getMinAddress(), r.getLength(),
                ins == null ? "-" : ins.getMnemonicString(),
                dd == null ? "-" : dd.getValueClass().getSimpleName(), bhex));
        }

        // program totals + scoped zero-caller census
        int totalF = fm.getFunctionCount();
        int zeroAll = 0;
        List<String> zeroScoped = new ArrayList<String>();
        fit = fm.getFunctions(true);
        while (fit.hasNext()) {
            Function f = fit.next();
            if (f.isExternal()) continue;
            Set<Function> callers = f.getCallingFunctions(monitor);
            if (callers.isEmpty()) {
                zeroAll++;
                String n = f.getName();
                if (n.contains("Huffman") || n.contains("Counts") || n.contains("Msh")
                    || n.contains("msh") || n.contains("Pal") || n.contains("pal_")
                    || n.contains("MESH") || n.contains("mesh")) {
                    zeroScoped.add(String.format("ZERO-CALLER-SCOPED %s body=%d",
                        fname(f), f.getBody().getNumAddresses()));
                }
            }
        }
        emit("PROGRAM-FUNCS " + totalF + " zeroCallerNonExt=" + zeroAll);
        for (String s : zeroScoped) emit(s);
        emit("DONE-DEADCODE");
    }
}
