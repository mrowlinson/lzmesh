#!/bin/bash
# prescreen recipe r9-mix1 (gated A/B 951 n=25; run AFTER matrix releases slot).
# Base = da1ecef95 enc (md5 155d258a...), new = lane tip enc (F6-PRE).
# DO NOT RUN while main tmp/CLAIM-air-slot.md exists (gate preempts).
set -u
export PATH="$HOME/.easy-ssh:$PATH"
WT=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-r9-mix1
MAIN=/Users/mrowlinson/Projects/LZMESH-cleanroom
cd "$WT" || exit 1

step_claim() { # abort if gate owns the box
  if [ -e "$MAIN/tmp/CLAIM-air-slot.md" ]; then echo "SLOT HELD -- stand down"; exit 3; fi
  echo "slot clear"
}
step_stage() { # base enc copy for remote base-bin build (untracked; rm after push)
  git show da1ecef95:port/src/lzmesh_enc.c > port/src/enc_base9.c
  md5 port/src/enc_base9.c  # expect 155d258aedaf69d08d927294265858f1
}
step_push() { easy-ssh --remote prescreen push; }
step_build() { # Air-built base+new bench bins, clang 21, warn capture
  easy-ssh --remote prescreen submit "cd port && cc -O2 -std=c11 -Wall -Wextra -Iinclude -c -o src/lzmesh_enc_new.o src/lzmesh_enc.c > ../build-r9mix1.log 2>&1 && cc -O2 -std=c11 -Wall -Wextra -Iinclude -c -o src/lzmesh_enc_base.o src/enc_base9.c >> ../build-r9mix1.log 2>&1 && cc -O2 -std=c11 -Wall -Wextra -Iinclude -c -o src/lzmesh_dec.o src/lzmesh_dec.c >> ../build-r9mix1.log 2>&1 && ar rcs lib-new9.a src/lzmesh_dec.o src/lzmesh_enc_new.o && ar rcs lib-base9.a src/lzmesh_dec.o src/lzmesh_enc_base.o && cc -O2 -std=c11 -Wall -Wextra -Iinclude -o bench/bench-new9 bench/bench.c lib-new9.a >> ../build-r9mix1.log 2>&1 && cc -O2 -std=c11 -Wall -Wextra -Iinclude -o bench/bench-base9 bench/bench.c lib-base9.a >> ../build-r9mix1.log 2>&1 && md5 bench/bench-new9 bench/bench-base9 >> ../build-r9mix1.log 2>&1 && cat ../build-r9mix1.log"
}
step_probe() { # read-only idle check (direct ssh, never easy-ssh run)
  ssh MacBookAir 'uptime; ps aux | grep -i -E "bztransmit|bzfilelist" | grep -v grep | head -n 4; echo ---; ls ~/Projects/ | head'
}
step_ab() { # gated A/B 951 n=25 levels=159 (R8 shape)
  easy-ssh --remote prescreen submit "cd port && BENCH_RUNS=5 BENCH_REPS=5 BENCH_LEVELS=159 sh bench/run_gated.sh --ab ab-r9mix1 ./bench/bench-base9 ./bench/bench-new9 bench/corpus/text-256k.bin bench/corpus/mixed-128k.bin bench/corpus/zeros-64k.bin && python3 bench/cmp.py ab-r9mix1/bbase ab-r9mix1/bnew"
}
step_pull() { # TSVs + gate log (pull nests one level; flatten after)
  easy-ssh --remote prescreen pull port/ab-r9mix1
  easy-ssh --remote prescreen pull build-r9mix1.log
}
step_rm() { # surgical-rm remote artifacts (bins/libs/objs/logs/staged base)
  easy-ssh --remote prescreen submit "cd port && rm -rf ab-r9mix1 bench/bench-new9 bench/bench-base9 lib-new9.a lib-base9.a src/lzmesh_enc_new.o src/lzmesh_enc_base.o src/lzmesh_dec.o src/enc_base9.c ../build-r9mix1.log && rm -f ../build-r9mix1.log && ls"
}
case "${1:-}" in
  claim|stage|push|build|probe|ab|pull|rm) "step_$1" ;;
  *) echo "usage: $0 claim|stage|push|build|probe|ab|pull|rm"; exit 2 ;;
esac
