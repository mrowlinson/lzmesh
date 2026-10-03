#!/usr/bin/env python3
# mk_reforms.py — r18-memo Q2 reforms (bed-only, NVME inputs).
# usage: python3 mk_reforms.py <src-dir>  (reads enc_unionp.c, writes enc_r1out.c/enc_r2early.c/enc_r2trail.c)
import sys
R = sys.argv[1]
u = open(f'{R}/enc_unionp.c').read()
helper = '''__attribute__((noinline)) static void
m18_diet_drain(int32_t *head, int32_t *prev, uint32_t *big,
               uint32_t *small, unsigned char *vis,
               const uint8_t *src, size_t size, unsigned hb,
               int level, const unsigned char *i5v,
               const unsigned char *i5m,
               const lzmesh_i5_mode *md, lzmesh_t4_q *q) {
    if (q->n != 0u)
        lzmesh_t4_drain(head, prev, big, small, vis, src, size, hb,
                        level, i5v, i5m, md, q);
}
static size_t lzmesh_u37_parse('''
a0 = 'static size_t lzmesh_u37_parse('
assert u.count(a0) == 1
u = u.replace(a0, helper)
hcall16 = '''                m18_diet_drain(head, prev, big, small, vis, src,
                                size, hb, level, i5v, i5m, &i5md,
                                &t4q);'''
hcall12 = '''            m18_diet_drain(head, prev, big, small, vis, src,
                            size, hb, level, i5v, i5m, &i5md,
                            &t4q);'''
s2b = '''                if (t4q.n != 0u)
                    lzmesh_t4_drain(head, prev, big, small, vis, src,
                                    size, hb, level, i5v, i5m, &i5md,
                                    &t4q);'''
assert u.count(s2b) == 1
u = u.replace(s2b, hcall16)
s5 = '''            if (level == 9 && r6_t4lag
                && t4q.n != 0u)
                lzmesh_t4_drain(head, prev, big, small, vis, src,
                                size, hb, level, i5v, i5m, &i5md,
                                &t4q);'''
assert u.count(s5) == 1
u = u.replace(s5, '''            if (level == 9 && r6_t4lag)
''' + hcall12)
s7 = '''                if (!cis_rep
                    && t4q.n != 0u)
                    lzmesh_t4_drain(head, prev, big, small, vis, src,
                                    size, hb, level, i5v, i5m, &i5md,
                                    &t4q);'''
assert u.count(s7) == 1
u = u.replace(s7, '''                if (!cis_rep)
''' + hcall16)
open(f'{R}/enc_r1out.c', 'w').write(u)
print('r1 ok')
e = open(f'{R}/enc_unionp.c').read()
e5 = '''            if (level == 9 && r6_t4lag
                && t4q.n != 0u)
                lzmesh_t4_drain(head, prev, big, small, vis, src,
                                size, hb, level, i5v, i5m, &i5md,
                                &t4q);'''
assert e.count(e5) == 1
e = e.replace(e5, '''            if (level == 9 && r6_t4lag)
                if (t4q.n != 0u)
                    lzmesh_t4_drain(head, prev, big, small, vis, src,
                                    size, hb, level, i5v, i5m, &i5md,
                                    &t4q);''')
e7 = '''                if (!cis_rep
                    && t4q.n != 0u)
                    lzmesh_t4_drain(head, prev, big, small, vis, src,
                                    size, hb, level, i5v, i5m, &i5md,
                                    &t4q);'''
assert e.count(e7) == 1
e = e.replace(e7, '''                if (!cis_rep)
                    if (t4q.n != 0u)
                        lzmesh_t4_drain(head, prev, big, small, vis, src,
                                        size, hb, level, i5v, i5m, &i5md,
                                        &t4q);''')
open(f'{R}/enc_r2early.c', 'w').write(e)
print('r2early ok')
t = open(f'{R}/enc_unionp.c').read()
t2a = '''            if (level == 9 && r6_t4lag
                && r6_t4pd) {'''
assert t.count(t2a) == 1
t = t.replace(t2a, '''            if (level == 9 && r6_t4lag
                && r6_t4pd
                && t4q.n != 0u) {''')
t2b = '''                if (t4q.n != 0u)
                    lzmesh_t4_drain(head, prev, big, small, vis, src,
                                    size, hb, level, i5v, i5m, &i5md,
                                    &t4q);'''
assert t.count(t2b) == 1
t = t.replace(t2b, '''                lzmesh_t4_drain(head, prev, big, small, vis, src,
                                size, hb, level, i5v, i5m, &i5md,
                                &t4q);''')
open(f'{R}/enc_r2trail.c', 'w').write(t)
print('r2trail ok')
