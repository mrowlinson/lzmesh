/* SPDX-License-Identifier: 0BSD */
/*
 * test_p14_s3_msort.c — P14-S3 msort-vs-insertion differential pins.
 *
 * lzmesh_s3_q1_msort must produce exactly the insertion sort's
 * permutation: freq ASC stable on input order (sym ASC for the base
 * path, ord sequence for firstocc-vals). Reference insertion mirrors
 * the replaced code verbatim. Includes src/lzmesh_enc.c for static
 * access. Exit 0 iff zero FAILs.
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

static uint64_t g_rng;
static uint32_t rnd(void)
{
	uint64_t x = g_rng;
	x ^= x << 13;
	x ^= x >> 7;
	x ^= x << 17;
	g_rng = x;
	return (uint32_t)(x >> 11);
}

/* Reference: the replaced insertion sort, verbatim logic. */
static void ref_insertion(const uint32_t *freq, uint16_t *q1, unsigned n)
{
	unsigned i;
	for (i = 1u; i < n; i++) {
		uint16_t x = q1[i];
		unsigned j = i;
		while (j > 0u && freq[x] < freq[q1[j - 1u]]) {
			q1[j] = q1[j - 1u];
			j--;
		}
		q1[j] = x;
	}
}

static void one_case(const uint32_t *freq, const uint16_t *order,
    unsigned n, const char *tag, unsigned long *mism)
{
	uint16_t a[256], b[256], tmp[256];
	unsigned i;
	static char detail[128];
	for (i = 0u; i < n; i++)
		a[i] = b[i] = order[i];
	ref_insertion(freq, a, n);
	lzmesh_s3_q1_msort(freq, b, tmp, n);
	for (i = 0u; i < n; i++) {
		if (a[i] != b[i]) {
			(*mism)++;
			if (*mism < 4u) {
				snprintf(detail, sizeof detail,
				    "%s n=%u i=%u ref=%u new=%u", tag, n, i,
				    a[i], b[i]);
				t_bad("s3-msort-ident", detail);
			}
			return;
		}
	}
}

int main(void)
{
	unsigned long mism = 0u;
	unsigned long cases = 0u;
	unsigned fi, k;
	uint16_t ident[256];
	for (k = 0u; k < 256u; k++)
		ident[k] = (uint16_t)k;
	g_rng = 0x243f6a8885a308d3ULL;
	/* Edge shapes. */
	{
		uint32_t freq[256];
		for (k = 0u; k < 256u; k++)
			freq[k] = 7u;
		one_case(freq, ident, 256u, "eq256", &mism);
		cases++;
		for (k = 0u; k < 256u; k++)
			freq[k] = k + 1u;
		one_case(freq, ident, 256u, "asc", &mism);
		cases++;
		for (k = 0u; k < 256u; k++)
			freq[k] = 256u - k;
		one_case(freq, ident, 256u, "desc", &mism);
		cases++;
		freq[0] = 5u;
		freq[1] = 5u;
		one_case(freq, ident, 2u, "n2tie", &mism);
		cases++;
		freq[0] = 99u;
		freq[1] = 1u;
		one_case(freq, ident, 2u, "n2", &mism);
		cases++;
		for (k = 0u; k < 256u; k++)
			freq[k] = 1u + (k % 3u);
		one_case(freq, ident, 256u, "ties3", &mism);
		cases++;
		/* reversed input order (ord-path shape, sym DESC fill). */
		{
			uint16_t rev[256];
			for (k = 0u; k < 256u; k++) {
				freq[k] = 1u + (k % 5u);
				rev[k] = (uint16_t)(255u - k);
			}
			one_case(freq, rev, 256u, "rev-ord", &mism);
			cases++;
		}
	}
	/* Fuzz: random n, input perms, tie-heavy + sparse + floored. */
	for (fi = 0u; fi < 4000u; fi++) {
		uint32_t freq[256];
		uint16_t order[256];
		unsigned n = 2u + rnd() % 255u;
		unsigned mode = fi % 5u;
		unsigned q = 1u + rnd() % 64u;
		for (k = 0u; k < 256u; k++) {
			freq[k] = 0u;
			order[k] = (uint16_t)k;
		}
		/* Fisher-Yates the input order (ord-path coverage). */
		for (k = 255u; k > 0u; k--) {
			unsigned j = rnd() % (k + 1u);
			uint16_t t = order[k];
			order[k] = order[j];
			order[j] = t;
		}
		for (k = 0u; k < n; k++) {
			unsigned s = order[k];
			uint32_t v;
			switch (mode) {
			case 0u:
				v = 1u + rnd() % 4u;
				break;
			case 1u:
				v = 1u + rnd() % 65536u;
				break;
			case 2u:
				v = (rnd() % 5u == 0u) ? 1000u : 1u;
				break;
			case 3u:
				/* qq-floor lift shape: floor small counts at q. */
				v = 1u + rnd() % 251u;
				if (v < q)
					v = q;
				break;
			default:
				v = 1u + rnd() % 251u;
				break;
			}
			freq[s] = v;
		}
		one_case(freq, order, n, "fuzz", &mism);
		cases++;
	}
	if (mism == 0u)
		t_ok("s3-msort 4007/4007 ident");
	printf("s3msort: cases=%lu mism=%lu pass=%d fail=%d\n", cases, mism,
	    t_pass, t_fail);
	return t_fail != 0;
}
