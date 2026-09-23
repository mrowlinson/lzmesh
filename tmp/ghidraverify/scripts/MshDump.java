import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.AddressSetView;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionIterator;
import ghidra.program.model.listing.Instruction;
import ghidra.program.model.listing.InstructionIterator;
import ghidra.program.model.symbol.Symbol;
import ghidra.program.model.symbol.SymbolIterator;
import java.io.FileWriter;
import java.io.PrintWriter;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

public class MshDump extends GhidraScript {
    PrintWriter out;

    void w(String s) throws Exception {
        out.println(s);
        println(s);
    }

    boolean isMsh(String n) {
        return n.contains("Msh") || n.contains("msh_");
    }

    String hexbytes(Instruction ins) {
        try {
            byte[] b = ins.getBytes();
            StringBuilder sb = new StringBuilder();
            for (byte x : b) {
                sb.append(String.format("%02x", x & 0xff));
            }
            return sb.toString();
        }
        catch (Exception e) {
            return "?";
        }
    }

    int countInsns(AddressSetView body) {
        int n = 0;
        InstructionIterator it = currentProgram.getListing().getInstructions(body, true);
        while (it.hasNext()) {
            it.next();
            n++;
        }
        return n;
    }

    @Override
    public void run() throws Exception {
        out = new PrintWriter(new FileWriter(
            "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ghidraverify/11-ghidra-mshdump.txt"));

        w("PROG name=" + currentProgram.getName() + " lang=" + currentProgram.getLanguageID() +
            " compiler=" + currentProgram.getCompilerSpec().getCompilerSpecID() + " imagebase=" +
            currentProgram.getImageBase() + " min=" + currentProgram.getMinAddress() + " max=" +
            currentProgram.getMaxAddress());

        List<Function> allfuncs = new ArrayList<Function>();
        FunctionIterator fit = currentProgram.getFunctionManager().getFunctions(true);
        while (fit.hasNext()) {
            allfuncs.add(fit.next());
        }
        w("FUNC-TOTAL " + allfuncs.size());

        List<Function> msh = new ArrayList<Function>();
        for (Function f : allfuncs) {
            if (isMsh(f.getName())) {
                msh.add(f);
            }
        }
        Collections.sort(msh, new Comparator<Function>() {
            public int compare(Function a, Function b) {
                return Long.compare(a.getEntryPoint().getOffset(), b.getEntryPoint().getOffset());
            }
        });
        w("MSH-NAMED-COUNT " + msh.size());

        long spanLo = Long.MAX_VALUE, spanHi = Long.MIN_VALUE;
        long totBody = 0, totIns = 0;
        for (Function f : msh) {
            AddressSetView body = f.getBody();
            int nins = countInsns(body);
            long nb = body.getNumAddresses();
            totBody += nb;
            totIns += nins;
            long eo = f.getEntryPoint().getOffset();
            if (eo < spanLo) {
                spanLo = eo;
            }
            long be = body.getMaxAddress().getOffset();
            if (be > spanHi) {
                spanHi = be;
            }
            w("MSH-FUNC name=" + f.getName() + " entry=" + f.getEntryPoint() + " bodybytes=" + nb +
                " bodymin=" + body.getMinAddress() + " bodymax=" + body.getMaxAddress() +
                " insns=" + nins + " thunk=" + f.isThunk() + " external=" + f.isExternal());
        }
        w("MSH-TOTALS bodybytes=" + totBody + " insns=" + totIns + " span=" +
            Long.toHexString(spanLo) + ".." + Long.toHexString(spanHi));

        w("--- IN-SPAN NON-MSH FUNCS ---");
        int extras = 0;
        for (Function f : allfuncs) {
            long eo = f.getEntryPoint().getOffset();
            if (eo >= spanLo && eo <= spanHi && !isMsh(f.getName())) {
                AddressSetView body = f.getBody();
                w("EXTRA name=" + f.getName() + " entry=" + f.getEntryPoint() + " bodybytes=" +
                    body.getNumAddresses() + " bodymin=" + body.getMinAddress() + " bodymax=" +
                    body.getMaxAddress() + " insns=" + countInsns(body) + " thunk=" + f.isThunk());
                extras++;
            }
        }
        w("EXTRA-COUNT " + extras);

        w("--- MSH SYMBOLS (all types) ---");
        SymbolIterator sit = currentProgram.getSymbolTable().getAllSymbols(true);
        int nsym = 0;
        while (sit.hasNext()) {
            Symbol s = sit.next();
            if (isMsh(s.getName())) {
                w("MSH-SYM name=" + s.getName() + " addr=" + s.getAddress() + " type=" +
                    s.getSymbolType() + " src=" + s.getSource());
                nsym++;
            }
        }
        w("MSH-SYM-COUNT " + nsym);

        String[] VEC = { ".8b", ".16b", ".4h", ".8h", ".2s", ".4s", ".1d", ".2d", ".1q" };
        w("--- MNEMONIC CENSUS PER MSH FUNC ---");
        for (Function f : msh) {
            Map<String, Integer> hist = new TreeMap<String, Integer>();
            List<String[]> vec = new ArrayList<String[]>();
            InstructionIterator it2 =
                currentProgram.getListing().getInstructions(f.getBody(), true);
            int total = 0;
            while (it2.hasNext()) {
                Instruction ins = it2.next();
                total++;
                String m = ins.getMnemonicString().toLowerCase();
                hist.put(m, hist.containsKey(m) ? hist.get(m) + 1 : 1);
                String txt = ins.toString();
                String low = txt.toLowerCase();
                boolean isvec = false;
                for (String v : VEC) {
                    if (low.contains(v)) {
                        isvec = true;
                        break;
                    }
                }
                boolean isfp = m.startsWith("f") || m.equals("ld1") || m.equals("st1") ||
                    m.equals("ld2") || m.equals("st2") || m.equals("ld3") || m.equals("st3") ||
                    m.equals("ld4") || m.equals("st4") || m.equals("dup") || m.equals("tbl") ||
                    m.equals("tbx") || m.equals("mov") || m.equals("aesd") || m.equals("aese") ||
                    m.equals("aesimc") || m.equals("aesmc");
                if (isvec || isfp) {
                    StringBuilder regop = new StringBuilder();
                    try {
                        for (int opi = 0; opi < ins.getNumOperands(); opi++) {
                            regop.append(" |");
                            regop.append(Arrays.toString(ins.getOpObjects(opi)));
                        }
                    }
                    catch (Exception e) {
                        regop.append(" |?");
                    }
                    vec.add(new String[] { ins.getAddress().toString(), hexbytes(ins), txt,
                        regop.toString() });
                }
            }
            w("CENSUS " + f.getName() + " distinct=" + hist.size() + " total=" + total);
            for (Map.Entry<String, Integer> e : hist.entrySet()) {
                w("  MN " + e.getKey() + " " + e.getValue());
            }
            w("VECDETAIL " + f.getName() + " count=" + vec.size());
            for (String[] v : vec) {
                w("  V " + v[0] + " " + v[1] + " " + v[2] + v[3]);
            }
        }

        out.close();
        println("WROTE mshdump");
    }
}
