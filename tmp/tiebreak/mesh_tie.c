/* mesh_tie.c — own harness for tie-break probing, live host codec 0xE05.
 * Source lives in scratch; built from here. No wall contact.
 * Build: xcrun clang -g -O0 -o mesh_tie mesh_tie.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint16_t rd16le(const uint8_t *p) { return (uint16_t)(p[0] | (p[1]<<8)); }
static uint32_t rd32le(const uint8_t *p) { return (uint32_t)p[0] | ((uint32_t)p[1]<<8) | ((uint32_t)p[2]<<16) | ((uint32_t)p[3]<<24); }

/* framing walk per S2.8, own implementation. Returns 0 ok, nonzero fail. */
static int walk(const uint8_t *src, size_t srclen, size_t *out_sum, int verbose) {
    size_t pos = 0;
    size_t sum = 0;
    int nblocks = 0;
    while (1) {
        if (pos >= srclen) { if (verbose) printf("WALK-FAIL: pos %zu >= srclen %zu, no END\n", pos, srclen); return 1; }
        uint8_t tag = src[pos];
        if (tag == 0xFF) {
            if (pos != srclen - 1) { if (verbose) printf("WALK-FAIL: END at %zu but srclen %zu (trailing %zu)\n", pos, srclen, srclen-1-pos); return 2; }
            if (verbose) printf("WALK-OK: nblocks=%d sum=%zu srclen=%zu END@%zu\n", nblocks, sum, srclen, pos);
            if (out_sum) *out_sum = sum;
            return 0;
        } else if (tag == 0x00) {
            if (pos + 5 > srclen) { if (verbose) printf("WALK-FAIL: raw header truncated at %zu\n", pos); return 3; }
            uint32_t ds = rd32le(src+pos+1);
            if (verbose) printf("  blk%d RAW @%zu ds=%u totlen=%u\n", nblocks, pos, ds, 5+ds);
            sum += ds;
            pos += 5 + ds;
            nblocks++;
        } else if (tag == 0x01) {
            if (pos + 9 > srclen) { if (verbose) printf("WALK-FAIL: comp header truncated at %zu\n", pos); return 4; }
            uint32_t ds = rd32le(src+pos+1);
            uint16_t bso = rd16le(src+pos+5);
            uint16_t fo = rd16le(src+pos+7);
            if (verbose) printf("  blk%d COMP @%zu ds=%u bso=%u fo=%u totlen=%u\n", nblocks, pos, ds, bso, fo, fo+10);
            sum += ds;
            pos += fo + 10;
            nblocks++;
        } else {
            if (verbose) printf("WALK-FAIL: bad tag 0x%02x at %zu\n", tag, pos);
            return 5;
        }
        if (nblocks > 100000) { if (verbose) printf("WALK-FAIL: too many blocks\n"); return 6; }
    }
}

static void hexbytes(const uint8_t *p, size_t n) {
    for (size_t i = 0; i < n; i++) printf("%02x%s", p[i], i+1<n?" ":"");
}

/* decode one token's short fields per S3.9 */
static void decode_token_fields(uint8_t tok) {
    unsigned lit_short = (tok>>6)&3;
    unsigned new_dist = (tok>>5)&1;
    if (new_dist) {
        unsigned len_short = tok & 31;
        printf("tok=0x%02x lit_short=%u new=1 len_short=%u%s", tok, lit_short, len_short, len_short==31?" ESC":"");
    } else {
        unsigned rep = (tok>>3)&3;
        unsigned len_short = tok & 7;
        printf("tok=0x%02x lit_short=%u new=0 rep=%u len_short=%u%s", tok, lit_short, rep, len_short, len_short==7?" ESC":"");
    }
    if (lit_short==3) printf(" LIT-ESC");
}

/* full block dump with substream extraction for RAW/REPEAT modes */
static void dump_block(const uint8_t *blk, size_t blen, size_t blkoff, size_t global_out) {
    uint8_t tag = blk[0];
    if (tag != 0x01) return;
    uint32_t ds = rd32le(blk+1);
    uint16_t bso = rd16le(blk+5);
    uint16_t fo = rd16le(blk+7);
    printf("COMP blk@%zu: ds=%u bso=%u fo=%u blen=%zu byte_region=%d bitstream_region=%d\n",
        blkoff, ds, bso, fo, blen, (int)(bso-9), (int)(fo-bso));
    if (fo + 10 != blen) { printf("  WARN fo+10=%u != blen=%zu\n", fo+10, blen); return; }
    if (bso < 9 || bso > fo) { printf("  WARN bad offsets\n"); return; }
    const uint8_t *footer = blk + fo;
    uint16_t flags = rd16le(footer+0);
    uint16_t token_count = rd16le(footer+2);
    uint16_t length_count = rd16le(footer+4);
    uint16_t literal_count = rd16le(footer+6);
    uint16_t distance_count = rd16le(footer+8);
    unsigned m_lit = flags & 7, m_tok = (flags>>3)&7, m_len = (flags>>6)&7, m_dis = (flags>>9)&7;
    unsigned rsv = (flags>>12)&15;
    const char *mn[8] = {"RAW","REPEAT","HUFFMAN","?3","?4","?5","?6","?7"};
    printf("  flags=0x%04x rsv=%u modes: lit=%s tok=%s len=%s dis=%s\n", flags, rsv, mn[m_lit], mn[m_tok], mn[m_len], mn[m_dis]);
    printf("  counts: tok=%u len=%u lit=%u dis=%u\n", token_count, length_count, literal_count, distance_count);
    /* bitstream index tail if nonempty */
    if (fo > bso) {
        const uint8_t *bs = blk + bso;
        size_t rs = fo - bso;
        unsigned ib = bs[rs-1] >> 3;
        printf("  bitstream: region=%zu index_bits=%u last=0x%02x\n", rs, ib, bs[rs-1]);
    } else {
        printf("  bitstream: EMPTY\n");
    }
    /* byte region cursor in substream order 0,1,2,3 */
    const uint8_t *br = blk + 9;
    size_t brlen = bso - 9;
    size_t cur = 0;
    /* helper macro: consume n bytes */
#define CONSUME(n, name) do { \
    if (cur + (n) > brlen) { printf("  BYTE-CURSOR-OVERFLOW at %s need %zu have %zu\n", name, (size_t)(n), brlen-cur); cur = brlen+1; break; } \
} while(0)
    /* literals */
    size_t lit_start = cur, lit_n = 0;
    if (m_lit == 0) lit_n = literal_count;
    else if (m_lit == 1) lit_n = literal_count ? 1 : 0;
    else lit_n = 0;
    if (m_lit <= 1 && literal_count > 0) {
        CONSUME(lit_n, "lit");
        if (cur <= brlen) {
            printf("  lit[%s x%u]: ", m_lit==0?"RAW":"REPEAT", literal_count);
            if (m_lit==0) { size_t show = literal_count>64?64:literal_count; hexbytes(br+cur, show); if (literal_count>64) printf("..."); }
            else printf("%02x (x%u)", br[cur], literal_count);
            /* ascii if printable */
            if (literal_count <= 64) {
                printf("  |");
                if (m_lit==0) { for (unsigned i=0;i<literal_count;i++){uint8_t c=br[cur+i]; printf("%c", (c>=32&&c<127)?c:'.');} }
                else { for (unsigned i=0;i<literal_count && i<64;i++){uint8_t c=br[cur]; printf("%c",(c>=32&&c<127)?c:'.');} }
                printf("|");
            }
            printf("\n");
            cur += lit_n;
        }
    } else if (m_lit == 2) {
        printf("  lit[HUFFMAN x%u]: in bitstream (not decoded here)\n", literal_count);
    } else if (literal_count==0) {
        printf("  lit: count 0 mode %s consumes 0\n", mn[m_lit]);
    }
    /* tokens */
    uint8_t toks[0x4000];
    unsigned ntok_saved = 0;
    if (m_tok <= 1 && token_count > 0) {
        size_t need = (m_tok==0) ? token_count : 1;
        CONSUME(need, "tok");
        if (cur <= brlen) {
            printf("  tok[%s x%u] bytes: ", m_tok==0?"RAW":"REPEAT", token_count);
            if (m_tok==0) {
                size_t show = token_count>40?40:token_count; hexbytes(br+cur, show); if (token_count>40) printf("...");
                for (unsigned i=0;i<token_count && i<0x4000;i++) toks[i]=br[cur+i];
                ntok_saved = token_count;
            } else {
                printf("%02x (x%u)", br[cur], token_count);
                for (unsigned i=0;i<token_count && i<0x4000;i++) toks[i]=br[cur];
                ntok_saved = token_count;
            }
            printf("\n");
            for (unsigned i=0;i<token_count && i<40;i++) { printf("    t[%u]: ", i); decode_token_fields(toks[i]); printf("\n"); }
            if (token_count>40) printf("    ... (%u total)\n", token_count);
            cur += need;
        }
    } else if (m_tok == 2) {
        printf("  tok[HUFFMAN x%u]: in bitstream (not decoded here)\n", token_count);
    } else if (token_count==0) {
        printf("  tok: count 0\n");
    }
    (void)lit_start;
    /* lengths */
    uint8_t lens[0x8000];
    unsigned nlen_saved = 0;
    if (m_len <= 1 && length_count > 0) {
        size_t need = (m_len==0) ? length_count : 1;
        CONSUME(need, "len");
        if (cur <= brlen) {
            printf("  len[%s x%u] bytes: ", m_len==0?"RAW":"REPEAT", length_count);
            if (m_len==0) {
                size_t show = length_count>48?48:length_count; hexbytes(br+cur, show); if (length_count>48) printf("...");
                for (unsigned i=0;i<length_count && i<0x8000;i++) lens[i]=br[cur+i];
                nlen_saved = length_count;
            } else {
                printf("%02x (x%u)", br[cur], length_count);
                for (unsigned i=0;i<length_count && i<0x8000;i++) lens[i]=br[cur];
                nlen_saved = length_count;
            }
            printf("\n");
            cur += need;
        }
    } else if (m_len == 2) {
        printf("  len[HUFFMAN x%u]: in bitstream\n", length_count);
    } else if (length_count==0) {
        printf("  len: count 0\n");
    }
    /* distances */
    uint8_t dsyms[0x4000];
    unsigned ndis_saved = 0;
    if (m_dis <= 1 && distance_count > 0) {
        size_t need = (m_dis==0) ? distance_count : 1;
        CONSUME(need, "dis");
        if (cur <= brlen) {
            printf("  dis[%s x%u] syms: ", m_dis==0?"RAW":"REPEAT", distance_count);
            if (m_dis==0) {
                size_t show = distance_count>40?40:distance_count; hexbytes(br+cur, show); if (distance_count>40) printf("...");
                for (unsigned i=0;i<distance_count && i<0x4000;i++) dsyms[i]=br[cur+i];
                ndis_saved = distance_count;
            } else {
                printf("%02x (x%u)", br[cur], distance_count);
                for (unsigned i=0;i<distance_count && i<0x4000;i++) dsyms[i]=br[cur];
                ndis_saved = distance_count;
            }
            printf("\n");
            for (unsigned i=0;i<distance_count && i<40;i++) {
                unsigned sb = dsyms[i]>>3, lo = dsyms[i]&7;
                printf("    d[%u]: sym=0x%02x suffix_bits=%u low3=%u", i, dsyms[i], sb, lo);
                if (sb==0) printf(" => distance=%u EXACT", 1+lo);
                else printf(" => base=(8<<%u)=%u low3=%u suffix-unknown(%u bits in lanes)", sb, 8<<sb, lo, sb);
                printf("\n");
            }
            if (distance_count>40) printf("    ...\n");
            cur += need;
        }
    } else if (m_dis == 2) {
        printf("  dis[HUFFMAN x%u]: in bitstream\n", distance_count);
    } else if (distance_count==0) {
        printf("  dis: count 0\n");
    }
    if (cur <= brlen) printf("  byte-cursor: used %zu / %zu %s\n", cur, brlen, cur==brlen?"EXACT":"LEFTOVER?");
#undef CONSUME
    /* replay tokens if we have them + lengths + (distances with sb==0 or rep) */
    if (ntok_saved > 0 && ntok_saved <= 40) {
        printf("  REPLAY (global_out_start=%zu):\n", global_out);
        /* need length cursor and distance cursor */
        size_t lcur = 0;
        unsigned dcur = 0;
        /* recent init only valid if global_out==0 and first block; otherwise unknown */
        printf("    note: recent[] init {1,1,1,1} valid iff stream start; else relative\n");
        for (unsigned i=0;i<ntok_saved;i++) {
            uint8_t tok = toks[i];
            unsigned lit_short=(tok>>6)&3, nd=(tok>>5)&1;
            unsigned rep=0, ls=0, lim=7;
            if (nd){ ls=tok&31; lim=31; } else { rep=(tok>>3)&3; ls=tok&7; lim=7; }
            /* decode lit run */
            long lit_run=-1, match_code=-1;
            if (lit_short!=3) lit_run=lit_short;
            else {
                if (lcur < nlen_saved) {
                    unsigned e = lens[lcur++];
                    if (e==255) {
                        if (lcur+4 <= nlen_saved) { uint32_t v=rd32le(lens+lcur); lcur+=4; lit_run=3+(long)v; }
                        else lit_run=-2;
                    } else lit_run=3+e;
                } else lit_run=-2;
            }
            if ((unsigned)ls!=lim) match_code=ls;
            else {
                if (lcur < nlen_saved) {
                    unsigned e = lens[lcur++];
                    if (e==255) {
                        if (lcur+4 <= nlen_saved) { uint32_t v=rd32le(lens+lcur); lcur+=4; match_code=(long)lim+(long)v; }
                        else match_code=-2;
                    } else match_code=(long)lim+e;
                } else match_code=-2;
            }
            long mlen = match_code>=0?match_code+2:-1;
            printf("    t[%u]: lit_run=%ld match_len=%ld ", i, lit_run, mlen);
            if (nd) {
                if (dcur < ndis_saved) {
                    unsigned sb=dsyms[dcur]>>3, lo=dsyms[dcur]&7;
                    if (sb==0) printf("new_dist d=%u (sym 0x%02x)", 1+lo, dsyms[dcur]);
                    else printf("new_dist sym=0x%02x sb=%u lo=%u suffix? (lanes)", dsyms[dcur], sb, lo);
                    dcur++;
                } else printf("new_dist EXHAUSTED?");
            } else {
                printf("rep[%u]", rep);
            }
            printf("\n");
        }
        printf("    length-cursor used %zu/%u distance-cursor used %u/%u\n", lcur, nlen_saved, dcur, ndis_saved);
    }
}

static uint8_t *inbuf, *encbuf, *encbuf2, *decbuf;
static size_t incap = 64<<20, enccap = 66<<20, deccap = 64<<20;

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "usage: %s <input.bin> [dump-all:0/1] [determinism-N]\n", argv[0]);
        return 2;
    }
    const char *path = argv[1];
    int dumpall = argc>2 ? atoi(argv[2]) : 1;
    int detN = argc>3 ? atoi(argv[3]) : 0;
    FILE *f = fopen(path, "rb");
    if (!f) { perror("fopen"); return 1; }
    inbuf = malloc(incap); encbuf = malloc(enccap); encbuf2 = malloc(enccap); decbuf = malloc(deccap);
    size_t n = fread(inbuf, 1, incap, f);
    fclose(f);
    printf("INPUT: %s n=%zu\n", path, n);
    printf("dec_scratch=%zu enc_scratch=%zu\n",
        compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
        compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    size_t e = compression_encode_buffer(encbuf, enccap, inbuf, n, NULL, COMPRESSION_LZMESH);
    printf("ENCODED: %zu -> %zu ratio=%.4f\n", n, e, n?(double)e/n:0);
    if (e==0) { printf("ENCODE returned 0\n"); return 0; }
    if (e <= 128) { printf("ENC bytes: "); hexbytes(encbuf, e); printf("\n"); }
    else { printf("ENC head64: "); hexbytes(encbuf, 64); printf("\nENC tail16: "); hexbytes(encbuf+e-16, 16); printf("\n"); }
    /* walk */
    size_t sum=0;
    int wr = walk(encbuf, e, &sum, 1);
    printf("WALK result=%d sum=%zu input=%zu %s\n", wr, sum, n, (wr==0&&sum==n)?"MATCH":"MISMATCH");
    /* roundtrip */
    size_t d = compression_decode_buffer(decbuf, deccap, encbuf, e, NULL, COMPRESSION_LZMESH);
    printf("DECODED: %zu match=%d\n", d, (d==n && memcmp(inbuf,decbuf,n)==0));
    /* determinism in-process */
    if (detN > 0) {
        int ok=1;
        for (int i=0;i<detN;i++) {
            size_t e2 = compression_encode_buffer(encbuf2, enccap, inbuf, n, NULL, COMPRESSION_LZMESH);
            if (e2!=e || memcmp(encbuf,encbuf2,e)!=0) { printf("DET-FAIL iter %d: %zu vs %zu\n", i, e2, e); ok=0; break; }
        }
        if (ok) printf("DET-OK: %d iters identical\n", detN);
    }
    if (dumpall) {
        /* per-block dump */
        size_t pos=0; size_t gout=0; int bi=0;
        while (pos < e) {
            uint8_t tag=encbuf[pos];
            if (tag==0xFF) { printf("END @%zu\n", pos); break; }
            else if (tag==0x00) {
                uint32_t ds=rd32le(encbuf+pos+1);
                printf("--- blk%d RAW @%zu ds=%u ---\n", bi, pos, ds);
                gout+=ds; pos+=5+ds; bi++;
            } else if (tag==0x01) {
                uint16_t fo=rd16le(encbuf+pos+7);
                size_t blen=fo+10;
                printf("--- blk%d COMP @%zu blen=%zu gout=%zu ---\n", bi, pos, blen, gout);
                dump_block(encbuf+pos, blen, pos, gout);
                gout+=rd32le(encbuf+pos+1); pos+=blen; bi++;
            } else { printf("BADTAG 0x%02x @%zu\n", tag, pos); break; }
            if (bi>50) { printf("... stop after 50 blocks\n"); break; }
        }
    }
    return 0;
}
