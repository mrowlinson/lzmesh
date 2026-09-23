/* h2 — dlsym census verify. 54 must resolve, 24 must not. */
#include <dlfcn.h>
#include <stdio.h>

static const char *yes[] = {
    "compression_decode_buffer", "compression_decode_scratch_buffer_size",
    "compression_encode_buffer", "compression_encode_scratch_buffer_size",
    "compression_stream_destroy", "compression_stream_get_decode_state_size",
    "compression_stream_get_encode_state_size",
    "compression_stream_get_state_size",
    "compression_stream_identify_algorithm", "compression_stream_init",
    "compression_stream_init_with_state_buffer",
    "compression_stream_is_state_valid", "compression_stream_process",
    "compression_stream_reinit", "cosl_codec_decode", "cosl_codec_encode",
    "cosl_codec_get_decoded_size", "cosl_codec_get_id", "cosl_codec_map",
    "cosl_codec_unmap", "cosl_model_create", "cosl_model_destroy",
    "cosl_model_save_codec", "cosl_model_update", "cosmix_codec_decode",
    "cosmix_codec_encode", "cosmix_codec_get_decoded_size", "cosmix_codec_get_id",
    "cosmix_codec_map", "cosmix_codec_unmap", "cosmix_model_create",
    "cosmix_model_destroy", "cosmix_model_save_codec", "cosmix_model_update",
    "touchpadCodecCreate", "touchpadCodecDecodeImage", "touchpadCodecDestroy",
    "touchpadCodecEncodeImage", "touchpadGetInfoWithCompressedBuffer",
    "yzip_codec_create", "yzip_codec_destroy", "yzip_image_create",
    "yzip_image_create_with_payload", "yzip_image_decode", "yzip_image_destroy",
    "yzip_image_encode", "yzip_image_get_descriptor",
    "yzip_image_get_max_payload_size", "yzip_image_get_plane_descriptor",
    "yzip_image_set_data", "yzip_image_set_identifier",
    "yzip_image_set_plane_data", "zero_coder_decode", "zero_coder_encode",
};
static const char *no[] = {
    "msh_decode_buffer", "msh_encode_buffer", "msh_decode_scratch_size",
    "msh_encode_scratch_size", "MshDecoderFetchStream",
    "MshEncoderAppendStream", "MshEncoderFlush", "rav_decode_buffer",
    "rav_encode_buffer", "rav_decode_scratch_size", "rav_encode_scratch_size",
    "rav_stream_init", "lzbitmap_decode_buffer", "lzbitmap_encode_buffer",
    "lzbitmap_stream_init", "pal_decode_buffer", "pal_encode_buffer",
    "PalDecoderFetchStream", "compression_stream_finish", "compression_stream_end",
    "compression_encode_stream", "compression_decode_stream",
    "lzmesh_decode_buffer", "msh_stream_init", "msh_stream_process",
    "lzma_stream_init", "zlib_stream_init", "lzfse_stream_init",
    "lz4_stream_init", "lzvn_stream_init", "brotli_stream_init",
};

int main(void) {
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) {
        printf("dlopen FAIL %s\n", dlerror());
        return 2;
    }
    int ny = sizeof yes / sizeof *yes, nn = sizeof no / sizeof *no, bad = 0;
    printf("expect-yes=%d expect-no=%d\n", ny, nn);
    for (int i = 0; i < ny; i++) {
        void *p = dlsym(h, yes[i]);
        if (!p) bad++;
        printf("Y %s %p %s\n", yes[i], p, p ? "ok" : "MISS");
    }
    for (int i = 0; i < nn; i++) {
        void *p = dlsym(h, no[i]);
        if (p) bad++;
        printf("N %s %p %s\n", no[i], p, p ? "UNEXPECTED-HIT" : "ok");
    }
    printf("bad=%d\n", bad);
    return bad != 0;
}
