#!/bin/bash
# p14-merge Air units x4 (run AFTER batteries: make clean wipes port_cli).
# base/new x default/scalar. port_cli rebuilt default after scalar, RT-OK.
cd /tmp/p17merge || exit 1
run_default() {
  d=$1; tag=$2
  (cd $d && make port_cli >/dev/null 2>&1 && make unit > /tmp/p17merge/unit-$tag-default.log 2>&1)
  echo "DONE $tag-default rc=$? pass=$(grep -c '^PASS' /tmp/p17merge/unit-$tag-default.log) fail=$(grep -c '^FAIL' /tmp/p17merge/unit-$tag-default.log)"
}
run_scalar() {
  d=$1; tag=$2
  (cd $d && make clean >/dev/null 2>&1 && make port_cli LZMESH_SCALAR=1 >/dev/null 2>&1 && make unit LZMESH_SCALAR=1 > /tmp/p17merge/unit-$tag-scalar.log 2>&1; make clean >/dev/null 2>&1; make port_cli bench >/dev/null 2>&1)
  echo "DONE $tag-scalar rc=$? pass=$(grep -c '^PASS' /tmp/p17merge/unit-$tag-scalar.log) fail=$(grep -c '^FAIL' /tmp/p17merge/unit-$tag-scalar.log)"
}
run_default port base
run_default port-new new
run_scalar port base
run_scalar port-new new
echo "UNITS-DONE"
