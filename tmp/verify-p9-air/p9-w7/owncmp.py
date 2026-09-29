import importlib.util, statistics
spec = importlib.util.spec_from_file_location("cmp", "port-base/bench/cmp.py")
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
import sys
base, _ = c.load(sys.argv[1]); opt, _ = c.load(sys.argv[2])
for corp in ("ownedheavy.bin",):
    for op in ("enc", "dec"):
        print(f"--- {corp} {op} ---")
        for lv in (0, 1, 5, 9):
            b, o = base.get((corp, lv, op), []), opt.get((corp, lv, op), [])
            if not b or not o: print("  L%d: missing" % lv); continue
            bv = [m for _, m in b]; ov = [m for _, m in o]
            mb, mo = statistics.median(bv), statistics.median(ov)
            s = c.separated(bv, ov)
            v = ("SEPARATED(opt %s)" % ("faster" if s > 0 else "slower")) if s != 0 else ("OVERLAP" + (f" suspect-{x}" if (x := c.suspect_run(b, o)) else ""))
            print(f"  L{lv}: base {mb:.2f} ({c.q(bv,.1):.2f}-{c.q(bv,.9):.2f}) opt {mo:.2f} ({c.q(ov,.1):.2f}-{c.q(ov,.9):.2f}) uplift {(mo-mb)/mb*100:+.1f}% n={len(b)}/{len(o)} {v}")
