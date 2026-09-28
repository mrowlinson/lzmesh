#!/usr/bin/env python3
"""line_hotspots.py — aggregate sample(1) SELF samples per (func, file:line).

Builds on tmp/p1-profile/parse_sample.py parse2 tree (same as P1 medians):
self(node) = count - sum(child counts), attributed to the node's own
(func, file:line). Handles collapsed multi-offset DWARF nodes that
parse_sample.report() skips. Lines pass (full-DWARF binary) only.
Usage: python3 line_hotspots.py <sampledir> [tags...]
"""
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "p1-profile"))
from parse_sample import parse2, Node  # noqa: E402

SRC_RE = re.compile(r"(\S+\.c:\d+)")

# Rebuild tree with rest kept (parse2 drops it); replicate its parsing.
import parse_sample as ps  # noqa: E402


def build_tree(path):
    root = None
    stack = []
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
                node = Node(int(tm.group(2)), tm.group(3), "", "")
                root = node
                total = node.count
                stack = [(0, node)]
                continue
            m = ps.NODE_RE.match(line)
            if not m:
                continue
            indent, markers, count, func, binary, rest = m.groups()
            if root is None:
                continue
            depth = (len(indent) - 4) // 2 + len(markers or "") // 2
            node = Node(int(count), func, binary, rest)
            while stack and stack[-1][0] >= depth:
                stack.pop()
            stack[-1][1].kids.append(node)
            stack.append((depth, node))
    return root, total


def analyze(path):
    root, total = build_tree(path)
    agg = defaultdict(int)
    func_tot = defaultdict(int)

    def walk(n):
        kid_sum = sum(k.count for k in n.kids)
        selfc = n.count - kid_sum
        if selfc < 0:
            selfc = 0
        if selfc > 0 and not n.func.startswith("Thread_"):
            sm = SRC_RE.search(n.rest or "")
            src = sm.group(1) if sm else ""
            b = "port" if n.binary.startswith("prof_harness") else n.binary
            agg[(n.func, b, src)] += selfc
        func_tot[(n.func, n.binary)] += n.count
        for k in n.kids:
            walk(k)

    if root is not None:
        walk(root)
    return agg, total


def main(argv):
    sdir = argv[1]
    tags = argv[2:] or sorted(
        t[:-7] for t in os.listdir(sdir) if t.endswith(".sample"))
    for tag in tags:
        agg, tot = analyze(os.path.join(sdir, tag + ".sample"))
        if not tot:
            print(f"===== {tag} (NO DATA) =====")
            continue
        print(f"===== {tag} (total={tot}) =====")
        for (func, binary, src), c in sorted(
                agg.items(), key=lambda kv: -kv[1])[:16]:
            print(f"{100*c/tot:6.1f} {c:7d}  {func} ({binary}) {src}")
        print()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
