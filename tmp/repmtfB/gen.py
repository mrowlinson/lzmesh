#!/usr/bin/env python3
# repmtfB gen: deterministic. fragments.
import random, sys, os
def rand_pre(n, seed):
    r=random.Random(seed)
    return bytearray(r.randrange(256) for _ in range(n))
def add_match(buf, dist, length):
    cur=len(buf)
    assert dist<=cur and dist>=1
    for i in range(length):
        buf.append(buf[cur-dist+i])
def write(p, b):
    open(p,'wb').write(bytes(b))
    print(p, len(b))
HERE=os.path.dirname(os.path.abspath(__file__))
def P(n): return os.path.join(HERE, n)
# mtf4 oldest/recent: pre2500 seed11, setups 256,512,1024,2048 L32, test 256/2048
pre=rand_pre(2500, 11)
b=bytearray(pre)
for d in (256,512,1024,2048): add_match(b,d,32)
add_match(b,256,32)
write(P("mtf4.bin"), b)
b2=bytearray(pre)
for d in (256,512,1024,2048): add_match(b2,d,32)
add_match(b2,2048,32)
write(P("mtf4r.bin"), b2)
# mtf3 oldest/recent: pre2532 seed11
pre3=rand_pre(2532, 11)
c=bytearray(pre3)
for d in (256,512,1024): add_match(c,d,32)
add_match(c,256,32)
write(P("mtf3.bin"), c)
c2=bytearray(pre3)
for d in (256,512,1024): add_match(c2,d,32)
add_match(c2,1024,32)
write(P("mtf3r.bin"), c2)
# far2048 single
f=bytearray(rand_pre(2500,11)); add_match(f,2048,32)
write(P("far2048.bin"), f)
# tieA: pre3000 seed21, plants 1064/2064 L32 identical, S1 D2000, S0 D1000, tie
pa=rand_pre(3000,21)
pat=bytes(random.Random(99).randrange(256) for _ in range(32))
pa[1064:1064+32]=pat; pa[2064:2064+32]=pat
ta=bytearray(pa)
add_match(ta,2000,32)  # S1 from 1000 (plant 1064? check: 3000-2000=1000, S1=pre[1000:1032] includes plant tail? plant at 1064, no overlap. Hmm S1 not plant. See A2: S1(D1)+S0(D0)+tie. S1 content = pre[1000:1032], S0 = ? 3032-1000=2032 => pre[2032:2064] includes plant head? plant 2064, no overlap (ends 2064). So S1/S0 not plants. Tie at 3064: D0 src 2064 (plant), D1 src 1064 (plant). Tie matches both. Good.)
add_match(ta,1000,32)
# tie: copy plant (from D0)
add_match(ta,1000,32)
write(P("tieA.bin"), ta)
# tieB: pre2500 seed22, plants 1012/2036 L24, S1 D1536, S0 D512, tie D512
pb=rand_pre(2500,22)
pat2=bytes(random.Random(100).randrange(256) for _ in range(24))
pb[1012:1012+24]=pat2; pb[2036:2036+24]=pat2
tb=bytearray(pb)
add_match(tb,1536,24)
add_match(tb,512,24)
add_match(tb,512,24)
write(P("tieB.bin"), tb)
# minimal chain: S3+test only (D2048 then D256), pre2500 seed11
m=bytearray(rand_pre(2500,11))
add_match(m,2048,32); add_match(m,256,32)
write(P("mini2.bin"), m)
# mini2 recent (D2048 then D2048)
m2=bytearray(rand_pre(2500,11))
add_match(m2,2048,32); add_match(m2,2048,32)
write(P("mini2r.bin"), m2)
# shrink pres for mtf4: pre500,1000,1500,2000
for pn in (500,1000,1500,2000):
    pp=rand_pre(pn,11)
    q=bytearray(pp)
    for d in (256,512,1024,2048):
        if d>len(q): continue
        add_match(q,d,32)
    add_match(q,256,32)
    write(P(f"mtf4p{pn}.bin"), q)
# large-D0: pre1.1M seed31, setups D0=1M,512,1024,2048 L32, test D0 (oldest) / D2048 (recent)
# keep runtime sane: 1.1M rand = slow but ok
preL=rand_pre(1100000,31)
L=bytearray(preL)
for d in (1000000,512,1024,2048): add_match(L,d,32)
add_match(L,1000000,32)
write(P("mtfL.bin"), L)
Lr=bytearray(preL)
for d in (1000000,512,1024,2048): add_match(Lr,d,32)
add_match(Lr,2048,32)
write(P("mtfLr.bin"), Lr)
# large-D0 slot2 control: pre1.1M, setups 1M,512,1024, test 1M (slot2) / 1024 (slot0)
M=bytearray(preL)
for d in (1000000,512,1024): add_match(M,d,32)
add_match(M,1000000,32)
write(P("mtfL3.bin"), M)
Mr=bytearray(preL)
for d in (1000000,512,1024): add_match(Mr,d,32)
add_match(Mr,1024,32)
write(P("mtfL3r.bin"), Mr)
print("gen done")
