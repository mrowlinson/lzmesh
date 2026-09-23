#!/usr/bin/env python3
"""Own crafted inputs: alphabet 2/4/16/64/256 + runs/periods. Deterministic."""
import random, os
OUT=os.path.dirname(os.path.abspath(__file__))

def w(name, data):
    p=os.path.join(OUT, name)
    open(p,'wb').write(data)
    print(f"{name} {len(data)}B")
    return p

def rand_alpha(n, k, seed, skew=None):
    """n bytes over alphabet size k. skew: None=uniform; 'zipf' approx; 'half' 50% sym0."""
    rnd=random.Random(seed)
    alpha=list(range(k))  # values 0..k-1; map to avoid 0? keep raw
    # map to printable-ish to avoid confusion? keep 0..k-1 plus offset 0x41 for small k
    if k<=64:
        alpha=[0x41+i for i in range(k)]
    else:
        alpha=list(range(256))
    if skew is None:
        return bytes(rnd.choice(alpha) for _ in range(n))
    elif skew=='half':
        out=[]
        for _ in range(n):
            if rnd.random()<0.5: out.append(alpha[0])
            else: out.append(rnd.choice(alpha))
        return bytes(out)
    elif skew=='zipf':
        # weight 1/(rank+1)
        weights=[1.0/(i+1) for i in range(k)]
        tot=sum(weights)
        cum=[]
        s=0
        for x in weights:
            s+=x/tot; cum.append(s)
        out=[]
        for _ in range(n):
            r=rnd.random()
            for i,c in enumerate(cum):
                if r<=c:
                    out.append(alpha[i]); break
        return bytes(out)

if __name__=='__main__':
    # runs / degenerate
    w("in_runA100.bin", b"A"*100)
    w("in_runA5k.bin", b"A"*5000)
    w("in_ab30.bin", b"AB"*15)
    w("in_ab5k.bin", b"AB"*2500)
    w("in_p3_5k.bin", (b"ABC"*1667)[:5000])
    w("in_p8_5k.bin", (b"ABCDEFGH"*625)[:5000])
    w("in_p64_5k.bin", (bytes(range(0x41,0x41+64))*79)[:5000])
    # uniform alphabets 5k
    w("in_a2_5k.bin", rand_alpha(5000,2,11))
    w("in_a4_5k.bin", rand_alpha(5000,4,22))
    w("in_a16_5k.bin", rand_alpha(5000,16,33))
    w("in_a64_5k.bin", rand_alpha(5000,64,44))
    w("in_a256_5k.bin", rand_alpha(5000,256,55))
    # skewed 256 (must Huffman where uniform won't)
    w("in_a256skew_5k.bin", rand_alpha(5000,256,56,skew='half'))
    w("in_a256zipf_5k.bin", rand_alpha(5000,256,57,skew='zipf'))
    w("in_a64skew_5k.bin", rand_alpha(5000,64,58,skew='half'))
    # textlike: english-ish words
    words=b"the quick brown fox jumps over lazy dog packing crates with five dozen liquor jugs; "
    w("in_text_1k.bin", (words*20)[:1000])
    w("in_text_3k.bin", (words*60)[:3000])
    w("in_text_5k.bin", (words*100)[:5000])
    w("in_text_20k.bin", (words*400)[:20000])
    # small
    w("in_text_100.bin", (words*2)[:100])
    w("in_text_300.bin", (words*6)[:300])
