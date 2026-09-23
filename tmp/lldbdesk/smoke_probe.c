/* smoke_probe.c — trivial self-built target for lldbdesk script mechanics.
 * Own buffers only. No codec, no compression.h, no Apple binary.
 * Build: xcrun clang -g -O0 -o smoke_probe smoke_probe.c
 * Globals give stable lldb exprs: &in_buf &out_buf &scratch_buf.
 */
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

static uint8_t in_buf[16384];
static uint8_t out_buf[16384];
static uint8_t scratch_buf[65536];

__attribute__((noinline)) static void fill_scratch(unsigned char v, size_t n) {
    for (size_t i = 0; i < n; i++) scratch_buf[i] = (unsigned char)(v + (i & 0x3));
}

__attribute__((noinline)) static void copy_a(uint8_t *d, uint8_t *s, size_t n) {
    for (size_t i = 0; i < n; i++) d[i] = s[i];
}

__attribute__((noinline)) static void copy_b(uint8_t *d, uint8_t *s, size_t n) {
    size_t i = 0;
    while (i < n) { d[i] = s[i]; i++; }
}

__attribute__((noinline)) static void cursor_tick(unsigned long v) {
    volatile unsigned long sink = v;
    (void)sink;
}

__attribute__((noinline)) static void walk_src(void) {
    for (unsigned long i = 0; i < 64; i++) {
        cursor_tick((unsigned long)&in_buf[i * 128]);
        volatile unsigned char x = in_buf[i * 128];
        (void)x;
    }
}

/* 6-arg shape mimics compression_decode_buffer reg layout (x0-x5). */
__attribute__((noinline)) static size_t smoke_dispatch(uint8_t *dst, size_t dst_sz,
        uint8_t *src, size_t src_sz, uint8_t *scr, int alg) {
    (void)scr; (void)alg;
    size_t half = 8192;
    if (dst_sz < 2 * half || src_sz < half) return 0;
    copy_a(dst, src, half);          /* call site A — distinct ret addr */
    copy_b(dst + half, src, half);   /* call site B — distinct ret addr */
    walk_src();
    return 2 * half;
}

int main(void) {
    for (size_t i = 0; i < sizeof in_buf; i++) in_buf[i] = (uint8_t)(i & 0xFF);
    memset(out_buf, 0, sizeof out_buf);
    fill_scratch(0x11, sizeof scratch_buf);   /* PRE state */
    size_t r = smoke_dispatch(out_buf, sizeof out_buf, in_buf, sizeof in_buf,
                              scratch_buf, 0xE05);
    fill_scratch(0x22, sizeof scratch_buf);   /* POST state (diff vs PRE) */
    int ok = (r == 16384) && (out_buf[0] == in_buf[0])
          && (out_buf[8192] == in_buf[0]) && (out_buf[16383] == in_buf[8191]);
    printf("done r=%zu ok=%d out0=%02x scratch0=%02x\n",
           r, ok, out_buf[0], scratch_buf[0]);
    return ok ? 0 : 1;
}
