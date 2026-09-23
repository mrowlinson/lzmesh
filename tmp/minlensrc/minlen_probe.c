// minlen_probe.c — OWN harness for min-length gate probes (clean-room RE).
// Builds crafted inputs, self-checks accidental repeats, encodes via host libcompression.
// usage: minlen_probe <T1|T2|T3|T4|T6> <E00|E01|E05|E09> [seed]
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint8_t inb[4096], enc[8192];
static uint32_t lcg_state;
static uint8_t lcg_next(void) { lcg_state = lcg_state * 1103515245u + 12345u; return (uint8_t)((lcg_state >> 16) & 0xff); }

// fill [lo,hi) with lcg bytes
static void lfill(int lo, int hi) { for (int i = lo; i < hi; i++) inb[i] = lcg_next(); }

// naive repeat scan: report every pair (i<j) with common prefix >= minl, cap reports
// allowed-zone check done by caller eyeballing output (deterministic per seed).
static int scan_repeats(int n, int minl, int maxrep) {
    int found = 0;
    for (int i = 0; i < n && found < maxrep; i++) {
        for (int j = i + 1; j < n && found < maxrep; j++) {
            int l = 0;
            while (i + l < n && j + l < n && inb[i + l] == inb[j + l]) l++;
            if (l >= minl) { printf("  rep i=%d j=%d len=%d\n", i, j, l); found++; }
        }
    }
    return found;
}

// forbid 3-byte runs (would fire +1rep0 2B probe) and dist-2 3B echoes (+2rep0 probe)
static int scan_periodic(int n) {
    int bad = 0;
    for (int i = 0; i + 2 < n; i++)
        if (inb[i] == inb[i+1] && inb[i+1] == inb[i+2]) { printf("  run3 @%d\n", i); bad++; }
    for (int i = 2; i + 3 <= n; i++)
        if (inb[i]==inb[i-2] && inb[i+1]==inb[i-1] && inb[i+2]==inb[i]) { printf("  per2 @%d\n", i); bad++; }
    return bad;
}

// T1: fresh 2B repeat (skip expected). T2: fresh 3B repeat (take-new expected).
static int build_T12(int n, int probelen) {
    lfill(0, n);
    static const uint8_t P[6] = {0xAA, 0xBB, 0xCC, 0xDD, 0xEE, 0xFF};
    memcpy(inb + 20, P, probelen);
    memcpy(inb + 80, P, probelen);
    inb[20 + probelen] ^= 0x40;  // break extension at plant side (len exact)
    inb[80 + probelen] ^= 0x41;  // ... and probe side
    if (inb[20 + probelen] == inb[80 + probelen]) inb[80 + probelen] ^= 0x01;
    return 80; // probe pos
}

// T3/T4/T6: rep-state setup + probe at 180.
// P1 @[8,48) copy @[48,88); gap [88,96); P2 @[96,136); gap [136,140); P2copy @[140,180); probe @180.
static int build_T346(int n) {
    lfill(0, 8); lfill(8, 48);              // P1 random
    memcpy(inb + 48, inb + 8, 40);          // P1 copy
    lfill(88, 96); lfill(96, 136);          // gap, P2 random
    lfill(136, 140);
    memcpy(inb + 140, inb + 96, 40);        // P2 copy
    lfill(180, n);                           // probe+tail (caller overwrites probe bytes)
    return 180;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s T1|T2|T3|T4|T6 E00|E01|E05|E09 [seed]\n", argv[0]); return 2; }
    int test = atoi(argv[1] + 1);
    int sel = (int)strtol(argv[2], 0, 16);
    uint32_t seed = argc > 3 ? (uint32_t)strtoul(argv[3], 0, 0) : 1;
    lcg_state = seed * 2654435761u + 97u;
    int n = 0, probe = -1;
    if (test == 1) { n = 160; probe = build_T12(n, 2); }
    else if (test == 2) { n = 160; probe = build_T12(n, 3); }
    else if (test == 10) { n = 160; probe = build_T12(n, 5); }
    else if (test == 11) { n = 160; probe = build_T12(n, 6); }
    else if (test == 3 || test == 4 || test == 6) {
        n = (test == 6) ? 240 : 224; probe = build_T346(n);
        if (test == 3) { memcpy(inb + 180, inb + 140, 3); inb[183] = (uint8_t)(inb[143] ^ 0xFF); if (inb[183]==inb[143]) inb[183]^=0x01; }
        if (test == 4) { memcpy(inb + 180, inb + 140, 4); inb[184] = (uint8_t)(inb[144] ^ 0xFF); if (inb[184]==inb[144]) inb[184]^=0x01; }
        if (test == 6) {
            probe = 190;
            if (inb[180] == inb[136]) inb[180] ^= 0x01;  // stop P2copy ext at 40
            if (inb[181] == inb[137]) inb[181] ^= 0x02;
            memcpy(inb + 190, inb + 146, 2);             // rep0=44: mem[190]-44=mem[146]
            inb[192] = (uint8_t)(inb[148] ^ 0xFF); if (inb[192]==inb[148]) inb[192]^=0x01;
        }
    }
    else if (test == 7 || test == 9) {  // 3B repeat at dist 4095 (take) / 4096 (filter-reject)
        // probe pinned at 4108: a parser-visited pos under skip-ahead for n=4128 (measured).
        n = 4128; probe = 4108;
        int plant = (test == 7) ? 13 : 12;  // D = 4095 / 4096
        lfill(0, n);
        static const uint8_t Q[3] = {0xDE, 0xAD, 0xBE};
        memcpy(inb + plant, Q, 3);
        memcpy(inb + probe, Q, 3);
        inb[probe + 3] = (uint8_t)(inb[plant + 3] ^ 0xFF);  // force len exactly 3 forward
        inb[probe - 1] = (uint8_t)(inb[plant - 1] ^ 0xFF);  // ... and backward
    }
    else if (test == 8) {  // rep3-never: 4 distinct takes, probe 4B at rep3 dist -> NEW, never -3
        n = 400; probe = 368;
        lfill(0, n);
        memcpy(inb + 48, inb + 8, 40);     // c1 d40
        memcpy(inb + 140, inb + 96, 40);   // c2 d44
        memcpy(inb + 233, inb + 188, 40);  // c3 d45
        memcpy(inb + 326, inb + 280, 40);  // c4 d46
        // stopper bytes so each copy is exactly 40
        if (inb[88] == inb[48]) inb[88] ^= 0x01;
        if (inb[180] == inb[136]) inb[180] ^= 0x01;
        if (inb[273] == inb[228]) inb[273] ^= 0x01;
        if (inb[366] == inb[320]) inb[366] ^= 0x01;
        // rep after takes: [46,45,44,40]; probe @368 dist40 -> mem[328:332] (=c4[2:6])
        memcpy(inb + 368, inb + 328, 4);
        inb[372] = (uint8_t)(inb[332] ^ 0xFF); if (inb[372]==inb[332]) inb[372]^=0x01;
    } else { fprintf(stderr, "bad test\n"); return 2; }

    printf("selfscan n=%d probe=%d seed=%u:\n", n, probe, seed);
    int r3 = scan_repeats(n, 3, 200);
    int per = scan_periodic(n);
    printf("repeats>=3: %d  periodic-bad: %d\n", r3, per);

    compression_algorithm algo;
    if (sel == 0xE00) algo = (compression_algorithm)0xE00;
    else if (sel == 0xE01) algo = (compression_algorithm)0xE01;
    else if (sel == 0xE05) algo = COMPRESSION_LZMESH;
    else if (sel == 0xE09) algo = (compression_algorithm)0xE09;
    else { fprintf(stderr, "bad sel\n"); return 2; }
    size_t e = compression_encode_buffer(enc, sizeof enc, inb, n, NULL, algo);
    printf("enc_T%d_E%03X_n%d_seed%u: %zu bytes\n", test, sel, n, seed, e);
    printf("hex: ");
    for (size_t i = 0; i < e && i < 64; i++) printf("%02x", enc[i]);
    printf("%s\n", e > 64 ? "..." : "");
    printf("dec_scratch=%zu enc_scratch=%zu\n",
        compression_decode_scratch_buffer_size(algo),
        compression_encode_scratch_buffer_size(algo));
    return 0;
}
