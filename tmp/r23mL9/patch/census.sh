#!/bin/bash
# census.sh v2: -S gate tip vs variant enc.o (insn-only, normalized)
V=/Volumes/NVME/lzmesh-cleanroom/waves/r23-mL9/veh
TIP=$V/tip.s
NEW=${1:-$V/m23.s}
fninsn() { # $1=file $2=label -> mnemonic stream
  awk -v fn="$2:" '$0==fn{on=1;next} on&&/^[_a-zA-Z][a-zA-Z0-9_.]*:$/{exit} on' "$1" \
  | grep -E '^[0-9a-f]{8,}[[:space:]]' | awk '{print $2}'
}
echo "== u37 per-fn census =="
for f in _lzmesh_u37_parse _lzmesh_u37_build; do
  fninsn $TIP $f | sort | uniq -c | sort -k2 > $V/c-tip.txt
  fninsn $NEW $f | sort | uniq -c | sort -k2 > $V/c-new.txt
  nt=$(fninsn $TIP $f | wc -l); nn=$(fninsn $NEW $f | wc -l)
  if diff -q $V/c-tip.txt $V/c-new.txt >/dev/null; then echo "$f $nt>$nn CENSUS-IDENTICAL"; else echo "$f $nt>$nn CENSUS-DIV:"; diff $V/c-tip.txt $V/c-new.txt; fi
done
echo "== whole-file histogram =="
grep -E '^[0-9a-f]{8,}[[:space:]]' $TIP | awk '{print $2}' | sort | uniq -c | sort -k2 > $V/h-tip.txt
grep -E '^[0-9a-f]{8,}[[:space:]]' $NEW | awk '{print $2}' | sort | uniq -c | sort -k2 > $V/h-new.txt
diff $V/h-tip.txt $V/h-new.txt && echo HISTOGRAM-IDENTICAL
echo "== bl total =="
grep -cE '^[0-9a-f]{8,}[[:space:]]bl[[:space:]]' $TIP
grep -cE '^[0-9a-f]{8,}[[:space:]]bl[[:space:]]' $NEW
