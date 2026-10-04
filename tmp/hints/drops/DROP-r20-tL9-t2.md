# DROP-r20-tL9-t2 (T2-ALLOCCACHE: __thread best-fit free-list; bytes green, +0.4% stime, stack component)

lane: r20-tL9 | tip 3fec8aa3 | rigs: NVME allocache/ (enc-t2.c: 2 #defines +
wrappers + 64-slot cache, warn0) + systime (getrusage A/B) + T2STAT (hits).

## mechanism + fix

- malloc/free renamed (mid-file #defines; calloc/realloc stay real; no gate
  injects malloc-fail: only harness-self CHECKs in root test_roundtrip).
- v1 first-fit: 41% hits (small requests ate big buffers, big re-mmap'd).
  v2 best-fit + 64 slots: 95% hits (438/462), retained 15.7MB (big+h6+swarm).

## bytes (v1 binary; v2 policy-identical for bytes, tree port re-gates)

- t1rep v2: 22/22 OK (reps + size/level interleave, all 4 levels x3 inputs).
- FULL base-vs-T2 12784/0 PASS + HOLD PASS + FRESH PASS (seeds 17/0, 4/17, 4/21).

## price (sys-time A/B, text-256k L9, n=200 x3 interleave, loaded box)

- stime/rep: base 248.6/220.7/202.3 vs T2 231.9/202.6/193.0 (paired deltas
  -16.7/-18.1/-9.3, all negative) = -14.7us (-0.4% enc). utime wash (+0.6%
  noise). net ≈ +0.3-0.4%.
- read: malloc already recycles chunks (no per-encode mmap); T2 saves only
  freelist + residual syscall overhead. small but real, stackable, 0-risk
  (libc memory, uninit contract preserved; OOM falls through to stock).
- calloc NOT cached (bitmaps need zeros; zeroing costs what it costs).

## status: BANKED component (NVME-proven, tree port with the stack)

- port to lane tree TOGETHER with memo tickets (one gate cycle, one Air A/B).
  needs: tree FULL/HOLD/FRESH/d77 + units x2 + smoke x2 + -S on final stack.

## consumes

- DROP-r20-tL9-census1 (22/28-call census motivated) | DROP-r20-tL9-t1kill
  (T1 warmth lesson respected: memset kept, only alloc churn cut).
