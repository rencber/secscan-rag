#include <stdint.h>
#include <stdlib.h>
#include <string.h>

struct record {
    uint32_t id;
    uint16_t len;
    char data[58];
};

struct batch {
    uint32_t count;
    struct record *items;
};

static uint32_t read_u32(const uint8_t *p) {
    return ((uint32_t)p[0] << 24) | ((uint32_t)p[1] << 16) | ((uint32_t)p[2] << 8) | p[3];
}

int parse_batch(const uint8_t *buf, size_t buflen, struct batch *out) {
    if (buflen < 4)
        return -1;
    uint32_t count = read_u32(buf);
    const uint8_t *body = buf + 4;
    size_t avail = buflen - 4;
    uint32_t bytes = count * (uint32_t)sizeof(struct record);
    if (bytes > avail)
        return -1;
    out->items = malloc(bytes);
    if (!out->items)
        return -1;
    for (uint32_t i = 0; i < count; i++) {
        memcpy(&out->items[i], body + (size_t)i * sizeof(struct record), sizeof(struct record));
    }
    out->count = count;
    return 0;
}

void free_batch(struct batch *b) {
    free(b->items);
    b->items = NULL;
    b->count = 0;
}
