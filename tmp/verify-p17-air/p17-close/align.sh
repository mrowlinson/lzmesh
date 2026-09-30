#!/bin/bash
# ALIGN ident check: align-build vs base, 9 cells.
cd /tmp/p17close || exit 1
n=0; t=0
for corp in text-256k mixed-128k zeros-64k; do
  for lv in e01 e05 e09; do
    f="port/bench/corpus/$corp.bin"
    ./port-al1/port_cli enc $lv < "$f" > al.out 2>/dev/null
    ./port/port_cli enc $lv < "$f" > base.out 2>/dev/null
    t=$((t+1))
    if cmp -s al.out base.out; then n=$((n+1)); st=IDENT; else st=DIFF; fi
    echo "$corp $lv $st"
  done
done
echo "ALIGN-IDENT $n/$t"
nm port-al1/port_cli | grep -E ' _lzmesh_u37_parse$'
nm port/port_cli | grep -E ' _lzmesh_u37_parse$'
