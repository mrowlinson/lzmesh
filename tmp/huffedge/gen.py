import random, os
d="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffedge"
def w(name,b):
    open(os.path.join(d,name),"wb").write(b)
    print(name,len(b))
# english-ish
txt=(b"The quick brown fox jumps over the lazy dog. "*2000)[:80000]
w("in_text80k.bin",txt)
# alphabet 4 random 60k
r=random.Random(0)
w("in_alpha4_60k.bin",bytes(r.choice(b"ABCD") for _ in range(60000)))
# alphabet 16 random 60k
r=random.Random(1)
w("in_alpha16_60k.bin",bytes(r.randrange(16) for _ in range(60000)))
# alphabet 256 random 60k (incompressible -> likely raw blocks)
r=random.Random(2)
w("in_alpha256_60k.bin",bytes(r.randrange(256) for _ in range(60000)))
# periodic
w("in_period16_60k.bin",(bytes(range(16))*3750))
# small text 5k
w("in_text5k.bin",(b"hello world, huffman test! "*500)[:5000])
