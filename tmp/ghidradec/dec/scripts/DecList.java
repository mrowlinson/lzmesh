import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.*;
import java.io.*;

public class DecList extends GhidraScript {
	static String hex(byte[] b) {
		StringBuilder s = new StringBuilder();
		for (byte x : b)
			s.append(String.format("%02x", x & 0xff));
		return s.toString();
	}

	@Override
	public void run() throws Exception {
		String[] a = getScriptArgs();
		if (a.length < 2) {
			println("usage: DecList <outfile> <funcname...>");
			return;
		}
		String out = a[0];
		PrintWriter w = new PrintWriter(new FileWriter(out));
		FunctionManager fm = currentProgram.getFunctionManager();
		Listing listing = currentProgram.getListing();
		for (int i = 1; i < a.length; i++) {
			String want = a[i];
			FunctionIterator it = fm.getFunctions(true);
			boolean found = false;
			while (it.hasNext()) {
				Function f = it.next();
				if (!f.getName().equals(want))
					continue;
				found = true;
				w.printf("FUNC %s %s body=%s..%s naddr=%d%n", f.getName(),
					f.getEntryPoint(), f.getBody().getMinAddress(),
					f.getBody().getMaxAddress(), f.getBody().getNumAddresses());
				InstructionIterator ins = listing.getInstructions(f.getBody(), true);
				while (ins.hasNext()) {
					Instruction c = ins.next();
					w.printf("I %s %s %s%n", c.getAddress(), hex(c.getBytes()),
						c.toString());
				}
			}
			if (!found)
				w.printf("MISS %s%n", want);
		}
		w.close();
		println("DECLIST-DONE " + out);
	}
}
