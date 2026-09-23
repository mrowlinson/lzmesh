# ROUND3 — progress flushes (vs port build 0541, sha e362a6d8, 57624B)

## Flush 1 — prior + harness read (done 05:41)
- Round1 (FULLBATTERY.md, smoke gate): cells=4928, ENC_DIFF=924 + DEC_ZERO_ASYM=924 (same 924 cells), rest 0. Fail set = every single-byte run n>=22 (3/seed x77 x4sel). Rule: port stored/raw-only (enc always tag00 len n+6; dec refuses Apple tag01 exit 10). Threshold n<=21 IDENT / n>=22 DIFF.
- Round2 (full 77-seed, STILL RUNNING vs snapshot bin-port-0454-57000): at seed 58, ENC_DIFF=23277 + DEC_ZERO_ASYM=23277, zero other buckets. Attempt1 (seeds 0-13) + attempt2 (seeds 0-5) killed by mid-run fix-lane rebuilds (mixed-build, archived not evidence). No DIVERGENCE triage file exists yet for round2.
- Harness: fullrun.py — 14,938 inputs x4 sel = 59,752 cells + 45 adv x4 = 180. Oracle enc from oraclecache zips (sha-validated + 1232 live spot re-enc audit); dec/cross/roundtrip/determ live via CLI. Checkpoint/seed, resume ok.
- SPECFINAL-v2.md read (triage refs). Wall intact: no port-source reads, no findings/evidence reads.

## Flush 2 — rebuild + snapshot + probe (done 05:43)
- `make clean && make` in tmp/portrepo: exit 0, zero warnings. Fresh sha e362a6d8 == pre-rebuild sha (deterministic; sources unchanged since 05:37 round3 merge dec u6b+u6h + enc u10/u11).
- Preserved sibling state across clean: portrepo/results/ restored from backup; unit test binaries rebuilt (`make tests/unit/...` exit 0). Pre-rebuild port_cli + lib + results backed up in round3/pre-rebuild-backup/.
- Snapshot: round3/bin-port-r3-0541-57624 (immune to sibling rebuilds; round2 run untouched — it uses its own snapshot).
- Black-box probe (NEW behavior vs round1/2 stored-only):
  - empty e05: ff IDENT. r22 e05: port 23B tag01 BYTE-IDENTICAL to Apple; DEC_A ok, CROSS ok, ROUNDTRIP ok.
  - run4096 e05: 27B IDENT both ways; DEC_A ok.
  - mixed2024 e05: ENC DIFF (Apple 551B vs port 2030B — port far larger) BUT port decodes Apple bytes ok (DEC_A ok).
  - Read: decoder fixes landed (COMP accepted); encoder fixed for runs/repeat, still weak on textured inputs.

## Flush 3 — full run launched + early signal (seeds 0-3)
- fullrun.py vs snapshot bin-port-r3-0541-57624, out=round3/run. Cache audit 1232/1232 PASS (campaign admissible).
- Seeds 0-3: ENC_DIFF=1091, DEC_ZERO_ASYM=80, DEC_DIFF=153, CROSS_FAIL=153 (vs round2 same point: 1581/1581/0/0).
- Early classes: (a) ENC_DIFF all selectors, port output LARGER (o26/p31=n+6=RAW shape?) — encoder still RAW-fallbacks some small inputs; e00 fewest. (b) NEW DEC_DIFF+CROSS_FAIL pair on DEC_A e05/e09 only, o_len==p_len (wrong bytes, full length) — port accepts Apple COMP but replays wrong. (c) DEC_ZERO_ASYM residual on e01/e05/e09 (none e00) — some Apple streams still refused.
- Round2 sibling run still going (seed 60+, own snapshot, unaffected).
