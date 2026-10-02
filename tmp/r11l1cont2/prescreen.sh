#!/bin/bash
# prescreen recipe r11-l1cont2 (gated A/B n=25 enc-0159; run AFTER matrix releases slot).
# Base = lanes/lane-4 @4962f2277 enc (md5 41ec58b7...), new = lane tip enc (H1+H2+H3 859286b6).
# DO NOT RUN while main tmp/CLAIM-air-slot.md exists (gate preempts).
set -u
export PATH="$HOME/.easy-ssh:$PATH"
WT=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-r11-l1cont2
MAIN=/Users/mrowlinson/Projects/LZMESH-cleanroom
cd "$WT" || exit 1

step_claim() { # abort if gate owns the box
  if [ -e "$MAIN/tmp/CLAIM-air-slot.md" ]; then echo "SLOT HELD -- stand down"; exit 3; fi
  echo "slot clear"
}
step_stage() { # base enc copy for remote base-bin build (untracked; rm after push)
  git show 4962f2277:port/src/lzmesh_enc.c > port/src/enc_base11c2.c
  md5 port/src/enc_base11c2.c  # expect 41ec58b7aa0621fea606dc6f5c258831
}
step_push() { easy-ssh --remote prescreen push; }
step_build() { # Air-built base+new bench bins, clang 21, warn capture
  easy-ssh --remote prescreen submit "cd port && cc -O2 -std=c11 -Wall -Wextra -Iinclude -c -o src/lzmesh_enc_new.o src/lzmesh_enc.c > ../build-r11l1c2.log 2>&1 && cc -O2 -std=c11 -Wall -Wextra -Iinclude -c -o src/lzmesh_enc_base.o src/enc_base11c2.c >> ../build-r11l1c2.log 2>&1 && cc -O2 -std=c11 -Wall -Wextra -Iinclude -c -o src/lzmesh_dec.o src/lzmesh_dec.c >> ../build-r11l1c2.log 2>&1 && ar rcs lib-new11c2.a src/lzmesh_dec.o src/lzmesh_enc_new.o && ar rcs lib-base11c2.a src/lzmesh_dec.o src/lzmesh_enc_base.o && cc -O2 -std=c11 -Wall -Wextra -Iinclude -o bench/bench-new11c2 bench/bench.c lib-new11c2.a >> ../build-r11l1c2.log 2>&1 && cc -O2 -std=c11 -Wall -Wextra -Iinclude -o bench/bench-base11c2 bench/bench.c lib-base11c2.a >> ../build-r11l1c2.log 2>&1 && md5 bench/bench-new11c2 bench/bench-base11c2 >> ../build-r11l1c2.log 2>&1 && cc --version | head -1 >> ../build-r11l1c2.log 2>&1 && cat ../build-r11l1c2.log"
}
step_probe() { # read-only idle check (direct ssh, never easy-ssh run)
  ssh MacBookAir 'uptime; ps aux | grep -i -E "bztransmit|bzfilelist" | grep -v grep | head -n 4; echo ---; ls ~/Projects/ | head'
}
step_ab() { # gated A/B n=25 (RUNS=5 REPS=5) levels=0159 (all enc: L1s + L5s + L9s + L0s)
  easy-ssh --remote prescreen submit "cd port && BENCH_RUNS=5 BENCH_REPS=5 BENCH_LEVELS=0159 sh bench/run_gated.sh --ab ab-r11l1c2 ./bench/bench-base11c2 ./bench/bench-new11c2 bench/corpus/text-256k.bin bench/corpus/mixed-128k.bin bench/corpus/zeros-64k.bin && python3 bench/cmp.py ab-r11l1c2/bbase ab-r11l1c2/bnew"
}
step_pull() { # TSVs + gate log + build log (pull nests one level; flatten after)
  easy-ssh --remote prescreen pull port/ab-r11l1c2
  easy-ssh --remote prescreen pull build-r11l1c2.log
}
step_rm() { # surgical-rm remote artifacts (bins/libs/objs/logs/staged base)
  easy-ssh --remote prescreen submit "cd port && rm -rf ab-r11l1c2 bench/bench-new11c2 bench/bench-base11c2 lib-new11c2.a lib-base11c2.a src/lzmesh_enc_new.o src/lzmesh_enc_base.o src/lzmesh_dec.o src/enc_base11c2.c ../build-r11l1c2.log && rm -f ../build-r11l1c2.log && ls"
}
case "${1:-}" in
  claim|stage|push|build|probe|ab|pull|rm) "step_$1" ;;
  *) echo "usage: $0 claim|stage|push|build|probe|ab|pull|rm"; exit 2 ;;
esac
