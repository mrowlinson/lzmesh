#!/bin/bash
# p17-pack Air bed run: build bed port, 12 bench cells, BED-P17 lines + bed==base bytes.
cd /tmp/p18pack || exit 1
rm -rf port-bed && cp -r port port-bed
python3 bed_p18_pack.py port-bed/src/lzmesh_enc.c || exit 1
touch port-bed/src/lzmesh_enc.c && sleep 1
(cd port-bed && make clean >/dev/null 2>&1; make > /tmp/p18pack/build-bed.log 2>&1) || { echo BED-BUILD-FAIL; tail -20 /tmp/p18pack/build-bed.log; exit 1; }
strings -a port-bed/port_cli | grep -q "BED-P18" || { echo BED-STALE-BINARY; exit 1; }
echo BED-BUILD-OK warn=$(grep -ci warning /tmp/p18pack/build-bed.log)
: > bed.txt
for f in port/bench/corpus/text-256k.bin port/bench/corpus/mixed-128k.bin port/bench/corpus/zeros-64k.bin; do
  for lv in e00 e01 e05 e09; do
    tag=$(basename $f .bin)-$lv
    ./port/port_cli enc $lv < $f > bed-base.bin 2>/dev/null; brc=$?
    ./port-bed/port_cli enc $lv < $f > bed-new.bin 2>bed-stderr.txt; nrc=$?
    if [ $brc -ne $nrc ]; then echo "$tag RC-DIFF base=$brc bed=$nrc" | tee -a bed.txt; continue; fi
    if [ $brc -eq 0 ] && ! cmp -s bed-base.bin bed-new.bin; then echo "$tag BYTES-DIFF" | tee -a bed.txt; continue; fi
    echo -n "$tag rc=$nrc " | tee -a bed.txt; tr '\n' ' ' < bed-stderr.txt | tee -a bed.txt; echo | tee -a bed.txt
  done
done
echo BED-DONE
