/* Inventory snapshot decoder: count comes from the network header. */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

struct item { uint32_t id; uint32_t qty; uint64_t price; };

struct snapshot { uint32_t count; struct item *items; };

static uint32_t rd32(const uint8_t *p) {
    return (uint32_t)p[0] | (uint32_t)p[1] << 8 | (uint32_t)p[2] << 16 | (uint32_t)p[3] << 24;
}

int decode_snapshot(struct snapshot *s, const uint8_t *buf, size_t len) {
    if (len < 4)
        return -1;
    uint32_t count = rd32(buf);
    uint32_t bytes = count * (uint32_t)sizeof(struct item);
    if (bytes > len - 4)
        return -1;
    s->items = malloc(bytes);
    if (!s->items)
        return -1;
    for (uint32_t i = 0; i < count; i++)
        memcpy(&s->items[i], buf + 4 + i * sizeof(struct item), sizeof(struct item));
    s->count = count;
    return 0;
}
