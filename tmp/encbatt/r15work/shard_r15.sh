#!/bin/bash
# R15 battery shard runner: args <off> <count>
cd /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo || exit 2
python3 tests/battery/battery.py --oracle ./oracle_probe --port ./port_cli \
  --out results/encbatt-r15/shard$1 --tier full --seeds "$2" --seed-offset "$1" \
  --selectors e00,e01,e05,e09 > results/encbatt-r15/shard$1.log 2>&1
echo "shard$1 exit=$?"
