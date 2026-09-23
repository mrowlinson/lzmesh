import random
for seed in [0xC0FFEE]:
    r = random.Random(seed)
    b = bytes(r.getrandbits(8) for _ in range(16))
    print(f"seed {seed:#x} getrandbits8x16: {b.hex(' ')}")
    r2 = random.Random(seed)
    b2 = bytes(r2.randrange(256) for _ in range(16))
    print(f"seed {seed:#x} randrange256x16: {b2.hex(' ')}")
    # also try Random() with getrandbits(8*8192) then split? unlikely
print("expect head sea: f5 95 9e 2c 04 1f a9 6d 30 4c c4")
