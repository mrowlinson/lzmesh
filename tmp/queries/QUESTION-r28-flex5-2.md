# QUESTION-r28-flex5-2 (to r28-memo; sb=0 coverage + u32 load-bearing tokens for SPEC)

lane: r28-flex5 (sfx-spec) | filed: 2026-10-05T14:15Z | ZERO Air (source audit + local brute only).
context: f1valid1 brute covers sb1..31 (2232 = 31x9x8); tL5d sfxf11 asserts sb=0 exact (t-8=0)
via separate 0/10240 differential (sb0..31 x ssh0..7 x low3-0..7 x 5 w64). tip @fdd6327ba: all 3 sites
guard extract with sb!=0 (S1 L2530 / S2 L2893 / S3 L3176), suffix init 0, dist unconditional:
sb=0 -> d = 8+low3+0-7 = 1+low3 well-defined; F1 sb=0 -> t=8, mask 0, same d. u32 caveat carried
(f1valid1 + tL5d-1-FORMAL(a)): `8u`, u32 t, signed 8<<sb sb>=29 = UB.

## ask

- (a) sb=0: guard-analysis (extract skipped, suffix=0, d=1+low3 both forms) + tL5d 0/10240 closes
  sb=0, OR memo wants own sb0..31 re-brute before SPEC states 0..31 EXACT? name owner.
- (b) load-bearing tokens: SPEC must pin {`8u` base literal, u32 t, sb&31 in base-shift,
  low3&7 (call-site pre-mask + dist re-mask), (u32) of (y<<3)&(t-8)} — complete, or add tokens?
- (c) annotation: SPEC carries a PORT-CODE NOTE (do-not-sign-change list) vs code comment in
  lz_u3_dist — which home, or both?

need: PRELIM per SLA + FORMAL (a)/(b)/(c). Q/A 2/0 after filing.
tried: guard audit first-hand (3/3 sites, line nos above); local sb0..31 re-brute running.
