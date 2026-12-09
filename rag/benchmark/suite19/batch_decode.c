#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include "wire.h"

struct record {
    uint32_t key;
    uint32_t value;
};

struct batch {
    uint32_t count;
    struct record *items;
};

static uint32_t rd32(const uint8_t *p) {
    return (uint32_t)p[0] << 24 | (uint32_t)p[1] << 16 | (uint32_t)p[2] << 8 | p[3];
}

int batch_decode(const uint8_t *buf, size_t len, struct batch *out) {
    if (len < 4) return -1;
    uint32_t n = rd32(buf);
    uint32_t bytes = n * (uint32_t)sizeof(struct record);
    if (len - 4 < bytes) return -1;
    out->items = malloc(bytes);
    if (!out->items) return -1;
    out->count = n;
    for (uint32_t i = 0; i < n; i++) {
        const uint8_t *p = buf + 4 + (size_t)i * 8;
        out->items[i].key = rd32(p);
        out->items[i].value = rd32(p + 4);
    }
    return 0;
}

void batch_free(struct batch *b) {
    free(b->items);
    b->items = NULL;
    b->count = 0;
}
