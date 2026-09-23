#!/usr/bin/env python3
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/gap08")
import forge_decode as F
# smoke: sb24..31 small-carrier REJECT (C13, not sym-invalid). all pred REJECT 0.
for cid,d in [("S24",134217721),("S25",268435449),("S28",2147483641),("L29min",4294967289),("L31max",34359738359)]:
    blk,ds,boff,foff,bs,s,sb,sf=F.build_l2(d,legal=False,small_carrier=True)
    ret,buf=F.apple_decode(blk,4096)
    print(f"{cid} d={d} sym={s:02x} sb={sb} suf={sf} ret={ret} pred=0 {'PASS' if ret==0 else 'FAIL'}",flush=True)
