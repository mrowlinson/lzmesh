#!/usr/bin/env python3
"""gapf4_gen.py — own input builder, zeros-sea Ln7 + short layouts. Deterministic xorshift."""
import sys

def xorshift64star(state):
    while True:
        state ^= (state >> 12) & 0xFFFFFFFFFFFFFFFF
        state ^= (state << 25) & 0xFFFFFFFFFFFFFFFF
        state ^= (state >> 27) & 0xFFFFFFFFFFFFFFFF
        state = (state * 0x2545F4914F6CDD1D) & 0xFFFFFFFFFFFFFFFF
        yield state

def rand_bytes_nonzero(rng, n, exclude_zero=True):
    out = bytearray()
    while len(out) < n:
        v = next(rng) & 0xFF
        if exclude_zero and v == 0:
            continue
        out.append(v)
    return bytes(out)

def build_ln7(dN, dF, Lf, tail_len=5, seed=0xC0FFEE, bridge=True):
    """Ln7 trick, zeros-sea, single-block intent.
    Q[0..Lf-1] query at p=dF. Far G at 0: G[0]!=Q[0], G[1..]=Q[1..]. Near at p-dN: Q[0..6].
    Force: near longer mismatch (sea after near != Q[7]), far longer mismatch (tail[0] vs sea after far),
    backext mismatch (p-1 != p-dN-1), Q[6]=0 bridge iff gap>=7 (dN-7>=7).
    Returns (input_bytes, meta dict).
    """
    assert Lf >= 9 and Lf <= 14, "Lf 9..14"
    assert dN >= 9 and dF > dN + 100
    rng = xorshift64star((seed ^ (dN * 0x9E3779B1) ^ (dF * 0x85EBCA6B) ^ (Lf * 0xC2B2AE35)) & 0xFFFFFFFFFFFFFFFF)
    # Q random non-zero Lf bytes
    Q = bytearray(rand_bytes_nonzero(rng, Lf))
    # ensure Q[0] != Q[1] (avoid near matching at p via shift? not critical for Ln7 but keep)
    if Q[0] == Q[1]:
        Q[1] ^= 0xFF
        if Q[1] == 0: Q[1] = 1
    # bridge Q[6]=0 iff gap>=7
    gap = dN - 7
    if bridge and gap >= 7:
        Q[6] = 0
    else:
        if Q[6] == 0:
            Q[6] = 0x41
    # G far: G[0] != Q[0], G[1..]=Q[1..]
    G = bytearray(Lf)
    G[1:] = Q[1:]
    g0 = Q[0] ^ 0xFF
    if g0 == 0 or g0 == Q[0]:
        g0 = (Q[0] + 1) & 0xFF
        if g0 == 0: g0 = 1
    G[0] = g0
    # total N = dF + Lf + tail
    N = dF + Lf + tail_len
    b = bytearray(N)  # zeros sea
    # far copy at 0
    b[0:Lf] = G
    # near copy at p-dN
    p = dF
    b[p - dN:p - dN + 7] = Q[0:7]
    # query at p
    b[p:p + Lf] = Q
    # force near-longer mismatch: sea after near (p-dN+7) != Q[7]
    # sea after near is zeros (b default 0). Q[7] non-zero? Q[7] from rand non-zero (Lf>=11 so Q[7] exists, non-zero).
    # zeros(0) != Q[7](non-zero). Good, mismatch automatic. If Q[7]==0? Q[7] non-zero by gen (only Q[6] zero). Good.
    # force far-longer mismatch: tail[0] (p+Lf) vs sea after far (Lf). Sea after far is zeros (0). tail[0] zeros (0). Match! Would extend far len to Lf+? Far G[0..Lf-1], after far zeros, after query tail zeros. At p, far doesn't match (G[0]!=Q[0]), so far len0 at p. Longer mismatch irrelevant for far at p (no match). At p+1, far len Lf-1, longer? After query tail zeros vs after far+1 zeros? Far+1 at 1..Lf-1 (G[1..]), after far+1 (Lf) zeros. After query+1 (p+Lf) tail zeros. Match! Far len at p+1 would be Lf-1 + tail? Tail 5 zeros + ...? Far suffix after Lf-1: G[Lf..]? Sea zeros. Query suffix after Lf-1: tail zeros. Both zeros, match continues! Far len at p+1 = (Lf-1) + 5 (tail zeros) + ...? Actually tail 5 zeros, then end. So far len = Lf-1+5 = Lf+4? Longer than intended Lf-1! That changes Dlen (len_next longer). Need to prevent far longer extension: force tail[0] != sea after far? Both zeros. Make tail[0] non-zero! Set tail[0] = 0x58 (non-zero) to break far extension. But tail must be <7 no-match? Tail 5 bytes: first byte non-zero random, rest zeros? Tail [p+Lf .. p+Lf+4]: set [0]=0x58, [1..4]=zeros? Then far len at p+1: Q[1..Lf-1] (Lf-1 bytes) + tail[0]=0x58 vs far sea zeros? 0x58 != 0, mismatch. Far len exactly Lf-1. Good. Tail: 0x58 + 4 zeros. At tail start, len? Tail 0x58 random, prior Q[Lf-1] non-zero random. Does 0x58 match anywhere? Unlikely. 4 zeros after 0x58: len4 <7, lits. Good. No extra new.
    b[p + Lf] = 0x58
    # force backext mismatch at p (near): p-1 vs p-dN-1. p-1 is zeros gap (0, since gap>=? For dN=200 gap193 zeros, p-1 zeros). p-dN-1 is zeros sea (0). Both zeros! Match! Backext would occur (preceding bytes both zero). Need mismatch: set p-1 != p-dN-1. Both zeros. Set p-1 = 0x59? But p-1 is last byte of gap (zeros). If set p-1 non-zero, gap becomes ...? Gap [p-dN+7 .. p-1] (193 zeros). Set last byte (p-1) = 0x59. Then at p, preceding byte 0x59 vs near preceding (p-dN-1 zeros 0) differ. No backext. Good. Does p-1=0x59 affect near len at p? Near match Q[0..6] at p, preceding bytes differ, no backext. Good. Does p-1=0x59 affect seg2 zeros matching? Seg2 zeros [p-dN+7 .. p-2] (192 zeros) + p-1=0x59. Seg2 zeros run broken by 0x59? Seg2 zeros 192 + 0x59. At seg2 start, d=1? Prior Q[6]=0, current zero: d=1 len? Following 192 zeros + 0x59? d=1 copies prior 0 repeatedly: 192 zeros match, 193rd byte 0x59 vs 0 differ. Len192. Adequate, taken as rep0? d=1 len192. Good, no new. Then 0x59 lit (1B). Then query. Good. Extra lit, fine. No new.
    # Only if gap>=1 (dN>7). For dN>=9 gap>=2. Good.
    if gap >= 1:
        b[p - 1] = 0x59
    # p-dN-1 is zeros sea (0). Good, differs from 0x59.
    # Also ensure Q[0..5],Q[7..] non-zero (gen ensures except Q[6]=0). Q[Lf..]? Lf up to 14, Q indices 0..Lf-1. Q[6]=0 bridge. Others non-zero. Good.
    meta = {"kind": "ln7", "dN": dN, "dF": dF, "Lf": Lf, "p": p, "N": N,
            "sbN": sb(dN), "sbF": sb(dF), "Dsb": sb(dF) - sb(dN),
            "len_cur": 7, "len_next": Lf - 1, "Dlen": Lf - 8, "tail": tail_len}
    return bytes(b), meta

def build_short(dCurFar, dNextNear, lenCur, lenNext, tail_len=5, seed=0xC0FFEE):
    """Short trap: cur lenCur@far (expensive), next lenNext@near (cheap).
    Q[0..lenCur-1] at p. Far copy at 0 = Q[0..lenCur-1]. Near copy at p+1-dNext = Q[1..lenNext] (lenNext bytes).
    Require lenCur=7, lenNext=3..8. Q len = max(lenCur, 1+lenNext). For lenNext<=6, Q len7. For lenNext=7/8, Q len8/9?
    Simplify: Q len = max(7, 1+lenNext). Far copy lenCur. Near copy lenNext.
    Gaps <7 (dNext small, e.g., 10) so no bridge. If dNext>=14 (gap>=7) use bridge Q[6]=0? For short traps dNext=10/40/200? d200 gap193>=7 needs bridge. Handle.
    """
    assert lenCur == 7
    assert 3 <= lenNext <= 8
    Lq = max(lenCur, 1 + lenNext)
    # Q random non-zero Lq bytes, Q[0]!=Q[1]
    rng = xorshift64star((seed ^ (dCurFar * 0x27D4EB2D) ^ (dNextNear * 0x165667B1) ^ (lenNext * 0x85EBCA6B)) & 0xFFFFFFFFFFFFFFFF)
    Q = bytearray(rand_bytes_nonzero(rng, Lq))
    if Q[0] == Q[1]:
        Q[1] ^= 0xFF
        if Q[1] == 0: Q[1] = 1
    # bridge if gap>=7? gap = dNext - lenNext (zeros between near copy end and query+1? Near at p+1-dNext, len lenNext, ends at p+1-dNext+lenNext. Gap to p+1 = dNext-lenNext. If gap>=7 and zeros long? Gap zeros. If gap>=7, zeros gap long, needs bridge? Prior byte near last (random) vs zeros? At gap start, d=1 len0, d=? Could match sea with new? To avoid, keep dNext small (10) so gap = 10-5=5 <7. For dNext=40 len5 gap35>=7 needs bridge? Bridge where? Gap zeros between near and query+1. Prior byte near last (Q[lenNext]? Actually near copy Q[1..lenNext], last byte Q[lenNext]. If Q[lenNext]=0 bridge? Complex. Simpler: restrict short traps to dNext<=12 (gap<7) except magnitude cells with dNext=40/200? For d40 len5 gap35>=7. Hmm. Alternative: use non-zero gap? Fill gap with random non-zero (not zeros) to avoid zeros-run matching? Gap random: no long matches. Good! For short traps, fill inter-copy gaps with random (not zeros) to avoid extra matches? But random gaps increase litc? Still small. Better: use random gaps for short traps to avoid bridge logic. Sea zeros only for large seg1 (far to near). Gaps near query small random.
    # Implement: sea zeros for [lenCurFar .. p+1-dNext-1] (long). Near copy. Gap1 [near_end .. p-1] random non-zero (dNext-lenNext-? ). Query. Tail.
    # Actually simpler: build with zeros sea everywhere, then overwrite gaps near query with random non-zero to break zeros runs.
    p = dCurFar  # query at p, far at 0, distance dCurFar
    N = p + Lq + tail_len
    b = bytearray(N)  # zeros
    # far copy at 0
    b[0:lenCur] = Q[0:lenCur]
    # near copy at p+1-dNext
    ns = p + 1 - dNextNear
    assert ns > lenCur + 10, "near overlaps far?"
    b[ns:ns + lenNext] = Q[1:1 + lenNext]
    # query at p
    b[p:p + Lq] = Q
    # break zeros runs near query with random guards (non-zero) to avoid gap>=7 zeros matching:
    # Gap A: [ns+lenNext .. p-1] (between near end and query). Fill with random non-zero.
    ga0, ga1 = ns + lenNext, p
    if ga1 > ga0:
        rb = rand_bytes_nonzero(rng, ga1 - ga0)
        # ensure first byte of gap (ns+lenNext) != Q[1+lenNext]? Actually to prevent near longer extension: near lenNext, longer? Near copy Q[1..lenNext], after near gap[0] random vs Q[1+lenNext]? Q[1+lenNext] exists if Lq>1+lenNext? For lenNext=5 Lq=7, Q[6] exists. Gap[0] random vs Q[6]? Ensure differ to keep near len exactly lenNext (not longer). Set gap[0] = Q[6]^0xFF (differ, non-zero).
        b[ga0:ga1] = rb
        if Lq > 1 + lenNext:
            need = Q[1 + lenNext]
            if b[ga0] == need:
                b[ga0] ^= 0xFF
                if b[ga0] == 0: b[ga0] = 1
        # backext at p+1 (near): preceding bytes Q[0] (p) vs gap last (p-1)? Gap last random vs Q[0] random. Ensure differ to prevent backext: if equal, flip.
        if b[p - 1] == Q[0]:
            b[p - 1] ^= 0xFF
            if b[p - 1] == 0: b[p - 1] = 1
    # Gap B: tail after query: b[p+Lq] random non-zero to break far longer? Far at p lenCur, longer? After query tail zeros vs after far sea zeros? Both zeros, far len would extend beyond lenCur (lenCur + tail zeros)? At p, far lenCur=7, longer? Query Q[0..6], after query tail[0] zeros vs after far sea zeros? Both zeros, match continues! Far len at p = 7 + tail? Tail 5 zeros + ...? Far len = 12? Longer than intended 7! Need to break: set tail[0] non-zero (0x58) to stop far extension. Good.
    b[p + Lq] = 0x58
    # Tail rest zeros (4 zeros). At tail+1, len4<7 lits. Good.
    # Backext at p (far): preceding bytes b[p-1] (gap random) vs b[-1]? Far at 0, no preceding (pos0). No backext (pos0). Actually far copy at 0, candidate at 0, no byte before. No backext. Good.
    # Near longer at p+1: near lenNext, after near gap[0] vs Q[1+lenNext]? Forced differ above. Good (if Lq>1+lenNext; else Lq==1+lenNext, Q[1+lenNext] out of range? lenNext=6 Lq=7, 1+6=7 out of range (0..6). After query? Query ends at p+7, tail[0]=0x58. Near longer? Near at p+1 len6 (Q[1..6]), after near gap[0] vs after query tail[0]=0x58? Gap[0] random vs 0x58? Ensure differ? If equal (1/256), near len7? Unlikely, accept.
    meta = {"kind": "short", "dFar": dCurFar, "dNear": dNextNear, "lenCur": lenCur, "lenNext": lenNext,
            "p": p, "N": N, "sbFar": sb(dCurFar), "sbNear": sb(dNextNear),
            "Dsb": sb(dNextNear) - sb(dCurFar), "Dlen": lenNext - lenCur}
    return bytes(b), meta

def sb(d):
    import math
    v = d + 7
    return v.bit_length() - 1 - 3

def bitlen(d):
    return d.bit_length()

if __name__ == "__main__":
    # smoke: build one Ln7 + one short, print meta
    b, m = build_ln7(200, 1048576, 13)
    print("ln7", m, "N", len(b))
    b2, m2 = build_short(1048576, 10, 7, 5)
    print("short", m2, "N", len(b2))
