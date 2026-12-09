/* Reviewed: no known vulnerabilities (false-positive control). */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <syslog.h>

struct item { uint32_t id; uint32_t qty; uint64_t price; };

struct item *decode_items(const uint8_t *buf, size_t len, uint32_t count) {
    if (count == 0 || count > (len / sizeof(struct item)))
        return NULL;
    struct item *items = calloc(count, sizeof *items);
    if (!items)
        return NULL;
    memcpy(items, buf, (size_t)count * sizeof *items);
    return items;
}

void log_line(const char *line) {
    syslog(LOG_INFO, "%s", line);
}
