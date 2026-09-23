#!/bin/sh
# 18 ENC goldens: M38 port_cli enc-match + dec-roundtrip
CLI=tmp/portrepo/port_cli
V=tmp/testlane/vec-iosr1/enc
OUT=tmp/encverify/r1out
mkdir -p "$OUT"
pass_e=0; fail_e=0; pass_d=0; fail_d=0
for inp in flip u19 n44 run100 zero64 abc100; do
  for sel in e01 e05 e09; do
    g="$V/e-$inp-$sel.bin"; r="$V/e-$inp.raw"
    # enc: raw -> M38, cmp golden
    "$CLI" enc "$sel" < "$r" > "$OUT/$inp-$sel.enc" 2>"$OUT/$inp-$sel.enc.err"
    rc=$?; esz=$(wc -c < "$OUT/$inp-$sel.enc.err")
    if [ $rc -eq 0 ] && [ "$esz" -eq 0 ] && cmp -s "$OUT/$inp-$sel.enc" "$g"; then
      pass_e=$((pass_e+1))
    else
      fail_e=$((fail_e+1)); echo "ENC-MISS $inp $sel rc=$rc stderr=$esz"
    fi
    # dec: golden -> M38, cmp raw
    "$CLI" dec "$sel" < "$g" > "$OUT/$inp-$sel.dec" 2>"$OUT/$inp-$sel.dec.err"
    rc=$?; dsz=$(wc -c < "$OUT/$inp-$sel.dec.err")
    if [ $rc -eq 0 ] && [ "$dsz" -eq 0 ] && cmp -s "$OUT/$inp-$sel.dec" "$r"; then
      pass_d=$((pass_d+1))
    else
      fail_d=$((fail_d+1)); echo "DEC-MISS $inp $sel rc=$rc stderr=$dsz"
    fi
  done
done
echo "enc_match=$pass_e enc_miss=$fail_e dec_roundtrip=$pass_d dec_miss=$fail_d"
