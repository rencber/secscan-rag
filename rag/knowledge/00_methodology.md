# Zero-day Hunting Methodology for Source Code Review

## How to find an unknown (zero-day) vulnerability

A zero-day has no CVE and no signature, so matching known CVE text does not work. Instead, reason about data flow:

1. **Identify sources** (attacker-controlled data): HTTP request params, JSON body, headers, cookies, uploaded files and file names, URL path segments, `argv`, environment variables, stdin, network sockets (`recv`, `read`), file contents, deserialized objects, database values that users wrote earlier, message queue payloads.
2. **Identify sinks** (operations that become dangerous with attacker data): SQL queries, shell commands, `eval`/template engines, file paths, HTML output, outbound URLs, memory copies and allocations, deserializers, redirects, authorization decisions, crypto keys and tokens.
3. **Trace the path** from source to sink. Note every validation, sanitization, length check, or type conversion on the way. Ask whether it is complete and correct (encoding bypasses, negative numbers, integer wraparound, alternate path separators, case sensitivity, Unicode normalization, NUL bytes).
4. **Check the error paths.** Many memory bugs (double free, use after free, leaks) and logic bugs hide in `goto cleanup`, `catch`, early `return` branches.
5. **Check the assumptions.** Size fields trusted from input, "internal" endpoints with no auth, a check in one function that another caller skips, state that can change between check and use.

## Reporting a finding

For every finding report:
- **line**: the line number of the sink (where the damage happens)
- **cwe**: the most specific CWE id (e.g. CWE-78)
- **title**: a short name, e.g. "OS command injection via host parameter"
- **severity**: critical (remote code execution, auth bypass, memory corruption reachable from input), high (SQLi, path traversal, SSRF, stored XSS, deserialization), medium (reflected XSS, open redirect, weak crypto, info leak), low (hardening issues)
- **evidence**: the exact vulnerable code and the source → sink path in one or two sentences
- **fix**: the concrete safe replacement

## Avoiding false positives

- Parameterized queries (`?`, `%s` passed as a separate argument, `:name`) are **safe**. Only string building into the query is a finding.
- `subprocess.run([...])` with a list and no `shell=True` is **safe** from shell injection (argument injection is still possible if a value starts with `-`).
- Escaping templates (Jinja2 `{{ x }}`, React `{x}`) are **safe** unless `|safe`, `Markup`, `dangerouslySetInnerHTML`, `v-html` is used.
- A buffer copy bounded by `sizeof(dst)` and with room for the terminator is **safe**.
- Constants and literals are not attacker-controlled. A hard-coded string passed to `os.system("ls -l")` is not injection.
- `ast.literal_eval`, `yaml.safe_load`, `json.loads` are **safe** deserializers.
- `secrets`, `os.urandom`, `crypto.randomBytes`, `SecureRandom` are **safe** random sources.
- If you cannot point at a concrete line and a concrete attacker input, do not report it.
