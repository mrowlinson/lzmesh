// EncInventory.java — Ghidra headless post-script (own creation, ghidra-enc track).
// Args: <outfile>
// Dumps: program info, full function inventory, Msh/Pal subset detail,
// non-function Msh/Pal labels, in-span extras, encoder call graph.
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.*;
import ghidra.program.model.symbol.*;
import ghidra.program.model.address.*;
import java.io.PrintWriter;
import java.io.File;
import java.util.*;

public class EncInventory extends GhidraScript {
    @Override
    public void run() throws Exception {
        String[] args = getScriptArgs();
        String out = args.length > 0 ? args[0] : "enc-inventory.txt";
        PrintWriter w = new PrintWriter(new File(out));
        try {
            Listing listing = currentProgram.getListing();
            FunctionManager fm = currentProgram.getFunctionManager();
            SymbolTable st = currentProgram.getSymbolTable();
            w.println("# EncInventory program=" + currentProgram.getName()
                + " lang=" + currentProgram.getLanguageID()
                + " imagebase=" + currentProgram.getImageBase());
            List<Function> all = new ArrayList<Function>();
            FunctionIterator fit = fm.getFunctions(true);
            while (fit.hasNext()) all.add(fit.next());
            w.println("# total_functions=" + all.size());
            // full inventory
            w.println("## ALL-FUNCS name entry end bodysz source");
            for (Function f : all) {
                Address e = f.getEntryPoint();
                Address m = f.getBody().getMaxAddress();
                long n = f.getBody().getNumAddresses();
                w.println("FUNC " + f.getName() + " " + e + " " + m + " " + n
                    + " " + f.getSymbol().getSource());
            }
            // Msh/Pal subset detail
            w.println("## MSH-FUNCS name entry end bodysz insns callsites callees");
            List<Function> msh = new ArrayList<Function>();
            for (Function f : all) {
                String n = f.getName();
                if (n.contains("Msh") || n.contains("msh_") || n.contains("Pal") || n.contains("pal_"))
                    msh.add(f);
            }
            Address lo = null, hi = null;
            for (Function f : msh) {
                Address e = f.getEntryPoint();
                if (lo == null || e.compareTo(lo) < 0) lo = e;
                Address m = f.getBody().getMaxAddress();
                if (hi == null || m.compareTo(hi) > 0) hi = m;
            }
            long totB = 0; int totI = 0;
            for (Function f : msh) {
                int ni = 0;
                InstructionIterator ii = listing.getInstructions(f.getBody(), true);
                while (ii.hasNext()) { ii.next(); ni++; }
                long nb = f.getBody().getNumAddresses();
                totB += nb; totI += ni;
                Set<Function> callees = f.getCalledFunctions(monitor);
                StringBuilder cb = new StringBuilder();
                for (Function c : callees) cb.append(c.getName()).append("@").append(c.getEntryPoint()).append(";");
                w.println("MSH " + f.getName() + " " + f.getEntryPoint() + " "
                    + f.getBody().getMaxAddress() + " " + nb + " " + ni
                    + " src=" + f.getSymbol().getSource() + " callees=[" + cb + "]");
            }
            w.println("# msh_totals funcs=" + msh.size() + " bytes=" + totB + " insns=" + totI
                + " span=" + lo + ".." + hi);
            // in-span extras: functions inside msh span but not msh-named
            w.println("## IN-SPAN-EXTRAS");
            int extra = 0;
            if (lo != null) {
                AddressSet span = new AddressSet(lo, hi);
                for (Function f : all) {
                    String n = f.getName();
                    if (n.contains("Msh") || n.contains("msh_") || n.contains("Pal") || n.contains("pal_")) continue;
                    if (span.contains(f.getEntryPoint())) {
                        w.println("EXTRA " + f.getName() + " " + f.getEntryPoint()
                            + " " + f.getBody().getNumAddresses() + " " + f.getSymbol().getSource());
                        extra++;
                    }
                }
            }
            w.println("# extra_count=" + extra);
            // non-function Msh/Pal labels (data)
            w.println("## MSH-LABELS name addr type source");
            SymbolIterator sit = st.getAllSymbols(true);
            while (sit.hasNext()) {
                Symbol s = sit.next();
                String n = s.getName();
                if (!(n.contains("Msh") || n.contains("msh_") || n.contains("Pal") || n.contains("pal_"))) continue;
                if (s.getSymbolType() == SymbolType.FUNCTION) continue;
                w.println("LABEL " + n + " " + s.getAddress() + " " + s.getSymbolType() + " " + s.getSource());
            }
            // encoder callers (who calls encoder funcs)
            w.println("## ENCODER-CALLERS func caller@addr");
            for (Function f : msh) {
                String n = f.getName();
                if (!(n.contains("Encoder") || n.contains("encode"))) continue;
                Set<Function> callers = f.getCallingFunctions(monitor);
                for (Function c : callers)
                    w.println("CALLER " + n + " " + c.getName() + "@" + c.getEntryPoint());
            }
            w.println("# done");
        } finally {
            w.close();
        }
        println("EncInventory wrote " + out);
    }
}
