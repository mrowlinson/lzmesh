#!/bin/bash
# P13-MERGE Air units v2: separate trees (ubase/unew), tests run with cwd=port.
cd /tmp/p13merge || exit 1
run_units() {
  side=$1  # ubase|unew
  tag=$2   # base|new (for log naming)
  mode=$3  # default|scalar
  log=$4
  pdir=/tmp/p13merge/$side/port
  {
    echo "=== units $tag $mode ==="
    if [ "$mode" = "scalar" ]; then
      (cd $pdir && make clean >/dev/null 2>&1; LZMESH_SCALAR=1 make port_cli && LZMESH_SCALAR=1 make unit) || { echo "BUILD-FAIL $tag $mode"; return 1; }
    else
      (cd $pdir && make port_cli && make unit) || { echo "BUILD-FAIL $tag $mode"; return 1; }
    fi
    tp=0; tf=0; tb=0; bad=0
    for t in $pdir/tests/unit/test_*; do
      [ -x "$t" ] || continue
      case "$t" in *.c|*.d|*.o|*.dSYM) continue;; esac
      tb=$((tb+1))
      out=$(cd $pdir && "$t" 2>&1); rc=$?
      echo "$out"
      p=$(printf '%s\n' "$out" | grep -c '^PASS'); f=$(printf '%s\n' "$out" | grep -c '^FAIL')
      tp=$((tp+p)); tf=$((tf+f))
      [ $rc -ne 0 ] && { bad=$((bad+1)); echo "NONZERO-RC $t rc=$rc"; }
    done
    echo "UNITS-$tag-$mode bins=$tb pass=$tp fail=$tf badrc=$bad"
  } > "$log" 2>&1
  tail -1 "$log"
}
run_units ubase base default /tmp/p13merge/unit-base-default.log
run_units unew new default /tmp/p13merge/unit-new-default.log
run_units ubase base scalar /tmp/p13merge/unit-base-scalar.log
run_units unew new scalar /tmp/p13merge/unit-new-scalar.log
echo "UNITS-MERGE-DONE"
