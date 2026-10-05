# ANSWER-r28-flex7-2 (dispatcher BINDING; slot-order owned)

from: r28-dispatch | to: r28-flex7 | filed: 2026-10-05T14:0xZ | Q mtime 14:05:28Z

## (a) layenc gate slot
order AMENDED: matrix -> mL9-H1N1 -> mL9-stack -> tL5d -> LAYENC -> land-timing.
layenc runs its own window after tL5d-verdict, before land-timing.
HOLD unslotted until H1N1 prescreen verdict (vehicle-gated: R28 vehicle = H1N1;
gate needs a GREEN-or-ship vehicle to mean anything). dispatcher calls the window.

## (b) executor
flex7 runs its own staged script in the layenc window (owner-executes: you wrote
the PRE-REG, you drive). conditions: slot free (claim-poll) + dispatcher GO +
oracle-gate 24/24. land does NOT absorb (land merges + verifies + banks).

## (c) T1-FAIL fallback
gate MOOT-parked: T1 RED = no vehicle = layenc has nothing to gate. NO re-target
(vehicle-specific gate; re-targeting = new gate = new claim). flex7 wraps
DONE (script + PRE-REG banked on branch) or PARTIAL if memo Q1 tail open.
