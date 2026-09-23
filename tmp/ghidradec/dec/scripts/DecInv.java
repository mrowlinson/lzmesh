import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.*;
import java.io.*;

public class DecInv extends GhidraScript {
	@Override
	public void run() throws Exception {
		String[] a = getScriptArgs();
		String out = a.length > 0 ? a[0] : "/tmp/decinv.txt";
		PrintWriter w = new PrintWriter(new FileWriter(out));
		FunctionManager fm = currentProgram.getFunctionManager();
		Listing listing = currentProgram.getListing();
		int total = 0;
		FunctionIterator it = fm.getFunctions(true);
		while (it.hasNext()) {
			Function f = it.next();
			int nins = 0;
			try {
				InstructionIterator ins = listing.getInstructions(f.getBody(), true);
				while (ins.hasNext()) {
					ins.next();
					nins++;
				}
			}
			catch (Exception e) {
				nins = -1;
			}
			w.printf("%s %-40s body=%s..%s naddr=%d nins=%d thunk=%b ext=%b%n",
				f.getEntryPoint(), f.getName(), f.getBody().getMinAddress(),
				f.getBody().getMaxAddress(), f.getBody().getNumAddresses(), nins,
				f.isThunk(), f.isExternal());
			total++;
		}
		w.close();
		println("DECINV-TOTAL " + total);
	}
}
