#!/usr/bin/env python3
# mk_p3.py: V0 -> P3 (ADD1 rank 3: minsize on u35_acc_flush ONLY).
# Usage: python3 mk_p3.py <v0enc> <outenc>
# P3 = __attribute__((minsize)) on lzmesh_u35_acc_flush definition. No other delta.
import sys

OLD = "static void lzmesh_u35_acc_flush(lzmesh_u35_acc *a) {"
NEW = "static void __attribute__((minsize)) lzmesh_u35_acc_flush(lzmesh_u35_acc *a) {"


def main():
    v0, out = sys.argv[1], sys.argv[2]
    src = open(v0).read()
    n = src.count(OLD)
    assert n == 1, f"OLD count={n}, want 1"
    open(out, "w").write(src.replace(OLD, NEW))
    print(f"P3-OK {v0} -> {out}")


if __name__ == "__main__":
    main()
