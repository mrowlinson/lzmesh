#!/bin/bash
# p15-merge non-timing checks (run BEFORE slot: byte-ident, schema, PGO build).
# Usage: ident.sh bytes|schema|pgo-build|pgo-ident|corpus
cd /tmp/p15merge || exit 1
MODE=$1
PCLI=./port-new/port_cli
ORACLE=./oracle_probe
if [ "$MODE" = "bytes" ]; then
  # port-new enc vs oracle enc, 12 cells + cross/self roundtrips
  fail=0; ident=0
  for spec in "text-256k.bin:262144" "mixed-128k.bin:131072" "zeros-64k.bin:65536"; do
    f=${spec%%:*}; sz=${spec##*:}
    for lv in e00 e01 e05 e09; do
      $PCLI enc $lv < port-new/bench/corpus/$f > id-p.bin 2>/dev/null; prc=$?
      $ORACLE enc $lv < port-new/bench/corpus/$f > id-o.bin 2>/dev/null; orc=$?
      if [ $prc -eq 0 ] && [ $orc -eq 0 ] && cmp -s id-p.bin id-o.bin; then
        echo "${f%%.bin} $lv IDENT len=$(wc -c < id-p.bin | tr -d ' ')"; ident=$((ident+1))
      else
        echo "${f%%.bin} $lv DIFF plen=$(wc -c < id-p.bin | tr -d ' ') olen=$(wc -c < id-o.bin | tr -d ' ') off=$(cmp id-p.bin id-o.bin 2>&1 | head -c 120)"
      fi
      # cross: port decodes apple bytes; self: apple decodes own bytes
      if [ $orc -eq 0 ]; then
        $PCLI dec x < id-o.bin > id-x.bin 2>/dev/null
        cmp -s port-new/bench/corpus/$f id-x.bin || { echo "XDEC-FAIL $f $lv"; fail=1; }
        DECODE_SIZE=$((sz+1024)) $ORACLE dec $lv < id-o.bin > id-s.bin 2>/dev/null
        cmp -s port-new/bench/corpus/$f id-s.bin || { echo "ODEC-FAIL $f $lv"; fail=1; }
      fi
    done
  done
  echo "IDENT-DONE ident=$ident/12 fail=$fail"
elif [ "$MODE" = "schema" ]; then
  # oracle-bench schema smoke: 1 rep over corpus, rc + row count
  ORACLE_PROBE=$ORACLE python3 port-new/bench/oracle-bench.py -n 1 port-new/bench/corpus/text-256k.bin port-new/bench/corpus/mixed-128k.bin port-new/bench/corpus/zeros-64k.bin > schema-smoke.tsv 2>schema-smoke.err; echo "rc=$?"
  wc -l schema-smoke.tsv; head -n 4 schema-smoke.tsv
elif [ "$MODE" = "pgo-build" ]; then
  cd port-new && make pgo > /tmp/p15merge/pgo-build.log 2>&1; echo "rc=$?"; grep -ci warning /tmp/p15merge/pgo-build.log
elif [ "$MODE" = "pgo-ident" ]; then
  fail=0
  for spec in "text-256k.bin" "mixed-128k.bin" "zeros-64k.bin"; do
    for lv in e00 e01 e05 e09; do
      $PCLI enc $lv < port-new/bench/corpus/$spec > id-p.bin 2>/dev/null; a=$?
      ./port-new/build-pgo/port_cli enc $lv < port-new/bench/corpus/$spec > id-g.bin 2>/dev/null; b=$?
      if [ $a -ne $b ] || ! cmp -s id-p.bin id-g.bin; then echo "PGO-DIFF $spec $lv"; fail=1; fi
    done
  done
  echo "PGO-IDENT-DONE fail=$fail/12"
elif [ "$MODE" = "corpus" ]; then
  (cd port && python3 bench/mkcorpus.py --check bench/corpus)
  (cd port-new && python3 bench/mkcorpus.py --check bench/corpus)
else
  echo "usage: ident.sh bytes|schema|pgo-build|pgo-ident|corpus"; exit 2
fi
