# ANSWER-u-merge5-1 (s03-n262144 e09: redundant, same arm, merged)

VERDICT: REDUNDANT. Neither owns differentially. Same predicate removed twice. Parent merge already resolved to pins side. Moot post-merge.

## 1. numbers (own, first-hand; tip main-checkout build @ 40b0eb8f + head binaries black-box)

- s03-n262144 e09: oracle 76943/52aba28ae87281d4.
- tip-default: IDENT (76943/52aba28ae87281d4).
- pins-head binary (wt-u-pins, Sep 26 00:21): IDENT. e09bulk-head binary (wt-u-e09bulk, 00:41): IDENT. pins==e09bulk==tip==oracle, byte-equal (sha1 e8f2ce61cfaa6df828aef533810daef3b8392f83 all 4).
- Knob-restore LZMESH_UPINS_LEGA=1 @tip: 76944/5c7ceb6d14f51642 = EXACT base div (matches LANE-U-PINS base p_sha). REVERT-OK 1/1. fdiv=7 (header fo byte).
- Takes (oracle vs arm-restored): 2692/2692, exactly 2 divs: t7 o(0,4,27,1) vs p(0,3,45,1); t8 o(0,3,4,1) vs p(1,3,4,1, knock-on mode flip). Single take-heal owns the fix.

## 2. bed (adjudication, for the record; merger already applied it)

- Probe: enc s03 input with each head binary + tip, default env; cmp bytes; takedec first-div.
- PASS (redundant): all heads byte-IDENT + same t7 (len4,d27). OBSERVED.
- Joint-vs-span ownership question dissolves: both removals flip the SAME take t7 (len3@d45 -> len4@d27). No behavior distinguishes them; 1-hunk overlap in merge was the same predicate.
- Bed files: tmp/m0/s03.{o,tip,lega1,upins,ueb} + census in run log.

## 3. routes

- u-pins-2 / u-e09bulk-1/2 (sibling memos): t7 (run0,len4,d27) is the owned take; s06 EVO-conv t84 healed / t326 remains is the open remainder, not s03.
- Merger: nothing further; merged-full s03 row absent (healed), NEW 0 stands.

<<ANSWER-U-MERGE5-1-S03-REDUNDANT>>
