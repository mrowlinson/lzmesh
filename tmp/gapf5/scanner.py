#!/usr/bin/env python3
"""gapf5 apple tie scanner — own code. For each candidate: apple encode (via
apple_xcheck enc.bin), tokdump if RAW/REPEAT+sb0, then compute rep-tie at each
token decision pos using Apple's own R trajectory. Reports Apple-verified ties.
Usage: scanner.py <cand_dir> (contains *.bin, excludes enc/dec artifacts)
"""
import os, subprocess, sys, glob, struct
import tokdump

def apple_encode(inpath, tmpd):
    os.makedirs(tmpd, exist_ok=True)
    r = subprocess.run(['./apple_xcheck','0xE05',inpath,tmpd],
                       capture_output=True, text=True)
    out = r.stdout
    # parse walk line for C/R
    is_comp = 'C(ds=' in out
    return out, os.path.join(tmpd,'enc.bin'), is_comp

def apple_traj(encpath, inpath):
    """Returns (dumpable, tokens_info, R_traj) or (False, reason, None).
    tokens_info: list of (tok_idx, out_before, lit_run, mlen, d, sel, R_before, R_after)
    """
    enc = open(encpath,'rb').read()
    exp = open(inpath,'rb').read()
    blocks = tokdump.walk(enc)
    # must be single COMP + END? allow multi but handle first only? require all COMP dumpable
    out = bytearray(); rep=[1,1,1,1]
    infos=[]
    for b in blocks:
        if b[0]=='END': break
        if b[0]=='RAW':
            _,bpos,blen,ds=b
            out+=enc[bpos+5:bpos+5+ds]
            # raw leaves recents unchanged (S3.12.c restore) — no update
            continue
        if b[0]!='COMP': return False, f'badblock {b}', None
        _,bpos,blen,ds,bo,fo=b
        r = tokdump.dump_comp(enc,bpos,ds,bo,fo)
        if 'err' in r: return False, r, None
        lit=r['subs']['lit']; toks=r['subs']['tok']; lens=r['subs']['len']; dsyms=r['subs']['dist']
        dist_vals=[]
        for s in dsyms:
            sb=(s>>3)&0x1F
            if sb!=0: return False, {'err':'need-suffix','syms':dsyms.hex()}, None
            dist_vals.append((8<<sb)+(s&7)-7)
        lit_cur=[0]; blk_start=len(out)
        if len(out)==0:
            if len(lit)==0: return False,'S4.1b',None
            out.append(lit[0]); lit_cur[0]=1
        len_cur=[0]; dq=[0]
        for t in toks:
            R_before=tuple(rep)
            out_before=len(out)
            try:
                lr,ml,d,sel=tokdump.replay_token(t,None,rep,len_cur,lens,dq,dist_vals)
            except IndexError as e:
                return False, f'replay {e}', None
            for _ in range(lr):
                if len(out)>=blk_start+ds: break
                out.append(lit[lit_cur[0]]); lit_cur[0]+=1
            if d==0 or d>len(out): return False, f'C13 d={d} out={len(out)}', None
            for _ in range(ml):
                if len(out)>=blk_start+ds: break
                out.append(out[len(out)-d])
            infos.append((len(infos),out_before,lr,ml,d,sel,R_before,tuple(rep)))
            if len(out)>=blk_start+ds:
                # block filled; remaining tokens should be none (terminator overrun handled by clamp)
                # continue to consume (clamped to 0) for R tracking? terminator already processed.
                pass
    if bytes(out)!=exp:
        return False, f'replay-mismatch {len(out)} vs {len(exp)}', None
    return True, infos, exp

def rep_ties_at(buf, p, R, minlen=2):
    valid=[]
    for i,d in enumerate(R):
        if 1<=d<=p:
            # match len capped by remaining
            L=0
            while p+L<len(buf) and buf[p+L]==buf[p-d+L]: L+=1
            valid.append((i,d,L))
    # strict: best distinct
    if not valid: return None
    best=max(L for _,_,L in valid)
    if best<minlen: return None
    slots=[(s,d) for s,d,L in valid if L==best]
    if len(set(d for _,d in slots))>=2:
        return (best,slots,valid)
    return None

def main():
    cdir=sys.argv[1] if len(sys.argv)>1 else '.'
    files=sorted(glob.glob(os.path.join(cdir,'*.bin')))
    # exclude harness artifacts
    files=[f for f in files if os.path.basename(f) not in ('enc.bin',) and '/lt' not in f and '/t1' not in f and '/t2' not in f]
    print(f'files={len(files)}')
    n_comp=0; n_dump=0; n_tie=0
    for fp in files:
        bn=os.path.basename(fp)
        if bn.startswith('in_n16'): continue
        tmpd=f'scan_{bn}'
        out,enc,is_comp=apple_encode(fp,tmpd)
        if not is_comp: continue
        n_comp+=1
        ok,infos,exp=apple_traj(enc,fp)
        if not ok:
            # print(f'{bn}: UNDUMPABLE {infos}')
            continue
        n_dump+=1
        buf=exp
        for (idx,out_before,lr,ml,d,sel,Rb,Ra) in infos:
            p=out_before+lr  # decision pos
            t=rep_ties_at(buf,p,Rb,2)
            if t:
                L,slots,valid=t
                print(f'TIE {bn} tok{idx} p={p} R={Rb} L={L} slots={slots} valid={valid} took_sel={sel} d={d} ml={ml} lr={lr}')
                n_tie+=1
    print(f'comp={n_comp} dump={n_dump} ties={n_tie}')

if __name__=='__main__':
    main()
