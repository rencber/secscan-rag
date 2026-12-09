/* Session table for a TCP chat server. */
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

struct session {
    int fd;
    char nick[32];
    struct session *next;
};

static struct session *sessions;

void drop_session(struct session *s) {
    struct session **pp = &sessions;
    while (*pp && *pp != s)
        pp = &(*pp)->next;
    if (*pp)
        *pp = s->next;
    close(s->fd);
    free(s);
}

void broadcast(const char *msg, size_t len) {
    for (struct session *s = sessions; s; s = s->next) {
        if (write(s->fd, msg, len) < 0)
            drop_session(s);
    }
}

void set_nick(struct session *s, const char *nick) {
    strncpy(s->nick, nick, sizeof s->nick - 1);
    s->nick[sizeof s->nick - 1] = '\0';
}
