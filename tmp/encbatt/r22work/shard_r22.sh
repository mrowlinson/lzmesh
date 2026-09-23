#!/bin/bash
# R22 battery: 10 shards, parallel xargs (no shell &).
cd /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo || exit 2
mkdir -p results/encbatt-r22
run_one() {
  off=$1; n=$2
  python3 tests/battery/battery.py --oracle ./oracle_probe --port ./port_cli \
    --out results/encbatt-r22/shard$off --tier full --seeds "$n" --seed-offset "$off" \
    --selectors e00,e01,e05,e09 > results/encbatt-r22/shard$off.log 2>&1
  echo "shard$off exit=$?"
}
export -f run_one
printf '%s\n' "0 8" "8 8" "16 8" "24 8" "32 8" "40 8" "48 8" "56 8" "64 7" "71 6" \
  | xargs -P 10 -n 2 bash -c 'run_one "$@"' _
echo ALLDONE
