# Memory Safety Vulnerabilities (C / C++)

These patterns describe *classes* of bugs, not specific CVEs. A zero-day is usually a new instance of an old class: look for the source → sink data flow, not for a known signature.

## CWE-787 / CWE-121 / CWE-122: Out-of-bounds Write (Stack and Heap Buffer Overflow)

**What it is:** Data is copied into a fixed-size buffer without checking that the data fits. Attacker-controlled length or content overwrites adjacent memory (return address, function pointers, heap metadata).

**Dangerous sinks:** `strcpy`, `strcat`, `sprintf`, `vsprintf`, `gets`, `scanf("%s")`, `memcpy`/`memmove` with an attacker-controlled length, manual loops `buf[i] = ...` where `i` is bounded by input length instead of buffer size, `read()`/`recv()` into a buffer with a size larger than the buffer.

**Vulnerable example:**
```c
void handle(char *input) {
    char name[32];
    strcpy(name, input);            // no length check -> stack overflow
}

void parse(const uint8_t *pkt, size_t n) {
    char buf[64];
    size_t len = pkt[0];            // length comes from the packet
    memcpy(buf, pkt + 1, len);      // len may be up to 255 > 64
}
```

**Detection hints:**
- Find every fixed-size array (`char x[N]`, `malloc(N)`), then find every write into it. Ask: is the write size bounded by `N` or by something the attacker controls?
- Length fields read from files, packets, headers, or `argv` are attacker-controlled.
- `sizeof(pointer)` used instead of buffer size is a bug.
- `strncpy(dst, src, strlen(src))` is as bad as `strcpy`.

**Fix:** Bound every copy by the destination size (`snprintf`, `strlcpy`, `memcpy(dst, src, MIN(len, sizeof dst))`), validate length fields before use, reject oversize input.

## CWE-125: Out-of-bounds Read

**What it is:** Reading past the end of a buffer, leaking memory (Heartbleed-style) or crashing.

**Vulnerable example:**
```c
int get(int *arr, int idx) { return arr[idx]; }   // idx unchecked, may be negative
// echo back "len" bytes, but the payload is shorter than len
memcpy(reply, payload, claimed_len);
```

**Detection hints:** an index or length from input used to read memory; signed index checked only for `< max` but not `>= 0`; a claimed length trusted over the real received length.

**Fix:** check `0 <= idx < size`; use the actual received length.

## CWE-190 / CWE-191: Integer Overflow / Underflow leading to buffer overflow

**What it is:** Arithmetic on sizes wraps around, so an allocation is too small or a bounds check passes incorrectly.

**Vulnerable example:**
```c
uint32_t count = read_u32(f);
struct item *items = malloc(count * sizeof(struct item));  // count*size wraps -> tiny allocation
for (uint32_t i = 0; i < count; i++) items[i] = read_item(f); // heap overflow

int len = user_len;            // signed
if (len > MAX) return;         // negative len passes the check
memcpy(buf, src, len);         // converted to huge size_t
```

**Detection hints:** multiplication or addition used in `malloc`/`calloc`/`new[]` size; signed/unsigned mixing in length checks; `len - header` where `len` can be smaller than `header` (underflow).

**Fix:** use `calloc` or check `count > SIZE_MAX / sizeof(T)`; use unsigned `size_t` consistently; check `len >= header` before subtracting.

## CWE-193: Off-by-one Error

**Vulnerable example:**
```c
char buf[16];
for (int i = 0; i <= 16; i++) buf[i] = src[i];   // writes buf[16]
strncpy(buf, src, sizeof buf); buf[sizeof buf] = 0; // index out of range
```

**Detection hints:** `<=` in loops over arrays, forgetting space for the NUL terminator, `buf[sizeof buf]`.

## CWE-416: Use After Free

**What it is:** Memory is used after it was freed. Attacker can often reallocate the freed chunk with controlled data and hijack control flow.

**Vulnerable example:**
```c
void close_session(struct session *s) {
    free(s->buf);
    if (s->error) log_error(s->buf);   // use after free
}

struct conn *c = lookup(id);
remove_conn(id);                       // frees c internally
c->state = CLOSED;                     // dangling pointer
```

**Detection hints:** a pointer used after `free`/`delete` on any path (including error paths); objects freed in a callback while a caller still holds a pointer; pointer not set to `NULL` after free; C++ iterators used after container modification; returning pointers/references to local variables (CWE-562).

**Fix:** set pointers to NULL after free, single clear ownership, reference counting, avoid freeing inside callbacks.

## CWE-415: Double Free

**Vulnerable example:**
```c
if (parse_error) { free(buf); goto cleanup; }
...
cleanup:
    free(buf);   // freed twice on the error path
```

**Detection hints:** cleanup labels that free memory already freed earlier; two owners of the same pointer.

## CWE-134: Uncontrolled Format String

**Vulnerable example:**
```c
printf(user_input);          // %x leaks stack, %n writes memory
syslog(LOG_INFO, msg);
fprintf(stderr, argv[1]);
```

**Detection hints:** any `printf`-family call whose *first* format argument is not a string literal.

**Fix:** `printf("%s", user_input);`

## CWE-476: NULL Pointer Dereference

**Vulnerable example:**
```c
char *p = malloc(n);
memcpy(p, src, n);            // malloc result not checked
struct user *u = find_user(name);
return u->id;                 // find_user may return NULL
```

**Detection hints:** return values of allocation or lookup functions used without a NULL check.

## CWE-367: Time-of-check Time-of-use (TOCTOU) Race Condition

**Vulnerable example:**
```c
if (access(path, W_OK) == 0) {   // check
    fd = open(path, O_WRONLY);   // use: path may now be a symlink to /etc/passwd
}
```

**Detection hints:** `access()`/`stat()` followed by `open()` on the same path; checking a file and then acting on it by name; shared state checked and then modified without a lock in threaded code.

**Fix:** open first, then `fstat()` the file descriptor; use `O_NOFOLLOW`; use locks.

## CWE-362: Race Condition on Shared Data

**Detection hints:** global or static variables modified by multiple threads without a mutex; reference counts incremented non-atomically; check-then-act on shared counters (e.g. balance checks).
