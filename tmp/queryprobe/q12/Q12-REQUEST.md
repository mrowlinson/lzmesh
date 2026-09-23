# QUERYPROBE-Q12 REQUEST — CC-VS-ORACLE (unqualified-G16 leg)

Role: queryprobe runner Q12. Wall: sibling ONLY, REPO ROOT LZMESH-cleanroom.
READ-ALLOW: Q8-ANSWERS + GAPLOG-u6z (+ same-task u6z_work vectors = test inputs)
+ COMPVERIFY-R12 + SPECFINAL-v2 §§1.6,3.10,4.4 (S5.13 ABSENT, S5 ends S5.9) + oracle rig.
FORBIDDEN (no contact): LZMESH/, evidence, all other lanes/rounds/pins. No commits.

## Question (closes R12 gap-ii / u6z gap-i; R24 needs it for unqualified G16)
Do CC-legal (count-consistent, lenc+=4) over-long vectors decode on live oracle?
Q8 proved oracle REFUSES frozen-count over-long 30/30 (form gate). Port (u6z,
both trees) ACCEPTS CC 6/6 byte-exact + 13/13 twins agree. CC-vs-oracle untested.

## Vectors (u6z vec-r19 r000-r072; selected 19, all framing-validated pre-probe)
| leg | vectors | shape | port-carried (u6z, both trees) | n x reps |
| L1 | r006-r011 | CC-replicas D1,D2,D3,D4,D5,FLIP | 6/6 ACC byte-exact | 6x3=18 |
| L2 | r032-r037 | CC-twins u=18,19,20 (1B+OL) | 3/3 pairs ACC (45B) | 6x3=18 |
| L3 | r022-r023 | CC-twins u=2 (1B+OL) refuse-control | pair both-REF | 2x3=6 |
| L4 | r012,r017,r063 | FZ-mirror: rep D1, rep FLIP, twinOL u=20 | all REF (0/6 + div) | 3x3=9 |
| L5 | r000,r005 | natives D1, FLIP controls | ACC exact | 2x1=2 |
Base 53 decodes; spare 7 for redrive. Budget: 53/60 (redrive cap 60/60).

## Method (Q8-adapted)
- Own rig `oq12` (own transcription, compression.h 0xE0x only).
- Encs UNCOUNTED: mint 6 natives x e01/e05/e09, check sel-identity + byte-identity
  vs u6z r000-r005 (S1.6 first-hand re-proof, Q8-style).
- Decodes COUNTED: decode ignores sel (R12 one-decoder finding) -> x3 means three
  independent `dec` invocations (nondet control), cap = rawlen+1024 (Q8-matching).
- Record per leg: rc + outlen + sha256 + byte-exact-vs-.raw flag. Flush ANSWERS after EVERY leg.
- No port contact (other lanes/rounds forbidden): port leg CARRIED from u6z record.

## Predictions
- P-CC-ACCEPT (brief H0): oracle ACCEPTS byte-exact (== .raw) on all CC (L1/L2/L3-OL?),
  REFUSES (rc10, empty) on frozen-mirror (L4). L3-1B (minimal 1B form): open.
- H1 (u6z form-gate): oracle REFUSES CC-OL too (form gate value-independent) ->
  accept-direction divergence, P0-opposite. L2 u=18/19/20 is the crux: port ACC both
  forms; oracle ACC=>agree, REF=>diverge.
- Data arbitrates. Verdict needs: CC==ACCEPT? FZ==REFUSE? port==oracle both legs?
