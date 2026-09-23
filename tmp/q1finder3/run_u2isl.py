#!/usr/bin/env python3
import os, sys
sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder3")
import q3lib as q
ROOT=q.ROOT
LOG=open(os.path.join(ROOT,"logs","U2isl-3.log"),"w")
for isl in [1,2,3,4,5,6,7,8,101,102,201,301]:
    buf,msg=q.build_ncollide(8000,1000,12,[12,28,40,52],seed_f=1,seed_isl=isl,helpers=True)
    p=q.save_inp(buf,f"U2isl-{isl}")
    r=q.qh_encdec(p,f"U2isl-{isl}",trials=7)
    sol=q.solve_stream(r['enc_bytes'],r['inp_bytes'],cap_bits=12)
    c=q.classify_P(sol,1000,12) if sol.get('ok') else {"v":"FAIL","msg":sol.get('msg')}
    LOG.write(f"isl{isl} enc={r['enc']} min_ns={r['min_ns']} v={c}\n"); LOG.flush()
    print(f"isl{isl} {c}",flush=True)
LOG.close()
