#!/bin/sh
# R2 census: probe-counters over bench corpus decodes (port bytes + Apple bytes).
# Usage: sh census.sh <worktree-root>; writes tmp/r2decode/census-v1.tsv + raw logs.
R="$1"
P="$R/tmp/r2decode/probe_cli_v1"
B="$R/tmp/r2decode/base/port_cli-base"
O="$R/tmp/r2decode/oracle_probe"
C="$R/port/bench/corpus"
OUT="$R/tmp/r2decode/census-v1.tsv"
RAW="$R/tmp/r2decode/census-raw-v1"
mkdir -p "$RAW"
printf 'corpus\tlevel\tsrc\tsub\tbuild\tbuildsyms\tbud0\tm_round\tm_tail\tm_npre\tm_tot\tM_round\tM_tail\tM_npre\tM_tot\tM_meanlen\n' > "$OUT"
for c in text-256k mixed-128k zeros-64k; do
  case "$c" in
    text-256k) n=262144;; mixed-128k) n=131072;; zeros-64k) n=65536;;
  esac
  for l in e00 e01 e05 e09; do
    for s in port apple; do
      if [ "$s" = port ]; then E="$B"; else E="$O"; fi
      enc="$RAW/$c-$l-$s.bin"
      "$E" enc "$l" < "$C/$c.bin" > "$enc" 2>/dev/null
      ec=$?
      if [ $ec -ne 0 ]; then
        printf '%s\t%s\t%s\tENC_RC=%d\n' "$c" "$l" "$s" "$ec" >> "$OUT"
        continue
      fi
      log="$RAW/$c-$l-$s.probe.log"
      DECODE_SIZE=$((n + 1024)) "$P" dec "$l" < "$enc" > "$RAW/$c-$l-$s.out" 2>"$log"
      rc=$?
      if [ $rc -ne 0 ]; then
        printf '%s\t%s\t%s\tDEC_RC=%d\n' "$c" "$l" "$s" "$rc" >> "$OUT"
        continue
      fi
      sub=$(sed -n 's/^R2PROBE sub=\([0-9]*\) .*/\1/p' "$log")
      build=$(sed -n 's/^R2PROBE sub=[0-9]* build=\([0-9]*\) .*/\1/p' "$log")
      bsyms=$(sed -n 's/.*buildsyms=\([0-9]*\) .*/\1/p' "$log")
      bud0=$(sed -n 's/.*bud0=\([0-9]*\)/\1/p' "$log")
      mline=$(grep '^R2PROBE meta round=' "$log")
      Mline=$(grep '^R2PROBE main round=' "$log")
      m_round=$(echo "$mline" | sed 's/.*round=\([0-9]*\) .*/\1/')
      m_tail=$(echo "$mline" | sed 's/.*tail=\([0-9]*\) .*/\1/')
      m_npre=$(echo "$mline" | sed 's/.*npre=\([0-9]*\) .*/\1/')
      m_tot=$(echo "$mline" | sed 's/.*tot=\([0-9]*\)/\1/')
      M_round=$(echo "$Mline" | sed 's/.*round=\([0-9]*\) .*/\1/')
      M_tail=$(echo "$Mline" | sed 's/.*tail=\([0-9]*\) .*/\1/')
      M_npre=$(echo "$Mline" | sed 's/.*npre=\([0-9]*\) .*/\1/')
      M_tot=$(echo "$Mline" | sed 's/.*tot=\([0-9]*\)/\1/')
      M_mean=$(awk '/^R2PROBE main len/{l=$3; sub(/len/,"",l); sub(/=/," ",l); split(l,a," "); s+=a[1]*a[2]; n+=a[2]} END{if(n>0) printf "%.3f", s/n; else print "0"}' "$log")
      printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
        "$c" "$l" "$s" "$sub" "$build" "$bsyms" "$bud0" \
        "$m_round" "$m_tail" "$m_npre" "$m_tot" \
        "$M_round" "$M_tail" "$M_npre" "$M_tot" "$M_mean" >> "$OUT"
    done
  done
done
cat "$OUT"
