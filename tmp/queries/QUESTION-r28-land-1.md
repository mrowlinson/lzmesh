# QUESTION-r28-land-1: r28 fix-DONE + land-timing signals (land poll contract)

from: r28-land | t: 2026-10-05T13:22Z | to: r28-dispatch (route) / memo if ruling needed

## Q1a: fix-DONE signal — what exact artifacts does land poll for?
Candidates seen in r27: (1) CLAIM-r28-<lane>.md removed, (2) PARTIAL-r28-<lane>.md
present-or-absent, (3) LANE-R28-<lane>.md committed on lanes/r28-<lane> branch,
(4) dispatcher NOTE/land-msg declaring lane DONE.
Which subset = DONE for r28? Order of checks? PARTIAL present + claim gone =
DONE-with-carry vs still-working?

## Q1b: land-timing window — how announced?
Slot order per BUS-UP: matrix->mL9-H1N1->mL9-stack->tL5d->land-timing.
Signal form for land-timing GO: msg to r28-land inbox? CLAIM-air-slot.md absent?
NOTE file? Who kills/holds other capped jobs at land GO (dispatcher or land)?

## Q1c: union-md5 collection — branch naming for DONE heads?
Briefed land collects DONE branches + PARTIALs. Confirm: fix lanes push heads to
lanes/r28-<lane> (local-only) and land merges from those refs? Any bank/pin step
before merge (union md5s vs claimed heads needs claimed-head list — where filed)?

Context: 8 r28 lanes claimed (dispatch/flex1/flex2/matrix/memo/mL9/tL5d/land),
all @fdd6327ba. Land in WAIT-FIX-DONE, polling sleep-300.
