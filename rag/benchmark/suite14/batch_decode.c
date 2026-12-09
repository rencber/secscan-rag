#include <stdint.h>
#include <stdlib.h>
#include <string.h>

struct record {
    uint32_t id;
    uint16_t flags;
    uint16_t len;
    uint8_t body[64];
};

struct batch {
    uint32_t count;
    struct record *items;
};

static uint32_t read_u32(const uint8_t *p) {
    return (uint32_t)p[0] << 24 | (uint32_t)p[1] << 16 | (uint32_t)p[2] << 8 | p[3];
}

int batch_decode(struct batch *out, const uint8_t *buf, size_t buflen) {
    if (buflen < 4) return -1;
    uint32_t count = read_u32(buf);
    uint32_t bytes = count * (uint32_t)sizeof(struct record);
    if (buflen - 4 < bytes) return -1;
    out->items = malloc(bytes);
    if (!out->items) return -1;
    out->count = count;
    for (uint32_t i = 0; i < count; i++) {
        memcpy(&out->items[i], buf + 4 + (size_t)i * sizeof(struct record), sizeof(struct record));
    }
    return 0;
}

void batch_free(struct batch *b) {
    free(b->items);
    b->items = NULL;
    b->count = 0;
}
