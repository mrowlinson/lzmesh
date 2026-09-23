// GlobDump.java — ghidra-glob: sigs, refs-to-data, tables, listing for Msh/Pal funcs.
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.*;
import ghidra.program.model.listing.*;
import ghidra.program.model.mem.*;
import ghidra.program.model.symbol.*;

import java.util.*;

public class GlobDump extends GhidraScript {
    static final String[] WANT = {
        "msh_decode_buffer", "msh_encode_buffer",
        "msh_decode_scratch_size", "msh_encode_scratch_size",
        "MshDecoderFetchStream", "MshEncoderAppendStream", "MshEncoderFlush",
        "pal_decode_buffer", "pal_encode_buffer",
        "pal_decode_scratch_size", "pal_encode_scratch_size",
        "PalDecoderFetchStream", "PalEncoderAppendStream", "PalEncoderFlush"
    };

    String hex(byte[] b) {
        StringBuilder sb = new StringBuilder();
        for (byte x : b) sb.append(String.format("%02x", x & 0xff));
        return sb.toString();
    }

    String dumpBytes(Address addr, int n) {
        try {
            Memory mem = currentProgram.getMemory();
            byte[] buf = new byte[n];
            int got = mem.getBytes(addr, buf);
            if (got <= 0) return "UNMAPPED";
            return hex(Arrays.copyOf(buf, got));
        } catch (Exception e) {
            return "ERR:" + e.getMessage();
        }
    }

    String labelAt(Address addr) {
        Symbol s = getSymbolAt(addr);
        if (s == null) return "-";
        return s.getName() + "/" + s.getSource().toString();
    }

    @Override
    public void run() throws Exception {
        for (MemoryBlock mb : currentProgram.getMemory().getBlocks()) {
            println("GLOB-BLOCK " + mb.getName() + " " + mb.getStart() + ".." + mb.getEnd()
                + " size=" + mb.getSize());
        }
        Set<String> want = new HashSet<String>(Arrays.asList(WANT));
        SymbolTable st = currentProgram.getSymbolTable();
        SymbolIterator all = st.getAllSymbols(true);
        int symCount = 0;
        while (all.hasNext()) {
            Symbol s = all.next();
            String nm = s.getName();
            if (nm.contains("Msh") || nm.contains("msh_") || nm.contains("Pal")
                    || nm.contains("pal_")) {
                symCount++;
                Data d = getDataAt(s.getAddress());
                String dt = (d == null) ? "-"
                    : (d.getDataType().toString() + ":" + d.getLength());
                println("GLOB-SYM " + s.getAddress() + " " + s.getSymbolType().toString()
                    + " " + s.getSource().toString() + " " + nm + " data=" + dt);
            }
        }
        println("GLOB-SYM-COUNT " + symCount);
        FunctionManager fm = currentProgram.getFunctionManager();
        FunctionIterator fit = fm.getFunctions(true);
        List<Function> targets = new ArrayList<Function>();
        while (fit.hasNext()) {
            Function f = fit.next();
            String n = f.getName();
            String bare = n.startsWith("_") ? n.substring(1) : n;
            if (want.contains(bare)) targets.add(f);
        }
        println("GLOB-TARGETS " + targets.size());
        for (Function f : targets) {
            Address entry = f.getEntryPoint();
            long bodyBytes = f.getBody().getNumAddresses();
            println("GLOB-FUNC " + f.getName() + " entry=" + entry + " body=" + bodyBytes);
            try {
                println("GLOB-SIG " + f.getName() + " :: " + f.getSignature(true));
            } catch (Exception e) {
                println("GLOB-SIG " + f.getName() + " ERR " + e.getMessage());
            }
            println("GLOB-RET " + f.getName() + " ret=" + f.getReturnType().getName()
                + " cc=" + f.getCallingConventionName());
            for (Parameter p : f.getParameters()) {
                println("GLOB-PARAM " + f.getName() + " " + p.getOrdinal() + " "
                    + p.getDataType().getName() + " " + p.getName()
                    + " storage=" + p.getVariableStorage().toString());
            }
            try {
                StackFrame frame = f.getStackFrame();
                if (frame != null)
                    println("GLOB-FRAME " + f.getName() + " frame=" + frame.getFrameSize()
                        + " paramsz=" + frame.getParameterSize()
                        + " localsz=" + frame.getLocalSize());
                else
                    println("GLOB-FRAME " + f.getName() + " NOFRAME");
            } catch (Exception e) {
                println("GLOB-FRAME " + f.getName() + " ERR " + e.getMessage());
            }
            try {
                for (Variable v : f.getAllVariables()) {
                    String extra = "";
                    if (v.isStackVariable()) extra = " stackoff=" + v.getStackOffset();
                    println("GLOB-VAR " + f.getName() + " " + v.getDataType().getName()
                        + " " + v.getName() + " firstuse=" + v.getFirstUseOffset() + extra
                        + " storage=" + v.getVariableStorage().toString());
                }
            } catch (Exception e) {
                println("GLOB-VAR " + f.getName() + " ERR " + e.getMessage());
            }
            Listing listing = currentProgram.getListing();
            InstructionIterator insns = listing.getInstructions(f.getBody(), true);
            long icount = 0;
            Set<String> seenRef = new HashSet<String>();
            while (insns.hasNext()) {
                Instruction ins = insns.next();
                icount++;
                StringBuilder ops = new StringBuilder();
                for (int i = 0; i < ins.getNumOperands(); i++) {
                    if (i > 0) ops.append(", ");
                    try {
                        ops.append(ins.getDefaultOperandRepresentation(i));
                    } catch (Exception e) {
                        ops.append("?");
                    }
                }
                println("GLOB-INSN " + f.getName() + " " + ins.getAddress() + " "
                    + hex(ins.getBytes()) + " " + ins.getMnemonicString() + " " + ops);
                Reference[] refs = ins.getReferencesFrom();
                for (Reference r : refs) {
                    Address to = r.getToAddress();
                    String key = ins.getAddress() + "->" + to;
                    if (!seenRef.add(key)) continue;
                    println("GLOB-REF " + f.getName() + " " + ins.getAddress() + " -> " + to
                        + " " + r.getReferenceType().getName() + " label=" + labelAt(to)
                        + " bytes16=" + dumpBytes(to, 16));
                }
            }
            println("GLOB-ICOUNT " + f.getName() + " " + icount);
        }
        SymbolIterator all2 = st.getAllSymbols(true);
        while (all2.hasNext()) {
            Symbol s = all2.next();
            String nm = s.getName();
            if ((nm.contains("rep_distance") || nm.contains("maxDistance"))
                    && (nm.contains("Msh") || nm.contains("Pal"))) {
                println("GLOB-TABLE " + nm + " @ " + s.getAddress()
                    + " hex128=" + dumpBytes(s.getAddress(), 128));
            }
        }
        println("GLOB-DONE");
    }
}
