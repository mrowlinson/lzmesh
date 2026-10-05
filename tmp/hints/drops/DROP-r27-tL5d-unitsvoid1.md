# DROP-r27-tL5d-unitsvoid1 (ERRATUM: (f) units VOID, m19-cli-cap SKIP, no ./port_cli; re-run queued)

lane: r27-tL5d | catch: flex8 (dispatcher-verified) + self-confirmed first-hand.
amends: DROP-r27-tL5d-bytes1 (f) MET claim WITHDRAWN => VOID-pending-rerun.

## cause (owned)

- units ran from port/ WITHOUT ./port_cli built => m19-cli-cap CLI-edges SKIP.
  logs: 1074 anywhere / 1067 linestart + SKIP=1 (both modes), short of bar
  1083/1076. VOID per SET bar (either-short-by-9+SKIP).
- secondary error owned: '=R26 identical' wrong -- R26 1067 was tip-vs-stack
  PASS-log comparison, not the 1076 skip-free gate count.

## fix (queued, same window serial after tipbase STOP)

- r27ab-units.sh: port_cli FIRST per mode (default + TRUE-scalar w/ echo),
  bar 1083/1076/0-FAIL/0-SKIP both modes, HALT on mismatch.
- tipbase scalar-echo leg inherits the same SKIP flaw (no port_cli) -- its
  units-scalar2 is VOID on arrival; r27ab-units.sh supersedes for (f).

## standing

- other gates unaffected ((g) smoke, FULL 0/0, PGO-IDENT, (e) NEW-diff).
