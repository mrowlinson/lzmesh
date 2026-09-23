#!/usr/bin/env python3
import os
HERE=os.path.dirname(os.path.abspath(__file__))
import parse3 as P
inf=os.path.join(HERE,"in_D20L4.bin")
enc=os.path.join(HERE,"enc_D20L4.bin")
real=open(inf,"rb").read()
fdata,blocks,out,recent=P.replay_stream(enc)
print(f"real len {len(real)} replay len {len(out)}")
# find first diff
for i in range(min(len(real),len(out))):
    if real[i]!=out[i]:
        print(f"first diff at {i} real={real[i]:02x} replay={out[i]:02x}")
        print(f" real[{max(0,i-20)}:{i+20}]={real[max(0,i-20):i+20].hex(' ')}")
        print(f" repl[{max(0,i-20)}:{i+20}]={bytes(out[max(0,i-20):i+20]).hex(' ')}")
        break
else:
    print("prefix match, extra:", bytes(out[len(real):]).hex(' ') if len(out)>len(real) else real[len(out):].hex(' '))
# dump lits full
b=blocks[0]
print(f"lits len {len(b['lits'])}: {bytes(b['lits']).hex(' ')}")
print(f"lens {b['lens']} toks {[f'{x:02x}' for x in b['toks']]} dists {b['dists']}")
print(f"trace {b.get('trace')}")
# real input hex around test/tail
print(f"real tail test region: {real[150:].hex(' ')}")
