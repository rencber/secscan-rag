/* Connection handling for the chat daemon. */
#include <stdio.h>
#include <stdlib.h>
#include <syslog.h>
#include <unistd.h>

struct conn { int fd; unsigned long bytes_in; char nick[32]; };

static void conn_close(struct conn *c) {
    close(c->fd);
    free(c);
}

static int handle_line(struct conn *c, const char *line, ssize_t n) {
    if (n <= 0) {
        conn_close(c);
        return -1;
    }
    syslog(LOG_INFO, line);
    return 0;
}

void on_readable(struct conn *c, const char *line, ssize_t n) {
    int rc = handle_line(c, line, n);
    c->bytes_in += n > 0 ? (unsigned long)n : 0;
    if (rc < 0)
        return;
}
