#include <stdint.h>
#include <stdlib.h>
#include <string.h>

struct entry {
    uint32_t id;
    uint32_t value;
};

static uint32_t rd32(const uint8_t *p)
{
    return (uint32_t)p[0] | ((uint32_t)p[1] << 8) | ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24);
}

int load_entries(const uint8_t *buf, size_t len, struct entry **out, uint32_t *n)
{
    if (len < 8)
        return -1;
    uint32_t count = rd32(buf);
    uint32_t stride = rd32(buf + 4);
    if (stride < sizeof(struct entry))
        return -1;
    uint32_t bytes = count * stride;
    if (8 + (size_t)bytes > len)
        return -1;
    struct entry *e = malloc(bytes ? bytes : 1);
    if (!e)
        return -1;
    const uint8_t *p = buf + 8;
    for (uint32_t i = 0; i < count; i++) {
        e[i].id = rd32(p);
        e[i].value = rd32(p + 4);
        p += stride;
    }
    *out = e;
    *n = count;
    return 0;
}
