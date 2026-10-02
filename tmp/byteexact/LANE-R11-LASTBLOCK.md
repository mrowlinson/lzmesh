# LANE-R11-LASTBLOCK (last-block-generic decode follow-up)

verdict: SHIP-CANDIDATE (exact text-dec +26.0/+15.7/+15.7% SEP, 0 slower, all gates green) | base: lanes/lane-4 @4962f2277 (verified, drift 0)
branch: lanes/r11-lastblock | worktree: tmp/wt-r11-lastblock
territory: room==ds exact-cap last block (ANSWER-r10-textdec-1 sec d #2:
11.8/12.8/20.6% of text tokens take generic); port/src/lzmesh_dec.c ONLY
style: caveman. numbers-first.

## 0. HEADLINE

- CENSUS (mkdec11.py, copy-only, 9/9 byte-IDENT): memo 11.8/12.8/20.6%
  reproduced EXACT (GEQ tok 3784/4168/7117); sole generic cause ROOM
  (all other guard clauses 0, 6/6 text/mixed cells); EQ block always
  exits via match-leg cap-stop (CAP_M1_EQ=1, END_GEQ=0); slack-cap
  (bench n+64) GEN_ENTER=0 all cells (matrix never touches this path).
- SHAPE: EQ block = 1/decode (the last). GEQ match takes mirror fast
  (take<=16 99.8%, dge ~100%) = Q2(b) answered. mixed GEQ 9.8/11.0/
  11.9%. zeros REPEAT (out of scope, stays generic by design).
- V1 (inline +261/-0): KILLED by Air. exact-cap text-L1-dec +14.5% SEP
  (win real, dose-response L1>L5>L9 = 20.6>12.8>11.8 shares) BUT
  matrix-shape text-dec -5.4/-6.6/-6.8% SEP SLOWER with ZERO executed
  delta (cold-code layout pollution). Evidence tmp/r11lastblock/air/n35.
- V2 (outlined noinline helper +324/-0, 1 bl/call-site): SHIP.
  Air n35v2: std 0 SEP/24 OV (regression GONE, text-dec +3.9/+3.5/
  +3.2 OV); exact text-L1/L5/L9-dec +26.0/+15.7/+15.7% SEP, mixed-dec
  +6.9/+7.7/+6.1 OV, enc/zeros OV, 0 slower anywhere. Local cmp regen
  IDENT. Bytes: 37600/0 + 964/0 + smoke 1232/0 + units 1083/0=base.

## 1. CENSUS (exact-cap n; byte-gate 9/9 IDENT vs port_cli)

- bed: tmp/r11lastblock/mkdec11.py (13 anchors) + census11_cli; blobs =
  port bytes L1/L5/L9 (pins 82232/79704/79169 + 34181/32799/32708 = R10).
- text e09: ENTER=5 GT=4 EQ=1, TOK_F=28300 TOK_GEQ=3784 (11.79%),
  GFAIL ROOM=1 rest 0, CAP_M1_EQ=1 rest 0, END_GEQ=0.
  MT_GEQ=0/19/2387/1371/6/0, DGE=0/19/2386/1370/6/0 (99.8% <=16).
- text e05: EQ=1, TOK 28355/4168 (12.82%), CAP_M1_EQ=1, END_GEQ=0.
  MT_GEQ=0/37/2647/1476/7/0.
- text e01: EQ=1, TOK 27510/7117 (20.55%), CAP_M1_EQ=1, END_GEQ=0.
  MT_GEQ=0/3/5788/1319/6/0.
- mixed e09/e05/e01: EQ=1, GEQ 572/653/614 (9.8/11.0/11.9%),
  CAP_M1_EQ=1, END_GEQ=0. MT_GEQ take<=16 ~93%, dge ~97%.
- zeros: EQ=1 block but TOKMODE+LITMODE fail (REPEAT) -> generic, 1 tok.
- slack n+64: GT=all, EQ=0, GEN_ENTER=0 (6/6). matrix shape never EQ.
- TSVs: tmp/r11lastblock/census/*.exact.cnt.

## 2. DESIGN

- v1: `else if` EQ leg with inline fast-body copy + ONE added check
  (generic match-leg `wblk>=room` cap-stop verbatim, AFTER dist/c13/
  mlen so FAILs keep precedence). Other 3 cap checks statically dead
  under room==ds (proven in comments). Fast guard/body + generic
  untouched (+261/-0). KILLED (sec 5).
- v2 (current): same loop out-of-line in `lz_u3_replay_eq`
  (__attribute__((noinline)), own end checks, re-homed ptr views,
  success-writeback mirrors fast) + 4-line call site (+324/-0).
  Linked binary: 1 bl to helper. enc.c untouched (md5 41ec58b7,
  0 diff lines). generic loop byte-verbatim. R-014 clean (no new
  copy sites: EQ memcpys mirror fast sites 1:1).
- liveness bed (copy-only): v1 EQ_ENTER=1 EQ_TOK=GEQ EQ_CAP=1 GEN=0
  (text/mixed), zeros EQ=0 GEN=1; v2 identical. bytes IDENT all.

## 3. EQUIVALENCE ARGUMENT (room==ds generic == EQ loop)

- lit-leg cap1 `wblk>=room`: dead (top check gives wblk<ds=room).
- lit-leg cap2 `take>room-wblk`: dead (take<=ds-wblk=room-wblk).
- match-leg cap2: dead (same clamp). match-leg cap1 `wblk>=room`:
  LIVE iff lit exactly filled; COPIED VERBATIM incl position
  (after dist/c13/mlen => FAIL precedence preserved; S4.5 cap
  exits skip end checks in both).
- recent[] stale on cap exit: dead (walker returns on cap_hit, no
  resume; R10 comment covers). lanes: frame-local, unread after
  replay on every exit (R10-established). lit_used<=lit_n invariant
  + c13/clamp reasoning room-independent (comments fixed to <=).
- fuzz proof: exact-cap failparity 482/0 (truncations interleave
  room==ds with dist/c13/mlen FAILs) + exact FULL/HOLD/FRESH 18800/0.

## 4. GATES (LOCAL: bytes/counts only; NO local timing claims)

- build: rc=0, warnings=0 (-Wall -Wextra). v1+v2.
- units: v1 default 1083/0 = base 1083/0 EXACT (delta vs R10's 1074
  reconciled: m19-cli-cap CLI edges need ./port_cli; base rerun with
  port_cli = 1083/0); scalar 1074/0. v2: default 1083/0, scalar 1074/0.
- smoke (oracle_probe tier smoke): v1 1232/0 PASS (local); v2 1232/0
  PASS (Air batch, box storm idle-evade; 28.5s).
- prescreen base-vs-new: v1 slack 18800/0 + exact 18800/0 (local);
  v2 slack 18800/0 + exact 18800/0 (Air batch).
- failparity: v1 slack 482/0 + exact 482/0 (local); v2 slack 482/0 +
  exact 482/0 (Air batch).
- roundtrip 6/6 IDENT (base vs new CLI, matrix blobs). __text v1
  +2516B (+13.4%); v2 helper out-of-line (replay body +call only).
- logs: tmp/r11lastblock/gates/.

## 5. TIMING (Air prescreen n=35, prescreen remote)

- v1 n35 (load1 1.28 flat, pin taskpolicy, pins bb5f2b9a/97692602/
  a7935b17/41ec58b7): exact text-L1-dec +14.5% SEP, L5 +4.5% SEP,
  L9 +4.0% OV; mixed-dec all OV +0.0; enc all OV (control);
  BUT std text-L1/L5/L9-dec -5.4/-6.6/-6.8% SEP SLOWER (3 SEP,
  21 OV; interleaved runs + enc control => real, not drift).
  => v1 KILLED (regression with proof). full TSVs + cmps in
  tmp/r11lastblock/air/n35/ (+ dec-new-v1.c pin-verified).
- v2 n35v2 (pins bb5f2b9a/db4ae6b7/a7935b17/41ec58b7; std load1
  1.28 flat; exact load1 1.73-1.91, interleaved + enc control ~0):
  std 0 SEP/24 OV (text-dec +3.9/+3.5/+3.2 OV — layout tax gone);
  exact text-L1/L5/L9-dec +26.0/+15.7/+15.7% SEP (3 SEP, 21 OV),
  mixed-dec +6.9/+7.7/+6.1 OV, enc/zeros OV. 0 slower anywhere.
  Local cmp.py regen from pulled TSVs: verdicts IDENT. Evidence
  tmp/r11lastblock/air/n35v2/ (+ dec-new-v2.c pin-verified).
  Remotes surgically cleaned (ab + bins + gates-out removed;
  staged sources remain).

## 6. VERDICT

SHIP-CANDIDATE. Criterion: NEW=0 (37600/0 + 964/0 + smoke 1232/0 +
units 1083/0 EXACT base parity) + 0 slower (std 24 OV, exact 0
base-faster) + >=5 rel pts SEP a decode cell (exact text-L1-dec
+26.0, L5 +15.7, L9 +15.7 SEP). Caveat: the win is on the exact-cap
decode shape (decoded_size-sized buffer, the natural API pattern);
matrix-shape (n+64) cells are unaffected by construction (EQ leg
dead there) and measure 0 SEP/24 OV. Dose-response L1>L5=L9 tracks
census GEQ shares 20.6>12.8~=11.8. Landing note: port/bench/air/
r11lastblock/ staging (dec-base/dec-new/bench-exact/r11ab.sh+gates/)
is lane evidence; parent decides what lands vs tmp-only.
