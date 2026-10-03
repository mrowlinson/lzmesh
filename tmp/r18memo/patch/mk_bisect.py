#!/usr/bin/env python3
# mk_bisect.py — r18-memo Q1 bisections (bed-only, NVME inputs).
# usage: python3 mk_bisect.py <src-dir>  (reads enc_tip.c/enc_unionp.c, writes enc_bisA.c/enc_site1.c)
import sys
R = sys.argv[1]
u = open(f'{R}/enc_unionp.c').read()
s2c = '''            /* R15-ML9-DRAIN: skip empty drain (n==0 <=> body is flag
             * 1->0 + n=0 stores only, unobservable single-threaded;
             * memo ANSWER-r15-mL9-1-ADD1: 79% empty mL9, IDENT 6/6).
             * R18 merge: D20 prefetch verbatim (outer arm untouched);
             * diet gates the drain call only (both ships preserved). */
'''
assert u.count(s2c) == 1
u = u.replace(s2c, '')
s2b = '''                if (t4q.n != 0u)
                    lzmesh_t4_drain(head, prev, big, small, vis, src,
                                    size, hb, level, i5v, i5m, &i5md,
                                    &t4q);'''
assert u.count(s2b) == 1
u = u.replace(s2b, '''                lzmesh_t4_drain(head, prev, big, small, vis, src,
                                size, hb, level, i5v, i5m, &i5md,
                                &t4q);''')
s5 = '''            /* R15-ML9-DRAIN: skip empty drain (same proof as peek site). */
            if (level == 9 && r6_t4lag
                && t4q.n != 0u)'''
assert u.count(s5) == 1
u = u.replace(s5, '''            if (level == 9 && r6_t4lag)''')
s7 = '''                /* R15-ML9-DRAIN: skip empty drain (same proof). */
                if (!cis_rep
                    && t4q.n != 0u)'''
assert u.count(s7) == 1
u = u.replace(s7, '''                if (!cis_rep)''')
open(f'{R}/enc_bisA.c', 'w').write(u)
print('bisA ok')
t = open(f'{R}/enc_tip.c').read()
a1 = '''            /* T4: L9 peek drains (L3-shape; LANE-T4 s04-n257 take10). */
            if (level == 9 && r6_t4lag'''
assert t.count(a1) == 1
t = t.replace(a1, '''            /* T4: L9 peek drains (L3-shape; LANE-T4 s04-n257 take10). */
            /* R15-ML9-DRAIN: skip empty drain (n==0 <=> body is flag
             * 1->0 + n=0 stores only, unobservable single-threaded;
             * memo ANSWER-r15-mL9-1-ADD1: 79% empty mL9, IDENT 6/6).
             * R18 merge: D20 prefetch verbatim (outer arm untouched);
             * diet gates the drain call only (both ships preserved). */
            if (level == 9 && r6_t4lag''')
a2 = '''                    __builtin_prefetch((const void *)&big[r17_ps1], 0, 3);
                }
                lzmesh_t4_drain(head, prev, big, small, vis, src,
                                size, hb, level, i5v, i5m, &i5md,
                                &t4q);'''
assert t.count(a2) == 1, t.count(a2)
t = t.replace(a2, '''                    __builtin_prefetch((const void *)&big[r17_ps1], 0, 3);
                }
                if (t4q.n != 0u)
                    lzmesh_t4_drain(head, prev, big, small, vis, src,
                                    size, hb, level, i5v, i5m, &i5md,
                                    &t4q);''')
open(f'{R}/enc_site1.c', 'w').write(t)
print('site1 ok')
