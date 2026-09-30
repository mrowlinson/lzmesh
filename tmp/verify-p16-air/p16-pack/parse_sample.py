#!/usr/bin/env python3
"""Parse sample(1) call-graph output into flat per-function self/total tables."""
import re
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SAMP = os.environ.get("SAMPLE_OUT", os.path.join(HERE, "samples"))

NODE_RE = re.compile(r"^( *)(?:(.*?))?(\d+) (\S.*?)  \(in ([^)]+)\)(.*)$")


def parse(path):
    total = 0
    # stack of [depth, count, func, binary]
    stack = []
    agg = {}  # (func, binary) -> [self, total, pcs Counter-ish dict]
    with open(path) as f:
        in_graph = False
        for line in f:
            line = line.rstrip("\n")
            if line == "Call graph:":
                in_graph = True
                continue
            if not in_graph:
                continue
            if not line.strip() or line.startswith("Binary Images"):
                break
            m = NODE_RE.match(line)
            if not m:
                continue
            indent, markers, count, func, binary, rest = m.groups()
            count = int(count)
            indent = len(indent)
            if func.startswith("Thread_"):
                depth = 0
                total = count
                stack = [[depth, count, func, binary]]
                continue
            if indent < 10:
                depth = (indent - 4) // 2
            else:
                depth = 3 + len(markers or "") // 2
            while stack and stack[-1][0] >= depth:
                # pop completed node, attribute self
                d, c, f_, b_ = stack.pop()
                kids = getattr(parse, "_kids", None)
                # self computed at pop time via children sums tracked separately
                key = (f_, b_)
                # children sums: we stored accumulated child counts in node[4]
                selfc = c - stack_pop_kids.pop(id(stack_pop_nodes.pop()), 0) if False else None
                raise AssertionError("unreachable")
            stack.append([depth, count, func, binary])
    return agg, total


# Simpler correct approach: build explicit tree first, then aggregate.
class Node:
    __slots__ = ("count", "func", "binary", "rest", "kids")

    def __init__(self, count, func, binary, rest):
        self.count = count
        self.func = func
        self.binary = binary
        self.rest = rest
        self.kids = []


def parse2(path):
    root = None
    stack = []  # (depth, node)
    total = 0
    with open(path) as f:
        in_graph = False
        for line in f:
            line = line.rstrip("\n")
            if line == "Call graph:":
                in_graph = True
                continue
            if not in_graph:
                continue
            if not line.strip():
                continue
            if line.startswith("Binary Images") or line.startswith("Model:"):
                break
            tm = re.match(r"^(\s*)(\d+) (Thread_\S+)", line)
            if tm:
                count = int(tm.group(2))
                node = Node(count, tm.group(3), "", "")
                root = node
                total = count
                stack = [(0, node)]
                continue
            m = NODE_RE.match(line)
            if not m:
                continue
            indent, markers, count, func, binary, rest = m.groups()
            count = int(count)
            indent = len(indent)
            if root is None:
                continue
            depth = (indent - 4) // 2 + len(markers or "") // 2
            node = Node(count, func, binary, rest)
            while stack and stack[-1][0] >= depth:
                stack.pop()
            stack[-1][1].kids.append(node)
            stack.append((depth, node))
    agg = {}

    def walk(n):
        kid_sum = sum(k.count for k in n.kids)
        selfc = n.count - kid_sum
        if selfc < 0:
            selfc = 0  # sampling artifacts
        key = (n.func, n.binary)
        a = agg.setdefault(key, [0, 0, {}, {}])
        a[0] += selfc
        a[1] += n.count
        # record hot PCs: rest like " + 2612  [0x100a034d4]  lzmesh_enc.c:123"
        pm = re.search(r"\+\s*(\d+)\s+\[(0x[0-9a-fA-F]+)\](?:\s+(\S+))?", n.rest or "")
        if pm:
            off = int(pm.group(1))
            src = pm.group(3) or ""
            if "???" not in n.func:
                d = a[2]
                k = (off, src)
                d[k] = d.get(k, 0) + selfc
        # top child calls of this node
        for k in n.kids:
            ck = (k.func, k.binary)
            a[3][ck] = a[3].get(ck, 0) + k.count
            walk(k)

    walk(root)
    return agg, total


def report(tag):
    agg, total = parse2(os.path.join(SAMP, tag + ".sample"))
    rows = sorted(agg.items(), key=lambda kv: -kv[1][0])
    print(f"===== {tag} (total={total}) =====")
    print(f"{'self%':>6} {'tot%':>6} {'self':>7} {'total':>7}  func (binary)")
    for (func, binary), (selfc, tot, pcs, kids) in rows[:25]:
        if selfc <= 0 and tot / total < 0.005:
            continue
        b = binary if binary.startswith("prof_harness") else binary
        if b.startswith("prof_harness"):
            b = "port"
        top = sorted(pcs.items(), key=lambda kv: -kv[1])[:3]
        top_pc = " ".join(f"{src or '+'+str(off)}:{c}" for (off, src), c in top if c > 0)
        print(f"{100*selfc/total:6.1f} {100*tot/total:6.1f} {selfc:7d} {tot:7d}  {func} ({b}) {top_pc}")
        if tot / total >= 0.05 and kids:
            tk = sorted(kids.items(), key=lambda kv: -kv[1])[:4]
            print("        kids: " + ", ".join(f"{f}({100*c/total:.1f}%)" for (f, _), c in tk))
    print()
    return agg, total


if __name__ == "__main__":
    tags = sys.argv[1:] or [
        "enc-e09-s21-alphabet", "enc-e09-g4-textlike", "enc-e09-g1-sparse",
        "enc-e05-s21-alphabet", "enc-e01-s22-alphabet", "enc-e00-s24-alphabet",
        "dec-e09-s21-alphabet", "dec-e09-g4-textlike", "dec-e09-g1-sparse",
        "dec-e01-s22-alphabet", "dec-e00-s24-alphabet", "dec-e05-s21-alphabet",
    ]
    for t in tags:
        report(t)
