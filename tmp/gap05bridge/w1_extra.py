# w1_extra.py — D04 follow-ups. count0-HUFFMAN mechanism.
import json, os
from w1_gen import emit, L256, M11, K_carrier
mainL=L256({0x41:1,0x42:2,0x43:2}); metaL=M11({0:1,1:2,2:2})
# D04b: dist HUFFMAN count0, NO dist header written (decoder-skip test)
l,t,lb,d,ds,N=K_carrier([0x41,0x42,0x43])
emit("D04b",l,t,lb,[],[],[2,1,0,2],{0:([0x41,0x42,0x43],mainL,metaL,[8])},N)
# D04c: len HUFFMAN count0 header-only. carrier: 5x rep Ml8, lit1, len0
main1=L256({0x41:1,0x42:1}); meta1=M11({0:1,1:1})
mainH=L256({0x41:1,0x42:2,0x43:2}); metaH=M11({0:1,1:2,2:2})
emit("D04c",[0x41],[0x06]*5,[],[],[],[2,0,2,0],{0:([0x41],main1,meta1,[8]),2:("headeronly",mainH,metaH,[8])},41)
# D04d: len REPEAT count0 control (same carrier, len REPEAT)
emit("D04d",[0x41],[0x06]*5,[],[],[],[2,0,1,0],{0:([0x41],main1,meta1,[8])},41)
print("extra done")
