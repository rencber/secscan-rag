#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

struct frame {
    uint8_t type;
    char payload[256];
};

struct conn {
    int fd;
    struct frame *cur;
};

static int read_full(int fd, void *buf, size_t n)
{
    size_t got = 0;
    while (got < n) {
        ssize_t r = read(fd, (char *)buf + got, n - got);
        if (r <= 0)
            return -1;
        got += (size_t)r;
    }
    return 0;
}

int conn_next_frame(struct conn *c)
{
    unsigned char hdr[3];
    if (read_full(c->fd, hdr, sizeof hdr) < 0)
        return -1;
    int16_t len = (int16_t)(hdr[1] << 8 | hdr[2]);
    struct frame *f = malloc(sizeof *f);
    if (!f)
        return -1;
    free(c->cur);
    c->cur = f;
    f->type = hdr[0];
    if (len > (int)sizeof f->payload) {
        free(f);
        return -1;
    }
    if (read_full(c->fd, f->payload, len) < 0)
        return -1;
    return f->type;
}
