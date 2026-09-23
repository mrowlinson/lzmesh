// DumpMsh.java — Ghidra headless post-script. own file.
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionIterator;
import java.io.FileWriter;

public class DumpMsh extends GhidraScript {
    @Override
    public void run() throws Exception {
        FileWriter out = new FileWriter(
            "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/decompcov3/ghidra-msh.txt");
        FunctionIterator it = currentProgram.getFunctionManager().getFunctions(true);
        int total = 0, msh = 0;
        long mshBytes = 0;
        StringBuilder sb = new StringBuilder();
        while (it.hasNext()) {
            Function f = it.next();
            total++;
            String name = f.getName();
            if (name.contains("Msh") || name.contains("msh_")) {
                long sz = f.getBody().getNumAddresses();
                sb.append(f.getEntryPoint() + " " + name + " size=" + sz + "\n");
                msh++;
                mshBytes += sz;
            }
        }
        out.write(sb.toString());
        out.write("GHIDRA_TOTAL_FUNCS=" + total + " MSH_FUNCS=" + msh + " MSH_BYTES=" + mshBytes + "\n");
        out.close();
        println("DumpMsh done total=" + total + " msh=" + msh);
    }
}
