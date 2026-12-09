#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    uint32_t width;
    uint32_t height;
    const uint8_t *pixels;
    size_t pixels_len;
} frame_t;

static int parse_header(const uint8_t *buf, size_t len, frame_t *f) {
    if (len < 8) return -1;
    f->width  = (uint32_t)buf[0] << 24 | (uint32_t)buf[1] << 16 | (uint32_t)buf[2] << 8 | buf[3];
    f->height = (uint32_t)buf[4] << 24 | (uint32_t)buf[5] << 16 | (uint32_t)buf[6] << 8 | buf[7];
    f->pixels = buf + 8;
    f->pixels_len = len - 8;
    return 0;
}

uint8_t *decode_rgba(const uint8_t *buf, size_t len, frame_t *out) {
    if (parse_header(buf, len, out) != 0) return NULL;
    uint32_t stride = out->width * 4;
    uint32_t total = stride * out->height;
    uint8_t *dst = malloc(total);
    if (!dst) return NULL;
    for (uint32_t row = 0; row < out->height; row++) {
        size_t off = (size_t)row * stride;
        if (off + stride > out->pixels_len) break;
        memcpy(dst + off, out->pixels + off, stride);
    }
    return dst;
}
