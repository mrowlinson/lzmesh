/* SPDX-License-Identifier: 0BSD */
/*
 * test_wa103_desert.c -- 1.0.3 desert-blindness fixpoint-rescue pins.
 *
 * Pass-1 parse goes take-blind after a 64K+ random desert (walk stride
 * jumps over the structured tail: exact.plist e05 823 takes, 62KB
 * pure-HTML block zero takes -> RAW, +49200B vs Apple). The fixpoint
 * re-parse finds the takes, but stock cap=2 (+ L1 rich-only cuts)
 * fails to converge, so the fail-safe restores the blind takes.
 * WA103-DESERT qualifies random-desert gaps (3x16KB samples, any
 * >=224 distinct bytes) and runs the fixpoint harder (cap 2->4;
 * L1 all-cuts).
 *
 * Pins: (1) threshold-margin premises (random 16K -> 256 distinct,
 * structured 16K -> <=162); (2) desert+html behavior pins at e01/e05
 * (post-fix sizes + margin; pre-fix was +tens of KB); (3) small
 * random->html transition roundtrips + whole-vs-split size sanity.
 * Deterministic (xorshift bytes, no external files, no oracle).
 * Public API only. Exit 0 iff zero FAILs.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "lzmesh.h"

/* Behavior pins: between pre-fix and post-fix sizes (n=687060:
 * e01 618908 -> 611372, pin 615100; e05 635265 -> 608910, pin
 * 622000; margins >=3.7K each side). e00/e09 + all small-fixture
 * sizes are stock-identical (no rescue there by construction). */
#define PIN_WA103_E01 615100u
#define PIN_WA103_E05 622000u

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

static uint32_t g_xs;

static void xs_seed(uint32_t s)
{
	g_xs = s ? s : 0x9E3779B9u;
}

static uint8_t xs_next(void)
{
	uint32_t x = g_xs;

	x ^= x << 13;
	x ^= x >> 17;
	x ^= x << 5;
	g_xs = x;
	return (uint8_t)((x >> 24) & 0xFFu);
}

/* Replica of the lzmesh_wa103_distinct counting loop (pins the
 * threshold premises, not the static itself). */
static size_t distinct_count(const uint8_t *p, size_t n)
{
	unsigned char seen[256];
	size_t i, d = 0u;

	memset(seen, 0, sizeof(seen));
	for (i = 0u; i < n; i++) {
		if (!seen[p[i]]) {
			seen[p[i]] = 1;
			d++;
		}
	}
	return d;
}

static void test_distinct(void)
{
	static uint8_t buf[16384];
	static const char B64[] =
		"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
	size_t i, d;
	char detail[128];

	/* Random 16K: all 256 byte values (margin: 256 vs 224). */
	xs_seed(0x103DE5EAu);
	for (i = 0u; i < sizeof(buf); i++)
		buf[i] = xs_next();
	d = distinct_count(buf, sizeof(buf));
	printf("INFO  wa103-distinct random16k :: distinct=%lu\n",
	       (unsigned long)d);
	if (d == 256u) {
		t_pass("wa103-distinct random16k==256");
	} else {
		snprintf(detail, sizeof(detail), "distinct=%lu want 256",
			 (unsigned long)d);
		t_fail("wa103-distinct random16k==256", detail);
	}

	/* 64-symbol alphabet 16K: exactly 64 (margin: <=162). */
	xs_seed(0xA1B2C3D4u);
	for (i = 0u; i < sizeof(buf); i++)
		buf[i] = (uint8_t)B64[xs_next() & 63];
	d = distinct_count(buf, sizeof(buf));
	printf("INFO  wa103-distinct alpha64-16k :: distinct=%lu\n",
	       (unsigned long)d);
	if (d <= 162u) {
		t_pass("wa103-distinct alpha64-16k<=162");
	} else {
		snprintf(detail, sizeof(detail), "distinct=%lu want <=162",
			 (unsigned long)d);
		t_fail("wa103-distinct alpha64-16k<=162", detail);
	}
}

/* HTML-ish soup with tags/CSS/JS lines (take-bearing when parsed). */
static const char *const W[] = {
	"article", "paragraph", "button", "content", "header",
	"footer", "sidebar", "widget", "photo", "caption",
	"text", "link", "menu", "title", "body"
};

static size_t gen_html(uint8_t *p, size_t size, uint32_t seed)
{
	size_t n = 0u;
	unsigned i = 0u;

	xs_seed(seed);
	while (n < size) {
		char line[160];
		int ln;
		size_t k;

		switch (i % 4u) {
		case 0u:
			ln = snprintf(line, sizeof(line),
				      "<div class=\"%s-%u\"><p>%s %s %s %s.</p></div>\n",
				      W[xs_next() % 15u], i,
				      W[xs_next() % 15u], W[xs_next() % 15u],
				      W[xs_next() % 15u], W[xs_next() % 15u]);
			break;
		case 1u:
			ln = snprintf(line, sizeof(line),
				      ".c%u{color:#%06x;margin:%dpx;padding:%dpx}\n",
				      i,
				      (unsigned)(xs_next() << 16 |
						 xs_next() << 8 | xs_next()),
				      (int)(xs_next() % 48),
				      (int)(xs_next() % 48));
			break;
		case 2u:
			ln = snprintf(line, sizeof(line),
				      "function f%u(x){return x*%d+%d;}\n",
				      i, (int)(xs_next() % 97),
				      (int)(xs_next() % 97));
			break;
		default:
			ln = snprintf(line, sizeof(line),
				      "<a href=\"/r%u.html\">%s %s</a>\n",
				      i, W[xs_next() % 15u],
				      W[xs_next() % 15u]);
			break;
		}
		if (ln <= 0 || n + (size_t)ln > size)
			break;
		for (k = 0u; k < (size_t)ln; k++)
			p[n + k] = (uint8_t)line[k];
		n += (size_t)ln;
		i++;
	}
	return n;
}

/* Layout: small text prefix (early takes) + random desert + html tail. */
static uint8_t *build_desert(size_t desert, size_t html, size_t *out_n)
{
	static const char PRE[] =
		"<?xml version=\"1.0\"?><plist><dict><key>WebMainResource</key>";
	size_t pre = sizeof(PRE) - 1u;
	size_t n = pre + desert + html, i;
	uint8_t *p = malloc(n ? n : 1);

	if (!p)
		return NULL;
	memcpy(p, PRE, pre);
	xs_seed(0xDE5E9711u);
	for (i = 0u; i < desert; i++)
		p[pre + i] = xs_next();
	gen_html(p + pre + desert, html, 0xA715EEDu & 0xFFFFFFFFu);
	*out_n = n;
	return p;
}

static size_t do_enc(uint8_t *enc, size_t ecap, const uint8_t *src,
		     size_t n, int level)
{
	return lzmesh_encode(enc, ecap, src, n, NULL, level);
}

static int roundtrip_ok(const uint8_t *src, size_t n, int level,
			size_t *out_size)
{
	uint8_t *enc = malloc(n + 1024u);
	uint8_t *dec = malloc(n + 64u);
	size_t eret, ds, dret, i;
	int ok = 0;

	if (!enc || !dec)
		goto out;
	eret = do_enc(enc, n + 1024u, src, n, level);
	if (eret == 0u || eret > n + 1024u)
		goto out;
	ds = lzmesh_decoded_size(enc, eret);
	if (ds != n)
		goto out;
	dret = lzmesh_decode(dec, n + 64u, enc, eret, NULL);
	if (dret != n)
		goto out;
	for (i = 0u; i < n; i++) {
		if (dec[i] != src[i])
			goto out;
	}
	*out_size = eret;
	ok = 1;
out:
	free(enc);
	free(dec);
	return ok;
}

static void test_desert_pins(void)
{
	static const int SELS[] = { 0xE01, 0xE05 };
	static const size_t PINS[] = { PIN_WA103_E01, PIN_WA103_E05 };
	static const char *const TAGS[] = { "e01", "e05" };
	uint8_t *src;
	size_t n, si;
	char name[96], detail[192];

	src = build_desert(585000u, 102000u, &n);
	if (!src) {
		t_fail("wa103-desert build", "oom");
		return;
	}
	for (si = 0u; si < 2u; si++) {
		size_t out = 0u;

		snprintf(name, sizeof(name), "wa103-desert %s pin", TAGS[si]);
		if (!roundtrip_ok(src, n, SELS[si], &out)) {
			t_fail(name, "roundtrip failed");
			continue;
		}
		printf("INFO  %s :: n=%lu out=%lu pin=%lu\n", name,
		       (unsigned long)n, (unsigned long)out,
		       (unsigned long)PINS[si]);
		if (PINS[si] != 0u && out <= PINS[si]) {
			t_pass(name);
		} else if (PINS[si] == 0u) {
			snprintf(detail, sizeof(detail),
				 "uncalibrated (out=%lu)",
				 (unsigned long)out);
			t_fail(name, detail);
		} else {
			snprintf(detail, sizeof(detail),
				 "out=%lu exceeds pin=%lu",
				 (unsigned long)out, (unsigned long)PINS[si]);
			t_fail(name, detail);
		}
	}
	/* e00/e09: roundtrip only (no rescue there; sizes informational). */
	{
		static const int S2[] = { 0xE00, 0xE09 };
		static const char *const T2[] = { "e00", "e09" };

		for (si = 0u; si < 2u; si++) {
			size_t out = 0u;

			snprintf(name, sizeof(name),
				 "wa103-desert %s roundtrip", T2[si]);
			if (!roundtrip_ok(src, n, S2[si], &out)) {
				t_fail(name, "roundtrip failed");
				continue;
			}
			printf("INFO  %s :: n=%lu out=%lu\n", name,
			       (unsigned long)n, (unsigned long)out);
			t_pass(name);
		}
	}
	free(src);
}

static void test_small_transition(void)
{
	static const int SELS[] = { 0xE00, 0xE01, 0xE05, 0xE09 };
	static const char *const TAGS[] = { "e00", "e01", "e05", "e09" };
	uint8_t *src;
	size_t n, si, i;
	char name[96], detail[192];

	/* 4K random + 4K html: gap < 64K, qualifier off by construction. */
	n = 8192u;
	src = malloc(n);
	if (!src) {
		t_fail("wa103-small build", "oom");
		return;
	}
	xs_seed(0x5AA11EEDu & 0xFFFFFFFFu);
	for (i = 0u; i < 4096u; i++)
		src[i] = xs_next();
	gen_html(src + 4096u, 4096u, 0x5EED5EEDu);
	for (si = 0u; si < 4u; si++) {
		size_t out = 0u, sza, szb;
		uint8_t *ea, *eb;

		snprintf(name, sizeof(name),
			 "wa103-small %s roundtrip+split", TAGS[si]);
		if (!roundtrip_ok(src, n, SELS[si], &out)) {
			t_fail(name, "roundtrip failed");
			continue;
		}
		/* Whole-vs-split sanity: the mixed-shape whole carries
		 * single-mode overhead (measured whole/split <= 1.15 on
		 * all selectors, stock-identical), so bound it at 1.25x
		 * to pin gross regressions, not exact modeling. */
		ea = malloc(4096u + 1024u);
		eb = malloc(4096u + 1024u);
		if (!ea || !eb) {
			t_fail(name, "oom");
			free(ea);
			free(eb);
			continue;
		}
		sza = do_enc(ea, 4096u + 1024u, src, 4096u, SELS[si]);
		szb = do_enc(eb, 4096u + 1024u, src + 4096u, 4096u,
			     SELS[si]);
		free(ea);
		free(eb);
		printf("INFO  %s :: whole=%lu split=%lu+%lu\n", name,
		       (unsigned long)out, (unsigned long)sza,
		       (unsigned long)szb);
		if (sza == 0u || szb == 0u) {
			t_fail(name, "split encode failed");
		} else if (out * 4u <= (sza + szb) * 5u) {
			t_pass(name);
		} else {
			snprintf(detail, sizeof(detail),
				 "whole=%lu > 1.25*split=%lu",
				 (unsigned long)out,
				 (unsigned long)(sza + szb));
			t_fail(name, detail);
		}
	}
	free(src);
}

int main(void)
{
	test_distinct();
	test_desert_pins();
	test_small_transition();
	printf("wa103-desert: %d passed, %d failed\n", g_pass, g_fail);
	return g_fail ? 1 : 0;
}
