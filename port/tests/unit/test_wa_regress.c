/* SPDX-License-Identifier: 0BSD */
/*
 * test_wa_regress.c -- desert-narrowing regression: 64K+ tokenless
 * alphabet seas must NOT take the dense-after-desert path (that arm
 * is for b64-blob deserts only). Pre-narrowing, dense found takes
 * the skip-walk misses on skewed ~165-symbol inputs and emitted
 * +4/+112B vs the stock skip (battery s09/s15/s21-n262144-alphabet
 * e01: +9/+7/+7B vs oracle). Post-narrowing the blob-content gate
 * (~26% b64 over any 64K window here vs >=75% needed) keeps the
 * stock skip and the smaller size.
 *
 * Deterministic (LCG bytes, no external files, no oracle). Asserts
 * encode success + END marker + decoded_size + exact roundtrip on
 * every case, plus regression pins (pre-fix size > pin >= post-fix
 * size). Public API only. Exit 0 iff zero FAILs.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "lzmesh.h"

/* Regression pins: pre-fix -> post-fix sizes (E01, 256KB LCG
 * alphabet seas). seed1: 237709 -> 237607. seed173: 233677 ->
 * 233565. seed241: 236379 -> 236269. Pins at midpoint (~50 margin
 * each side). */
#define PIN_SEA1 237658u
#define PIN_SEA173 233621u
#define PIN_SEA241 236324u

#define SEA_N 262144u
#define SEA_K 256u

static int g_pass, g_fail;

static void t_pass(const char *name)
{
	g_pass++;
	printf("PASS  %s\n", name);
}

static void t_fail(const char *name, const char *detail)
{
	g_fail++;
	printf("FAIL  %s :: %s\n", name, detail);
}

/* glibc-rand-style LCG; byte per step from bits 16..23. */
static uint32_t g_lcg;

static void lcg_seed(uint32_t s)
{
	g_lcg = s;
}

static uint8_t lcg_next(void)
{
	g_lcg = g_lcg * 1103515245u + 12345u;
	return (uint8_t)((g_lcg >> 16) & 0xFFu);
}

/* Battery-alphabet analog: 256-entry skewed alpha (LCG bytes, dupes
 * kept), then SEA_N draws. Pre-fix the dense arm fires and grows
 * output; post-fix the stock skip holds. */
static uint8_t *build_sea(uint32_t seed)
{
	uint8_t alpha[SEA_K], *p;
	size_t i;

	p = malloc(SEA_N ? SEA_N : 1);
	if (!p)
		return NULL;
	lcg_seed(seed);
	for (i = 0u; i < SEA_K; i++)
		alpha[i] = lcg_next();
	for (i = 0u; i < SEA_N; i++)
		p[i] = alpha[lcg_next()];
	return p;
}

static void run_one(const char *tag, uint32_t seed, size_t pin)
{
	char name[96], detail[192];
	uint8_t *src, *enc, *dec;
	size_t eret, ds, dret, i;
	int ok;

	snprintf(name, sizeof(name), "wa-regress %s sel=e01", tag);
	src = build_sea(seed);
	enc = malloc(SEA_N + 1024);
	dec = malloc(SEA_N + 64);
	if (!src || !enc || !dec) {
		t_fail(name, "oom");
		goto out;
	}
	eret = lzmesh_encode(enc, SEA_N + 1024, src, SEA_N, NULL, 0xE01);
	printf("INFO  %s :: n=%lu out=%lu\n", name,
	       (unsigned long)SEA_N, (unsigned long)eret);
	if (eret == 0 || eret > SEA_N + 1024) {
		snprintf(detail, sizeof(detail), "encode returned %lu",
			 (unsigned long)eret);
		t_fail(name, detail);
		goto out;
	}
	if (enc[eret - 1] != 0xFF) {
		t_fail(name, "missing END marker");
		goto out;
	}
	ds = lzmesh_decoded_size(enc, eret);
	if (ds != SEA_N) {
		snprintf(detail, sizeof(detail), "decoded_size=%lu want %lu",
			 (unsigned long)ds, (unsigned long)SEA_N);
		t_fail(name, detail);
		goto out;
	}
	dret = lzmesh_decode(dec, SEA_N + 64, enc, eret, NULL);
	ok = (dret == SEA_N);
	for (i = 0; i < SEA_N && ok; i++)
		if (dec[i] != src[i])
			ok = 0;
	if (!ok) {
		snprintf(detail, sizeof(detail), "roundtrip dret=%lu",
			 (unsigned long)dret);
		t_fail(name, detail);
		goto out;
	}
	if (pin && eret > pin) {
		snprintf(detail, sizeof(detail),
			 "regression pin: %lu > %lu",
			 (unsigned long)eret, (unsigned long)pin);
		t_fail(name, detail);
		goto out;
	}
	t_pass(name);
out:
	free(src);
	free(enc);
	free(dec);
}

int main(void)
{
	run_one("alpha-sea-seed1", 1u, PIN_SEA1);
	run_one("alpha-sea-seed173", 173u, PIN_SEA173);
	run_one("alpha-sea-seed241", 241u, PIN_SEA241);
	printf("---\nwa-regress: pass=%d fail=%d\n", g_pass, g_fail);
	return g_fail ? 1 : 0;
}
