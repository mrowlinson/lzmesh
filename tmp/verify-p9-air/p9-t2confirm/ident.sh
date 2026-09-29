#!/bin/sh
pass=0; total=0
for f in /tmp/p9t2/new/port/bench/corpus/*.bin; do
  for lvl in e00 e01 e05 e09; do
    total=$((total+1))
    /tmp/p9t2/base/port/port_cli enc $lvl < "$f" > /tmp/p9t2/b.out 2>/dev/null
    /tmp/p9t2/new/port/port_cli enc $lvl < "$f" > /tmp/p9t2/n.out 2>/dev/null
    if cmp -s /tmp/p9t2/b.out /tmp/p9t2/n.out; then pass=$((pass+1)); else echo MISMATCH $f $lvl; fi
  done
done
echo IDENT=$pass/$total
