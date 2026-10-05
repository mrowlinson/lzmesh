#!/bin/sh
# E1 job1c (prescreen, non-timing): repair ev1c evidence (rebuild + root + clismoke + smoke x2).
# Reason: job1b pulled selectively; remote ev1 cleaned before findings/root logs pulled.
# Regenerates + re-proves (rebuild md5 must match job1 pins).
EV=$PWD/e1scratch/ev1c
mkdir -p $EV
halt() { echo "E1-JOB1C HALT: $1"; echo "$1" > $EV/HALT1c.txt; exit 1; }
note() { echo "E1-JOB1C[$1] $2"; }

note STEP "1/3 rebuild tip + e1 + scalar pair (determinism re-proof)"
make BUILDDIR=build-tip >$EV/build-tip.log 2>&1 || halt "build-tip rc=$?"
make BUILDDIR=build-e1 CFLAGS='-O2 -std=c11 -Wall -Wextra -DR27E1_IMMMASK' >$EV/build-e1.log 2>&1 || halt "build-e1 rc=$?"
make BUILDDIR=build-tips CFLAGS='-O2 -std=c11 -Wall -Wextra -DLZMESH_SCALAR=1' >$EV/build-tips.log 2>&1 || halt "build-tips rc=$?"
make BUILDDIR=build-e1s CFLAGS='-O2 -std=c11 -Wall -Wextra -DR27E1_IMMMASK -DLZMESH_SCALAR=1' >$EV/build-e1s.log 2>&1 || halt "build-e1s rc=$?"
for b in tip e1 tips e1s; do
  w=$(grep -ci 'warning' $EV/build-$b.log || true)
  [ "$w" = "0" ] || halt "warnings in build-$b: $w"
done
for b in tip e1 tips e1s; do cp build-$b/port_cli $EV/port_cli_$b; done
md5 $EV/port_cli_tip $EV/port_cli_e1 $EV/port_cli_tips $EV/port_cli_e1s | tee $EV/md5.txt
T=$(md5 -q $EV/port_cli_tip); E=$(md5 -q $EV/port_cli_e1)
TIPS=$(md5 -q $EV/port_cli_tips); E1S=$(md5 -q $EV/port_cli_e1s)
[ "$T" = "68a295d9f43769fcb7e7e027467865fd" ] || halt "tip rebuild md5 drift: $T"
[ "$E" = "68a295d9f43769fcb7e7e027467865fd" ] || halt "e1 rebuild md5 drift: $E"
[ "$TIPS" = "2c876ebe471cc732318d47500979302d" ] || halt "tips rebuild md5 drift: $TIPS"
[ "$E1S" = "2c876ebe471cc732318d47500979302d" ] || halt "e1s rebuild md5 drift: $E1S"
note OK "rebuild md5-match (deterministic), tip==e1 both modes"

note STEP "2/3 root tests + clismoke tip + e1"
: > $EV/roottip.log; : > $EV/roote1.log
for t in build-tip/tests/*; do ./$t >>$EV/roottip.log 2>&1 || halt "roottip $t rc=$?"; done
sh tests/smoke_cli.sh $EV/port_cli_tip $EV/cli-smoke-tip >>$EV/roottip.log 2>&1 || halt "clismoke-tip rc=$?"
for t in build-e1/tests/*; do ./$t >>$EV/roote1.log 2>&1 || halt "roote1 $t rc=$?"; done
sh tests/smoke_cli.sh $EV/port_cli_e1 $EV/cli-smoke-e1 >>$EV/roote1.log 2>&1 || halt "clismoke-e1 rc=$?"
note OK "root + clismoke"

note STEP "3/3 smoke tip-vs-tree x2 (regenerate findings)"
python3 port/tests/battery/battery.py --oracle $EV/port_cli_tip --port $EV/port_cli_e1 \
  --out $EV/smoke-default --tier smoke --selectors e00,e01,e05,e09 2>&1 | tee $EV/smoke-default-run.log || halt "smoke-default FAIL"
python3 port/tests/battery/battery.py --oracle $EV/port_cli_tips --port $EV/port_cli_e1s \
  --out $EV/smoke-scalar --tier smoke --selectors e00,e01,e05,e09 2>&1 | tee $EV/smoke-scalar-run.log || halt "smoke-scalar FAIL"
note DONE "job1c complete"
ls -la $EV $EV/smoke-default $EV/smoke-scalar
