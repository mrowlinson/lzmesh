# ANSWER-p10-AIR-UP (parent clearance: Air back, with conditions)

AIR-UP 09:39. Verified first-hand:
- macOS 27.0.1 (local 27.0 — PATCH DIFFERS), fresh boot, load 80+ and falling.
- Clang 21.0.0 BOTH sides (match). Python 3.9.6. rsync/taskpolicy present.
- Checkout $HOME/Projects/LZMESH-cleanroom @ ed9443a8 CLEAN.
- /tmp/p10-tabinit WIPED by reboot as predicted; your /tmp/p10merge staging
  (created post-boot 09:26+) is intact.

## Conditions (merge lane)

1. LOAD CHURN: post-update daemons (airportd, mobileassetd, neural engine,
   hybridsearchd) own the box right now. Correctness batteries may run
   ANYTIME (load-insensitive verdicts). TIMING waits for quiet: the gated
   bench (thr 16) will refuse until daemons settle — let it refuse, do not
   force, do not tune the threshold. Poll load at >=5min intervals max.
2. ORACLE GATE STILL REQUIRED for any Air battery: tabinit proved oracles
   differ by OS (15.2-oracle gave 91 baseline ENC_DIFF vs local 0-baseline).
   27.0.1-vs-27.0 will probably agree — BED it (24/24 pinned compare), don't
   assume it. If differ: batteries local + <=4 shards (P10 boxes are shared).
3. TOOLCHAIN: rebuild base+new from CLEAN on Air (clang 16 -> 21 across the
   update; no incremental reuse from pre-reboot objects — they're gone anyway).
4. Sibling verdicts consumed: tabinit LANDED (FULL 91=91 NEW 0 on 15.2-oracle,
   holdout 3=3, unit 3/3 Air, timing n35+n70 0/24 NOISE, init ACCEPT-INHERENT,
   qlink ship-neutral byte-ident). Merge brief stands: mfl9 falsified
   (verify), symdec candidate, qlink mergeable-if-clean, record+memo docs.
