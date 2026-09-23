#!/usr/bin/env python3
# TERM U1 minimal validation matrix: mutate valid R1K/A1, observe ret/mlen
import subprocess,struct
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ucloser"
U=D+"/ucloser"
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
def dec(enc,inb,cap):
  open(f"{D}/u1v.enc","wb").write(enc); open(f"{D}/u1v.in","wb").write(inb)
  return run([U,"dec",f"{D}/u1v.enc",f"{D}/u1v.in",str(cap)])
r1k_in=open(f"{D}/w_run1000.bin","rb").read(); r1k_enc=bytearray(open(f"{D}/w_run1000.enc","rb").read())
a1_in=open(f"{D}/w_a1.bin","rb").read(); a1_enc=bytearray(open(f"{D}/w_a1.enc","rb").read())
print(f"r1k base len={len(r1k_enc)} {bytes(r1k_enc).hex(' ')}")
print(f"a1 base len={len(a1_enc)} {bytes(a1_enc).hex(' ')}")
# R1K cmp block: tag01 dsE8030000 bo1000 fo1000 ... footer at 16: flags0900 tok0100 len0500 lit0100 dis0000, END FF at 26.
# Mutations (one at a time, full length kept, END kept):
tests=[]
# C2 ds==0 (empty block, reject)
m=bytearray(r1k_enc); struct.pack_into('<I',m,1,0); tests.append(("C2-ds0",bytes(m),r1k_in,1000))
# C4 bo<9 (bo=8)
m=bytearray(r1k_enc); struct.pack_into('<H',m,5,8); tests.append(("C4-bo8",bytes(m),r1k_in,1000))
# C5 bo>fo (bo=17, fo=16)
m=bytearray(r1k_enc); struct.pack_into('<H',m,5,17); tests.append(("C5-bo17>fo16",bytes(m),r1k_in,1000))
# C6 fo>=ds (fo=1000? ds=1000, fo1000>=1000 fails C6 fo<ds. fo=1000 (0x03E8). Need fo+10<remaining? Remaining=enclen=27. fo1000+10=1010>=27 fails C7 too. To isolate C6 (fo<ds) without C7? Need fo<ds fail but fo+10<remaining pass? Remaining27, fo+10<27 → fo<17. Fo16 passes C7 (16+10=26<27). C6 fo<ds: ds1000, fo16<1000 passes. To fail C6 (fo>=ds) need fo>=1000, but then C7 fails (fo+10>=27). Can't isolate C6 without C7 (fo large fails both). Skip C6 isolate, test fo=17 (fo+10=27 not <27, fails C7, passes C6? 17<1000 passes C6. So fo17 isolates C7 (C7 fail, C6 pass).
m=bytearray(r1k_enc); struct.pack_into('<H',m,7,17); tests.append(("C7-fo17",bytes(m),r1k_in,1000))
# C8 tok==0
m=bytearray(r1k_enc); struct.pack_into('<H',m,18,0); tests.append(("C8-tok0",bytes(m),r1k_in,1000))
# C12 dis>tok (dis=2, tok=1)
m=bytearray(r1k_enc); struct.pack_into('<H',m,24,2); tests.append(("C12-dis2>tok1",bytes(m),r1k_in,1000))
# bad mode (mode_lits=3 reserved): flags 0x0009 (0000000000001001). mode_lits bits2:0=001=1. Set to 3 (011): flags 0x000B? 0009|0002=000B (1011? 0009=1001, 000B=1011, bits2:0=011=3). Yes.
m=bytearray(r1k_enc); struct.pack_into('<H',m,16,0x000B); tests.append(("modeL3-res",bytes(m),r1k_in,1000))
# A1 raw: ds0? C2 (ds!=0). Raw ds=1. Set ds=0 (empty raw, reject? S2.2: MUST be non-zero. C2? C2 is cmp? Raw ds0? S2.2.a? Raw ds MUST non-zero. Test.
m=bytearray(a1_enc); struct.pack_into('<I',m,1,0); tests.append(("RAW-ds0",bytes(m),a1_in,1))
for name,enc,inb,cap in tests:
  # caps: exact, huge
  huge=5000 if len(inb)>10 else 1028
  print(f"{name} cap{cap}: {dec(enc,inb,cap)} huge: {dec(enc,inb,huge)}")
