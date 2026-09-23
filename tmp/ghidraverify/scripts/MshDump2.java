import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.AddressSetView;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionIterator;
import ghidra.program.model.listing.Instruction;
import ghidra.program.model.listing.InstructionIterator;
import java.io.FileWriter;
import java.io.PrintWriter;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;

public class MshDump2 extends GhidraScript {
    PrintWriter out;
    PrintWriter lst;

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
            "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ghidraverify/13-ghidra-mshdump2.txt"));
        lst = new PrintWriter(new FileWriter(
            "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ghidraverify/14-ghidra-msh-listing.txt"));

        List<Function> allfuncs = new ArrayList<Function>();
        FunctionIterator fit = currentProgram.getFunctionManager().getFunctions(true);
        while (fit.hasNext()) {
            allfuncs.add(fit.next());
        }
        w("FUNC-TOTAL " + allfuncs.size());

        List<Function> msh = new ArrayList<Function>();
        List<Function> zerofunc = new ArrayList<Function>();
        for (Function f : allfuncs) {
            if (isMsh(f.getName())) {
                if (countInsns(f.getBody()) == 0) {
                    zerofunc.add(f);
                }
                else {
                    msh.add(f);
                }
            }
        }
        Collections.sort(msh, new Comparator<Function>() {
            public int compare(Function a, Function b) {
                return Long.compare(a.getEntryPoint().getOffset(), b.getEntryPoint().getOffset());
            }
        });
        w("MSH-CODE-COUNT " + msh.size());
        for (Function f : zerofunc) {
            w("ZEROFUNC name=" + f.getName() + " entry=" + f.getEntryPoint() + " bodybytes=" +
                f.getBody().getNumAddresses() + " src=ANALYSIS-MISFIRE-ON-DATA-LABEL");
        }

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
                " bodymax=" + body.getMaxAddress() + " insns=" + nins);
        }
        w("MSH-TOTALS bodybytes=" + totBody + " insns=" + totIns + " span=" +
            Long.toHexString(spanLo) + ".." + Long.toHexString(spanHi));

        w("--- IN-SPAN NON-MSH FUNCS (true code span) ---");
        int extras = 0;
        for (Function f : allfuncs) {
            long eo = f.getEntryPoint().getOffset();
            if (eo >= spanLo && eo <= spanHi && !isMsh(f.getName())) {
                AddressSetView body = f.getBody();
                w("EXTRA name=" + f.getName() + " entry=" + f.getEntryPoint() + " bodybytes=" +
                    body.getNumAddresses() + " bodymax=" + body.getMaxAddress() + " insns=" +
                    countInsns(body) + " thunk=" + f.isThunk());
                extras++;
            }
        }
        w("EXTRA-COUNT " + extras);

        w("--- FULL LISTING PER MSH FUNC -> 14 ---");
        for (Function f : msh) {
            lst.println("FUNC " + f.getName() + " " + f.getEntryPoint());
            InstructionIterator it2 =
                currentProgram.getListing().getInstructions(f.getBody(), true);
            while (it2.hasNext()) {
                Instruction ins = it2.next();
                lst.println("  I " + ins.getAddress() + " " + hexbytes(ins) + " " + ins.toString());
            }
        }
        lst.close();

        // gap check: any undefined bytes inside span?
        w("--- UNDEFINED-BYTE GAPS IN SPAN ---");
        ghidra.program.model.address.Address lo =
            currentProgram.getAddressFactory().getDefaultAddressSpace().getAddress(spanLo);
        ghidra.program.model.address.Address hi =
            currentProgram.getAddressFactory().getDefaultAddressSpace().getAddress(spanHi);
        ghidra.program.model.address.AddressRange rng =
            new ghidra.program.model.address.AddressRangeImpl(lo, hi);
        ghidra.program.model.address.AddressSetView spanSet =
            new ghidra.program.model.address.AddressSet(rng);
        long undefBytes = 0;
        ghidra.program.model.address.AddressIterator ait = spanSet.getAddresses(true);
        while (ait.hasNext()) {
            ghidra.program.model.address.Address a = ait.next();
            if (currentProgram.getListing().getInstructionAt(a) == null &&
                currentProgram.getListing().getDefinedDataAt(a) == null) {
                undefBytes++;
                if (undefBytes < 20) {
                    w("UNDEF " + a);
                }
            }
        }
        w("UNDEF-BYTES-IN-SPAN " + undefBytes);

        out.close();
        println("WROTE mshdump2");
    }
}
