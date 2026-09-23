// EncList.java — Ghidra headless post-script (own creation, ghidra-enc track).
// Args: <outfile> <funcname> [funcname...]
// Dumps per-function instruction listing (addr, bytes, text) + basic-block map.
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.*;
import ghidra.program.model.symbol.*;
import ghidra.program.model.address.*;
import ghidra.program.model.block.*;
import java.io.PrintWriter;
import java.io.File;
import java.util.*;

public class EncList extends GhidraScript {
    static String hex(byte[] b) {
        StringBuilder s = new StringBuilder();
        for (byte x : b) s.append(String.format("%02x", x & 0xff));
        return s.toString();
    }
    @Override
    public void run() throws Exception {
        String[] args = getScriptArgs();
        if (args.length < 2) { println("EncList: need <outfile> <func>..."); return; }
        PrintWriter w = new PrintWriter(new File(args[0]));
        try {
            Listing listing = currentProgram.getListing();
            FunctionManager fm = currentProgram.getFunctionManager();
            BasicBlockModel bbm = new BasicBlockModel(currentProgram);
            for (int k = 1; k < args.length; k++) {
                List<Function> fs = new ArrayList<Function>();
                FunctionIterator allf = fm.getFunctions(true);
                while (allf.hasNext()) { Function cf = allf.next(); if (cf.getName().equals(args[k])) fs.add(cf); }
                if (fs.isEmpty()) { w.println("# NOFUNC " + args[k]); continue; }
                for (Function f : fs) {
                    w.println("## FUNC " + f.getName() + " entry=" + f.getEntryPoint()
                        + " end=" + f.getBody().getMaxAddress()
                        + " bytes=" + f.getBody().getNumAddresses()
                        + " src=" + f.getSymbol().getSource());
                    int n = 0;
                    InstructionIterator ii = listing.getInstructions(f.getBody(), true);
                    while (ii.hasNext()) {
                        Instruction ins = ii.next();
                        w.println("I " + ins.getAddress() + " " + hex(ins.getBytes()) + " " + ins.toString());
                        n++;
                    }
                    w.println("# insns=" + n);
                    w.println("## BLOCKS func=" + f.getName());
                    CodeBlockIterator cb = bbm.getCodeBlocksContaining(f.getBody(), monitor);
                    int nb = 0;
                    while (cb.hasNext()) {
                        CodeBlock b = cb.next();
                        StringBuilder d = new StringBuilder();
                        CodeBlockReferenceIterator dr = b.getDestinations(monitor);
                        while (dr.hasNext()) {
                            CodeBlockReference r = dr.next();
                            d.append(r.getDestinationBlock().getMinAddress())
                             .append("(").append(r.getFlowType()).append(");");
                        }
                        w.println("B " + b.getName() + " " + b.getMinAddress() + ".." + b.getMaxAddress()
                            + " nops=" + b.getNumAddresses() + " dst=[" + d + "]");
                        nb++;
                    }
                    w.println("# blocks=" + nb);
                }
            }
            w.println("# done");
        } finally {
            w.close();
        }
        println("EncList wrote " + args[0]);
    }
}
