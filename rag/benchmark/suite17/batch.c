#include <stdint.h>
#include <stdlib.h>
#include <string.h>

struct record {
    uint16_t tag;
    uint16_t width;
    uint8_t payload[64];
};

struct batch {
    uint32_t count;
    struct record *items;
};

static uint32_t read_u32(const uint8_t *p)
{
    return (uint32_t)p[0] | ((uint32_t)p[1] << 8) | ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24);
}

int decode_batch(const uint8_t *buf, size_t len, struct batch *out)
{
    if (len < 4)
        return -1;
    uint32_t count = read_u32(buf);
    uint32_t bytes = count * (uint32_t)sizeof(struct record);
    if (bytes > len - 4)
        return -1;
    struct record *items = malloc(bytes);
    if (!items)
        return -1;
    const uint8_t *p = buf + 4;
    for (uint32_t i = 0; i < count; i++) {
        memcpy(&items[i], p, sizeof(struct record));
        p += sizeof(struct record);
    }
    out->count = count;
    out->items = items;
    return 0;
}
