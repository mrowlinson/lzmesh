#!/usr/bin/env python3
"""GAPF5 scratch finder model — disposable model checker, own code only.
Sources: S3.12/S5.3/S5.8/S3.9.b/c per BOUND.md. No CRs. No S6 (beyond 1001).
Variants V1-V4 x take A1/REP-ALWAYS + V0 ceiling. See BOUND.md for assumptions A1-A8.
"""
import itertools, hashlib, sys, time, json

ALPH_BIN = [0x41, 0x42]
ALPH_TER = [0x41, 0x42, 0x43]

def match_len(buf, p, d):
    n = len(buf)
    if d < 1 or d > p:
        return 0
    maxl = n - p
    l = 0
    # forward byte-by-byte (overlap irrelevant for finder; pure memcmp vs history)
    while l < maxl and buf[p+l] == buf[p-d+l]:
        l += 1
    return l

def recents_update(R, sel, d_new=None):
    # S3.12.a: sel 0..3 rep, 4 new
    R = list(R)
    if sel == 4:
        d = d_new
    else:
        d = R[sel]
    for j in range(min(sel,3), 0, -1):
        R[j] = R[j-1]
    R[0] = d
    return R

def rep_lengths(buf, p, R):
    out = []
    for i, d in enumerate(R):
        if 1 <= d <= p:
            out.append((i, d, match_len(buf, p, d)))
        else:
            out.append((i, d, -1))  # invalid
    return out

def check_ties(repinfo, minlen):
    # repinfo: list (slot, dist, L); L=-1 invalid
    valid = [(s,d,L) for (s,d,L) in repinfo if L >= 0]
    # LOOSE: any distinct-dist equal-L>=minlen
    loose = []
    strict = []
    # group by L
    from collections import defaultdict
    byL = defaultdict(list)
    for s,d,L in valid:
        if L >= minlen:
            byL[L].append((s,d))
    for L, lst in byL.items():
        dists = set(d for s,d in lst)
        if len(dists) >= 2:
            loose.append((L, sorted(lst)))
    # STRICT: tie for BEST rep length
    if valid:
        best = max(L for s,d,L in valid)
        if best >= minlen:
            best_slots = [(s,d) for s,d,L in valid if L == best]
            if len(set(d for s,d in best_slots)) >= 2:
                strict.append((best, sorted(best_slots)))
    return loose, strict

class HashTables:
    def __init__(self):
        self.t6 = {}
        self.t4 = {}
        self.t3 = {}
    def query(self, buf, p):
        n = len(buf)
        cands = []  # (d, L, k)
        if p+6 <= n:
            k = bytes(buf[p:p+6])
            if k in self.t6:
                prev = self.t6[k]
                d = p - prev
                if 1 <= d <= p:
                    L = match_len(buf, p, d)
                    if L >= 6:
                        cands.append((d, L, 6))
        if p+4 <= n:
            k = bytes(buf[p:p+4])
            if k in self.t4:
                prev = self.t4[k]
                d = p - prev
                if 1 <= d <= p:
                    L = match_len(buf, p, d)
                    if L >= 4:
                        cands.append((d, L, 4))
        if p+3 <= n:
            k = bytes(buf[p:p+3])
            if k in self.t3:
                prev = self.t3[k]
                d = p - prev
                if 1 <= d <= p:
                    L = match_len(buf, p, d)
                    if L >= 3:
                        cands.append((d, L, 3))
        return cands
    def insert(self, buf, p):
        n = len(buf)
        if p+6 <= n:
            self.t6[bytes(buf[p:p+6])] = p
        if p+4 <= n:
            self.t4[bytes(buf[p:p+4])] = p
        if p+3 <= n:
            self.t3[bytes(buf[p:p+3])] = p

def perfect_new(buf, p):
    best_d, best_L = None, 0
    for d in range(1, p+1):
        L = match_len(buf, p, d)
        if L > best_L or (L == best_L and best_d is not None and d < best_d):
            # A7: smallest-d wins new-vs-new tie (documented assumption)
            best_d, best_L = d, L
    if best_L >= 2:
        return [(best_d, best_L)]
    return []

def parse_sim(buf, hashed=False, skip1=False, take_rule='A1', minlen_strict=2, new_min=9):
    """Returns dict: visited, strict_hits, loose_hits, trajectory.
    strict_hits: list of (pos, R_tuple, L, slots[(slot,dist)...])
    """
    n = len(buf)
    R = [1,1,1,1]
    ht = HashTables() if hashed else None
    pos = 1
    lit_pending = 0
    visited = []
    strict_hits = []
    loose_hits = []
    traj = []  # (pos, R, Lrep_best, Lnew_best, decision)
    skipped = set()
    steps = 0
    while pos < n and steps < 10000:
        steps += 1
        if pos in skipped:
            # skipped pos: no query, no insert, advance by 1 as literal? Model: skipped counts as literal pending?
            lit_pending += 1
            pos += 1
            continue
        visited.append(pos)
        Rtup = tuple(R)
        rinfo = rep_lengths(buf, pos, R)
        loose, strict = check_ties(rinfo, minlen_strict)
        for L, slots in loose:
            loose_hits.append((pos, Rtup, L, tuple(slots)))
        for L, slots in strict:
            strict_hits.append((pos, Rtup, L, tuple(slots)))
        # best rep
        valid_reps = [(s,d,L) for s,d,L in rinfo if L >= 0]
        best_rep_L = max((L for s,d,L in valid_reps), default=0)
        best_rep_slots = [(s,d) for s,d,L in valid_reps if L == best_rep_L and best_rep_L >= 2]
        # best new (found)
        if hashed:
            cands = ht.query(buf, pos)
            if cands:
                # longest wins; tie smallest d (A7)
                cands.sort(key=lambda x: (-x[1], x[0]))
                new_d, new_L = cands[0][0], cands[0][1]
            else:
                new_d, new_L = None, 0
        else:
            c = perfect_new(buf, pos)
            if c:
                new_d, new_L = c[0]
            else:
                new_d, new_L = None, 0
        new_eligible = (new_L >= new_min)  # A3: BOUND=9 per S3.9.c; ADDENDUM=3 per Apple meas
        rep_exists = (best_rep_L >= 2)
        # take decision
        decision = 'LIT'
        take_rep = False
        take_new = False
        rep_slot_choice = None
        if rep_exists:
            if take_rule == 'REP-ALWAYS':
                take_rep = True
            elif take_rule == 'A1':
                # A1: rep iff Lrep>=Lnew(eligible? or found?) — use eligible Lnew if eligible else 0?
                # Use found Lnew for comparison if eligible, else rep wins (new not takeable).
                # Documented: compare vs eligible only.
                cmp_new = new_L if new_eligible else 0
                if best_rep_L >= cmp_new:
                    take_rep = True
                else:
                    take_new = True
            else:
                raise ValueError('take_rule')
            if take_rep:
                # tie-break lowest slot (assumed; tie already recorded)
                best_rep_slots.sort()
                rep_slot_choice = best_rep_slots[0][0]
        else:
            if new_eligible:
                take_new = True
        if take_rep:
            # S5.8 step1 take as-is, no backext
            Ltake = best_rep_L
            decision = f'REP{rep_slot_choice}:L{Ltake}'
            R = recents_update(R, rep_slot_choice)
            # lit_pending flushed into token; advance past match
            # pos advancement: pos += Ltake (match covers input[pos:pos+Ltake])
            lit_pending = 0
            if hashed:
                ht.insert(buf, pos)
            pos += Ltake
            if pos <= visited[-1]:
                pos = visited[-1] + 1  # safety (Ltake>=2 so no-op)
        elif take_new:
            # S5.8 step2 backext-7 (new only), step3 long>39, else take (A2 collapse)
            k = 0
            if lit_pending > 0 and pos > 0:
                maxk = min(7, lit_pending)
                # check backwards: buf[pos-1-j] vs buf[pos-new_d-1-j]
                for j in range(maxk):
                    if pos-1-j < 0 or pos-new_d-1-j < 0:
                        break
                    if buf[pos-1-j] == buf[pos-new_d-1-j]:
                        k += 1
                    else:
                        break
            Ltake = new_L + k
            # backext consumes k literals: new match starts at pos-k
            decision = f'NEWd{new_d}:L{new_L}+bx{k}={Ltake}'
            R = recents_update(R, 4, new_d)
            lit_pending = max(0, lit_pending - k)
            # lit_pending flushed; advance: original pos + new_L (backext part already counted? pos-k+Ltake = pos+new_L)
            lit_pending = 0
            if hashed:
                ht.insert(buf, pos)
            pos = pos + new_L
        else:
            # literal / miss
            decision = f'LIT(newL{new_L}{"e" if new_eligible else ""},repL{best_rep_L})'
            lit_pending += 1
            if hashed:
                ht.insert(buf, pos)
            if skip1:
                # SKIP1: skip p+1 (parity-like assumption A6)
                skipped.add(pos+1)
            pos += 1
        traj.append((visited[-1], Rtup, best_rep_L, new_L, decision))
    return {'visited': visited, 'strict': strict_hits, 'loose': loose_hits, 'traj': traj,
            'final_R': tuple(R), 'skipped': sorted(skipped)}

def v0_shapes(buf, minlen=2):
    """Combinatorics-only: all pos, all distinct-distance equal-L pairs."""
    n = len(buf)
    hits = []
    for p in range(1, n):
        # all d
        Ls = {}
        for d in range(1, p+1):
            L = match_len(buf, p, d)
            if L >= minlen:
                Ls.setdefault(L, []).append(d)
        for L, ds in Ls.items():
            if len(set(ds)) >= 2:
                hits.append((p, L, tuple(sorted(set(ds)))))
    return hits

def gen_all(alphabet, min_n, max_n):
    for n in range(min_n, max_n+1):
        for tup in itertools.product(alphabet, repeat=n):
            yield bytes(tup)

def run_exhaustive(alphabet, min_n, max_n, label, out_path, take_rules=('A1','REP-ALWAYS'),
                   minlen_list=(2,9), max_report=20, new_min=9):
    t0 = time.time()
    total = 0
    # counts: [variant][take][minlen] -> n_inputs_with_strict, n_strict_hits, n_loose_inputs
    variants = [('V1', False, False), ('V2', False, True), ('V3', True, False), ('V4', True, True)]
    stats = {}
    for vname, hashed, skip1 in variants:
        for tr in take_rules:
            for ml in minlen_list:
                stats[(vname,tr,ml)] = {'inputs_hit':0, 'hits':0, 'loose_inputs':0}
    v0_stats = {ml: {'inputs_hit':0,'hits':0} for ml in minlen_list}
    first_constructions = []  # (input_hex, ascii, pos, R, L, slots, variant, take)
    first_by_config = {}
    for buf in gen_all(alphabet, min_n, max_n):
        total += 1
        # V0
        for ml in minlen_list:
            h = v0_shapes(buf, ml)
            if h:
                v0_stats[ml]['inputs_hit'] += 1
                v0_stats[ml]['hits'] += len(h)
        # V1-V4
        for vname, hashed, skip1 in variants:
            for tr in take_rules:
                # run once per minlen? strict threshold affects only counting, not trajectory? Trajectory uses L>=2 for repExists, L>=9 new.
                # To keep trajectory identical, run with minlen=2 sim then filter for 9? Simpler: run per minlen (same trajectory, different hit filter).
                # parse_sim minlen only affects hit recording, not decisions (decisions use fixed 2/9). So one run suffices; derive both.
                pass
        # single trajectory per (variant,take) — decisions independent of minlen filter
        for vname, hashed, skip1 in variants:
            for tr in take_rules:
                r = parse_sim(buf, hashed=hashed, skip1=skip1, take_rule=tr, minlen_strict=2, new_min=new_min)
                # strict L2 from run
                if r['strict']:
                    stats[(vname,tr,2)]['inputs_hit'] += 1
                    stats[(vname,tr,2)]['hits'] += len(r['strict'])
                    if len(first_constructions) < max_report*4:
                        for (p,Rt,L,slots) in r['strict'][:1]:
                            key = (vname,tr,2)
                            if key not in first_by_config:
                                first_by_config[key] = (buf, p, Rt, L, slots)
                            if len(first_constructions) < max_report:
                                first_constructions.append((buf.hex(), ''.join(chr(b) for b in buf), p, Rt, L, slots, vname, tr))
                            break
                if r['loose']:
                    stats[(vname,tr,2)]['loose_inputs'] += 1
                # strict L9: filter strict hits with L>=9
                s9 = [h for h in r['strict'] if h[2] >= 9]
                if s9:
                    stats[(vname,tr,9)]['inputs_hit'] += 1
                    stats[(vname,tr,9)]['hits'] += len(s9)
                # loose L9
                l9 = [h for h in r['loose'] if h[2] >= 9]
                if l9:
                    stats[(vname,tr,9)]['loose_inputs'] += 1
        if total % 20000 == 0:
            print(f'{label}: {total} ... {time.time()-t0:.1f}s', flush=True)
    dt = time.time()-t0
    # write log
    with open(out_path, 'w') as f:
        f.write(f'# {label} exhaustive log new_min={new_min}\n')
        f.write(f'alphabet={[hex(b) for b in alphabet]} lens={min_n}..{max_n} total_inputs={total} secs={dt:.2f}\n')
        f.write(f'variants=V1..V4 x take={take_rules} x minlen={minlen_list}\n')
        f.write(f'time_end={time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}\n\n')
        f.write('## V0 combinatorics (ANY-R ceiling)\n')
        for ml in minlen_list:
            s = v0_stats[ml]
            f.write(f'V0-L{ml}: inputs_hit={s["inputs_hit"]}/{total} hits={s["hits"]}\n')
        f.write('\n## Reachable strict (per config)\n')
        for vname, hashed, skip1 in variants:
            for tr in take_rules:
                for ml in minlen_list:
                    s = stats[(vname,tr,ml)]
                    f.write(f'{vname}-{tr}-L{ml}: strict_inputs={s["inputs_hit"]} strict_hits={s["hits"]} loose_inputs={s["loose_inputs"]}\n')
        f.write('\n## First strict-L2 constructions (up to %d)\n' % max_report)
        for hx, asc, p, Rt, L, slots, vn, tr in first_constructions[:max_report]:
            f.write(f'{hx} ascii={asc} pos={p} R={Rt} L={L} slots={slots} {vn}-{tr}\n')
        f.write('\n## First per config (strict-L2)\n')
        for k in sorted(first_by_config):
            buf,p,Rt,L,slots = first_by_config[k]
            asc = ''.join(chr(b) for b in buf)
            f.write(f'{k}: {buf.hex()} ascii={asc} pos={p} R={Rt} L={L} slots={slots}\n')
    print(f'{label} done: total={total} secs={dt:.1f} -> {out_path}')
    return {'total': total, 'v0': v0_stats, 'stats': stats}

if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--which', default='all', choices=['bin','ter','all'])
    ap.add_argument('--dir', default='.')
    ap.add_argument('--new-min', type=int, default=9)
    ap.add_argument('--out-suffix', default='')
    args = ap.parse_args()
    d = args.dir
    if args.which in ('bin','all'):
        run_exhaustive(ALPH_BIN, 1, 14, 'B-BIN', f'{d}/exhaustive-bin{args.out_suffix}.log', new_min=args.new_min)
    if args.which in ('ter','all'):
        run_exhaustive(ALPH_TER, 1, 8, 'B-TER', f'{d}/exhaustive-ter{args.out_suffix}.log', new_min=args.new_min)
