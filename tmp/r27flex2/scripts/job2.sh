#!/bin/sh
# E1 job2 (batch, non-timing): FULL17 + HOLD + FRESH tip-vs-tree, default + scalar.
# Requires ev1 CLIs (job1). Serial-safe: own out dirs.
EV=$PWD/e1scratch/ev1
EV2=$PWD/e1scratch/ev2
mkdir -p $EV2
halt() { echo "E1-JOB2 HALT: $1"; echo "$1" > $EV2/HALT.txt; exit 1; }
note() { echo "E1-JOB2[$1] $2"; }
[ -x $EV/port_cli_tip ] || halt "job1 CLIs missing (run job1 first)"
[ -x $EV/port_cli_e1s ] || halt "job1 scalar CLIs missing"

run_tier() {
  name=$1; seeds=$2; off=$3; mode=$4; ocli=$5; pcli=$6
  note STEP "$name/$mode seeds=$seeds off=$off"
  python3 port/tests/battery/battery.py --oracle $ocli --port $pcli \
    --out $EV2/$name-$mode --tier full --selectors e00,e01,e05,e09 \
    --seeds $seeds --seed-offset $off 2>&1 | tee $EV2/$name-$mode-run.log || halt "$name-$mode FAIL"
}
run_tier full17 17 0 default $EV/port_cli_tip $EV/port_cli_e1
run_tier hold4 4 17 default $EV/port_cli_tip $EV/port_cli_e1
run_tier fresh4 4 21 default $EV/port_cli_tip $EV/port_cli_e1
run_tier full17 17 0 scalar $EV/port_cli_tips $EV/port_cli_e1s
run_tier hold4 4 17 scalar $EV/port_cli_tips $EV/port_cli_e1s
run_tier fresh4 4 21 scalar $EV/port_cli_tips $EV/port_cli_e1s
note DONE "job2 complete: 6/6 tiers"
grep -H '"cells"\|"fail_cells"\|"verdict"' $EV2/*/summary.json
