#!/usr/bin/env python3
"""mk_memcensus.py: instrumented lzmesh_enc.c copy counting memset/calloc per site.

Usage: mk_memcensus.py <portdir> <outdir>
Writes <outdir>/lzmesh_enc_mem.c + builds nothing (caller compiles).
Counters dump via destructor to stderr as MEMC lines: MEMC <kind> <line> <calls> <bytes>.
"""
import re
import sys

portdir, outdir = sys.argv[1], sys.argv[2]
src = open(f"{portdir}/src/lzmesh_enc.c").read().split("\n")

prelude = r'''
/* MEMC census prelude (bed-only, never merged). */
#include <stdio.h>
static unsigned long memc_calls[21000], memc_bytes[21000];
static unsigned long mccc_calls[21000], mccc_bytes[21000];
static void memc_add(int line, unsigned long n){ memc_calls[line]++; memc_bytes[line]+=n; }
static void mccc_add(int line, unsigned long n){ mccc_calls[line]++; mccc_bytes[line]+=n; }
#define MSET(line,dst,v,n) (memc_add(line,(unsigned long)(n)), memset((dst),(v),(n)))
#define MCALL(line,n,s) (mccc_add(line,(unsigned long)(n)*(unsigned long)(s)), calloc((n),(s)))
__attribute__((destructor)) static void memc_dump(void){
    int i;
    for(i=0;i<21000;i++) if(memc_calls[i]) fprintf(stderr,"MEMC memset %d %lu %lu\n",i,memc_calls[i],memc_bytes[i]);
    for(i=0;i<21000;i++) if(mccc_calls[i]) fprintf(stderr,"MEMC calloc %d %lu %lu\n",i,mccc_calls[i],mccc_bytes[i]);
}
'''

out = []
ns = nc = 0
for i, ln in enumerate(src, start=1):
    if re.search(r'^[^*]*[^_a-zA-Z]memset\s*\(', ln):
        ln = re.sub(r'memset\s*\(', f'MSET({i},', ln, count=1)
        ns += 1
    if re.search(r'calloc\s*\(', ln) and 'calloc(' in ln and not ln.strip().startswith('*') and not ln.strip().startswith('/*'):
        ln = re.sub(r'calloc\s*\(', f'MCALL({i},', ln, count=1)
        nc += 1
    out.append(ln)

# insert prelude after last #include block (after line with string.h include)
ins = 0
for i, ln in enumerate(out):
    if ln.startswith('#include'):
        ins = i + 1
out.insert(ins, prelude)
open(f"{outdir}/lzmesh_enc_mem.c", "w").write("\n".join(out))
print(f"instrumented memset={ns} calloc={nc}")
