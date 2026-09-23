"""upcensus.py — UP vs DOWN vs take across all seas. Own code."""
import c7lib

def census(seed, S=41):
    buf = c7lib.gen_input(seed, S)
    iend = 2000 + S
    cands = c7lib.scan_3mers(buf)
    # exclude island AAA self-matches (mer 414141)? Those are cnt39, not cnt2, so already excluded (scan only cnt2). Good.
    shape = [c for c in cands if c["ml"] == 3 and c["backext"] == 0]
    up = [c for c in shape if c["dst"] < 2000]
    down = [c for c in shape if c["dst"] >= iend]
    isle = [c for c in shape if 2000 <= c["dst"] < iend]
    # straddle among down?
    strad = [c for c in down if c["src"] < 2000]
    return {"total": len(shape), "up": len(up), "down": len(down), "isle": len(isle), "strad": len(strad),
            "up_list": up, "down_list": down}

print("seed : total up down isle strad | take? (from prior runs)")
# compraw6 S41 takes 0/4; C0FFEE take1; spectrum takes: 217 only
takes = {100: 0, 101: 0, 102: 0, 103: 0, 0xC0FFEE: 1, 217: 1}
for seed in (100, 101, 102, 103, 0xC0FFEE, 217):
    c = census(seed)
    print(f"{seed}: tot={c['total']} up={c['up']} down={c['down']} isle={c['isle']} strad={c['strad']} take={takes[seed]}")
    for u in c["up_list"]:
        print(f"  UP {u['mer']} {u['src']}->{u['dst']} d{u['dist']}")
print("\nspectrum 200-219:")
for seed in range(200, 220):
    c = census(seed)
    take = 1 if seed == 217 else 0  # 217 not in 200-219? 217 IS in 200-219! range 200-219 includes 217. Yes.
    # actually spectrum seeds 200..219 includes 217. Takes: 217 only.
    print(f"{seed}: tot={c['total']} up={c['up']} down={c['down']} isle={c['isle']} strad={c['strad']} take={take}")
    for u in c["up_list"]:
        print(f"  UP {u['mer']} {u['src']}->{u['dst']} d{u['dist']}")
print("done")
