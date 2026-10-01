# LANE-P26-SPAN (SPAN-coverage diet: KILLED with proof, 66.7% prize evaporated)

lane: p26-span | base: lanes/lane-4 @5eea07c3 (tip verified, drift 0)
branch: lanes/p26-span | box: LOCAL only (counts/bytes, load-robust; no Air)
TARGET: fixed-cost gap via SPAN-coverage diet (memo prize 43.8M/65.7M) +
flood-guard-adjacent trims (guard channel VOID 0/72.4M)
evidence: tmp/p26span/ (mkspan.py, enc_span.c, sweep.py, roster.txt,
guard-roster.txt, flood-roster.txt, sweep-main.tsv 9648 rows,
sweep-flood.tsv, sweep-guard.tsv, sweep-floodreaders.tsv 11625 rows)
status: KILLED (no-safe-trim VERIFIED, all shapes DIV)

## 0. HEADLINE (kill, first-hand)

ANSWER-p25diet-2 sized a SPAN coverage prize (66.7%: keep 1x/pos-value,
skip repeat-value stores) needing its own pin-sweep + gate. Own
independent sweep (own subclass-skip knobs from base sources, own byte
compares, port/ untouched): EVERY 1x/pos shape DIVs massively —
H3ONLY 598 / H2ONLY 555 / H1ONLY 598 of 1072 cells; every single-table
removal alone DIVs (NOH3 367 / NOH2 510 / NOH1 459); text + mixed anchors
DIV on ALL 7 SPAN shapes. Each table uniquely load-bearing (68/60/26
single-table-only DIV cells). Prize EVAPORATED. Flood coverage dead too
(NOFLOOD 27 incl 1 FRESH / NOFH3 23 / NOFH2 169 / NOFH1 5 of 2325;
NOFH2-alone >> NOFLOOD-superset = clobber non-monotonicity). Flood-guard
removal byte-harmless (0/1450) but ADDS stores (anti-diet) — keep.
NO diet variant built, NO FULL gate spent, NO Air consumed. Kill fast: done.

## 1. Own SPAN pin-sweep (not memo trust)

Probe: mkspan.py patches base lzmesh_enc.c copies ONLY (port/ untouched):
env-gated skips at the 3 i5_span store sites (h3-small/h2-big/h1-big) +
flood-guard + 4 flood-subclass knobs. 0 warnings (-Wall -Wextra),
knob-off byte-identical to base build (OFF 0/1072 + 0/378 + 0/2325).

Main matrix (sweep-main.tsv), 1072 cells (964 FULL + 50 HOLD + 56 FRESH
SPAN readers + text/mixed anchors), base span_base_cli vs span_cli:
- NOSPAN 665 / NOH3 367 / NOH2 510 / NOH1 459 DIV
- H3ONLY 598 / H2ONLY 555 / H1ONLY 598 DIV (all prize shapes dead)
- FLOODNOGUARD 0 / OFF 0. Run reproduced 2/2 IDENT (deterministic).
- Text (base 79169): NOSPAN 80076 (+907) / NOH3 79128 / NOH2 79276 /
  NOH1 80038 — DIV all 7; mixed likewise. Text alone kills every rule.
- Uniqueness: NOH3-only 68 / NOH2-only 60 / NOH1-only 26; all3 258;
  any-NOH 616. All 3 tables serve live reads — no table is dead.
- Subsets: NOH3 0 / NOH2 2 / NOH1 1 outside NOSPAN (near-SUBSETs, 3
  non-monotonic cells); H3ONLY 1 / H2ONLY 1 / H1ONLY 0 outside.
- Roundtrip: 35/35 sampled DIVs dec(base)==dec(knob)==input (real
  re-encodes, not corruption).

## 2. Flood coverage + guard (flood-adjacent trims closed)

Flood sweep on SPAN roster (sweep-flood.tsv): NOFLOOD 23 / NOFH3 19 /
NOFH2 143 / NOFH1 5 of 1072. Flood-reader roster (sweep-floodreaders.tsv,
2325 = 2102 FULL + 106 HOLD + 115 FRESH + 2 anchors): NOFLOOD 27
(26 FULL + 1 FRESH s2001-n262144-alphabet, fresh-live CONFIRMED; all 27
alphabet) / NOFH3 23 (SUBSET of NOFLOOD) / NOFH2 169 (155 FULL + 6 FRESH
+ 6 HOLD + text+mixed anchors) / NOFH1 5. Non-monotonicity CONFIRMED on
flood roster: NOFH2-outside-NOFLOOD 158/169 (kept h3/h1 flood stores
clobber productive values; full removal reveals them — text/mixed are
NOFH2-DIV yet NOFLOOD-IDENT). Every flood shape DIVs: no safe flood
trim of any tested shape; FLOOD-trim-LAST stands.
Guard: FLOODNOGUARD 0/1072 + 0/378 (all s13/s16 e09 + anchors). V5c
s13-n60/s16-n57 pins NOT reproduced (q2b gpin>0 cells are s13-n55 etc.,
all IDENT under NOGUARD here) — guard is byte-unobservable in 1450
tested cells. Removal direction adds stores (anti-diet); the guard as
shipped is a valid store-saver. No diet available in guard channel.

## 3. Kills banked (this lane, first-hand bytes)

1. SPAN 1x/pos coverage KILLED: 555-598 DIV per keep-one-table shape
   (incl HOLD/FRESH readers); singles 367-510; anchors DIV all.
2. SPAN global trim KILLED: NOSPAN 665/1072 (62%).
3. Flood coverage/subclass KILLED: 5-169 DIV per shape (min 5 > 0).
4. Flood-guard diet KILLED-as-direction: 0/1450 byte effect, wrong way
   (removal adds stores). Keep shipped guard.
5. No variant stacked (nothing to stack; V6b base untouched).

## 4. Mailbox + hazards + protocol

- Q1 (QUESTION-p26span-1): per-table SPAN live + narrowest 1x/pos rule
  ASK. Q2 (QUESTION-p26span-2): SPAN kill numbers + flood
  non-monotonicity + guard scope + staged LAZYPRE ASK. answers/
  re-checked at finalize: no same-wave answers yet (memo async).
- PARTIAL-p26-span filed mid-run. Claim removed at end.
- NEEDS honored: N1 MOOT (no variant; DIV matrices adjudicate),
  N2/N3' UNUSED (kill needs no timing; 0 Air slots), N3 reused
  (p24-fixed job24a base 45.33 n=70).
- 3 hazards: MOOT — no Air used (no quiet-wait/serial/pipe-floor
  exposure); all counts LOCAL (load-robust byte compares).
- Sizes/pins unchanged: port/ == base EXACT (git status: only
  tmp/p26span/ + this doc added); base `make test` GREEN (api 41/41,
  roundtrip 152/152, cli smoke 10/10, ROOT-TEST-GREEN).

## 5. NEXT (for parent)

SPAN family CLOSED — do not re-propose coverage/offset/table-conditional
SPAN trims in any shape (reads need fresh last-values in all 3 tables;
offset-flat + coverage both dead with numbers). Flood family CLOSED for
coverage shapes (27 strict pins incl FRESH; non-monotonicity makes even
analysis ungateable). Guard channel: no diet either way (VOID for PEEK,
wrong-way for removal). Last untested diet class is LAZYPRE rules from
the live lists (1,473 cells) — needs its own pin-sweep + gate if pursued.
