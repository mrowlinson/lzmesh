/* SPDX-License-Identifier: 0BSD */
/*
 * test_zrun_edge_table.c -- zedge table-vs-scalar differential pins.
 *
 * lzmesh_zedge_hit(&ze, src, size, c) must equal lzmesh_zrun_edge(src,
 * size, c) for every c in [0, size] on every crafted shape: empty,
 * no-zero, all-zero (1 .. 70000, incl 65535/65536/65537 bounds),
 * single runs at 0/mid/end with lengths 65535/65536/65537, adjacent
 * runs (gaps 1/4095/4096/4097), runs at size edges, short-run mixes,
 * and a multi-run scatter. Plus fallback pins: NULL table, NULL
 * hit (OOM shape), src/size mismatch, and c > size all take the
 * exact scalar path. Includes src/lzmesh_enc.c for static access.
 * Exit 0 iff zero FAILs.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "../../src/lzmesh_enc.c"

static int t_pass, t_fail;

static void t_ok(const char *name)
{
	t_pass++;
	printf("PASS  %s\n", name);
}

static void t_bad(const char *name, const char *detail)
{
	t_fail++;
	printf("FAIL  %s :: %s\n", name, detail);
}

/* Compare table vs scalar on every c in [lo_c, hi_c]; returns mismatches. */
static unsigned long cmp_range(const lzmesh_zedge_t *ze, const uint8_t *src,
			       size_t size, size_t lo_c, size_t hi_c)
{
	unsigned long mism = 0u;
	size_t c;
	if (hi_c > size)
		hi_c = size;
	for (c = lo_c; c <= hi_c; c++) {
		int want = lzmesh_zrun_edge(src, size, c);
		int got = lzmesh_zedge_hit(ze, src, size, c);
		if (want != got)
			mism++;
		if (c == hi_c)
			break;
	}
	return mism;
}

/* Full [0, size] comparison with a built table. */
static void one_case(uint8_t *src, size_t size, const char *name,
		     int exhaustive)
{
	lzmesh_zedge_t ze;
	unsigned long mism = 0u;
	size_t c;
	lzmesh_zedge_build(src, size, &ze);
	/* RAM2 struct: runs==NULL alone is a valid empty table (no
	 * >=64K run); OOM is failed==1 (runs dropped), lazy-not-built
	 * is built==0. Eager build sets built==1 immediately. */
	if (size > 0u && (!ze.built || ze.failed)) {
		t_bad(name, "build failed (OOM?) on small input");
		return;
	}
	if (exhaustive) {
		mism = cmp_range(&ze, src, size, 0u, size);
	} else {
		/* Edge neighborhoods (transitions live within 2048 of a
		 * run edge) + sparse stride samples + tail/head. */
		mism += cmp_range(&ze, src, size, 0u, 6000u);
		if (size > 6000u)
			mism += cmp_range(&ze, src, size, size - 6000u,
					  size);
		for (c = 0u; c <= size; c += 7919u) {
			int want = lzmesh_zrun_edge(src, size, c);
			int got = lzmesh_zedge_hit(&ze, src, size, c);
			if (want != got)
				mism++;
		}
	}
	lzmesh_zedge_free(&ze);
	if (mism == 0u)
		t_ok(name);
	else
		t_bad(name, "table/scalar mismatch");
}

/* Targeted neighborhoods around one run [s, q) plus global samples. */
static void run_case(uint8_t *src, size_t size, size_t s, size_t q,
		     const char *name)
{
	lzmesh_zedge_t ze;
	unsigned long mism = 0u;
	size_t lo, hi;
	lzmesh_zedge_build(src, size, &ze);
	if (!ze.built || ze.failed) {
		t_bad(name, "build failed");
		return;
	}
	lo = (s >= 4000u) ? s - 4000u : 0u;
	hi = s + 4000u;
	mism += cmp_range(&ze, src, size, lo, hi);
	lo = (q >= 4000u) ? q - 4000u : 0u;
	hi = q + 4000u;
	mism += cmp_range(&ze, src, size, lo, hi);
	mism += cmp_range(&ze, src, size, 0u, 3000u);
	if (size > 3000u)
		mism += cmp_range(&ze, src, size, size - 3000u, size);
	lzmesh_zedge_free(&ze);
	if (mism == 0u)
		t_ok(name);
	else
		t_bad(name, "table/scalar mismatch near run");
}

static uint32_t g_xs;

static uint32_t xs_next(void)
{
	g_xs ^= g_xs << 13;
	g_xs ^= g_xs >> 17;
	g_xs ^= g_xs << 5;
	return g_xs;
}

int main(void)
{
	/* 1. empty / degenerate. */
	{
		lzmesh_zedge_t ze;
		uint8_t one = 0x41;
		if (lzmesh_zrun_edge(NULL, 0u, 0u) == 0
		    && lzmesh_zedge_hit(NULL, NULL, 0u, 0u) == 0) {
			lzmesh_zedge_build(NULL, 0u, &ze);
			if (ze.built && !ze.failed && ze.runs == NULL
			    && ze.nruns == 0u
			    && lzmesh_zedge_hit(&ze, NULL, 0u, 0u) == 0)
				t_ok("empty-null");
			else
				t_bad("empty-null", "fallback mismatch");
			lzmesh_zedge_free(&ze);
		} else {
			t_bad("empty-null", "scalar nonzero on empty");
		}
		one_case(&one, 1u, "one-nonzero", 1);
	}

	/* 2. small no-zero / small all-zero. */
	{
		static uint8_t nz[100];
		static uint8_t az[4096];
		size_t k;
		for (k = 0u; k < sizeof nz; k++)
			nz[k] = (uint8_t)(0x41u + (k % 26u));
		memset(az, 0, sizeof az);
		one_case(nz, sizeof nz, "small-nozero", 1);
		one_case(az, 1u, "zeros-1", 1);
		one_case(az, 4095u, "zeros-4095", 1);
		one_case(az, 4096u, "zeros-4096", 1);
	}

	/* 3. all-zero threshold bounds (sampled: full compare is O(n^2)
	 * under the scalar walk). */
	{
		static uint8_t az[70000];
		size_t k;
		memset(az, 0, sizeof az);
		one_case(az, 65535u, "zeros-65535", 0);
		one_case(az, 65536u, "zeros-65536", 0);
		one_case(az, 65537u, "zeros-65537", 0);
		one_case(az, sizeof az, "zeros-70000", 0);
		/* Hand pins: edges fire, deep interior does not. */
		{
			lzmesh_zedge_t ze;
			int ok = 1;
			(void)k;
			lzmesh_zedge_build(az, sizeof az, &ze);
			ok &= (lzmesh_zedge_hit(&ze, az, sizeof az, 0u)
				== 1);
			ok &= (lzmesh_zedge_hit(&ze, az, sizeof az,
						2048u) == 1);
			ok &= (lzmesh_zedge_hit(&ze, az, sizeof az,
						2049u) == 0);
			ok &= (lzmesh_zedge_hit(&ze, az, sizeof az,
						35000u) == 0);
			ok &= (lzmesh_zedge_hit(&ze, az, sizeof az,
						sizeof az - 2048u) == 1);
			ok &= (lzmesh_zedge_hit(&ze, az, sizeof az,
						sizeof az - 2049u) == 0);
			ok &= (lzmesh_zedge_hit(&ze, az, sizeof az,
						sizeof az) == 1);
			lzmesh_zedge_free(&ze);
			if (ok)
				t_ok("zeros-70000-hand");
			else
				t_bad("zeros-70000-hand",
				      "edge/interior hand value wrong");
		}
	}

	/* 4. single runs: lengths 65535/65536/65537 at 0/mid/end. */
	{
		static uint8_t buf[200000];
		size_t k;
		for (k = 0u; k < sizeof buf; k++)
			buf[k] = (uint8_t)(0x61u + (k % 26u));
		memset(buf, 0, 65536u); /* run [0, 65536) */
		run_case(buf, sizeof buf, 0u, 65536u, "run65536-at0");
		for (k = 0u; k < sizeof buf; k++)
			buf[k] = (uint8_t)(0x61u + (k % 26u));
		memset(buf + 50000u, 0, 65535u); /* [50000, 115535) */
		run_case(buf, sizeof buf, 50000u, 50000u + 65535u,
			 "run65535-mid");
		memset(buf + 50000u, 1, 65535u);
		memset(buf + 50000u, 0, 65536u); /* [50000, 115536) */
		run_case(buf, sizeof buf, 50000u, 50000u + 65536u,
			 "run65536-mid");
		memset(buf + 50000u, 1, 65536u);
		memset(buf + 50000u, 0, 65537u); /* [50000, 115537) */
		run_case(buf, sizeof buf, 50000u, 50000u + 65537u,
			 "run65537-mid");
		for (k = 0u; k < sizeof buf; k++)
			buf[k] = (uint8_t)(0x61u + (k % 26u));
		memset(buf + sizeof buf - 65536u, 0, 65536u);
		run_case(buf, sizeof buf, sizeof buf - 65536u,
			 sizeof buf, "run65536-atend");
	}

	/* 5. adjacent runs: gaps 1 / 4095 / 4096 / 4097. */
	{
		static uint8_t buf[200000];
		size_t k, g;
		static const size_t gaps[4] = { 1u, 4095u, 4096u, 4097u };
		static const char *gn[4] = { "gap1", "gap4095",
					     "gap4096", "gap4097" };
		for (g = 0u; g < 4u; g++) {
			size_t s2 = 60000u + 65536u + gaps[g];
			for (k = 0u; k < sizeof buf; k++)
				buf[k] =
				    (uint8_t)(0x61u + (k % 26u));
			memset(buf + 60000u, 0, 65536u);
			memset(buf + s2, 0, 65536u);
			run_case(buf, sizeof buf, 60000u,
				 60000u + 65536u, gn[g]);
			run_case(buf, sizeof buf, s2, s2 + 65536u,
				 gn[g]);
		}
	}

	/* 6. run of length 1 at size-1; tiny trailing run (no fire). */
	{
		static uint8_t buf[70000];
		size_t k;
		for (k = 0u; k < sizeof buf; k++)
			buf[k] = (uint8_t)(0x41u + (k % 26u));
		buf[sizeof buf - 1u] = 0u;
		one_case(buf, sizeof buf, "trail1", 0);
	}

	/* 7. short-run mix (max run 1675, like mixed-128k: never fires). */
	{
		static uint8_t buf[131072];
		size_t k, pos = 0u;
		g_xs = 0x12345678u;
		for (k = 0u; k < 26u; k++)
			buf[k] = (uint8_t)(0x61u + k);
		while (pos + 2000u < sizeof buf) {
			size_t rl = 1u + (xs_next() % 1675u);
			memset(buf + pos, 0, rl);
			pos += rl + 1u + (xs_next() % 97u);
			if (pos < sizeof buf)
				buf[pos - 1u] = 0x7Eu;
		}
		for (k = pos; k < sizeof buf; k++)
			buf[k] = (uint8_t)(0x30u + (k % 10u));
		one_case(buf, sizeof buf, "shortmix-128k", 0);
	}

	/* 8. no-zero 256K (text-256k shape: always 0). */
	{
		static uint8_t buf[262144];
		size_t k;
		for (k = 0u; k < sizeof buf; k++)
			buf[k] = (uint8_t)(1u + (xs_next() % 255u));
		one_case(buf, sizeof buf, "nozero-256k", 0);
	}

	/* 9. multi-run scatter incl. sub-threshold runs. */
	{
		static uint8_t buf[200000];
		size_t k;
		for (k = 0u; k < sizeof buf; k++)
			buf[k] = (uint8_t)(0x61u + (k % 26u));
		memset(buf + 1000u, 0, 100u); /* sub-threshold */
		memset(buf + 10000u, 0, 70000u); /* [10K, 80K) */
		memset(buf + 90000u, 0, 65536u); /* [90K, 155536) */
		memset(buf + 190000u, 0, 5000u); /* tail sub-threshold */
		one_case(buf, sizeof buf, "scatter", 0);
		run_case(buf, sizeof buf, 10000u, 80000u,
			 "scatter-run1");
		run_case(buf, sizeof buf, 90000u, 155536u,
			 "scatter-run2");
	}

	/* 10. fallback pins: NULL table, stale table, c > size. */
	{
		static uint8_t a[70000], b[70000];
		lzmesh_zedge_t ze;
		int ok = 1;
		memset(a, 0, sizeof a);
		memset(b, 0x33, sizeof b);
		lzmesh_zedge_build(a, sizeof a, &ze);
		/* NULL table -> scalar. */
		ok &= (lzmesh_zedge_hit(NULL, a, sizeof a, 0u)
			== lzmesh_zrun_edge(a, sizeof a, 0u));
		/* src mismatch -> scalar. */
		ok &= (lzmesh_zedge_hit(&ze, b, sizeof b, 0u)
			== lzmesh_zrun_edge(b, sizeof b, 0u));
		/* size mismatch -> scalar. */
		ok &= (lzmesh_zedge_hit(&ze, a, sizeof a - 1u, 0u)
			== lzmesh_zrun_edge(a, sizeof a - 1u, 0u));
		/* c > size -> scalar (table only spans [0, size]). */
		ok &= (lzmesh_zedge_hit(&ze, a, sizeof a,
					sizeof a + 1u)
			== lzmesh_zrun_edge(a, sizeof a,
					     sizeof a + 1u));
		ok &= (lzmesh_zedge_hit(&ze, a, sizeof a,
					sizeof a + 5000u)
			== lzmesh_zrun_edge(a, sizeof a,
					     sizeof a + 5000u));
		lzmesh_zedge_free(&ze);
		if (ok)
			t_ok("fallback-paths");
		else
			t_bad("fallback-paths", "fallback != scalar");
	}

	printf("zrun_edge_table: %d pass %d fail\n", t_pass, t_fail);
	return t_fail ? 1 : 0;
}
