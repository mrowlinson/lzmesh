#!/bin/sh
# E1 job3 (batch, non-timing): d77 (seeds0-76, 57904 cells) tip-vs-tree, default + scalar.
# Requires ev1 CLIs (job1). ~2.4h per mode. Serial-safe: own out dirs.
EV=$PWD/e1scratch/ev1
EV3=$PWD/e1scratch/ev3
mkdir -p $EV3
halt() { echo "E1-JOB3 HALT: $1"; echo "$1" > $EV3/HALT.txt; exit 1; }
note() { echo "E1-JOB3[$1] $2"; }
[ -x $EV/port_cli_tip ] || halt "job1 CLIs missing (run job1 first)"
[ -x $EV/port_cli_e1s ] || halt "job1 scalar CLIs missing"

note STEP "d77/default seeds=77 off=0"
python3 port/tests/battery/battery.py --oracle $EV/port_cli_tip --port $EV/port_cli_e1 \
  --out $EV3/d77-default --tier full --selectors e00,e01,e05,e09 \
  --seeds 77 --seed-offset 0 2>&1 | tee $EV3/d77-default-run.log || halt "d77-default FAIL"
note STEP "d77/scalar seeds=77 off=0"
python3 port/tests/battery/battery.py --oracle $EV/port_cli_tips --port $EV/port_cli_e1s \
  --out $EV3/d77-scalar --tier full --selectors e00,e01,e05,e09 \
  --seeds 77 --seed-offset 0 2>&1 | tee $EV3/d77-scalar-run.log || halt "d77-scalar FAIL"
note DONE "job3 complete: 2/2 d77"
grep -H '"cells"\|"fail_cells"\|"verdict"' $EV3/*/summary.json
