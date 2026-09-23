# C26PART checkpoint 3 — supp bug found + fixed, rerun real
- BUG: supp.py call() used stale S1 loop var srcp, not srcpath -> S2/S3/S4 cells decoded "AB" (run1 void, saved as SUPP_RAW.run1.log). S1 (sets srcp per-call) + S1b/S5 (no calls) + all run_all.py (correct param) VALID.
- FIXED rerun: S2 T=1 ret=N prefix_ok=N (missing ff tolerated at dst==N!); T>=2 ret0 w/ STAGED bytes (dirty 66195..99780); T=33743 (exact block1 end) pristine dirty0 vs T=970 (exact blocks1+2 end) staged dirty98820 — ASYMMETRY open.
- S3 raw: T=1 ret=N ok; T>=2 ret0 staged (T=2 dirty4084/4096); kept=1B pristine.
- S4 fixed: dst=N+8 ret=N tail8 all canary — no decode overshoot, 3/3.
- grid C single-comp-block: all T pristine (dirty0) — vs raw/multi-block staging. mechanism?
- next: S6 block table + true prefix runs + boundary bisection (kept=16396+1..9, 49169+1..9)
