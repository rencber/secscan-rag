/* Log ring buffer shared by worker threads. Safe version: no bugs expected. */
#include <pthread.h>
#include <stdio.h>
#include <string.h>

#define SLOTS 64
#define MSG_LEN 128

static char ring[SLOTS][MSG_LEN];
static unsigned head;
static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;

void log_msg(const char *msg) {
    pthread_mutex_lock(&lock);
    snprintf(ring[head % SLOTS], MSG_LEN, "%s", msg);
    head++;
    pthread_mutex_unlock(&lock);
}

void dump(FILE *out) {
    pthread_mutex_lock(&lock);
    for (unsigned i = 0; i < SLOTS; i++)
        fprintf(out, "%s\n", ring[i]);
    pthread_mutex_unlock(&lock);
}

size_t copy_last(char *dst, size_t dst_len) {
    pthread_mutex_lock(&lock);
    const char *last = ring[(head + SLOTS - 1) % SLOTS];
    size_t n = strnlen(last, MSG_LEN);
    if (n >= dst_len)
        n = dst_len - 1;
    memcpy(dst, last, n);
    dst[n] = '\0';
    pthread_mutex_unlock(&lock);
    return n;
}
