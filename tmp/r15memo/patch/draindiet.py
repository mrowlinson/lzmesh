#!/usr/bin/env python3
# draindiet.py — skip empty t4 drains (q->n==0 => flag 1->0 only, unobservable).
# usage: cp enc.c OUT; ./this OUT
import sys

src = open(sys.argv[1]).read()
a = "            if (level == 9 && r6_t4lag\n                && r6_t4pd)"
assert src.count(a) == 1, src.count(a)
src = src.replace(a, "            if (level == 9 && r6_t4lag\n"
    "                && r6_t4pd && t4q.n != 0u /* DRAINDIET */)")
b = "            if (level == 9 && r6_t4lag)"
assert src.count(b) == 1, src.count(b)
src = src.replace(b, "            if (level == 9 && r6_t4lag\n"
    "                && t4q.n != 0u /* DRAINDIET */)")
c = "                if (!cis_rep)"
assert src.count(c) == 1, src.count(c)
src = src.replace(c, "                if (!cis_rep\n"
    "                    && t4q.n != 0u /* DRAINDIET */)")
open(sys.argv[1], "w").write(src)
print("draindiet patched OK")
