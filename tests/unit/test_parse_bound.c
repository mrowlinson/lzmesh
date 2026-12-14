/* SPDX-License-Identifier: 0BSD */
/*
 * test_parse_bound.c — XL-J1CAP: the L1 finder walk is bounded (1.0.1).
 *
 * Consumer finding 3: an in-process encode sat in lzmesh_u37_parse for
 * 14+ CPU-minutes (unreproduced). Audit: the outer parse loop always
 * net-advances pos >= +1/iteration (take += clen>=2 with J4's tandem
 * litrun/backtrack accounting, skip += step>=1, challenger +1), so
 * iterations <= n. The one unbounded inner loop is the L1 MX chain
 * walk (J1): a corrupted chain (prev[p]==p self-loop or a cycle,
 * via a non-idempotent re-store of a chained pos — the S4 once-bitmap
 * guard was deleted by R7-NOBITMAP) spins it forever when every link
 * in the cycle is span-hidden (pos==last_end take interiors: hidden
 * links never decide, only continue). In-code precedent: s12-n65536
 * e01 0.03s -> 415s on a corrupted chain.
 *
 * XL-J1CAP caps both J1 walkers (s2_mx_best + r6_l1_mx_r0) at 4096
 * links/query (10x the observed max of 389 over 4789 e01 encodes);
 * past the cap the walk ends exactly like chain exhaustion (K5
 * check, else miss). This test pins, via TU-include of lzmesh_enc.c:
 *  (a) a hidden self-loop and a hidden 2-cycle RETURN (bounded),
 *      with last_rep=1 (K5 disabled) yielding miss (0), and with
 *      last_rep=0 yielding the same K5 take as the valid exhausted
 *      chain (cap == exhaustion semantics);
 *  (b) adversarial inputs complete fast via the public API
 *      (periods, tiled+noise, sparse, k-runs, 2-letter alphabet to
 *      2 MiB, all levels): each encode < 30 CPU-seconds (observed
 *      <0.2s), deterministic, roundtrips, and COMP-shaped (never
 *      STORED) where highly compressible.
 * Hang insurance (non-WASI): each corrupt-chain call runs under a
 * 10s SIGALRM that fails the test instead of hanging the suite.
 * Under WASI (no alarm) the corrupt-chain pins run unguarded;
 * they return in microseconds when the cap is present.
 * Exit 0 iff zero FAILs.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#ifndef __wasi__
#include <signal.h>
#include <unistd.h>
#endif

#include "lzmesh.h"
#include "../../src/lzmesh_enc.c"
#include "test_harness.h"

#ifndef __wasi__
static void alarm_fail(int sig)
{
	const char msg[] = "FAIL  parse-bound :: SIGALRM (finder hang)\n";
	(void)sig;
	(void)write(STDERR_FILENO, msg, sizeof(msg) - 1);
	_exit(1);
}
#endif

/* --- (a) corrupt-chain pins (TU-include, static access) --- */

#define HB10 10u
#define NSLOT (1u << HB10)

/* Build head/prev for a 64B zero input with a hidden link set per spec:
 * mode 0 = valid (single link, prev=-1); 1 = self-loop; 2 = 2-cycle.
 * Returns the slot used. last_m=16, last_end=32=pos, hidden=[lo,32).
 * PPROBE: prev entries are interleaved {prev,val}; val mirrors the
 * link write (first 4 bytes at the linked position) so the corrupt
 * shapes below vary only the .prev fields, as before. */
static uint32_t mkchain(int32_t *head, lzmesh_chain_ent *prev,
			const uint8_t *src, size_t pos, unsigned mode)
{
	uint32_t s;
	size_t i;

	for (i = 0; i < NSLOT; i++)
		head[i] = -1;
	for (i = 0; i < 64; i++) {
		prev[i].prev = -1;
		prev[i].val = lzmesh_probe_val(src, 64, i);
	}
	s = lzmesh_s2_hx(lzmesh_u2_load_n(src + pos, LZMESH_S2_MXLOAD),
			 HB10);
	head[s] = 20;
	if (mode == 0) {
		prev[20].prev = -1;
	} else if (mode == 1) {
		prev[20].prev = 20;
	} else {
		prev[20].prev = 21;
		prev[21].prev = 20;
	}
	return s;
}

static void arm_alarm(void)
{
#ifndef __wasi__
	signal(SIGALRM, alarm_fail);
	alarm(10);
#endif
}

static void disarm_alarm(void)
{
#ifndef __wasi__
	alarm(0);
#endif
}

/* Expectation: last_rep=1 disables K5, so every chain shape below must
 * miss (return 0): valid-exhausted, self-loop, 2-cycle. */
static void corrupt_miss_pins(void)
{
	static uint8_t src[64];
	int32_t head[NSLOT]; lzmesh_chain_ent prev[64];
	uint32_t blen, bdist;
	int r0, r1, r2, q0, q1, q2;

	memset(src, 0, sizeof(src));
	/* s2_mx_best, last_rep=1. */
	mkchain(head, prev, src, 32, 0);
	arm_alarm();
	r0 = lzmesh_s2_mx_best(src, 64, 32, head, prev, HB10, &blen,
			       &bdist, 1, 16, 32, 1, 1, 0);
	disarm_alarm();
	mkchain(head, prev, src, 32, 1);
	arm_alarm();
	r1 = lzmesh_s2_mx_best(src, 64, 32, head, prev, HB10, &blen,
			       &bdist, 1, 16, 32, 1, 1, 0);
	disarm_alarm();
	mkchain(head, prev, src, 32, 2);
	arm_alarm();
	r2 = lzmesh_s2_mx_best(src, 64, 32, head, prev, HB10, &blen,
			       &bdist, 1, 16, 32, 1, 1, 0);
	disarm_alarm();
	if (r0 == 0 && r1 == 0 && r2 == 0)
		t_pass("j1cap s2 selfloop+cycle miss");
	else
		t_fail("j1cap s2 selfloop+cycle miss", "want 0/0/0");

	/* r6_l1_mx_r0 twin. */
	mkchain(head, prev, src, 32, 0);
	arm_alarm();
	q0 = lzmesh_r6_l1_mx_r0(src, 64, 32, head, prev, HB10, &blen,
				&bdist, 16, 32, 1, 1);
	disarm_alarm();
	mkchain(head, prev, src, 32, 1);
	arm_alarm();
	q1 = lzmesh_r6_l1_mx_r0(src, 64, 32, head, prev, HB10, &blen,
				&bdist, 16, 32, 1, 1);
	disarm_alarm();
	mkchain(head, prev, src, 32, 2);
	arm_alarm();
	q2 = lzmesh_r6_l1_mx_r0(src, 64, 32, head, prev, HB10, &blen,
				&bdist, 16, 32, 1, 1);
	disarm_alarm();
	if (q0 == 0 && q1 == 0 && q2 == 0)
		t_pass("j1cap r6 selfloop+cycle miss");
	else
		t_fail("j1cap r6 selfloop+cycle miss", "want 0/0/0");
}

/* Expectation: last_rep=0 enables K5; the capped corrupt walks must
 * yield exactly the K5 take of the valid exhausted chain (cap ==
 * exhaustion semantics). src[28]=0xAA ends the K5 extend at ln=8
 * (k=8 compares src[40] vs src[28]) while keeping the 6B heads
 * ([32..38) vs [20..26)) clean; it also defeats the rep@P+1
 * deferral (rep0=5: src[33]=0 vs src[28)=0xAA). All three chains
 * must take (1, blen=8, bdist=12). */
static void corrupt_k5_pins(void)
{
	static uint8_t src[64];
	int32_t head[NSLOT]; lzmesh_chain_ent prev[64];
	uint32_t blen0, bdist0, blen1, bdist1, blen2, bdist2;
	uint32_t clen0, cdist0, clen1, cdist1, clen2, cdist2;
	int r0, r1, r2, q0, q1, q2;

	memset(src, 0, sizeof(src));
	src[28] = 0xaa;
	mkchain(head, prev, src, 32, 0);
	arm_alarm();
	r0 = lzmesh_s2_mx_best(src, 64, 32, head, prev, HB10, &blen0,
			       &bdist0, 1, 16, 32, 0, 5, 0);
	disarm_alarm();
	mkchain(head, prev, src, 32, 1);
	arm_alarm();
	r1 = lzmesh_s2_mx_best(src, 64, 32, head, prev, HB10, &blen1,
			       &bdist1, 1, 16, 32, 0, 5, 0);
	disarm_alarm();
	mkchain(head, prev, src, 32, 2);
	arm_alarm();
	r2 = lzmesh_s2_mx_best(src, 64, 32, head, prev, HB10, &blen2,
			       &bdist2, 1, 16, 32, 0, 5, 0);
	disarm_alarm();
	if (r0 == 1 && r1 == 1 && r2 == 1 && blen0 == 8 && bdist0 == 12
	    && blen1 == 8 && bdist1 == 12 && blen2 == 8 && bdist2 == 12)
		t_pass("j1cap s2 k5-engaging equal");
	else
		t_fail("j1cap s2 k5-engaging equal", "want (1,8,12)x3");

	mkchain(head, prev, src, 32, 0);
	arm_alarm();
	q0 = lzmesh_r6_l1_mx_r0(src, 64, 32, head, prev, HB10, &clen0,
				&cdist0, 16, 32, 0, 5);
	disarm_alarm();
	mkchain(head, prev, src, 32, 1);
	arm_alarm();
	q1 = lzmesh_r6_l1_mx_r0(src, 64, 32, head, prev, HB10, &clen1,
				&cdist1, 16, 32, 0, 5);
	disarm_alarm();
	mkchain(head, prev, src, 32, 2);
	arm_alarm();
	q2 = lzmesh_r6_l1_mx_r0(src, 64, 32, head, prev, HB10, &clen2,
				&cdist2, 16, 32, 0, 5);
	disarm_alarm();
	if (q0 == 1 && q1 == 1 && q2 == 1 && clen0 == 8 && cdist0 == 12
	    && clen1 == 8 && cdist1 == 12 && clen2 == 8 && cdist2 == 12)
		t_pass("j1cap r6 k5-engaging equal");
	else
		t_fail("j1cap r6 k5-engaging equal", "want (1,8,12)x3");
}

/* --- (b) adversarial completes-fast via the public API --- */

static uint64_t g_rng;

static uint32_t rnd(void)
{
	return th_rnd64shr11(&g_rng);
}

/* 30 CPU-seconds per encode; observed worst is <0.2s. Only a true
 * pathology trips this. */
#define BUDGET_SEC 30.0

static void adv_one(const char *name, uint8_t *src, size_t n, int level,
		    int want_comp)
{
	char tname[160], detail[192];
	uint8_t *enc, *enc2, *dec;
	size_t cap = n + 65536, e1, e2, dr;
	clock_t t0, t1;
	double secs;

	snprintf(tname, sizeof(tname), "parse-bound %s L%x n=%lu", name,
		 level, (unsigned long)n);
	enc = malloc(cap);
	enc2 = malloc(cap);
	dec = malloc(n + 64);
	if (!enc || !enc2 || !dec) {
		t_fail(tname, "oom");
		goto out;
	}
	t0 = clock();
	e1 = lzmesh_encode(enc, cap, src, n, NULL, level);
	t1 = clock();
	secs = (double)(t1 - t0) / (double)CLOCKS_PER_SEC;
	if (e1 == 0) {
		t_fail(tname, "encode refused");
		goto out;
	}
	if (secs > BUDGET_SEC) {
		snprintf(detail, sizeof(detail), "%.1fs > %.0fs budget",
			 secs, BUDGET_SEC);
		t_fail(tname, detail);
		goto out;
	}
	e2 = lzmesh_encode(enc2, cap, src, n, NULL, level);
	if (e2 != e1 || memcmp(enc, enc2, e1) != 0) {
		t_fail(tname, "nondeterministic");
		goto out;
	}
	dr = lzmesh_decode(dec, n + 64, enc, e1, NULL);
	if (dr != n || memcmp(dec, src, n) != 0) {
		t_fail(tname, "roundtrip");
		goto out;
	}
	if (want_comp && e1 >= n + 6) {
		snprintf(detail, sizeof(detail), "STORED? out=%lu",
			 (unsigned long)e1);
		t_fail(tname, detail);
		goto out;
	}
	t_pass(tname);
out:
	free(enc);
	free(enc2);
	free(dec);
}

/* Exact-period tiling (unit drawn from rng). */
static uint8_t *mk_period(size_t period, size_t n)
{
	uint8_t *b = malloc(n ? n : 1), *u;
	size_t i;

	if (!b)
		return NULL;
	u = malloc(period);
	if (!u) {
		free(b);
		return NULL;
	}
	for (i = 0; i < period; i++)
		u[i] = (uint8_t)rnd();
	/* Avoid a degenerate all-equal unit (that's a run, not a find). */
	if (period > 1)
		u[period - 1] ^= 0x01;
	for (i = 0; i < n; i++)
		b[i] = u[i % period];
	free(u);
	return b;
}

/* One random block tiled + ~0.2% noise. */
static uint8_t *mk_repnoise(size_t blen, size_t n)
{
	uint8_t *b = malloc(n ? n : 1), *blk;
	size_t i, k;

	if (!b)
		return NULL;
	blk = malloc(blen);
	if (!blk) {
		free(b);
		return NULL;
	}
	for (i = 0; i < blen; i++)
		blk[i] = (uint8_t)rnd();
	for (i = 0; i < n; i++)
		b[i] = blk[i % blen];
	for (k = 0; k < n / 500; k++)
		b[rnd() % n] = (uint8_t)rnd();
	free(blk);
	return b;
}

static void adversarial(void)
{
	static const int levels[] = { 0xE01, 0xE05, 0xE09 };
	static const size_t pers[] = { 65, 100, 1000 };
	uint8_t *b;
	size_t li, pi, i;

	g_rng = 0x123456789abcdefULL;
	/* Periods past the shape arms (u18 covers to 64): finder stress. */
	for (pi = 0; pi < 3; pi++) {
		b = mk_period(pers[pi], 1048576);
		if (!b) {
			t_fail("parse-bound period", "oom");
			return;
		}
		for (li = 0; li < 3; li++)
			adv_one("period", b, 1048576, levels[li], 1);
		free(b);
	}
	/* Tiled 64K + noise at 2M (giant-sea/split stress). */
	b = mk_repnoise(65536, 2097152);
	if (!b) {
		t_fail("parse-bound repnoise", "oom");
		return;
	}
	for (li = 0; li < 3; li++)
		adv_one("repnoise", b, 2097152, levels[li], 1);
	free(b);
	/* 2-letter alphabet at 2M (long hash chains). */
	b = malloc(2097152);
	if (!b) {
		t_fail("parse-bound alpha2", "oom");
		return;
	}
	for (i = 0; i < 2097152; i++)
		b[i] = (rnd() & 1) ? 0x41 : 0x42;
	for (li = 0; li < 3; li++)
		adv_one("alpha2", b, 2097152, levels[li], 1);
	free(b);
	/* Sparse 100K (the 389-link observed max shape). */
	b = calloc(100000, 1);
	if (!b) {
		t_fail("parse-bound sparse", "oom");
		return;
	}
	for (i = 0; i < 100000 / 64; i++)
		b[rnd() % 100000] = (uint8_t)(1 + rnd() % 255);
	for (li = 0; li < 3; li++)
		adv_one("sparse", b, 100000, levels[li], 1);
	free(b);
	/* Equal k-runs (HUF-lane + reclaim stress). */
	b = malloc(120000);
	if (!b) {
		t_fail("parse-bound krun", "oom");
		return;
	}
	{
		uint8_t v = 0x41;
		size_t p = 0;

		for (i = 0; i < 12; i++) {
			memset(b + p, v, 10000);
			p += 10000;
			v++;
		}
	}
	for (li = 0; li < 3; li++)
		adv_one("krun", b, 120000, levels[li], 1);
	free(b);
}

int main(void)
{
	corrupt_miss_pins();
	corrupt_k5_pins();
	adversarial();
	printf("parse_bound: pass=%d fail=%d\n", g_pass, g_fail);
	return g_fail == 0 ? 0 : 1;
}
