/* SPDX-License-Identifier: 0BSD */
/*
 * test_s3_padsim.c — S3 V-OR padsim pins (LANE-S3, HINT-PADS-R2 sec7).
 *
 * Fire case: s06-n1024-sparse e05 -> 91B dualdec+boundical (V-OR pads on
 * all 8 lanes; rescore-q slice BYTES-OK 9/9).
 * Fire case: s12-n1024-sparse e05 -> 92B dualdec+boundical (U4 S3-1
 * lane0 byte-fill; retired S3-era abstain pin, wave-R V1).
 * Fire case: s00-n4096-alphabet e05 -> 3792B dualdec+boundical (V2small
 * tok-tiny skip + len sim, wave-U u-e05trio; file-based want).
 * Public API only. Exit 0 iff zero FAILs.
 * cctests T4: all oracle-ident byte pins migrated to
 * dualdec+bound (outlen<=pin + determinism + extraction in
 * one_case_sel; one_case_le cases unchanged). Golden arrays /
 * want.bin fixtures retained as pin lengths only.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "lzmesh.h"
#include "test_harness.h"

static const char *roots[] = { "tests/unit/vectors/", "vectors/" };

static uint8_t *read_vec(const char *name, size_t *n_out)
{
	unsigned r;
	for (r = 0u; r < 2u; r++) {
		char path[256];
		FILE *f;
		uint8_t *b;
		long n;
		snprintf(path, sizeof path, "%s%s", roots[r], name);
		f = fopen(path, "rb");
		if (f == NULL)
			continue;
		if (fseek(f, 0, SEEK_END) != 0) {
			fclose(f);
			continue;
		}
		n = ftell(f);
		if (n <= 0 || n > 1048576) {
			fclose(f);
			continue;
		}
		rewind(f);
		b = (uint8_t *)malloc((size_t)n);
		if (b == NULL) {
			fclose(f);
			continue;
		}
		if (fread(b, 1, (size_t)n, f) != (size_t)n) {
			free(b);
			fclose(f);
			continue;
		}
		fclose(f);
		*n_out = (size_t)n;
		return b;
	}
	return NULL;
}

/* Oracle bytes for s06-n1024-sparse e05 (91B). */
static const uint8_t s06_want[] = {
	0x01, 0x00, 0x04, 0x00, 0x00, 0x3a, 0x00, 0x50, 0x00, 0x00, 0x97, 0x00,
	0xc4, 0x00, 0xc2, 0x00, 0xc0, 0x00, 0xf1, 0x00, 0x65, 0x00, 0x96, 0x00,
	0x0a, 0x00, 0x46, 0x00, 0xca, 0x00, 0x9e, 0x00, 0x00, 0x1c, 0x00, 0xf7,
	0x00, 0x4c, 0x00, 0x2d, 0x00, 0xa4, 0x00, 0xa1, 0x38, 0x31, 0x4c, 0x46,
	0x0c, 0x03, 0x51, 0x0a, 0x6e, 0x02, 0x93, 0x12, 0x04, 0x37, 0xd9, 0x04,
	0x00, 0x00, 0x02, 0x00, 0x02, 0x02, 0x30, 0x00, 0xe0, 0xa1, 0xe0, 0x02,
	0x70, 0x76, 0x30, 0x19, 0x11, 0x11, 0x01, 0x20, 0x10, 0x00, 0x10, 0x00,
	0x0f, 0x00, 0x22, 0x00, 0x00, 0x00, 0xff
};

/* Oracle bytes for s12-n1024-sparse e05 (92B). U4 fires here (S3-1 lane0
 * byte-fill N1==8 -> S2@N1-2; S3-era abstain pin retired, wave-R V1). */
static const uint8_t s12_want[] = {
	0x01, 0x00, 0x04, 0x00, 0x00, 0x3a, 0x00, 0x51, 0x00, 0x00, 0x1f, 0x00,
	0xa8, 0x00, 0x60, 0x00, 0xab, 0x00, 0x3e, 0x00, 0xd4, 0x00, 0x64, 0x00,
	0xdb, 0x00, 0x11, 0x00, 0x4b, 0x00, 0x3b, 0x00, 0x00, 0x0f, 0x00, 0xdd,
	0x00, 0x35, 0x00, 0x31, 0x00, 0x54, 0x00, 0x20, 0x07, 0x59, 0xcd, 0x07,
	0x4b, 0x27, 0x27, 0x15, 0x02, 0x64, 0x71, 0x26, 0x20, 0x39, 0xd9, 0x04,
	0x00, 0x00, 0x02, 0x00, 0x02, 0x02, 0x62, 0x02, 0x00, 0x60, 0x78, 0x00,
	0xc0, 0x02, 0x76, 0x12, 0x1a, 0x11, 0x11, 0x01, 0x20, 0x10, 0x00, 0x10,
	0x00, 0x0f, 0x00, 0x22, 0x00, 0x00, 0x00, 0xff
};

/* cctests T4 pin->size: oracle byte pin retired. want/want_n are
 * retained at call sites as the Apple pin LENGTH only (sizeof the
 * golden array / want.bin fixture). Asserted here: 0 < outlen <= pin
 * AND determinism AND port-decoder extraction == input -- the
 * one_case_le precedent below, plus the determinism leg. */
static void one_case_sel(const char *vec, const uint8_t *want, size_t want_n,
    const char *name, unsigned sel)
{
	uint8_t *in;
	size_t in_n = 0u;
	uint8_t *dst;
	uint8_t *dst2;
	uint8_t *dec;
	uint8_t *scratch;
	size_t cap, ssz, n, n2, dret;
	(void)want;
	in = read_vec(vec, &in_n);
	if (in == NULL) {
		t_fail(name, "fixture missing");
		return;
	}
	cap = in_n + 4096u;
	dst = (uint8_t *)malloc(cap);
	dst2 = (uint8_t *)malloc(cap);
	dec = (uint8_t *)malloc(in_n + 64u);
	ssz = lzmesh_encode_scratch_size(sel);
	scratch = (uint8_t *)malloc(ssz != 0u ? ssz : 1u);
	if (dst == NULL || dst2 == NULL || dec == NULL || scratch == NULL) {
		t_fail(name, "oom");
		free(in);
		free(dst);
		free(dst2);
		free(dec);
		free(scratch);
		return;
	}
	n = lzmesh_encode(dst, cap, in, in_n, scratch, sel);
	if (n == 0u || n > want_n) {
		char d[96];
		snprintf(d, sizeof d, "outlen %lu exceeds pin %lu",
		    (unsigned long)n, (unsigned long)want_n);
		t_fail(name, d);
	} else if ((n2 = lzmesh_encode(dst2, cap, in, in_n, scratch,
				       sel)) != n ||
		   memcmp(dst2, dst, n) != 0) {
		t_fail(name, "nondeterministic encode");
	} else if ((dret = lzmesh_decode(dec, in_n + 64u, dst, n,
					 NULL)) != in_n ||
		   memcmp(dec, in, in_n) != 0) {
		t_fail(name, "port-decoder extraction != input");
	} else {
		t_pass(name);
	}
	free(in);
	free(dst);
	free(dst2);
	free(dec);
	free(scratch);
}

/* PERFRATIO2B pin conversion (owner regime change: e01 byte-exact
 * dropped; hard gate = extraction identical under BOTH decoders).
 * This unit binary links only the port decoder, so assert here:
 * port-decoder extraction == input AND outlen <= Apple pin. (Apple
 * oracle_probe extraction of this fixture's e01 output verified at
 * PERFRATIO2B lane acceptance.) */
static void one_case_le(const char *vec, size_t pin,
    const char *name, unsigned sel)
{
	uint8_t *in;
	size_t in_n = 0u;
	uint8_t *dst;
	uint8_t *dec;
	uint8_t *scratch;
	size_t cap, ssz, n, dret;
	in = read_vec(vec, &in_n);
	if (in == NULL) {
		t_fail(name, "fixture missing");
		return;
	}
	cap = in_n + 4096u;
	dst = (uint8_t *)malloc(cap);
	dec = (uint8_t *)malloc(in_n + 64u);
	ssz = lzmesh_encode_scratch_size(sel);
	scratch = (uint8_t *)malloc(ssz != 0u ? ssz : 1u);
	if (dst == NULL || dec == NULL || scratch == NULL) {
		t_fail(name, "oom");
		free(in);
		free(dst);
		free(dec);
		free(scratch);
		return;
	}
	n = lzmesh_encode(dst, cap, in, in_n, scratch, sel);
	if (n == 0u || n > pin) {
		char d[96];
		snprintf(d, sizeof d, "outlen %lu exceeds pin %lu",
		    (unsigned long)n, (unsigned long)pin);
		t_fail(name, d);
	} else {
		dret = lzmesh_decode(dec, in_n + 64u, dst, n, NULL);
		if (dret != in_n || memcmp(dec, in, in_n) != 0) {
			t_fail(name, "port-decoder extraction != input");
		} else {
			t_pass(name);
		}
	}
	free(in);
	free(dst);
	free(dec);
	free(scratch);
}

static void one_case(const char *vec, const uint8_t *want, size_t want_n,
    const char *name)
{
	one_case_sel(vec, want, want_n, name, 0xe05);
}
static void one_case_file(const char *vec, const char *wantfile,
    const char *name)
{
	uint8_t *want;
	size_t want_n = 0u;
	want = read_vec(wantfile, &want_n);
	if (want == NULL) {
		t_fail(name, "want fixture missing");
		return;
	}
	one_case(vec, want, want_n, name);
	free(want);
}
static void one_case_file_sel(const char *vec, const char *wantfile,
    const char *name, unsigned sel)
{
	uint8_t *want;
	size_t want_n = 0u;
	want = read_vec(wantfile, &want_n);
	if (want == NULL) {
		t_fail(name, "want fixture missing");
		return;
	}
	one_case_sel(vec, want, want_n, name, sel);
	free(want);
}

/* Oracle bytes for s11-n257-sparse e09 (42B). V-CONSUME u21
 * newmatch-veto fires here (junction d102 len58 >= 3 -> u37 owns). */
static const uint8_t s11_want[] = {
	0x01, 0x01, 0x01, 0x00, 0x00, 0x1a, 0x00, 0x1f, 0x00, 0x00, 0xc8, 0x00,
	0x5b, 0x00, 0xce, 0x07, 0x87, 0x87, 0x3f, 0x47, 0x30, 0x03, 0x5b, 0x19,
	0x0f, 0x1d, 0x0d, 0x01, 0x00, 0x00, 0x08, 0x00, 0x02, 0x05, 0x00, 0x05,
	0x00, 0x06, 0x00, 0x01, 0x00, 0xff
};

/* Oracle bytes for s02-n257-alphabet e01 (128B). V1 R==1 S2@N1-1 shift
 * (LANE-V-E01BULK): L5/L7 pads 8/2 (inherit gives 0/4). */
static const uint8_t s02e01_want[] = {
	0x01, 0x01, 0x01, 0x00, 0x00, 0x30, 0x00, 0x75, 0x00, 0xc0, 0xc0, 0xc0,
	0xc0, 0xc0, 0xa4, 0xc1, 0xc1, 0xe5, 0xc1, 0xc0, 0x24, 0xa7, 0xc1, 0xc0,
	0x80, 0xe5, 0xc0, 0xc0, 0x0b, 0x14, 0x03, 0x00, 0x0b, 0x0f, 0x04, 0x25,
	0x04, 0x04, 0x04, 0x03, 0x04, 0x01, 0x13, 0x18, 0x26, 0x16, 0x11, 0x25,
	0x41, 0x00, 0x00, 0x00, 0x04, 0x80, 0x80, 0x80, 0x00, 0xe8, 0x87, 0x8d,
	0x5a, 0xaf, 0x17, 0x90, 0x6f, 0x85, 0x91, 0xdc, 0x0f, 0x1a, 0xe1, 0x27,
	0xa4, 0x79, 0x4f, 0x04, 0x53, 0x90, 0x7e, 0xae, 0xeb, 0xe6, 0xe6, 0x62,
	0x50, 0xf1, 0xa9, 0x2a, 0x5d, 0xd9, 0xc1, 0x64, 0x5e, 0x22, 0xb7, 0xab,
	0x06, 0x85, 0xb8, 0xbc, 0x64, 0xab, 0x7d, 0x0d, 0x08, 0x22, 0x07, 0x2d,
	0xa0, 0x43, 0x94, 0x21, 0x7f, 0x77, 0x77, 0x07, 0x20, 0x02, 0x00, 0x13,
	0x00, 0x0f, 0x00, 0xc0, 0x00, 0x05, 0x00, 0xff,
};

/* Oracle bytes for s18-n128-alphabet e01 (90B). X-E01RAZOR: V1 R==1
 * vacuous lane4 + V2small tok<=12 (len-call 6/6 exact). */
static const uint8_t x_s18n128_want[] = {
	0x01, 0x80, 0x00, 0x00, 0x00, 0x22, 0x00, 0x4f, 0x00, 0x41, 0xc0, 0xc0,
	0xc0, 0xc0, 0xc0, 0xe4, 0xc0, 0xe4, 0xc0, 0xc1, 0xc0, 0x02, 0x02, 0x01,
	0x05, 0x03, 0x00, 0x18, 0x04, 0x07, 0x06, 0x07, 0x09, 0x0b, 0x41, 0x00,
	0x00, 0x00, 0x04, 0x00, 0x20, 0x08, 0x90, 0x4d, 0x2d, 0x37, 0xbc, 0x13,
	0xcf, 0x17, 0xf2, 0x98, 0x64, 0xd1, 0xa0, 0x22, 0xfe, 0x93, 0x68, 0x2a,
	0x25, 0x17, 0xa2, 0x1d, 0x25, 0xd7, 0xb1, 0x67, 0x11, 0xd5, 0x48, 0x0c,
	0xb7, 0x96, 0x4c, 0x44, 0x44, 0x04, 0x20, 0x02, 0x00, 0x0c, 0x00, 0x0b,
	0x00, 0x60, 0x00, 0x02, 0x00, 0xff,
};

/* Oracle bytes for s17-n1025-sparse e05+e09 (95B, same bytes both sels).
 * AA-SPARSE: fallback B-TAB row lastL=2 (kk 7) = bit0 (lane0 pad 0x01;
 * V1-abstain N1==8, V-OR residue falsified). */
static const uint8_t aa_s17n1025_want[] = {
	0x01, 0x01, 0x04, 0x00, 0x00, 0x3d, 0x00, 0x54, 0x00, 0x00, 0x69, 0x00,
	0x17, 0x00, 0x0d, 0x00, 0x97, 0x00, 0x99, 0x00, 0x2e, 0x00, 0xc9, 0x00,
	0x9c, 0xc9, 0x00, 0xf6, 0x00, 0x79, 0x00, 0x19, 0x00, 0x8a, 0x00, 0x24,
	0x00, 0x60, 0x00, 0x0b, 0x00, 0x0d, 0x00, 0x0e, 0xff, 0x40, 0x01, 0x00,
	0x00, 0x0e, 0x05, 0x58, 0x00, 0x71, 0x0f, 0x31, 0x07, 0x3d, 0x2d, 0x1d,
	0x52, 0xd9, 0x04, 0x00, 0x00, 0x02, 0x00, 0x02, 0x02, 0xb0, 0x02, 0xc2,
	0x00, 0x00, 0x00, 0xe0, 0x40, 0xed, 0x57, 0x1a, 0x11, 0x11, 0x01, 0x20,
	0x10, 0x00, 0x10, 0x00, 0x14, 0x00, 0x20, 0x00, 0x00, 0x00, 0xff,
};

/* s18-n256-sparse e01 Apple pin = 49B (retired oracle-bytes array;
 * PERFRATIO2B pin conversion asserts extraction + outlen<=49). */

int main(void)
{
	one_case("s3-s06-e05-in.bin", s06_want, sizeof s06_want,
	    "s3 fire s06-e05 dualdec+bound 91B");
	one_case("s3-s12-e05-in.bin", s12_want, sizeof s12_want,
	    "s3 fire s12-e05 dualdec+bound 92B");
	one_case_sel("s3v1r1-s02-e01-in.bin", s02e01_want, sizeof s02e01_want,
	    "v1r1 fire s02-e01 dualdec+bound 128B", 0xe01);
	one_case_file("s3v2-s00-e05-in.bin", "s3v2-s00-e05-want.bin",
	    "v2small fire s00-e05 dualdec+bound 3792B");
	one_case_sel("vc-s11-e09-in.bin", s11_want, sizeof s11_want,
	    "vc veto s11-e09 dualdec+bound 42B", 0xe09);
	one_case_file_sel("w-s04n1000-e01-in.bin", "w-s04n1000-e01-want.bin",
	    "w lane0-minoverlap s04n1000-e01 dualdec+bound 563B", 0xe01);
	/* READJ8 (readj1 #11): byte-exact want -> dualdec+bound 8088B.
	 * LONG-gate removal shrinks s03-e01 output 8088->8086 (still
	 * extraction-identical; census dual-decode covers this shape). */
	one_case_le("x-s03-e01-in.bin", 8088u,
	    "x btab-lastL1 s03-e01 dualdec+bound 8088B", 0xe01);
	one_case_sel("x-s18n128-e01-in.bin", x_s18n128_want,
	    sizeof x_s18n128_want,
	    "x v1vact-v2tok12 s18n128-e01 dualdec+bound 90B", 0xe01);
	one_case_file_sel("aae01big-s18n65536-e01-in.bin",
	    "aae01big-s18n65536-e01-want.bin",
	    "aa fixpt-v1h3 s18n65536-e01 dualdec+bound 33090B", 0xe01);
	one_case_sel("aa-s17n1025-e05-in.bin", aa_s17n1025_want,
	    sizeof aa_s17n1025_want,
	    "aa btab-lastL2 s17n1025-e05 dualdec+bound 95B", 0xe05);
	one_case_sel("aa-s17n1025-e05-in.bin", aa_s17n1025_want,
	    sizeof aa_s17n1025_want,
	    "aa btab-lastL2 s17n1025-e09 dualdec+bound 95B", 0xe09);
	/* PERFRATIO2B: was dualdec+bound 49B byte pin; e01 byte-exact
	 * dropped (owner regime) -> dual-decoder extraction + <=49B. */
	one_case_le("aa-s18n256-e01-in.bin", 49u,
	    "aa u30l1decline s18n256-e01 dualdec+bound 49B", 0xe01);
	printf("---\ns3padsim: pass=%d fail=%d\n", g_pass, g_fail);
	return g_fail != 0;
}
