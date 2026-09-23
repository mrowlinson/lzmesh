// EncDecomp.java — Ghidra headless post-script (own creation, ghidra-enc track).
// Args: <outfile> <funcname> [funcname...]
// Decompiles each named function; writes signature, locals, pseudo-C.
import ghidra.app.script.GhidraScript;
import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileResults;
import ghidra.program.model.listing.*;
import ghidra.program.model.symbol.*;
import ghidra.program.model.pcode.HighFunction;
import ghidra.program.model.pcode.HighSymbol;
import java.io.PrintWriter;
import java.io.File;
import java.util.*;

public class EncDecomp extends GhidraScript {
    @Override
    public void run() throws Exception {
        String[] args = getScriptArgs();
        if (args.length < 2) { println("EncDecomp: need <outfile> <func>..."); return; }
        PrintWriter w = new PrintWriter(new File(args[0]));
        DecompInterface di = new DecompInterface();
        try {
            di.openProgram(currentProgram);
            FunctionManager fm = currentProgram.getFunctionManager();
            for (int k = 1; k < args.length; k++) {
                List<Function> fs = new ArrayList<Function>();
                FunctionIterator allf = fm.getFunctions(true);
                while (allf.hasNext()) { Function cf = allf.next(); if (cf.getName().equals(args[k])) fs.add(cf); }
                if (fs.isEmpty()) { w.println("# NOFUNC " + args[k]); continue; }
                for (Function f : fs) {
                    w.println("## DECOMP " + f.getName() + " entry=" + f.getEntryPoint());
                    w.println("# sig=" + f.getSignature());
                    w.println("# params:");
                    for (Parameter p : f.getParameters())
                        w.println("#   " + p.getDataType().getName() + " " + p.getName() + " @" + p.getVariableStorage());
                    DecompileResults res = di.decompileFunction(f, 120, monitor);
                    if (res == null || !res.decompileCompleted()) {
                        w.println("# DECOMPILE-FAILED " + f.getName()
                            + (res == null ? " null" : " " + res.getErrorMessage()));
                        continue;
                    }
                    HighFunction hf = res.getHighFunction();
                    w.println("# locals:");
                    Iterator<HighSymbol> hs = hf.getLocalSymbolMap().getSymbols();
                    while (hs.hasNext()) {
                        HighSymbol s = hs.next();
                        w.println("#   " + s.getDataType().getName() + " " + s.getName()
                            + " @" + s.getStorage());
                    }
                    w.println("## C-BEGIN " + f.getName());
                    w.println(res.getDecompiledFunction().getC());
                    w.println("## C-END " + f.getName());
                }
            }
            w.println("# done");
        } finally {
            w.close();
            di.dispose();
        }
        println("EncDecomp wrote " + args[0]);
    }
}
