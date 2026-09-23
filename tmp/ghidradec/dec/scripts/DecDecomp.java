import ghidra.app.script.GhidraScript;
import ghidra.app.decompiler.*;
import ghidra.program.model.listing.*;
import java.io.*;

public class DecDecomp extends GhidraScript {
	@Override
	public void run() throws Exception {
		String[] a = getScriptArgs();
		if (a.length < 2) {
			println("usage: DecDecomp <outfile> <funcname...>");
			return;
		}
		String out = a[0];
		PrintWriter w = new PrintWriter(new FileWriter(out));
		FunctionManager fm = currentProgram.getFunctionManager();
		DecompInterface d = new DecompInterface();
		d.openProgram(currentProgram);
		for (int i = 1; i < a.length; i++) {
			String want = a[i];
			FunctionIterator it = fm.getFunctions(true);
			boolean found = false;
			while (it.hasNext()) {
				Function f = it.next();
				if (!f.getName().equals(want))
					continue;
				found = true;
				w.printf("===== DECOMP %s %s =====%n", f.getName(), f.getEntryPoint());
				try {
					DecompileResults r = d.decompileFunction(f, 120, monitor);
					if (r != null && r.decompileCompleted())
						w.println(r.getDecompiledFunction().getC());
					else
						w.println("DECOMP-FAILED " + want);
				}
				catch (Exception e) {
					w.println("DECOMP-EXC " + want + " " + e);
				}
			}
			if (!found)
				w.printf("MISS %s%n", want);
		}
		d.dispose();
		w.close();
		println("DECDECOMP-DONE " + out);
	}
}
