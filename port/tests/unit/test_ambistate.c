/* SPDX-License-Identifier: 0BSD */
/*
 * test_ambistate.c -- cross-call ambient-state invariance regression.
 *
 * The encoder must be call-order invariant: encode(input, level,
 * workers) bytes may not depend on earlier calls in the process.
 * Two layers:
 *
 * (a) White-box site pin (the AMBISTATE hole): lzmesh_h3_b64ends has
 *     an exact-span memo scoped to one build by lzmesh_b64cache_gen.
 *     The gen bump lived only at lzmesh_u37_build entry, but the
 *     stitch drivers reach b64ends without a build (chunk-0 online
 *     parse via lzmesh_r10_parse_chunk0_L5, which enters through
 *     lzmesh_r10_memo_reset). On a thread that parses stitch chunks
 *     inline (workers=1 submitter), entries from a previous encode
 *     kept a matching gen and, with a reused src buffer, could
 *     return ends computed for different bytes. The bump now lives
 *     in lzmesh_r10_memo_reset (shared build-entry reset). This
 *     section drives exactly that entry sequence: reset + query,
 *     overwrite the buffer, reset + query must recompute.
 *
 * (b) Black-box sequence invariance over reused src/scratch buffers:
 *     reference encodes first, a battery of unrelated encodes
 *     (whole-stream, MT-chunked >=8MiB, stitch-class periodic at
 *     workers=1, interleaved decodes), then target re-encodes must
 *     be byte-identical to the references (length + FNV-1a64 pins
 *     embedded from the fresh-process values).
 *
 * Includes src/lzmesh_enc.c for static access (white-box precedent,
 * cf. test_p6_u35acc.c). Exit 0 iff zero FAILs.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "../../src/lzmesh_enc.c"
#include "test_harness.h"

/* ---- shared helpers ---- */

static uint64_t t_fnv(const uint8_t *p, size_t n)
{
	uint64_t h = 1469598103934665603ull;
	size_t i;
	for (i = 0; i < n; i++) {
		h ^= p[i];
		h *= 1099511628211ull;
	}
	return h;
}

static uint32_t t_xs;

static void t_seed(uint32_t s)
{
	t_xs = s ? s : 0x9E3779B9u;
}

static uint8_t t_byte(void)
{
	return (uint8_t)(th_xs32(&t_xs) >> 24);
}

/* Random-ish fill (no long b64 runs). */
static void fill_rand(uint8_t *p, size_t n, uint32_t seed)
{
	size_t i;
	t_seed(seed);
	for (i = 0; i < n; i++)
		p[i] = t_byte();
}

/* Text-like fill: word soup (all b64-class bytes, short runs only
 * because spaces break them). */
static void fill_words(uint8_t *p, size_t n, uint32_t seed)
{
	static const char *ws[] = { "the ", "quick ", "brown ", "fox ",
		"lzmesh ", "token ", "\n", "compression ", "stream " };
	size_t i = 0;
	t_seed(seed);
	while (i < n) {
		const char *w = ws[th_xs32(&t_xs) % 9u];
		size_t k;
		for (k = 0; w[k] != '\0' && i < n; k++)
			p[i++] = (uint8_t)w[k];
	}
}

/* ---- (a) white-box b64ends memo scope ---- */

static void test_b64_scope(void)
{
	enum { N = 200000 };
	uint8_t *buf = (uint8_t *)malloc(N);
	size_t out[16];
	size_t n1, n2, n3;
	if (buf == NULL) {
		t_fail("ambistate/b64-scope", "oom");
		return;
	}
	/* Phase 1 (a build phase for this buffer): no b64 run >=4096. */
	fill_rand(buf, N, 0xA1B2C3D4u);
	lzmesh_r10_memo_reset();
	n1 = lzmesh_h3_b64ends(buf, 0u, N, out, 16u);
	if (n1 != 0u) {
		t_fail("ambistate/b64-scope", "phase1 expected 0 ends");
		free(buf);
		return;
	}
	/* Same buffer, different bytes: 50000-byte b64 run at [0,50000)
	 * ends strictly inside the span. The next driver entry is the
	 * same lzmesh_r10_memo_reset the stitch chunk-0 driver uses. */
	memset(buf, 'A', 50000u);
	fill_rand(buf + 50000u, N - 50000u, 0x5EED1234u);
	buf[50000u] = 0x00u; /* non-b64 terminator: run end is exactly 50000 */
	lzmesh_r10_memo_reset();
	n2 = lzmesh_h3_b64ends(buf, 0u, N, out, 16u);
	if (n2 == 1u && out[0] == 50000u)
		t_pass("ambistate/b64-scope-recompute");
	else
		t_fail("ambistate/b64-scope-recompute",
		       "stale b64ends entry survived memo_reset");
	/* Within one build the memo may legitimately hit. */
	n3 = lzmesh_h3_b64ends(buf, 0u, N, out, 16u);
	if (n3 == 1u && out[0] == 50000u)
		t_pass("ambistate/b64-scope-within-build");
	else
		t_fail("ambistate/b64-scope-within-build", "within-build mismatch");
	free(buf);
}

/* ---- (b) black-box sequence invariance ---- */

/* POOLFRAGXL re-pin: T1 pool-like e09 now routes cls=9
 * double-keep-best (whole-stock vs chunk2M+prime16M); 988276B
 * < tip cls4-chunked 1009043B < Apple 1015548B (lane REPORT).
 * PDISC re-pin: AUTO mirror (pool-like content: hit8 0.99,
 * distinct 23) fires on the e05 legs feeding cls9 geometry,
 * e09 out 988276 -> 934405 (smaller, still < Apple 1015548);
 * =0 reproduces the old pin exactly (lane REPORT).
 * P9CHUNKFLIP re-pin: e09 primed AUTO mirror fires on the
 * pool-like primed legs, e09 out 934405 -> 621058 (smaller,
 * still < Apple 1015548); MIRROR9_CHUNK=0 reproduces the old
 * pin exactly (lane REPORT). */
#define PIN_T1_E09_LEN 621058u
#define PIN_T1_E09_FNV 0x0310b88929a2c661ull
#define PIN_T2_E05_LEN 35u
#define PIN_T2_E05_FNV 0x8a74d59de6048644ull

typedef struct {
	uint8_t *bytes;
	size_t len;
	uint64_t fnv;
} enc_t;

static enc_t enc_copy(const uint8_t *dst, size_t w)
{
	enc_t e;
	e.len = w;
	e.fnv = w ? t_fnv(dst, w) : 0u;
	e.bytes = (uint8_t *)malloc(w ? w : 1);
	if (e.bytes != NULL && w != 0u)
		memcpy(e.bytes, dst, w);
	return e;
}

static int enc_eq(const enc_t *a, const uint8_t *dst, size_t w)
{
	return a->len == w && (w == 0u || memcmp(a->bytes, dst, w) == 0);
}

static void test_sequence(void)
{
	const size_t n1 = (8u << 20) + 4096u; /* MT-chunked pool-like */
	const size_t n2 = (8u << 20);         /* periodic (stitch class) */
	const size_t n3 = 1u << 20;           /* whole-stream 1MiB */
	uint8_t *src = (uint8_t *)malloc(n1);
	uint8_t *dst = (uint8_t *)malloc(n1 + n1 / 8u + 65536u);
	uint8_t *dec = (uint8_t *)malloc(n1);
	void *scr = malloc(lzmesh_encode_scratch_size(0xE09));
	enc_t r1e5, r1e9, r2e5, r2e5w1, r3e9;
	size_t w, i;
	int ok;

	if (src == NULL || dst == NULL || dec == NULL || scr == NULL) {
		t_fail("ambistate/sequence", "oom setup");
		free(src); free(dst); free(dec); free(scr);
		return;
	}

	/* T1: pool-like -- 64 distinct 4KiB word tiles, pseudo-random
	 * order (deterministic). */
	{
		uint8_t *tiles = (uint8_t *)malloc(64u * 4096u);
		size_t t, pos = 0u;
		if (tiles == NULL) {
			t_fail("ambistate/sequence", "oom tiles");
			free(src); free(dst); free(dec); free(scr);
			return;
		}
		for (t = 0; t < 64u; t++)
			fill_words(tiles + t * 4096u, 4096u, 0x7000u + (uint32_t)t);
		t_seed(0xC0FFEE01u);
		while (pos < n1) {
			size_t tl = th_xs32(&t_xs) % 64u;
			size_t cp = n1 - pos < 4096u ? n1 - pos : 4096u;
			memcpy(src + pos, tiles + tl * 4096u, cp);
			pos += cp;
		}
		free(tiles);
	}
	w = lzmesh_encode(dst, n1 + n1 / 8u + 65536u, src, n1, scr, 0xE05);
	r1e5 = enc_copy(dst, w);
	w = lzmesh_encode(dst, n1 + n1 / 8u + 65536u, src, n1, scr, 0xE09);
	r1e9 = enc_copy(dst, w);

	/* T2: periodic 7-byte tile repeated. */
	{
		uint8_t tile[7];
		t_seed(0x77u);
		for (i = 0; i < 7u; i++)
			tile[i] = t_byte();
		for (i = 0; i < n2; i++)
			src[i] = tile[i % 7u];
	}
	w = lzmesh_encode(dst, n2 + n2 / 8u + 65536u, src, n2, scr, 0xE05);
	r2e5 = enc_copy(dst, w);
	w = lzmesh_encode_ex(dst, n2 + n2 / 8u + 65536u, src, n2, 0xE05,
	                     NULL, 0u, 1u);
	r2e5w1 = enc_copy(dst, w);

	/* T3: 1MiB word soup. */
	fill_words(src, n3, 0xBEEF01u);
	w = lzmesh_encode(dst, n3 + n3 / 8u + 65536u, src, n3, scr, 0xE09);
	r3e9 = enc_copy(dst, w);

	/* Pins (fresh-process values; filled on first landing). */
	if (PIN_T1_E09_LEN == 0u)
		printf("PINPROBE t1e9 len=%zu fnv=%016llx\n", r1e9.len,
		       (unsigned long long)r1e9.fnv);
	if (PIN_T2_E05_LEN == 0u)
		printf("PINPROBE t2e5 len=%zu fnv=%016llx\n", r2e5.len,
		       (unsigned long long)r2e5.fnv);
	if (PIN_T1_E09_LEN != 0u) {
		if (r1e9.len == PIN_T1_E09_LEN && r1e9.fnv == PIN_T1_E09_FNV)
			t_pass("ambistate/pin-t1-e09");
		else
			t_fail("ambistate/pin-t1-e09", "len/fnv pin mismatch");
	}
	if (PIN_T2_E05_LEN != 0u) {
		if (r2e5.len == PIN_T2_E05_LEN && r2e5.fnv == PIN_T2_E05_FNV)
			t_pass("ambistate/pin-t2-e05");
		else
			t_fail("ambistate/pin-t2-e05", "len/fnv pin mismatch");
	}

	/* Battery: unrelated encodes through the SAME src/dst/scratch
	 * buffers (same pointers, reused workspace), all levels,
	 * MT and whole shapes, workers=1 ex, interleaved decodes. */
	{
		static const int levs[4] = { 0xE00, 0xE01, 0xE05, 0xE09 };
		int round, li;
		for (round = 0; round < 3; round++) {
			fill_rand(src, n1, 0xD00Du + (uint32_t)round);
			for (li = 0; li < 4; li++) {
				w = lzmesh_encode(dst, n1 + n1 / 8u + 65536u,
				                  src, n1, scr, levs[li]);
				if (w != 0u) {
					size_t dw = lzmesh_decode(dec, n1, dst, w, NULL);
					if (dw != n1 || memcmp(dec, src, n1) != 0)
						t_fail("ambistate/battery-roundtrip",
						       "decode mismatch");
				}
			}
			fill_words(src, n3, 0xCAFE00u + (uint32_t)round);
			for (li = 0; li < 4; li++)
				(void)lzmesh_encode(dst, n3 + n3 / 8u + 65536u,
				                    src, n3, scr, levs[li]);
			memset(src, 0, n2);
			(void)lzmesh_encode_ex(dst, n2 + n2 / 8u + 65536u, src, n2,
			                       0xE05, scr,
			                       lzmesh_encode_scratch_size(0xE05), 1u);
		}
	}

	/* Re-encode targets (restore contents into the reused buffer)
	 * and byte-compare against the references. T1 regenerated
	 * identically (same generator + seeds as above). */
	{
		uint8_t *tiles = (uint8_t *)malloc(64u * 4096u);
		size_t t, pos = 0u;
		if (tiles == NULL) {
			t_fail("ambistate/sequence", "oom tiles2");
			free(src); free(dst); free(dec); free(scr);
			return;
		}
		for (t = 0; t < 64u; t++)
			fill_words(tiles + t * 4096u, 4096u, 0x7000u + (uint32_t)t);
		t_seed(0xC0FFEE01u);
		while (pos < n1) {
			size_t tl = th_xs32(&t_xs) % 64u;
			size_t cp = n1 - pos < 4096u ? n1 - pos : 4096u;
			memcpy(src + pos, tiles + tl * 4096u, cp);
			pos += cp;
		}
		free(tiles);
	}
	w = lzmesh_encode(dst, n1 + n1 / 8u + 65536u, src, n1, scr, 0xE05);
	ok = enc_eq(&r1e5, dst, w);
	w = lzmesh_encode(dst, n1 + n1 / 8u + 65536u, src, n1, scr, 0xE09);
	ok = enc_eq(&r1e9, dst, w) && ok;
	if (ok)
		t_pass("ambistate/seq-t1-pool");
	else
		t_fail("ambistate/seq-t1-pool", "pool-like target drifted");

	{
		uint8_t tile[7];
		t_seed(0x77u);
		for (i = 0; i < 7u; i++)
			tile[i] = t_byte();
		for (i = 0; i < n2; i++)
			src[i] = tile[i % 7u];
	}
	w = lzmesh_encode(dst, n2 + n2 / 8u + 65536u, src, n2, scr, 0xE05);
	ok = enc_eq(&r2e5, dst, w);
	w = lzmesh_encode_ex(dst, n2 + n2 / 8u + 65536u, src, n2, 0xE05,
	                     NULL, 0u, 1u);
	ok = enc_eq(&r2e5w1, dst, w) && ok;
	if (ok)
		t_pass("ambistate/seq-t2-periodic");
	else
		t_fail("ambistate/seq-t2-periodic", "periodic target drifted");

	fill_words(src, n3, 0xBEEF01u);
	w = lzmesh_encode(dst, n3 + n3 / 8u + 65536u, src, n3, scr, 0xE09);
	if (enc_eq(&r3e9, dst, w))
		t_pass("ambistate/seq-t3-words");
	else
		t_fail("ambistate/seq-t3-words", "words target drifted");

	free(r1e5.bytes); free(r1e9.bytes); free(r2e5.bytes);
	free(r2e5w1.bytes); free(r3e9.bytes);
	free(src); free(dst); free(dec); free(scr);
}

int main(void)
{
	test_b64_scope();
	test_sequence();
	printf("---\nambistate: pass=%d fail=%d\n", g_pass, g_fail);
	return g_fail != 0;
}
