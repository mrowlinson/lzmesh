# w1_extra2.py — D04 mechanism: count0 must be RAW?
from w1_gen import emit, L256, M11
main1=L256({0x41:1,0x42:1}); meta1=M11({0:1,1:1})
mainH=L256({0x41:1,0x42:2,0x43:2}); metaH=M11({0:1,1:2,2:2})
# D04e: all-zero-counts RAW. lit HUFFMAN count1, tok RAW, len RAW0, dist RAW0.
emit("D04e",[0x41],[0x06]*5,[],[],[],[2,0,0,0],{0:([0x41],main1,meta1,[8])},41)
# D04c2: len HUFFMAN count0 header-only, resized N=49 (6 toks) for C6.
emit("D04c2",[0x41],[0x06]*6,[],[],[],[2,0,2,0],{0:([0x41],main1,meta1,[8]),2:("headeronly",mainH,metaH,[8])},49)
# D04f: dist REPEAT count0 (same carrier as D04e + dist REPEAT0).
emit("D04f",[0x41],[0x06]*5,[],[],[],[2,0,0,1],{0:([0x41],main1,meta1,[8])},41)
print("extra2 done")
