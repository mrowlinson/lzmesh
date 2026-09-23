#!/usr/bin/env python3
# u34 e5-input reconstruct (GAPLOG-pack9 filed parse ONLY):
# A=01..07 x10 ++ B=01..2C x10 (p1=7/a=10, p2=44/b=10, ds=510).
U34 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/u34"
A = bytes(range(1, 8)) * 10
B = bytes(range(1, 45)) * 10
s = A + B
assert len(s) == 510
# cross-checks from filed parse text
assert s[7:77] == s[0:70]      # d7/ml70
assert s[70:77] == bytes(range(1, 8))  # extends 7B into B
assert s[77:114] == bytes(range(8, 45))  # t1 37 lits 08..2C
assert s[114:510] == s[70:466]  # d44/ml396
open(f"{U34}/vec_e5r.bin", "wb").write(s)
print("e5r: n=510 reconstruct-OK")
