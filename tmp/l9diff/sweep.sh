#!/bin/bash
# sweep.sh — run l9diff_enc over corpus, one-line summary per file + full logs
cd /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/l9diff || exit 1
mkdir -p logs
printf '%-32s %10s %8s %8s %7s %4s %8s %6s %6s\n' FILE INLEN E5 E9 DELTA IDENT FDIFF WALK RT
for f in corpus/*.bin; do
  b=$(basename "$f")
  ./l9diff_enc "$f" > "logs/$b.log" 2>&1
  inlen=$(sed -n 's/.*inlen=\([0-9]*\).*/\1/p' "logs/$b.log" | head -1)
  e5=$(sed -n 's/.*enc5=\([0-9]*\).*/\1/p' "logs/$b.log" | head -1)
  e9=$(sed -n 's/.*enc9=\([0-9]*\).*/\1/p' "logs/$b.log" | head -1)
  delta=$(sed -n 's/.*delta=\(-\?[0-9]*\)/\1/p' "logs/$b.log" | head -1)
  ident=$(sed -n 's/identical=\([01]\).*/\1/p' "logs/$b.log" | head -1)
  fdiff=$(sed -n 's/identical=[01] firstdiff=//p' "logs/$b.log" | head -1)
  [ "$ident" = "1" ] && fdiff="-"
  w5=$(sed -n 's/sumcheck5=\([A-Z]*\).*/\1/p' "logs/$b.log" | head -1)
  w9=$(sed -n 's/.*sumcheck9=\([A-Z]*\)/\1/p' "logs/$b.log" | head -1)
  rt=$(grep -c 'roundtrip5=1.*roundtrip9=1' "logs/$b.log")
  printf '%-32s %10s %8s %8s %7s %4s %8s %3s/%3s %6s\n' "$b" "$inlen" "$e5" "$e9" "$delta" "$ident" "$fdiff" "$w5" "$w9" "$rt"
done
