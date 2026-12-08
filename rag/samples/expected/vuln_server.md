# SecScan RAG Raporu

- Model: `qwen2.5:3b`  
- Taranan dosya: 1  
- Bulgu: **4**  
- Sure: 42 sn

## 1. [HIGH] CWE-134 - Uncontrolled Format String
- Konum: `samples/vuln_server.c:13`
- Kanit: The `printf` function is used with `client_name` as the first argument, which is attacker-controlled input and not a string literal, making it vulnerable to format string attacks.
- Duzeltme: Use parameterized format strings or a safe pattern such as `snprintf` or `vprintf` with a fixed format string.

## 2. [HIGH] CWE-787 - Out-of-bounds Write (Stack and Heap Buffer Overflow)
- Konum: `samples/vuln_server.c:24`
- Kanit: The memcpy function copies up to 255 bytes from the packet into the name buffer, which has a fixed size of 64 bytes. The length of the data to be copied (name_len) is provided by the attacker-controlled packet, which can be up to 255 bytes.
- Duzeltme: Validate the length before memcpy and ensure it does not exceed the buffer size, or use snprintf with a minimum length to prevent overflows.

## 3. [HIGH] CWE-787 - Out-of-bounds Write (Buffer Overflow)
- Konum: `samples/vuln_server.c:29`
- Kanit: The memcpy function is used to copy 4 bytes from the packet into the 'count' variable, which is not bounded by any input length. The attacker-controlled 'name_len' can be up to 255, which means the length of the packet being copied into 'count' can be up to 259 bytes, potentially overwriting adjacent memory.
- Duzeltme: Add a length check before memcpy, e.g., `memcpy(&count, pkt + 1 + name_len, MIN(4, name_len))` to ensure the copy does not exceed the bounds of the 'count' variable.

## 4. [HIGH] CWE-190 - Integer Overflow in Memory Allocation
- Konum: `samples/vuln_server.c:30`
- Kanit: The arithmetic operation `count * sizeof(struct record)` can wrap around, leading to a tiny allocation of `recs` which can cause a buffer overflow.
- Duzeltme: Use `calloc` instead of `malloc` to ensure the allocation is not too small. Also, check that `count` does not exceed `SIZE_MAX / sizeof(struct record)`.
