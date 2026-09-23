#!/bin/bash
# Mutation tests on t_dup.lz (D=4096,L=600 single-token block).
# Distance symbol at file off 4121 (0x4F: k=9,low3=7); lane0 payload off 4122..4123.
# bytes_written at match (S4.3 hypothesis) = 1 + 4100 = 4101.
set -u
P=./distmax_probe
t() { # name off val expect
  "$P" mutate t_dup.lz m.lz "$2" "$3" >/dev/null
  R=$("$P" decode m.lz m.out 4696 | sed -n 's/.*ret=//p')
  if [ "$R" = "4696" ]; then
    FD=$(cmp -l t_dup.bin m.out 2>/dev/null | head -1 | awk '{print $1}')
    echo "$1 off=$2 val=$3 ret=$R firstdiff=${FD:-none} expect=$4"
  else
    echo "$1 off=$2 val=$3 ret=$R expect=$4"
  fi
}
echo "--- accept-expect (same k, d<=4101) ---"
t M5-low3-0   4121 0x48 "accept d=4089 diff@4101"
t M4-k8       4121 0x47 "accept d=2048 diff@4101"
echo "--- C13 boundary (suffix=1 via off4122 0x00->0x01) ---"
# need double mutation: do manually
"$P" mutate t_dup.lz m1.lz 4122 0x01 >/dev/null
"$P" mutate m1.lz m2.lz 4121 0x4F >/dev/null # k=9,low3=7,suf=1 => d=4104
R=$("$P" decode m2.lz m2.out 4696 | sed -n 's/.*ret=//p'); echo "M2a d=4104 ret=$R expect=reject(0)"
"$P" mutate m1.lz m3.lz 4121 0x4C >/dev/null # low3=4,suf=1 => d=4101
R=$("$P" decode m3.lz m3.out 4696 | sed -n 's/.*ret=//p')
FD=$(cmp -l t_dup.bin m3.out 2>/dev/null | head -1 | awk '{print $1}'); echo "M2b d=4101 ret=$R firstdiff=${FD:-none} expect=accept-boundary"
"$P" mutate m1.lz m4.lz 4121 0x4D >/dev/null # low3=5,suf=1 => d=4102
R=$("$P" decode m4.lz m4.out 4696 | sed -n 's/.*ret=//p'); echo "M2c d=4102 ret=$R expect=reject(0)"
echo "--- huge k=31 ---"
t M3-k31      4121 0xFF "reject? d=huge"
echo done
