#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#define MAX_FIELDS 16

struct record {
    uint16_t fields[MAX_FIELDS];
    int count;
};

static int add_field(struct record *r, uint16_t v)
{
    if (r->count > MAX_FIELDS)
        return -1;
    r->fields[r->count++] = v;
    return 0;
}

static char *copy_payload(const unsigned char *src, size_t len)
{
    int n = len;
    if (n < 0 || n > 65536) return NULL;
    char *buf = malloc((size_t)n + 1);
    if (!buf) return NULL;
    memcpy(buf, src, len);
    buf[n] = '\0';
    return buf;
}

int parse_record(const unsigned char *data, size_t len, struct record *out, char **payload)
{
    size_t off = 0;
    out->count = 0;
    while (off + 2 <= len && data[off] != 0xFF) {
        uint16_t v = (uint16_t)((data[off] << 8) | data[off + 1]);
        if (add_field(out, v) != 0)
            return -1;
        off += 2;
    }
    off += 1;
    if (off > len) return -1;
    *payload = copy_payload(data + off, len - off);
    return *payload ? 0 : -1;
}
