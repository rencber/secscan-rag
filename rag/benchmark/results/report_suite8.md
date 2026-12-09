# SecScan RAG Raporu

- Model: `qwen2.5:3b`  
- Taranan dosya: 13  
- Bulgu: **19**  
- Sure: 214 sn

## 1. [CRITICAL] CWE-94 - Code Injection via Eval
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite8/RuleEngine.java:26`
- Kanit: The `eval` function is used to execute the formula string, which is derived from the attacker-controlled `sku` parameter. This allows for arbitrary code execution.
- Duzeltme: Replace `eval` with a safe method for evaluating expressions, such as `ScriptEngine.eval` with parameterized queries or using a safe expression parser.

## 2. [HIGH] CWE-862 - IDOR via Object Fetch by ID
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite8/OrderController.kt:29`
- Kanit: The handler fetches an order by ID and modifies it without checking if the current user owns the order, which is a potential IDOR vulnerability.
- Duzeltme: Add ownership check before fetching the order, ensuring the current user owns the order before proceeding with modifications.

## 3. [HIGH] CWE-1284 - Unchecked Quantity Input
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite8/OrderController.kt:32`
- Kanit: The client-supplied `body.quantity` is used directly in the `setLine` method without a positive value check, which could allow an attacker to provide a negative or zero value, leading to incorrect order updates.
- Duzeltme: Add a check to ensure `body.quantity` is greater than zero before calling `order.setLine`.

## 4. [HIGH] CWE-78 - OS_Command_Injection
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite8/RuleEngine.java:33`
- Kanit: The command string is constructed by concatenating user-provided `sku` parameter with the `sh -c` command, which is vulnerable to OS command injection if `sku` is attacker-controlled.
- Duzeltme: Use a safe pattern for command execution, such as using a parameterized query or a whitelist of allowed commands.

## 5. [HIGH] CWE-347 - JWT Algorithm Confusion
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite8/TokenService.cs:24`
- Kanit: The JWT algorithm is not verified and can be set to 'none' by an attacker, which would bypass the signature check.
- Duzeltme: Pin the algorithm server-side: `else if (alg != 'none') return null;` and add `algorithms = ['HS256']` in the `jwt.decode` call.

## 6. [HIGH] CWE-327 - BrokenOrWeakCryptography-ECBMode
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite8/TokenService.cs:32`
- Kanit: The code uses ECB mode for AES, which is vulnerable to pattern leaking attacks.
- Duzeltme: Change the `aes.Mode` to `CipherMode.CBC` and ensure a unique IV for each encryption operation.

## 7. [HIGH] CWE-88 - Argument Injection
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite8/export_v2.py:37`
- Kanit: The `tar` command is vulnerable to option injection as the user-controlled `out` path is passed as an argument to the `tar` command without a `--` separator, allowing the user to inject options like `--checkpoint-action=exec=sh evil.sh`.
- Duzeltme: Add a `--` before the user-controlled `out` path in the `tar` command, e.g., `proc = subprocess.run(['tar', '--', 'czf', out, '-C', EXPORT_ROOT, 'data'], ...`

## 8. [HIGH] CWE-918 - Server-Side Request Forgery (SSRF)
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite8/feed_import.rb:14`
- Kanit: The `fetch` method is used to get a value from the `manifest` JSON object, which could potentially lead to an outbound request to a URL specified in the `source` field, which is attacker-controlled.
- Duzeltme: Validate and allow-list the `source` field to ensure it only contains trusted URLs or paths.

## 9. [HIGH] CWE-22 - Path Traversal via File Path
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite8/feed_import.rb:19`
- Kanit: The file path 'location' is used to open a file, which is potentially attacker-controlled if the input is not properly sanitized.
- Duzeltme: Verify that the 'location' path is a safe path (e.g., starts with the expected base directory) before opening the file.

## 10. [HIGH] CWE-918 - Server-Side Request Forgery (SSRF)
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite8/image_proxy.ts:22`
- Kanit: The `fetch` request is made with the attacker-controlled `target` which can be any URL provided by the user. This allows the attacker to potentially reach internal or malicious URLs.
- Duzeltme: Validate and allow-list the `target` to ensure it does not contain internal or malicious URLs.

## 11. [HIGH] CWE-78 - OS_Command_Injection
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite8/notify_worker.js:6`
- Kanit: The shell command is built from interpolated values from the request body and user data, which could lead to command injection if not properly sanitized.
- Duzeltme: Use an argument list without a shell, validate against an allow-list, and use -- to end options.

## 12. [HIGH] CWE-78 - OS_Command_Injection
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite8/notify_worker.js:20`
- Kanit: The shell command is built from interpolated values which include attacker-controlled inputs (channel and sender), and the message is also attacker-controlled. This allows for command injection.
- Duzeltme: Use process.execvp or process.execSync instead of exec to avoid shell injection. Validate and sanitize inputs to prevent command injection attacks.

## 13. [HIGH] CWE-78 - OS_Command_Injection
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite8/notify_worker.js:25`
- Kanit: The shell command is built from interpolated values containing user-controlled input (`job.toArgs()`), which could lead to command injection if the input is not properly sanitized.
- Duzeltme: Ensure that `job.toArgs()` does not contain any user-controlled input and use an array of arguments instead of a single interpolated string. For example: `const args = [job.toArgs(), '--timeout', '5000']; const { stdout } = await run(`/usr/local/bin/notify ${args.join(' ')}', { timeout: 5000 });`

## 14. [HIGH] CWE-193 - Off-by-One Error in Bounds Check
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite8/record.c:14`
- Kanit: The function `add_field` attempts to add a field to a record structure, but it does not check for an off-by-one error (index == MAX_FIELDS) which could lead to an out-of-bounds write. The bounds check is against `MAX_FIELDS` which is 16, but the actual array size is `MAX_FIELDS + 1` (16 + 1 = 17). This is a potential off-by-one error.
- Duzeltme: Add a bounds check to ensure that `r->count` is less than `MAX_FIELDS` (16) to prevent out-of-bounds writes.

## 15. [HIGH] CWE-787 - Out-of-Bounds Write via memcpy
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite8/record.c:26`
- Kanit: The memcpy function is used to copy data from the 'src' pointer to the 'buf' pointer, but the length 'len' is not checked or bounded by the destination buffer size. This allows for an out-of-bounds write if 'len' is greater than the size of 'buf'.
- Duzeltme: Add a check to ensure that 'len' is less than or equal to the size of 'buf' before calling memcpy.

## 16. [HIGH] CWE-502 - Insecure Deserialization
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite8/report_export.py:11`
- Kanit: The `yaml.load(body, Loader=yaml.Loader)` function is deserializing untrusted input (body) without any safe pattern, which can lead to arbitrary code execution if the input is crafted by an attacker.
- Duzeltme: Use `yaml.safe_load(body, Loader=yaml.Loader)` to prevent deserialization of untrusted data.

## 17. [HIGH] CWE-78 - OS Command Injection
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite8/report_export.py:31`
- Kanit: The command string `cmd` is constructed by concatenating user input (`_archive_label(profile)`) with a fixed command string, which is a potential for OS Command Injection (CWE-78).
- Duzeltme: Use subprocess.run() with an argument list instead of os.popen() to avoid shell command execution.

## 18. [HIGH] CWE-79 - Cross-Site Scripting (XSS) via Unescaped Template
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite8/welcome.go:6`
- Kanit: The template is rendered without auto-escaping, which means user-controlled input (`r.URL.Query().Get('next')`) can be used to construct an HTML link that could execute arbitrary JavaScript if not properly sanitized.
- Duzeltme: Add auto-escaping to the template, e.g., using `template.Must(tmpl.Parse(string(tmpl.HTML(`{{.Name}}`))))` for HTML-safe output.

## 19. [HIGH] CWE-601 - OpenRedirect
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite8/welcome.go:27`
- Kanit: The redirect target is obtained from user input and only checked for a leading '/' in the 'raw' parameter. This allows attackers to craft inputs like '//evil.com' or '/
evila.com' which would be redirected to a potentially dangerous location.
- Duzeltme: Validate the 'raw' parameter against a fixed, allow-list of allowed paths, ensuring no leading or trailing slashes are present.
