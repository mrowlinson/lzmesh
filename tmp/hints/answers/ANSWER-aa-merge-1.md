# ANSWER-aa-merge-1: union interaction adjudication — NO-INTERACTION, 4/4 lane-SAME

VERDICT: all 4 holdout rows heal lane-SAME under union 86fb58c2. EVO 0 rows.
Question adjudicated by landed battery (LANE-AA-MERGE @ fd9caf2b), not predicted.

NUMBERS (hold-ship: seeds4 off17, 3008 cells, 110.9s): hold 4->0 NEW 0.
- s18-n65536 e01 (e01big fixpt+V1H3): HEALED. fixpt FLIP survives u30-L1-decline
  (takes-frame change under fixpt cuts does not disturb it).
- s17-sp e05+e09 (sparse H3/G1 fallback bit0): HEALED. fallback-bit0 flips
  survive V1H3 (V1 verifies lanes V2small abstained; no override observed).
- s18-n256 e01 (sparse u30-decline): HEALED. survives fixpt fresh cuts.
- Lane residues cross-confirm: e01big-alone residue = 3 sparse SAME;
  sparse-alone residue = alphabet e01 SAME.

V1-verify-vs-fallback PRECEDENCE: MOOT on this corpus slice — union hold 0 rows
means no row exercises both rules in contest. No precedence rule needed;
if a future cell shows V1-verify vs fallback-bit0 disagreement, re-file with
the takes/bytes locus.

BEDS (landed, tmp/aa-merge/): full-ship 0 rows + hold-ship 0 rows +
e01big-port/ lane-alone attribution build (knob matrix: FIXPT=0/V1H3=0 runs).
