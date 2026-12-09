/* Minimal HTTP/1.1 chunked transfer decoder for an embedded web server. */
#include <stdlib.h>
#include <string.h>

#define BODY_MAX 4096

int decode_chunked(const char *in, size_t in_len, char *body, size_t *body_len) {
    size_t pos = 0, out = 0;
    while (pos < in_len) {
        char *end;
        long sz = strtol(in + pos, &end, 16);
        if (sz == 0)
            break;
        pos = (size_t)(end - in) + 2;
        if (out + sz > BODY_MAX)
            return -1;
        memcpy(body + out, in + pos, sz);
        out += sz;
        pos += sz + 2;
    }
    *body_len = out;
    return 0;
}
