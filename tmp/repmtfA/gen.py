#!/usr/bin/env python3
# gen 4 tie inputs. terse.
import os
D=os.path.dirname(os.path.abspath(__file__))
def w(name,b):
    p=os.path.join(D,name)
    open(p,'wb').write(bytes(b))
    print(name,len(b))
# T01 rep0-vs-rep1 var1: D8 vs D16, period8
b=list(range(16))                    # 0..15
b+=list(range(16))                   # 16..31 D16 L16
b+=[8,9,10,11,12,13,14,15]*2         # 32..47 D8 L16 (period8)
tie=[8,9,10,11,12,13,14,15]*8        # 48..111 period8, 64B
b+=tie
w('t01_r0r1_a.bin',b)                # total 112
# T02 rep0-vs-rep1 var2: D16 vs D32, period16
b2=list(range(32))                   # 0..31
b2+=list(range(16))                  # 32..47 D32 L16
b2+=list(range(16))                  # 48..63 D16 L16
b2+=list(range(16))*4                # 64..127 period16, 64B
w('t02_r0r1_b.bin',b2)                # total 128
# T03 rep1-vs-rep2 var1: recent [1,8,16], tie 8v16, rep0=1 miss
b3=list(range(16))
b3+=list(range(16))                  # 16..31
b3+=[8,9,10,11,12,13,14,15]*2        # 32..47
b3+=[0x5A]*5                         # 48..52 Zx5 (48 lit,49..52 D1 rep)
# tie from 53: start phase 13 (pos45=13,pos37=13)
seq=[13,14,15,8,9,10,11,12]*8        # 64B
b3+=seq
w('t03_r1r2_a.bin',b3)                # total 117
# T04 rep1-vs-rep2 var2: recent [1,16,32], tie 16v32
b4=list(range(32))
b4+=list(range(16))                  # 32..47
b4+=list(range(16))                  # 48..63
b4+=[0x5A]*5                         # 64..68 Zx5
# tie from 69: start phase 5 (pos53=5,pos37=5), period16 5..15,0..4
cyc=list(range(5,16))+list(range(5)) # 5..15,0..4
seq2=(cyc*8)[:64]
b4+=seq2
w('t04_r1r2_b.bin',b4)                # total 133
print('done')
