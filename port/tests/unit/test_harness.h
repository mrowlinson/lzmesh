/* SPDX-License-Identifier: 0BSD */
/*
 * test_harness.h -- shared scaffold for port/tests/unit/test_*.c.
 *
 * Extracted (cctests T2) from the per-file copies of the same
 * t_pass/t_fail/counters/rnd scaffold. Codec-free on purpose: this
 * header includes no lzmesh headers and calls no codec functions, so
 * white-box files may include it AFTER "#include ../../src/lzmesh_enc.c"
 * (or lzmesh_dec.c) exactly like black-box files include it after
 * "lzmesh.h". Include order never matters for the helpers below.
 *
 * Drop-in names: g_pass/g_fail/g_xfail/g_xpass counters and
 * t_pass/t_fail/t_xfail/t_xpass reporters keep the exact output
 * dialect ("PASS  %s\n", "FAIL  %s :: %s\n", XFAIL/XPASS likewise)
 * every unit file already printed. t_ok/t_bad are kept as aliases of
 * t_pass/t_fail. All helpers are marked unused-attribute: a TU that
 * uses only (say) t_pass must not warn over the rest.
 *
 * rnd helpers are PURE (state passed by pointer, kept in each file's
 * own pinned-stream variable with its own seed): th_xs32 is the
 * 13/17/5 xorshift32 step; th_rnd64shr11 / th_rs64shr16 are the
 * 13/7/17 xorshift64 steps returning >>11 / >>16; th_lcg64shr33 is
 * the MMIX LCG64 step returning >>33; th_lcg32byte is the
 * 1103515245/12345 LCG32 step returning the top byte. File-local
 * wrappers (old names/signatures) forward to these so pinned random
 * streams are bit-identical to the pre-extraction copies.
 *
 * th_alloc(n) is malloc(max(n,1)) for the alloc pairs every test
 * spells as malloc(n + 1024)/malloc(n + 64) + oom-stanza; sites keep
 * their own sizes/labels (they differ per file) and may use it
 * directly.
 *
 * Documented non-users (keep their local scaffold, see REPORT.md):
 * test_concurrency.c (mutex-protected t_fail; no t_pass), and
 * test_p11_sb_clz.c (custom 4-arg t_fail(name, d, got, want)).
 */
#ifndef TEST_HARNESS_H
#define TEST_HARNESS_H

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef TH_UNUSED
#if defined(__GNUC__) || defined(__clang__)
#define TH_UNUSED __attribute__((unused))
#else
#define TH_UNUSED
#endif
#endif

TH_UNUSED static int g_pass, g_fail, g_xfail, g_xpass;

TH_UNUSED static void t_pass(const char *name)
{
	g_pass++;
	printf("PASS  %s\n", name);
}

TH_UNUSED static void t_fail(const char *name, const char *detail)
{
	g_fail++;
	printf("FAIL  %s :: %s\n", name, detail);
}

TH_UNUSED static void t_xfail(const char *name, const char *reason)
{
	g_xfail++;
	printf("XFAIL %s :: %s\n", name, reason);
}

TH_UNUSED static void t_xpass(const char *name, const char *detail)
{
	g_xpass++;
	printf("XPASS %s :: %s\n", name, detail);
}

TH_UNUSED static void t_ok(const char *name)
{
	t_pass(name);
}

TH_UNUSED static void t_bad(const char *name, const char *detail)
{
	t_fail(name, detail);
}

/* xorshift32 step (13/17/5) on caller state; returns new state. */
TH_UNUSED static uint32_t th_xs32(uint32_t *s)
{
	uint32_t x = *s;

	x ^= x << 13;
	x ^= x >> 17;
	x ^= x << 5;
	*s = x;
	return x;
}

/* xorshift64 step (13/7/17), return bits [43:11] (>>11). */
TH_UNUSED static uint32_t th_rnd64shr11(uint64_t *s)
{
	uint64_t x = *s;

	x ^= x << 13;
	x ^= x >> 7;
	x ^= x << 17;
	*s = x;
	return (uint32_t)(x >> 11);
}

/* xorshift64 step (13/7/17), return >>16. */
TH_UNUSED static uint32_t th_rs64shr16(uint64_t *s)
{
	uint64_t x = *s;

	x ^= x << 13;
	x ^= x >> 7;
	x ^= x << 17;
	*s = x;
	return (uint32_t)(x >> 16);
}

/* MMIX LCG64 step, return >>33 (fits 31 bits). */
TH_UNUSED static uint32_t th_lcg64shr33(uint64_t *s)
{
	*s = *s * 6364136223846793005ull + 1442695040888963407ull;
	return (uint32_t)(*s >> 33);
}

/* glibc-constant LCG32 step, return top byte. */
TH_UNUSED static uint8_t th_lcg32byte(uint32_t *s)
{
	*s = *s * 1103515245u + 12345u;
	return (uint8_t)((*s >> 16) & 0xFFu);
}

/* malloc that never returns NULL for size 0. */
TH_UNUSED static void *th_alloc(size_t n)
{
	return malloc(n ? n : 1);
}

#endif /* TEST_HARNESS_H */
