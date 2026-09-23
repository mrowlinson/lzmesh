import sys
sys.path.insert(0, '.')
from parse2b import parse_stream, replay
r = parse_stream('tHuff.enc')
orig = open('tHuff.bin','rb').read()
rr0 = replay([r['blocks'][0]])
assert rr0['out']==orig[:len(rr0['out'])]
b0, b1 = r['blocks'][0], r['blocks'][1]
recent = list(rr0['toks'][-1]['recent_after'])
lit = b1['subs']['lit']; tok = b1['subs']['tok']; lb = b1['subs']['len']; dd = b1['dists']
out = bytearray(rr0['out'])  # seed cross-block window
base0 = len(out)
st = {"lip":0,"lep":0,"dp":0}
def dl(short, esc):
    if short!=esc: return short
    e=lb[st["lep"]]; st["lep"]+=1
    if e==255:
        e=lb[st["lep"]]|(lb[st["lep"]+1]<<8)|(lb[st["lep"]+2]<<16)|(lb[st["lep"]+3]<<24); st["lep"]+=4
    return esc+e
bad_at=None
for ti, t in enumerate(tok):
    rb = list(recent)
    lit_short=(t>>6)&3; new=(t>>5)&1
    if new: ls=t&0x1F; lim=31; rep=None
    else: rep=(t>>3)&3; ls=t&7; lim=7
    lr=dl(lit_short,3); mc=dl(ls,lim); ml=mc+2
    if new: d=dd[st["dp"]]; st["dp"]+=1; kind='NEW'
    else: d=recent[rep]; kind=f'REP{rep}'
    if new:
        for j in range(3,0,-1): recent[j]=recent[j-1]
        recent[0]=d
    else:
        dd0=recent[rep]
        for j in range(min(rep,3),0,-1): recent[j]=recent[j-1]
        recent[0]=dd0
    pre=len(out)-base0
    out.extend(lit[st["lip"]:st["lip"]+lr]); st["lip"]+=lr
    for _ in range(ml): out.append(out[len(out)-d])
    seg=bytes(out[base0+pre:]); exp=orig[base0+pre:base0+pre+len(seg)]
    if seg!=exp and bad_at is None:
        bad_at=ti
        print(f"FIRST DIV at tok{ti} {t:02x} {kind} D={d} L={ml} lit={lr} mc={mc} rb={rb}")
        for k in range(len(seg)):
            if k>=len(exp) or seg[k]!=exp[k]:
                print("  byte+%d: got %02x want %02x"%(k,seg[k],exp[k]) if k < len(exp) else "  byte+%d: extra %02x"%(k,seg[k]))
                break
        print(f"  pre={pre} seglen={len(seg)}")
        lo=max(0,ti-3)
        print("  ctx:", [f"{tok[j]:02x}" for j in range(lo,min(len(tok),ti+4))])
        break
print("bad_at=", bad_at, "ntok=", len(tok))
print("blk1 out len=", len(out)-base0, "want", b1['ds'], "lip", st["lip"], "/", len(lit), "dp", st["dp"], "/", len(dd), "lep", st["lep"], "/", len(lb))
