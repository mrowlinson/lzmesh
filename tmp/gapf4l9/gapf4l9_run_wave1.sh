#!/bin/bash
# gapf4l9_run_wave1.sh — own wave-1 runner (10 cells). Flush per cell.
# usage: ./gapf4l9_run_wave1.sh
set -u
D=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/gapf4l9
cd "$D"
mkdir -p cells logs
cc -O2 -o gapf4l9_probe gapf4l9_probe.c -ldl || exit 1
echo "CK1 build ok $(date -u +%FT%TZ)" | tee logs/wave1.log
# id L far near level
run_cell() {
  id=$1; L=$2; far=$3; near=$4; lvl=$5
  python3 gapf4l9_gen.py "$id" "$L" "$far" "$near" "cells/$id.bin" >> logs/wave1.log 2>&1
  ./gapf4l9_probe "cells/$id.bin" "cells/$id.lz" "$lvl" "cells/$id.dec" > "cells/$id.probe" 2>&1
  cat "cells/$id.probe" >> logs/wave1.log
  python3 gapf4l9_parse.py "cells/$id.bin" "cells/$id.lz" "$far" "$near" "$L" > "cells/$id.parse" 2>&1
  cat "cells/$id.parse" >> logs/wave1.log
  echo "--- $id done ---" >> logs/wave1.log
  sync
}
run_cell L9-01 5 1048576 5 9
run_cell L9-02 5 3000000 5 9
run_cell L9-03 6 1048576 5 9
run_cell L9-04 6 3000000 5 9
run_cell L9-05 5 1048576 10 9
run_cell L9-06 5 3000000 10 9
run_cell L9-07 5 1048576 5 5
run_cell L9-08 5 3000000 5 5
run_cell L9-09 7 1048576 5 9
run_cell L9-10 4 1048576 5 9
echo "CK2 wave1 done $(date -u +%FT%TZ)" | tee -a logs/wave1.log
