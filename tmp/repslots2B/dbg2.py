import sys
sys.path.insert(0, '.')
from parse2b import parse_stream, replay
r = parse_stream('tHuff.enc')
orig = open('tHuff.bin','rb').read()
rr = None
# replay blk0 fully
rr0 = replay([r['blocks'][0]])
print("blk0 last3 toks:")
for t in rr0['toks'][-3:]:
    print(f"  t{t['idx']} {t['tok']:02x} {t['kind']} D={t['D']} L={t['L']} lit={t['lit']} rb={t['recent_before']}")
b1 = r['blocks'][1]
print("blk1: tc=%d lc=%d litc=%d dc=%d ds=%d"%(b1['tc'],b1['lc'],b1['litc'],b1['dc'],b1['ds']))
print("blk1 last token bytes:", [f"{t:02x}" for t in b1['subs']['tok'][-5:]])
print("blk1 length bytes tail:", b1['subs']['len'][-6:])
print("blk1 lit tail:", bytes(b1['subs']['lit'][-10:]))
print("orig tail 16:", orig[-16:])
# cumulative: sum over blk1 tokens of lit+L from parsed values (need per-token decode; reuse replay error data)
# manual walk to get per-token lr/ml for last 5
lit=b1['subs']['lit']; tok=b1['subs']['tok']; lb=b1['subs']['len']; dd=b1['dists']
st={"lip":0,"lep":0,"dp":0}
recent=list(rr0['toks'][-1]['recent_after'])
rows=[]
def dl(short, esc):
    if short!=esc: return short
    e=lb[st["lep"]]; st["lep"]+=1
    if e==255:
        e=lb[st["lep"]]|(lb[st["lep"]+1]<<8)|(lb[st["lep"]+2]<<16)|(lb[st["lep"]+3]<<24); st["lep"]+=4
    return esc+e
for ti,t in enumerate(tok):
    lit_short=(t>>6)&3; new=(t>>5)&1
    if new: ls=t&0x1F; lim=31
    else: rep=(t>>3)&3; ls=t&7; lim=7
    lr=dl(lit_short,3); mc=dl(ls,lim); ml=mc+2
    if new: d=dd[st["dp"]]; st["dp"]+=1
    else: d=recent[rep]
    # update recent
    if new:
        for j in range(3,0,-1): recent[j]=recent[j-1]
        recent[0]=d
    else:
        dd0=recent[rep]
        for j in range(min(rep,3),0,-1): recent[j]=recent[j-1]
        recent[0]=dd0
    st["lip"]+=lr
    rows.append((ti,t,lr,ml,d))
tot=sum(lr+ml for _,_,lr,ml,_ in rows)
print("sum(lr+L) blk1 =", tot, " ds=", b1['ds'], " first-byte-adj=", tot+1 if False else tot)
for row in rows[-4:]:
    print("  t%d %02x lr=%d L=%d D=%d"%(row[0],row[1],row[2],row[3],row[4]))
