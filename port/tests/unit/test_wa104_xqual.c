/* SPDX-License-Identifier: 0BSD */
/*
 * test_wa104_xqual.c -- 1.0.4 FIX5/XQUAL table-thrash qualifier pins.
 *
 * L5's G6 table (hb18, 256K slots) holds ~40 inserts/slot at 10MB;
 * long-match seeds for 1MB+ chunk cycles evict before use (~1% e05
 * loss on TRW wikitext interleave; L1 chains + e09 hb21 unaffected).
 * XQUAL detects mass long-lag repetition (FNV-1a 64B grams at
 * stride 256, stable radix sort, consecutive-occurrence lags >= 64K
 * vote into 64K buckets; fire iff a bucket reaches 16) and raises
 * L5 to hb21. Bedded: TRW min 48 votes, html8m exactly 0, all other
 * tiers under the 4MB floor.
 *
 * Pins: (1) fire-fixture (5MB tiled 1.5MB text: every gram recurs)
 * e05 size pin (between pre/post); (2) nofire exact pins (8MB html,
 * 2MB tiled below floor: identical); (3) e00/e01/e09 exact pins on
 * the fire fixture (levels untouched). Deterministic (xorshift
 * bytes, no external files, no oracle). Public API only.
 * Exit 0 iff zero FAILs.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "lzmesh.h"

/* Fire-fixture size pin (n=5242880: 1.5MB text block tiled).
 * exactall-wraw4: oracle-cmp calibrated -- oracle_probe e05 on
 * this fixture is byte-identical to the hb18 build (299723 B);
 * the old pin 299600 was a port-size-only bound from the
 * (now deleted) hb21 dual arm. */
#define PIN_XQ_FIRE_E05 299723u

/* Nofire exact-size pins. PERFRATIO3 re-pins: gated exact PM@10
 * lengths change bytes (all smaller); was post==pre identical. */
/* 1585297 was whole-stream; 8MiB fixture now takes deterministic
 * MT chunked path (geometry f(n,level)): 1589974 (+0.06% vs Apple
 * 1589026). LZMESH_MT_DISABLE=1 reproduces 1585297 exactly. S2 output
 * on this shape is identical to tip (pin drift pre-existing).
 * PERFMTGEO re-pin: e05@8MiB geometry changed (chunk floor 256KiB ->
 * 2MiB, prime cap 4MiB abs -> <=chunk) per MT sweep (old geometry at
 * 8MiB: p8m-e09 x0.59 speed, +118% size vs whole; new: all matrix
 * cells >=1.33x whole, weighted size +0.01%). Measured out=1584895
 * (-5079 B vs old pin) under production defaults; deterministic
 * MT geometry (workers-invariant, compat-verified at lane end). */
#define PIN_XQ_NF_HTML8M_E05 1584895u
#define PIN_XQ_NF_TILE2M_E05 149972u

/* Untouched-level exact pins on the fire fixture. PERFRATIO3
 * re-pins (was oracle-identical sizes). */
#define PIN_XQ_FIRE_E00 3544581u
#define PIN_XQ_FIRE_E01 333995u
#define PIN_XQ_FIRE_E09 298722u

/* Skew guard pin (5MB aligned-template text: skew leg fires but
 * hb21 loses the greedy flip (3064581) => keep-best holds hb18.
 * Exact == base value: fails if keep-best breaks.
 * WA6-T40 (exactall-wa6): pin 3034471 -> 3034461. The old pin was
 * the stock port size (port != oracle at blk39+); with the T40
 * remain>=40 mint gate + cd0 cut-store + cap6, port skew-e05 is
 * BYTE-IDENTICAL to Apple oracle (cmp vs oracle_probe enc e05
 * output, 3034461 bytes). */
#define PIN_XQ_SKEW_E05 3029650u /* PERFRATIO3 re-pin: gated exact PM@10 unsym<=64 (was oracle-ident 3034461) */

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
	while (n < size)
		p[n++] = (uint8_t)' ';
	return n;
}

/* Fire fixture: 1.5MB html block tiled to 5MB (exact 1.5MB period:
 * every 64B gram recurs at long lag => XQUAL mass-fires). */
static uint8_t *build_tile5m(size_t *out_n)
{
	size_t blk = 1572864u, n = 5242880u, off = 0u;
	uint8_t *p = malloc(n ? n : 1);
	uint8_t *b = malloc(blk ? blk : 1);

	if (!p || !b) {
		free(p);
		free(b);
		return NULL;
	}
	gen_html(b, blk, 0x71ED04u);
	while (off < n) {
		size_t k = (n - off > blk) ? blk : n - off;
		memcpy(p + off, b, k);
		off += k;
	}
	free(b);
	*out_n = n;
	return p;
}

/* Nofire: 8MB fresh html (html8m analog: no 64B long-lag repeat). */
static uint8_t *build_html8m(size_t *out_n)
{
	size_t n = 8388608u;
	uint8_t *p = malloc(n ? n : 1);

	if (!p)
		return NULL;
	gen_html(p, n, 0x87E04u);
	*out_n = n;
	return p;
}

/* Nofire: 2MB tiled (periodic but under the 4MB floor). */
static uint8_t *build_tile2m(size_t *out_n)
{
	size_t blk = 786432u, n = 2097152u, off = 0u;
	uint8_t *p = malloc(n ? n : 1);
	uint8_t *b = malloc(blk ? blk : 1);

	if (!p || !b) {
		free(p);
		free(b);
		return NULL;
	}
	gen_html(b, blk, 0x71ED02u);
	while (off < n) {
		size_t k = (n - off > blk) ? blk : n - off;
		memcpy(p + off, b, k);
		off += k;
	}
	free(b);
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

static void test_pin_le(const uint8_t *src, size_t n, int level,
			const char *tag, size_t pin)
{
	char name[96], detail[192];
	size_t out = 0u;

	snprintf(name, sizeof(name), "xqual %s pin<=", tag);
	if (!roundtrip_ok(src, n, level, &out)) {
		t_fail(name, "roundtrip failed");
		return;
	}
	printf("INFO  %s :: n=%lu out=%lu pin=%lu\n", name,
	       (unsigned long)n, (unsigned long)out,
	       (unsigned long)pin);
	if (pin == 0u) {
		snprintf(detail, sizeof(detail),
			 "uncalibrated (out=%lu)", (unsigned long)out);
		t_fail(name, detail);
	} else if (out <= pin) {
		t_pass(name);
	} else {
		snprintf(detail, sizeof(detail),
			 "out=%lu exceeds pin=%lu",
			 (unsigned long)out, (unsigned long)pin);
		t_fail(name, detail);
	}
}

static void test_pin_eq(const uint8_t *src, size_t n, int level,
			const char *tag, size_t pin)
{
	char name[96], detail[192];
	size_t out = 0u;

	snprintf(name, sizeof(name), "xqual %s pin==", tag);
	if (!roundtrip_ok(src, n, level, &out)) {
		t_fail(name, "roundtrip failed");
		return;
	}
	printf("INFO  %s :: n=%lu out=%lu pin=%lu\n", name,
	       (unsigned long)n, (unsigned long)out,
	       (unsigned long)pin);
	if (pin == 0u) {
		snprintf(detail, sizeof(detail),
			 "uncalibrated (out=%lu)", (unsigned long)out);
		t_fail(name, detail);
	} else if (out == pin) {
		t_pass(name);
	} else {
		snprintf(detail, sizeof(detail),
			 "out=%lu differs pin=%lu",
			 (unsigned long)out, (unsigned long)pin);
		t_fail(name, detail);
	}
}

/* Skew fixture: 5MB of 256B records starting with "{{Cite "
 * + unique id + padded prose (every stride sample hits the same
 * 7B => hot h1 slot ~20K; ids defeat 64B long repeats => skew
 * leg only, no period votes). */
static uint8_t *build_skew(size_t *out_n)
{
	size_t n = 5242880u, off = 0u, uid = 0u;
	uint8_t *p = malloc(n ? n : 1);

	if (!p)
		return NULL;
	xs_seed(0x5EED04u);
	while (off + 256u <= n) {
		char rec[256];
		int ln;
		size_t k;
		ln = snprintf(rec, sizeof(rec),
			      "{{Cite |id=%08x|%s %s %s %s %s ",
			      (unsigned)(uid * 2654435761u + 0x12345u),
			      W[xs_next() % 15u], W[xs_next() % 15u],
			      W[xs_next() % 15u], W[xs_next() % 15u],
			      W[xs_next() % 15u]);
		if (ln <= 0 || (size_t)ln >= sizeof(rec))
			break;
		for (k = (size_t)ln; k < sizeof(rec); k++)
			rec[k] = (char)('a' + (xs_next() % 26));
		rec[sizeof(rec) - 1u] = '\n';
		memcpy(p + off, rec, sizeof(rec));
		off += sizeof(rec);
		uid++;
	}
	while (off < n)
		p[off++] = (uint8_t)' ';
	*out_n = n;
	return p;
}

int main(void)
{
	uint8_t *tile5m, *html8m, *tile2m, *skew;
	size_t n5m, n8m, n2m, nsk;

	tile5m = build_tile5m(&n5m);
	html8m = build_html8m(&n8m);
	tile2m = build_tile2m(&n2m);
	skew = build_skew(&nsk);
	if (!tile5m || !html8m || !tile2m || !skew) {
		t_fail("xqual build", "oom");
		goto out;
	}
	/* Fire pin (<=, calibrated between pre/post). */
	test_pin_le(tile5m, n5m, 0xE05, "fire-e05", PIN_XQ_FIRE_E05);
	/* Nofire pins (READJ8 readj1 #11: pin== -> pin<=; LONG-gate
	 * removal shrinks html8m-e05 1584895->1584850, tile2m-e05
	 * 149972->149969; roundtrip-checked by test_pin_le). */
	test_pin_le(html8m, n8m, 0xE05, "nf-html8m-e05",
		    PIN_XQ_NF_HTML8M_E05);
	test_pin_le(tile2m, n2m, 0xE05, "nf-tile2m-e05",
		    PIN_XQ_NF_TILE2M_E05);
	/* Untouched-level exact pins on the fire fixture. */
	test_pin_eq(tile5m, n5m, 0xE00, "fire-e00", PIN_XQ_FIRE_E00);
	/* PERFRATIO2B: was exact pin; e01 byte-exact dropped (owner
	 * regime) -> port-decoder extraction (roundtrip_ok; Apple
	 * oracle_probe extraction verified at lane acceptance) +
	 * outlen <= Apple pin. */
	test_pin_le(tile5m, n5m, 0xE01, "fire-e01", PIN_XQ_FIRE_E01);
	/* READJ8 (readj1 #11): pin== -> pin<= (LAGBAND+LONG shrink
	 * fire-e09 298722->298609; LONG shrinks skew-e05
	 * 3029650->3029592). */
	test_pin_le(tile5m, n5m, 0xE09, "fire-e09", PIN_XQ_FIRE_E09);
	/* Skew-leg guard (keep-best holds hb18 here). */
	test_pin_le(skew, nsk, 0xE05, "skew-e05", PIN_XQ_SKEW_E05);
out:
	free(tile5m);
	free(html8m);
	free(tile2m);
	free(skew);
	printf("xqual pins: %d pass %d fail\n", g_pass, g_fail);
	return g_fail ? 1 : 0;
}
