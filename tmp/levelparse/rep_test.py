#!/usr/bin/env python3
"""Rep-slot tests: which rep slots L1 vs L5 find."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
from trap_gen import compare
import random

def build_rep_test(seed=100, target_rep=1, match_len=12):
    """Establish recent=[D0,D1,D2,D3] distinct, then target uses D_target.
    Construction:
    - anchor compressible to force block
    - seq to set recents: emit matches at D0=12, D1=30, D2=50, D3=70 in order?
      Recent update: new distances shift. To get recent=[D0,D1,D2,D3], emit new distances in reverse order: D3, D2, D1, D0.
      Each match: 20 bytes at its distance.
    - Then gap, then target: match_len bytes at D_target.
    Simplify: use distinct patterns for each D to avoid cross-matches.
    """
    random.seed(seed)
    anchor=(b"REPTEST123456"*25)[:300]
    # distinct blocks for each distance
    # We'll build history:Rand + P3 + gap + P2 + gap + P1 + gap + P0 + gap, then target copies one Pi.
    # Distances: need precise control. Easier: build sequentially, record positions.
    out=bytearray(anchor)
    out.extend(bytes(random.randrange(256) for _ in range(50)))  # prefix gap
    # P3, P2, P1, P0 each 30 bytes random distinct
    P={}
    for name in ["P3","P2","P1","P0"]:
        P[name]=bytes(random.randrange(256) for _ in range(30))
    # place P3, then gap, then copy P3 (20 bytes) to set D3? Actually to set recent, need matches.
    # Instead of trying to force matches via placement, let encoder find them naturally:
    # Place P3, gap1, P3_copy (20) -> match at D3 = len(gap1)+20? Hmm D3 = distance from copy to original.
    # Let's place: P3 (30), gapA (10), P3b (20 = P3[:20]) -> match 20 at D=30? P3 at pos X, P3b at X+30+10=X+40, dist=40. So D3=40.
    # Similarly for others with different gaps to get distinct D.
    # To get D3=70, D2=50, D1=30, D0=12: need gaps accordingly.
    # This is getting complex; simpler: use fixed distances via construction and verify via parse.
    # Alternative simpler: use period patterns to set rep0, then test rep0 vs rep1.
    # For now, implement straightforward: sequential matches with known distances, then check recents via parse.
    pos0=len(out)
    # D3=70: P3 (30) + gap 40 + copy 20 -> dist = 30+40=70? copy at pos0+70, original at pos0, dist 70. Yes.
    out.extend(P["P3"])
    out.extend(bytes(random.randrange(256) for _ in range(40)))
    out.extend(P["P3"][:20])
    # D2=50: P2 (30) + gap 20 + copy 20 -> dist 50
    out.extend(bytes(random.randrange(256) for _ in range(10)))  # separator
    p2_start=len(out)
    out.extend(P["P2"])
    out.extend(bytes(random.randrange(256) for _ in range(20)))
    out.extend(P["P2"][:20])
    # D1=30: P1 (30) + gap 0? Need dist 30: P1 (30) + copy 20 immediately -> dist 30. Yes (no gap).
    out.extend(bytes(random.randrange(256) for _ in range(10)))
    p1_start=len(out)
    out.extend(P["P1"])
    out.extend(P["P1"][:20])  # dist 30
    # D0=12: P0: need dist 12: place 12-byte pattern, then copy? P0 30 bytes, but dist 12 means overlap? Use 12-byte repeat: "X"*12? Simpler: use 12-byte pattern repeated: place 12, then 20 more same 12-period? That gives dist 12.
    out.extend(bytes(random.randrange(256) for _ in range(10)))
    p0_pat=bytes(random.randrange(256) for _ in range(12))
    out.extend(p0_pat)
    out.extend((p0_pat*3)[:20])  # 20 bytes period 12 -> dist 12 match
    # Now recents should be [12,30,50,70] if all matches taken as new in order (most recent first).
    # Gap then target
    out.extend(bytes(random.randrange(256) for _ in range(30)))
    targ_start=len(out)
    # target: match_len bytes from one of the Pi
    if target_rep==0:  # D0=12: copy p0_pat continued? Need 12-back match: copy last 12? Actually to get dist 12, copy bytes from targ_start-12.
        # targ_start-12 is within gap (random). To make match, set target = gap[-12:][:match_len]? But gap random, need to copy.
        # Simpler: target = out[targ_start-12:targ_start-12+match_len]
        src=targ_start-12
        out.extend(out[src:src+match_len])
    elif target_rep==1:  # D1=30: copy from targ_start-30
        src=targ_start-30
        out.extend(out[src:src+match_len])
    elif target_rep==2:  # D2=50
        src=targ_start-50
        out.extend(out[src:src+match_len])
    elif target_rep==3:  # D3=70
        src=targ_start-70
        out.extend(out[src:src+match_len])
    out.extend(bytes(random.randrange(256) for _ in range(40)))  # suffix
    return bytes(out), {"p2":p2_start,"p1":p1_start,"targ":targ_start}

if __name__=="__main__":
    for rep in [0,1,2,3]:
        data,meta=build_rep_test(seed=100+rep, target_rep=rep, match_len=15)
        print(f"\n===== REP{rep} targ={meta['targ']} len={len(data)} =====")
        r=compare(data,f"rep{rep}")
        if r:
            s1,s5,s9,i1,i5,i9=r
            from parse_raw import fmt_events
            print("--- L1 events ---")
            for b in i1["blocks"]:
                if b["type"]=="COMP":
                    for ev in b.get("events",[]):
                        print(f"  t{ev['idx']}: lit={ev['lit_run']} mlen={ev['mlen']} dist={ev['dist']} new={ev['new_dist']} rep={ev['rep_idx']} out={ev['out_before']}->{ev['out_after']}")
                    print(f"  dists={b.get('distances')} litc={b['litc']} tc={b['tc']}")
            print("--- L5 events ---")
            for b in i5["blocks"]:
                if b["type"]=="COMP":
                    for ev in b.get("events",[]):
                        print(f"  t{ev['idx']}: lit={ev['lit_run']} mlen={ev['mlen']} dist={ev['dist']} new={ev['new_dist']} rep={ev['rep_idx']} out={ev['out_before']}->{ev['out_after']}")
                    print(f"  dists={b.get('distances')} litc={b['litc']} tc={b['tc']}")
