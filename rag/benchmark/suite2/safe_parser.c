/* Length-prefixed record reader. Reviewed: no known vulnerabilities (false-positive control). */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#define MAX_REC 1024

int read_record(const uint8_t *buf, size_t buf_len, uint8_t **out, size_t *out_len) {
    if (buf_len < 2)
        return -1;
    size_t n = (size_t)buf[0] << 8 | buf[1];
    if (n > MAX_REC || n > buf_len - 2)
        return -1;
    uint8_t *rec = malloc(n ? n : 1);
    if (!rec)
        return -1;
    memcpy(rec, buf + 2, n);
    *out = rec;
    *out_len = n;
    return 0;
}
