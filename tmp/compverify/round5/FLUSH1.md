# ROUND5-FLUSH1 — M19 rebuild + binary freeze

State: M19 CLOSED (DECISIONS MERGE-M19, T1–T5 flushed, no u18, lanes stable).
Built immediately per brief, no waiting.
- `make all`: nothing-to-do (M19 binary current, built 07:03:30).
- `make unit` exit 0: 64/84/4/18/18/3/7/47/5/127 = 377 PASS / 0 FAIL.
  Matches M19 merge-gate totals exactly. comp-roundtrip 84 (L0cap
  62881+62882 XFAIL->PASS present). No source reads (DECISIONS tail +
  stat only). No commits. No `make clean` (preserves results/r8probe/).

Freeze (bin-freeze/, cp -p, sha256 re-verified identical):
- port_cli 74984 B 5d1ca811… (M19; R4 was 95aeac3f… 74920 B)
- oracle_probe 34064 B 5bd4fef5… (UNCHANGED since R3)
- liblzmesh.a 49416 B eabb9184…

Next: task 2 M12 3-leg proof.
