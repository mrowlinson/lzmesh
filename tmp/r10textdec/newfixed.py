#!/usr/bin/env python3
# newfixed.py -- schema-agnostic base-vs-new battery comparison (row-identity).
# Usage: newfixed.py <base-outdir> <new-outdir>
# Prints NEW/FIXED row counts + verdict/cell lines. Exit 0 iff NEW==0.
import json
import sys


def load_rows(d):
    rows = set()
    try:
        with open(d + "/findings.jsonl") as fh:
            for line in fh:
                line = line.strip()
                if line:
                    rows.add(json.dumps(json.loads(line), sort_keys=True))
    except FileNotFoundError:
        pass
    return rows


def load_summary(d):
    try:
        with open(d + "/summary.json") as fh:
            return json.load(fh)
    except FileNotFoundError:
        return {}


def main():
    base, new = sys.argv[1], sys.argv[2]
    br, nr = load_rows(base), load_rows(new)
    bs, ns = load_summary(base), load_summary(new)
    only_new = sorted(nr - br)
    only_base = sorted(br - nr)
    print(f"base: cells={bs.get('cells')} fail={bs.get('fail_cells')} "
          f"verdict={bs.get('verdict')} rows={len(br)}")
    print(f"new: cells={ns.get('cells')} fail={ns.get('fail_cells')} "
          f"verdict={ns.get('verdict')} rows={len(nr)}")
    print(f"NEW={len(only_new)} FIXED={len(only_base)}")
    for r in only_new[:10]:
        print(f"NEW-ROW {r[:300]}")
    for r in only_base[:10]:
        print(f"FIXED-ROW {r[:300]}")
    sys.exit(0 if len(only_new) == 0 else 1)


if __name__ == "__main__":
    main()
