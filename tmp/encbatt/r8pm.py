#!/usr/bin/env python3
"""R8: exact package-merge reimplementation (from lzmesh_enc.c pack1_solve).
Expansion overflow (>256 leaves): C pm_expand returns 0 -> cmp==0 vs
everything -> node pins its position in insertion sort. Replicated exactly
via pinned-segment stable sort.
"""
V0 = dict(lexdir=1, prefix='short', expand='left', child='minleft',
          base='asc', listorder='pkgfirst', pairing='droplast')
INF = 10 ** 9

class PM:
    def __init__(self, freq, nsym, limit, key=None):
        self.K = key or dict(V0)
        self.nsym = nsym
        self.limit = limit
        self.pool = []   # [w, l, r]
        self.syms = [i for i in range(nsym) if freq[i]]
        for s in self.syms:
            self.pool.append([freq[s], -1, s])
        self.n = len(self.syms)
        self.exp = {}    # idx -> tuple or None (overflow)

    def expansion(self, idx):
        if idx in self.exp:
            return self.exp[idx]
        w, l, r = self.pool[idx]
        if l == -1:
            self.exp[idx] = (r,)
            return self.exp[idx]
        out = []
        st = [idx]
        while st:
            c = st.pop()
            _, ll, rr = self.pool[c]
            if ll == -1:
                out.append(rr)
                if len(out) > 256:
                    self.exp[idx] = None
                    return None
            else:
                if self.K['expand'] == 'left':
                    st.append(rr); st.append(ll)
                else:
                    st.append(ll); st.append(rr)
        self.exp[idx] = tuple(out)
        return self.exp[idx]

    def skey(self, idx):
        # sort key for NON-overflow nodes; None if overflow (pinned)
        e = self.expansion(idx)
        if e is None:
            return None
        s = 1 if self.K['lexdir'] == 1 else -1
        if self.K['prefix'] == 'short':
            lex = tuple(s * x for x in e)
            plen = len(e)
        else:  # longer-first: sentinel inverts prefix rule
            lex = tuple(s * x for x in e) + (s * INF,)
            plen = -len(e)
        return (self.pool[idx][0], lex, plen)

    def sort(self, lst):
        # exact insertion-sort-with-pins equivalent: pinned nodes (key None)
        # keep positions; sort each free segment stably by key.
        keys = [self.skey(i) for i in lst]
        out = list(lst)
        j = 0
        N = len(lst)
        while j < N:
            if keys[j] is None:
                j += 1
                continue
            k = j
            while k < N and keys[k] is not None:
                k += 1
            seg = out[j:k]
            seg.sort(key=lambda idx: self.skey(idx))
            out[j:k] = seg
            j = k
        return out

    def solve(self):
        K = self.K
        n = self.n
        if n < 2 or self.limit < 1 or self.limit > 10:
            return None
        if n > (1 << self.limit):
            return None
        cur = list(range(n))
        if K['base'] == 'desc':
            cur.reverse()
        cur = self.sort(cur)
        for lv in range(1, self.limit):
            idxs = list(cur)
            if len(idxs) & 1:
                idxs = idxs[1:] if K['pairing'] == 'dropfirst' else idxs[:-1]
            pkgs = []
            for i in range(0, len(idxs), 2):
                a, b = idxs[i], idxs[i + 1]
                l, r = (a, b) if K['child'] == 'minleft' else (b, a)
                self.pool.append([self.pool[a][0] + self.pool[b][0], l, r])
                pkgs.append(len(self.pool) - 1)
            leaves = list(range(n))
            if K['base'] == 'desc':
                leaves.reverse()
            cur = self.sort(pkgs + leaves if K['listorder'] == 'pkgfirst'
                            else leaves + pkgs)
        take = 2 * n - 2
        if len(cur) < take:
            return None
        lens = [0] * self.nsym
        for k in range(take):
            e = self.expansion(cur[k])
            if e is None:
                return None
            for s in e:
                if s >= self.nsym:
                    return None
                lens[s] += 1
                if lens[s] > self.limit:
                    return None
        if sum(1 << (16 - l) for l in lens if l) != 0x10000:
            return None
        return lens

def pm_solve(freq, nsym, limit, key=None):
    return PM(freq, nsym, limit, key).solve()
