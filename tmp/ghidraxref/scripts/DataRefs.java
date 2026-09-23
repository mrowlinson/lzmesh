// DataRefs.java — data/bss/const refs FROM LZMESH TEXT + table-user hunt.
// Writes 21-datarefs-<prog>.txt + println mirror.
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.*;
import ghidra.program.model.listing.*;
import ghidra.program.model.symbol.*;
import ghidra.program.model.mem.*;
import java.io.*;
import java.util.*;

public class DataRefs extends GhidraScript {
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

    static String hex(byte[] b) { return hex(b, b.length); }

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
        out = new PrintWriter(new FileWriter(dir + "/21-datarefs-" + prog + ".txt"));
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
        SymbolTable st = currentProgram.getSymbolTable();

        List<Function> targets = new ArrayList<Function>();
        FunctionIterator fit = fm.getFunctions(true);
        while (fit.hasNext()) {
            Function f = fit.next();
            if (isTarget(f.getName())) targets.add(f);
        }
        AddressSet span = new AddressSet();
        Map<Address, String> entryName = new HashMap<Address, String>();
        for (Function f : targets) {
            span.add(f.getBody());
            entryName.put(f.getEntryPoint(), f.getName());
        }
        emit("TARGETS " + targets.size());

        // every ref FROM span to OUTSIDE span
        long nData = 0, nCode = 0;
        Set<String> seenTgt = new HashSet<String>();
        InstructionIterator insns = listing.getInstructions(span, true);
        while (insns.hasNext()) {
            Instruction ins = insns.next();
            List<Reference> refs = java.util.Arrays.asList(rm.getReferencesFrom(ins.getAddress()));
            for (Reference r : refs) {
                Address to = r.getToAddress();
                if (span.contains(to)) continue;
                Function tf = fm.getFunctionContaining(to);
                MemoryBlock blk = null;
                try { blk = mem.getBlock(to); } catch (Exception e) { }
                Symbol sym = st.getPrimarySymbol(to);
                byte[] buf = new byte[16];
                String bhex = "-";
                try {
                    int n = mem.getBytes(to, buf);
                    bhex = hex(buf, n);
                } catch (Exception e) { }
                Function ff = fm.getFunctionContaining(ins.getAddress());
                String who = (ff == null) ? "-" : ff.getName();
                boolean isCode = (tf != null);
                if (isCode) nCode++; else nData++;
                String key = to.toString();
                if (!seenTgt.contains(key)) {
                    seenTgt.add(key);
                    emit(String.format("DATAREF from=%s(%s) %s to=%s blk=%s func=%s sym=%s type=%s bytes=%s",
                        ins.getAddress(), who, ins.getMnemonicString(), to,
                        blk == null ? "-" : blk.getName(), fname(tf),
                        sym == null ? "-" : sym.getName(), r.getReferenceType(), bhex));
                }
            }
        }
        emit("DATAREF-SUMMARY uniqueTargets=" + seenTgt.size()
            + " toData=" + nData + " toCode=" + nCode);

        // TABLE-USERS: all refs to the 4 named LZMESH tables (+128B window each, deduped)
        SymbolIterator sit = st.getAllSymbols(true);
        List<Symbol> tables = new ArrayList<Symbol>();
        while (sit.hasNext()) {
            Symbol s = sit.next();
            String n = s.getName();
            if (n.contains("rep_distance") || n.contains("maxDistance")) tables.add(s);
        }
        emit("TABLES " + tables.size());
        Set<String> seenRef = new HashSet<String>();
        for (Symbol s : tables) {
            Address base = s.getAddress();
            emit("TABLE " + s.getName() + " @ " + base);
            for (int off = 0; off < 128; off++) {
                Address a;
                try { a = base.add(off); } catch (Exception e) { break; }
                List<Reference> refs = new ArrayList<Reference>();
                { ReferenceIterator _it2 = rm.getReferencesTo(a);
                  while (_it2.hasNext()) refs.add(_it2.next()); }
                for (Reference r : refs) {
                    String key = r.getFromAddress() + "->" + a;
                    if (seenRef.contains(key)) continue;
                    seenRef.add(key);
                    Function ff = fm.getFunctionContaining(r.getFromAddress());
                    boolean inSpan = span.contains(r.getFromAddress());
                    Instruction ins = listing.getInstructionAt(r.getFromAddress());
                    emit(String.format("TABLE-USER tbl=%s+%d from=%s inSpan=%b fromFunc=%s ins=%s type=%s",
                        s.getName(), off, r.getFromAddress(), inSpan, fname(ff),
                        ins == null ? "-" : (ins.getMnemonicString() + ":" + hex(ins.getBytes())),
                        r.getReferenceType()));
                }
            }
        }
        emit("DONE-DATAREFS");
    }
}
