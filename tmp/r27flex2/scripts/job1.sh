#!/bin/sh
# E1 job1 (batch, non-timing): builds x5 + warn0 + md5 + -S census + root tests + port units x4 + smoke x2.
# Runs in synced worktree root on Air. Halts loudly on any gate miss.
EV=$PWD/e1scratch/ev1
mkdir -p $EV
halt() { echo "E1-JOB1 HALT: $1"; echo "$1" > $EV/HALT.txt; exit 1; }
note() { echo "E1-JOB1[$1] $2"; }

echo "== env =="
uname -m; sw_vers -productVersion; cc --version | head -1

note STEP "1/6 base CLI from pristine HEAD file"
cp port/src/lzmesh_enc.c /tmp/e1_work_enc.c
cp e1scratch/base_enc.c port/src/lzmesh_enc.c
make BUILDDIR=build-base >$EV/build-base.log 2>&1 || halt "build-base rc=$?"
cp build-base/port_cli $EV/port_cli_base
cp /tmp/e1_work_enc.c port/src/lzmesh_enc.c
cmp -s port/src/lzmesh_enc.c /tmp/e1_work_enc.c || halt "src restore mismatch"

note STEP "2/6 tip + e1 + scalar-pair CLIs"
make BUILDDIR=build-tip >$EV/build-tip.log 2>&1 || halt "build-tip rc=$?"
make BUILDDIR=build-e1 CFLAGS='-O2 -std=c11 -Wall -Wextra -DR27E1_IMMMASK' >$EV/build-e1.log 2>&1 || halt "build-e1 rc=$?"
make BUILDDIR=build-tips CFLAGS='-O2 -std=c11 -Wall -Wextra -DLZMESH_SCALAR=1' >$EV/build-tips.log 2>&1 || halt "build-tips rc=$?"
make BUILDDIR=build-e1s CFLAGS='-O2 -std=c11 -Wall -Wextra -DR27E1_IMMMASK -DLZMESH_SCALAR=1' >$EV/build-e1s.log 2>&1 || halt "build-e1s rc=$?"
for b in base tip e1 tips e1s; do
  w=$(grep -ci 'warning' $EV/build-$b.log || true)
  [ "$w" = "0" ] || halt "warnings in build-$b: $w"
done
for b in tip e1 tips e1s; do cp build-$b/port_cli $EV/port_cli_$b; done
md5 $EV/port_cli_base $EV/port_cli_tip $EV/port_cli_e1 $EV/port_cli_tips $EV/port_cli_e1s | tee $EV/md5.txt
cmp -s $EV/port_cli_base $EV/port_cli_tip || halt "tip binary != base binary"
note OK "builds 5/5 warn0, tip==base md5"

note STEP "3/6 -S census tip vs e1"
cc -O2 -std=c11 -Wall -Wextra -Iport/include -S -o $EV/enc-tip.s port/src/lzmesh_enc.c 2>$EV/S-tip.log || halt "-S tip rc=$?"
cc -O2 -std=c11 -Wall -Wextra -DR27E1_IMMMASK -Iport/include -S -o $EV/enc-e1.s port/src/lzmesh_enc.c 2>$EV/S-e1.log || halt "-S e1 rc=$?"
cc -O2 -std=c11 -Iport/include -c -o $EV/enc-tip.o port/src/lzmesh_enc.c || halt "-c tip"
cc -O2 -std=c11 -DR27E1_IMMMASK -Iport/include -c -o $EV/enc-e1.o port/src/lzmesh_enc.c || halt "-c e1"
size -m $EV/enc-tip.o > $EV/size-tip.txt 2>&1; size -m $EV/enc-e1.o > $EV/size-e1.txt 2>&1
otool -tv $EV/enc-tip.o > $EV/otool-tip.txt 2>&1; otool -tv $EV/enc-e1.o > $EV/otool-e1.txt 2>&1
python3 - "$EV" <<'PYEOF' | tee $EV/census.txt || halt "census py"
import re, sys
ev = sys.argv[1]
def read(p):
    with open(p) as fh: return fh.read()
out = []
for tag in ("tip", "e1"):
    s = read("%s/enc-%s.s" % (ev, tag))
    lines = s.splitlines()
    masks = len(re.findall(r"mf_masks", s))
    imm = len([l for l in lines if re.search(r"\b(and|tst)[ \t]+[xw]\d+, [xw\d]+, #0xff", l)])
    adrp = len([l for l in lines if "adrp" in l])
    o = read("%s/otool-%s.txt" % (ev, tag)).splitlines()
    insn = len([l for l in o if re.match(r"^[0-9a-f]+\t", l)])
    bl = len([l for l in o if re.search(r"\tbl\t", l)])
    out.append("%s: mf_masks_refs=%d imm_and_tst_ff=%d adrp=%d otool_insn=%d bl=%d" % (tag, masks, imm, adrp, insn, bl))
print("\n".join(out))
PYEOF
note OK "census done"

note STEP "4/6 root tests + clismoke tip + e1"
: > $EV/roottip.log; : > $EV/roote1.log
for t in build-tip/tests/*; do ./$t >>$EV/roottip.log 2>&1 || halt "roottip $t rc=$?"; done
sh tests/smoke_cli.sh $EV/port_cli_tip $EV/cli-smoke-tip >>$EV/roottip.log 2>&1 || halt "clismoke-tip rc=$?"
for t in build-e1/tests/*; do ./$t >>$EV/roote1.log 2>&1 || halt "roote1 $t rc=$?"; done
sh tests/smoke_cli.sh $EV/port_cli_e1 $EV/cli-smoke-e1 >>$EV/roote1.log 2>&1 || halt "clismoke-e1 rc=$?"
note OK "root tests + clismoke tip+e1"

note STEP "5/6 port units x4 (tip/e1 x default/scalar)"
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
note OK "units x4"

note STEP "6/6 smoke tip-vs-tree x2 modes"
python3 port/tests/battery/battery.py --oracle $EV/port_cli_tip --port $EV/port_cli_e1 \
  --out $EV/smoke-default --tier smoke --selectors e00,e01,e05,e09 2>&1 | tee $EV/smoke-default-run.log || halt "smoke-default FAIL"
python3 port/tests/battery/battery.py --oracle $EV/port_cli_tips --port $EV/port_cli_e1s \
  --out $EV/smoke-scalar --tier smoke --selectors e00,e01,e05,e09 2>&1 | tee $EV/smoke-scalar-run.log || halt "smoke-scalar FAIL"
note DONE "job1 complete"
ls -la $EV | head -n 40
