# hashcheck.py — replicate harness inputs, compute L1 buckets. Args: P L d e
import sys
P,L,d,elen=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
n=1600; S=P-d
C=0x5D97CB4C1DB10000; hb=15; sh=64-hb
rng=0xC0FFEE
def xs():
    global rng
    rng^=(rng<<13)&0xFFFFFFFF; rng&=0xFFFFFFFF
    rng^=rng>>17; rng^=(rng<<5)&0xFFFFFFFF; rng&=0xFFFFFFFF
    return rng
T=[0]*n
for i in range(n): T[i]=(xs()>>9)&0xFF
for i in range(2,n):
    if T[i]==T[i-1]==T[i-2]: T[i]^=0xFF
for i in range(L): T[S+i]=0x41+i; T[P+i]=0x41+i
T[S-1]=0x00; T[P-1]=0xFF; T[S+L]=0x00; T[P+L]=0xFF
if elen:
    for i in range(elen): w=0x61+(i%26); T[80+i]=w; T[100+i]=w
    T[79]=0x00; T[99]=0xFF; T[80+elen]=0x00; T[100+elen]=0xFF
for i in range(600,n): T[i]=0x58
def u64(pos): return sum(T[pos+i]<< (8*i) for i in range(8))
def bucket(pos): return ((u64(pos)*C)&0xFFFFFFFFFFFFFFFF)>>sh
def u48(pos): return sum(T[pos+i]<<(8*i) for i in range(6))
bS=bucket(S); bP=bucket(P)
print("S",S,"P",P,"bS %05x"%bS,"bP %05x"%bP,"same" if bS==bP else "DIFF")
print("u48S %012x u48P %012x same6B"% (u48(S),u48(P)), u48(S)==u48(P))
# top2
print("top2S %02x%02x top2P %02x%02x"% (T[S+6],T[S+7],T[P+6],T[P+7]))
# check intervening overwrites: positions q in S+1..P-1 with same bucket as P
ovs=[q for q in range(S+1,P) if bucket(q)==bP]
print("overwriters S+1..P-1 same bucket:",ovs)
for q in ovs[:5]:
    print(" q",q,"u48 %012x"%u48(q),"match6B",u48(q)==u48(P))
# also check 6B equality anywhere before P (accidental V copies)
copies=[q for q in range(0,P) if q!=S and u48(q)==u48(P)]
print("6B copies before P (excl S):",copies[:10])
