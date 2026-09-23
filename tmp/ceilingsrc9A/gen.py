import random, hashlib, os
D = os.path.dirname(os.path.abspath(__file__))
def gen(tag, alph, seed):
    rng = random.Random(seed)
    nmax = 174057
    data = bytes(rng.randrange(alph) for _ in range(nmax))
    for name, n in (("1", 16393), ("2", 111609), ("3", 174057)):
        p = os.path.join(D, f"{tag}{name}.bin")
        with open(p, "wb") as f:
            f.write(data[:n])
        h = hashlib.sha256(data[:n]).hexdigest()[:16]
        print(f"{tag}{name}.bin n={n} sha={h} head={data[:8].hex()}")
gen("fa", 4, 777)
gen("fb", 8, 555)
print("GEN DONE")
