#!/usr/bin/env python3
# run_u567.py — U6 short L6 @d1024, U7 rep2/3 L2, U10 edges, U8 needcap
import os, sys, json, csv
sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder3")
import q3lib as q
ROOT=q.ROOT
LOG=open(os.path.join(ROOT,"logs","U567-3.log"),"w")
CSV=open(os.path.join(ROOT,"U567-3.csv"),"w",newline="")
W=csv.writer(CSV); W.writerow(["grid","P","d","K","s","N","enc","min_ns","verdict","tb","ml","tc","msg"])
def cell_single(grid,N,P,d,K,s,helpers=True,cap=12):
    tag=f"{grid}-P{P}-d{d}-K{K}-s{s}-h{int(helpers)}"
    buf,msg=q.build_single(N,P,d,K,seed_f=s,seed_isl=101,helpers=helpers)
    if buf is None:
        LOG.write(f"{tag} OOB {msg}\n"); LOG.flush(); return
    p=q.save_inp(buf,tag)
    r=q.qh_encdec(p,tag,trials=7)
    sol=q.solve_stream(r['enc_bytes'],r['inp_bytes'],cap_bits=cap)
    if sol.get('ok'):
        c=q.classify_P(sol,P,K)
        v=c.get('v'); tb=c.get('tb',''); ml=c.get('ml','')
        try:
            blks,_,_,_=q.walk_blocks(r['enc_bytes'])
            tcs=[]
            for b in blks:
                if b['tag']==1:
                    f=q.parse_comp_footer(r['enc_bytes'],b)
                    tcs.append(str(f['tc']))
            tc=",".join(tcs)
        except: tc=""
        LOG.write(f"{tag} enc={r['enc']} min_ns={r['min_ns']} v={v} tb={tb} ml={ml} tc={tc} {c}\n"); LOG.flush()
        W.writerow([grid,P,d,K,s,N,r['enc'],r['min_ns'],v,tb,ml,tc,str(c)]); CSV.flush()
    else:
        m=sol.get('msg','')
        LOG.write(f"{tag} enc={r['enc']} FAIL {m}\n"); LOG.flush()
        W.writerow([grid,P,d,K,s,N,r['enc'],r['min_ns'],"FAIL","","","","",m]); CSV.flush()

# U6 short L6 @d1024: try different P (1000? 3000? 5000?) with helpers, K6
for P in [1000,2000,3000,5000]:
    for K in [6,12]:
        for s in [1]:
            cell_single("U6short",8000,P,1024,K,s,helpers=True)
    LOG.write(f"CHECKPOINT U6short-P{P}\n"); LOG.flush()
    print(f"CHECKPOINT U6short-P{P}",flush=True)
# U6 d512 P2000 K12 (state vs range): try P1000/3000/5000 d512 K12
for P in [1000,2000,3000,5000]:
    cell_single("U6d512",8000,P,512,12,1,helpers=True)
    LOG.write(f"CHECKPOINT U6d512-P{P}\n"); LOG.flush()
    print(f"CHECKPOINT U6d512-P{P}",flush=True)
# U6 stronger helpers? try 4x post? For P2000 d1024 K6, try with extra helpers (manual: add 2 more post? Our add_helpers fixed 2 post+2 big. To strengthen, plant extra periodic at P+192/256? Let's do custom.)
def cell_strong_helpers(P,d,K):
    import random
    N=8000; s=1
    buf,msg=q.build_single(N,P,d,K,seed_f=s,seed_isl=101,helpers=True)
    # add 2 more post helpers at P+192, P+256
    for H in [P+192,P+256]:
        if H+16<=N:
            q.plant_periodic(buf,H,8,16,seed=9100+H)
    tag=f"U6strong-P{P}-d{d}-K{K}"
    p=q.save_inp(buf,tag)
    r=q.qh_encdec(p,tag,trials=7)
    sol=q.solve_stream(r['enc_bytes'],r['inp_bytes'],cap_bits=12)
    c=q.classify_P(sol,P,K) if sol.get('ok') else {"v":sol.get('msg')}
    LOG.write(f"{tag} enc={r['enc']} min_ns={r['min_ns']} v={c}\n"); LOG.flush()
    W.writerow(["U6strong",P,d,K,s,N,r['enc'],r['min_ns'],c.get('v'),c.get('tb',''),c.get('ml',''),"",str(c)]); CSV.flush()
for K in [6,12]:
    cell_strong_helpers(2000,1024,K)
LOG.write("CHECKPOINT U6strong\n"); LOG.flush()
print("CHECKPOINT U6strong",flush=True)

# U7 rep2/3 L2: priors d10/d20/d30 L12 @400/600/800, P1000 L2 d? recent?
# Need to understand recent stack after priors. Priors: plant matches at 400 (d10), 600 (d20), 800 (d30), each L12. After priors, recent = [d30, d20?, d10?, 1?]? Order depends on discovery order (400,600,800 sequential). After 400: recent=[10,1,1,1]. After 600: recent=[20,10,1,1]. After 800: recent=[30,20,10,1]. So recent0=30, recent1=20, recent2=10, recent3=1. P1000 L2 with d20 = recent1 (rep1). For rep2, need d10 (recent2). For rep3, need d1 (recent3=1). Test rep2 L2 (d10) and rep3 L2 (d1).
def build_rep(N,P_priors,P_target,L_target,d_target,seed_f=1):
    # priors: list of (pos,d,L)
    buf=q.filler(N,seed_f)
    # plant priors
    for (pos,d,L) in P_priors:
        Q=pos-d
        isl=q.island(L,seed=200+pos)
        q.plant(buf,Q,isl); q.plant(buf,pos,isl)
        q.guard_pair(buf,Q,pos,L)
    # plant target
    Q=P_target-d_target
    isl=q.island(L_target,seed=999)
    # for rep, need Q bytes == P bytes? Yes, plant same island at Q and P. But Q may overlap priors? Ensure Q not overlapping priors? For P1000 d10, Q=990. Priors at 400,600,800 (each L12). Q990 not overlapping. Good. For d1, Q=999, touching P? Q+L=1001==P+1? Overlap? L2 d1: Q=999, P=1000, Q region [999,1001), P region [1000,1002). Overlap 1 byte. Need periodic handling? For d1 L2, need buf[999]==buf[1000] and buf[1000]==buf[1001]? That's 3 bytes same? Actually match d1 L2 at P1000 means buf[1000:1002]==buf[999:1001]. So buf[1000]==buf[999] and buf[1001]==buf[1000]. So 3 bytes same (run of 3). Plant by setting 3 bytes same.
    if d_target==1 and L_target==2:
        # run of 3
        b=isl[0]
        buf[Q]=b; buf[P_target]=b; buf[P_target+1]=b
        # guards: Q-1 != P-1? Q-1=998, P-1=999. 998 vs 999 (both? 999 is b, 998 random). If equal, tweak 998. Q+L=1001, P+L=1002. 1001 is b, 1002 random. If equal, tweak 1002.
        if buf[998]==buf[999]:
            buf[998]=(buf[998]+1)&0xFF
        if buf[1001]==buf[1002]:
            buf[1002]=(buf[1002]+1)&0xFF
    else:
        q.plant(buf,Q,isl); q.plant(buf,P_target,isl)
        q.guard_pair(buf,Q,P_target,L_target)
    q.add_helpers(buf,P_target)
    return buf
for (d_target,rep) in [(20,1),(10,2),(1,3)]:
    priors=[(400,10,12),(600,20,12),(800,30,12)]
    buf=build_rep(8000,priors,1000,2,d_target,seed_f=1)
    tag=f"U7-rep{rep}-d{d_target}"
    p=q.save_inp(buf,tag)
    r=q.qh_encdec(p,tag,trials=7)
    sol=q.solve_stream(r['enc_bytes'],r['inp_bytes'],cap_bits=12)
    c=q.classify_P(sol,1000,2) if sol.get('ok') else {"v":sol.get('msg')}
    LOG.write(f"{tag} enc={r['enc']} min_ns={r['min_ns']} v={c} priors={priors}\n"); LOG.flush()
    W.writerow(["U7",1000,d_target,2,1,8000,r['enc'],r['min_ns'],c.get('v'),c.get('tb',''),c.get('ml',''),"",str(c)]); CSV.flush()
    # also log all matches to see priors found?
    if sol.get('ok'):
        LOG.write(f"  matches={sol['matches'][:12]}\n"); LOG.flush()
LOG.write("CHECKPOINT U7\n"); LOG.flush()
print("CHECKPOINT U7",flush=True)

# U10 edges already covered in U3 (1283-87). Re-log? Already have. Skip, but do 1039-1041? Already have. So U10 done via U3.
# U8 needcap: P996/1020/1044 s1 tot13-14? Q1FINDER2 had NEED-CAP at P996/1020/1044 s1, P400 6 cells. Our builder solved P400 (no NEED-CAP). Try P996/1020/1044 with our builder + cap16? Use single? Q1FINDER2 U3 skip used contest ds [12,40]? NEED-CAP at P996/1020/1044 s1. Let's try contest ds [12,40] P996/1020/1044 s1 with cap16.
for P in [996,1020,1044]:
    for cap in [12,16]:
        ds=[12,40]
        buf,msg=q.build_ncollide(8000,P,12,ds,seed_f=1,seed_isl=101,helpers=True)
        tag=f"U8-P{P}-cap{cap}"
        p=q.save_inp(buf,tag)
        r=q.qh_encdec(p,tag,trials=3)
        sol=q.solve_stream(r['enc_bytes'],r['inp_bytes'],cap_bits=cap)
        c=q.classify_P(sol,P,12) if sol.get('ok') else {"v":sol.get('msg')}
        LOG.write(f"{tag} enc={r['enc']} v={c} msg={sol.get('msg')}\n"); LOG.flush()
        W.writerow(["U8",P,0,0,1,8000,r['enc'],r['min_ns'],c.get('v'),"","","",str(c)]); CSV.flush()
LOG.write("CHECKPOINT U8\n"); LOG.flush()
print("CHECKPOINT U8",flush=True)
LOG.close(); CSV.close()
print("U567 done")
