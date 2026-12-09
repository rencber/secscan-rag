/* Growable string buffer used by the HTTP parser. */
#include <stdlib.h>
#include <string.h>

struct strbuf { char *data; size_t len, cap; };

int sb_append(struct strbuf *sb, const char *s, size_t n) {
    char *old = sb->data;
    if (sb->len + n + 1 > sb->cap) {
        sb->cap = (sb->len + n + 1) * 2;
        sb->data = realloc(sb->data, sb->cap);
        if (!sb->data)
            return -1;
    }
    memcpy(old + sb->len, s, n);
    sb->len += n;
    sb->data[sb->len] = '\0';
    return 0;
}
