#!/bin/sh
# E1 job1b (prescreen, non-timing): complete job1 owed steps (units x4 + smoke x2 + o-md5).
# Reuses ev1 CLIs. Vectors shipped explicitly (216K, rsync); guard halts if sync wiped them.
EV=$PWD/e1scratch/ev1
mkdir -p $EV
halt() { echo "E1-JOB1B HALT: $1"; echo "$1" > $EV/HALT1b.txt; exit 1; }
note() { echo "E1-JOB1B[$1] $2"; }
[ -x $EV/port_cli_tip ] || halt "ev1 CLIs missing"
[ -f port/tests/unit/vectors/n000000.bin ] || halt "vectors missing (sync wiped?)"
cmp -s $EV/enc-tip.o $EV/enc-e1.o && note OK "enc.o BYTE-IDENTICAL tip==e1" || halt "enc.o differs"
md5 $EV/enc-tip.o $EV/enc-e1.o | tee $EV/md5-o.txt

note STEP "1/3 port units x4 (tip/e1 x default/scalar)"
cd port
mkunits() {
  cfg=$1; shift
  rm -f src/*.o liblzmesh.a port_cli
  for f in tests/unit/test_*.c; do rm -f "${f%.c}"; done
  make unit "$@" >$EV/unit-$cfg.log 2>&1 || halt "unit-$cfg rc=$?"
  md5 liblzmesh.a | tee -a $EV/unit-md5.txt
  shasum -a 256 $EV/unit-$cfg.log | tee -a $EV/unit-sha.txt
}
: > $EV/unit-md5.txt; : > $EV/unit-sha.txt
mkunits tip-default
mkunits tip-scalar LZMESH_SCALAR=1
mkunits e1-default CFLAGS='-O2 -std=c11 -Wall -Wextra -Iinclude -DR27E1_IMMMASK'
mkunits e1-scalar CFLAGS='-O2 -std=c11 -Wall -Wextra -Iinclude -DR27E1_IMMMASK' LZMESH_SCALAR=1
cd ..
python3 - "$EV" <<'PYEOF' | tee $EV/unit-counts.txt || halt "unit counts py"
import re, sys
ev = sys.argv[1]
for cfg in ("tip-default", "tip-scalar", "e1-default", "e1-scalar"):
    lines = open("%s/unit-%s.log" % (ev, cfg)).read().splitlines()
    g = lambda rx: len([l for l in lines if re.search(rx, l)])
    print("%s: linestart_P=%d anywhere_P=%d XFAIL=%d XPASS=%d FAIL=%d SKIP=%d rc-lines=%d" % (
        cfg, g(r"^PASS"), g(r"PASS"), g(r"^XFAIL"), g(r"^XPASS"), g(r"^FAIL"), g(r"^SKIP"), len(lines)))
PYEOF
cmp -s $EV/unit-tip-default.log $EV/unit-e1-default.log && note OK "unit logs tip==e1 default IDENT" || note WARN "unit default logs differ (see counts)"
cmp -s $EV/unit-tip-scalar.log $EV/unit-e1-scalar.log && note OK "unit logs tip==e1 scalar IDENT" || note WARN "unit scalar logs differ (see counts)"
note OK "units x4"

note STEP "2/3 smoke tip-vs-tree x2 modes"
python3 port/tests/battery/battery.py --oracle $EV/port_cli_tip --port $EV/port_cli_e1 \
  --out $EV/smoke-default --tier smoke --selectors e00,e01,e05,e09 2>&1 | tee $EV/smoke-default-run.log || halt "smoke-default FAIL"
python3 port/tests/battery/battery.py --oracle $EV/port_cli_tips --port $EV/port_cli_e1s \
  --out $EV/smoke-scalar --tier smoke --selectors e00,e01,e05,e09 2>&1 | tee $EV/smoke-scalar-run.log || halt "smoke-scalar FAIL"
note OK "smoke x2"

note STEP "3/3 root tests confirm (tip+e1 already PASS job1; md5 pin)"
md5 $EV/port_cli_tip $EV/port_cli_e1 | tee -a $EV/md5.txt
note DONE "job1b complete"
