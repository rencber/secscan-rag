# SecScan RAG Raporu

- Model: `qwen2.5:3b`  
- Taranan dosya: 11  
- Bulgu: **16**  
- Sure: 166 sn

## 1. [HIGH] CWE-338 - Non-Cryptographic Random Generator
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite19/PasswordResetService.cs:9`
- Kanit: The static tool flagged the use of `new Random()` as a non-cryptographic random generator, which is a known vulnerability (CWE-338). This is because the `Random` class in .NET does not provide cryptographic security and should not be used for generating tokens or session IDs.
- Duzeltme: Replace the `Random` instance with a secure random generator such as `System.Security.Cryptography.RandomNumberGenerator` or `System.Security.Cryptography.RNGCryptoServiceProvider`.

## 2. [HIGH] CWE-915 - Prototype Pollution via Object.assign
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite19/ProfileController.kt:27`
- Kanit: The `updateValue` method merges the `changes` map into the `user` object, which can lead to prototype pollution if the `changes` map contains properties that are also valid JavaScript object properties (e.g., `__proto__`, `constructor`, `prototype`).
- Duzeltme: Implement a safe pattern such as using a whitelist of allowed properties or a custom object cloning method that does not allow prototype pollution.

## 3. [HIGH] CWE-611 - XML External Entity (XXE)
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite19/ProfileController.kt:34`
- Kanit: The XML parser is configured to allow external entities, which is a security risk.
- Duzeltme: Disable external entity processing by setting `DocumentBuilderFactory.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true)` before creating the DocumentBuilder.

## 4. [HIGH] CWE-611 - XML External Entity (XXE) Attack
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite19/ProfileController.kt:35`
- Kanit: The XML parser is enabled to handle external entities, which can lead to XML External Entity (XXE) attacks if untrusted data is parsed.
- Duzeltme: Disable external entity resolution by setting `dbf.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true)` before creating the DocumentBuilder.

## 5. [HIGH] CWE-190 - Integer Overflow in Buffer Allocation
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite19/batch_decode.c:23`
- Kanit: The multiplication of `n` (a 32-bit integer) with `sizeof(struct record)` (a 32-bit integer) can result in an overflow if `n` is very large, leading to a buffer overflow in the allocation of `out->items`.
- Duzeltme: Use `size_t` for the multiplication to allow for overflow detection: `uint32_t bytes = n * sizeof(struct record);`

## 6. [HIGH] CWE-502 - Insecure Deserialization
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite19/invoice_worker.py:15`
- Kanit: The code deserializes a string (`meta`) using `yaml.load` which is a vulnerable pattern as it does not use a safe pattern (SafeLoader).
- Duzeltme: Use `yaml.safe_load` instead of `yaml.load` to safely deserialize the string.

## 7. [HIGH] CWE-918 - Server-Side Request Forgery (SSRF)
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite19/invoice_worker.py:20`
- Kanit: The request is being sent to a URL specified by the user (`job['notify']['url']`), which is attacker-controlled.
- Duzeltme: Validate and allow-list the target URL to ensure it does not contain internal or malicious addresses.

## 8. [HIGH] CWE-639 - IDOR (Insecure Direct Object Reference)
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite19/order_resolver.ts:29`
- Kanit: The order is fetched by its ID without any check to ensure the user owns the order, allowing any user to access any order.
- Duzeltme: Add a check to ensure the user owns the order before fetching it, e.g., `const found = await ctx.orders.findOne({ where: { id: args.id, customerId: user.id }, relations: ['items', 'shippingAddress'] });`

## 9. [HIGH] CWE-89 - SQL built with Sprintf
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite19/report_store.go:29`
- Kanit: 
- Duzeltme: 

## 10. [HIGH] CWE-22 - Path Traversal
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite19/report_store.go:48`
- Kanit: The `filepath.Join` function concatenates the `s.BaseDir`, `owner`, and `name` to form a file path. If `name` is attacker-controlled, the resulting path could be manipulated to include arbitrary paths, leading to path traversal vulnerabilities.
- Duzeltme: Use `os.ExpandPath` or `filepath.Clean` to ensure the path does not contain '..' or other traversal sequences.

## 11. [HIGH] CWE-22 - Path Traversal
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite19/report_store.go:49`
- Kanit: The file path is constructed using the attacker-controlled 'name' parameter, which can be manipulated to include '../' to traverse directories.
- Duzeltme: Use os.Open instead of os.ReadFile to read the file contents securely and avoid direct file access.

## 12. [HIGH] CWE-79 - Cross-Site Scripting (XSS) via Unescaped User Input
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite19/reports.php:6`
- Kanit: The variable $msg is concatenated into an HTML string without being escaped, which could allow for XSS attacks if $msg contains user-controlled input.
- Duzeltme: Ensure that $msg is escaped or sanitized before being used in the HTML string, e.g., using htmlspecialchars() or a similar function.

## 13. [HIGH] CWE-601 - OpenRedirect
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite19/reports.php:21`
- Kanit: The redirect target is derived from user input ($_POST['return_to']), which is not sanitized or validated against an allow-list of trusted destinations.
- Duzeltme: Validate and allow-list the 'return_to' parameter before constructing the redirect URL.

## 14. [HIGH] CWE-918 - Server-Side Request Forgery (SSRF)
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite19/thumbnail_job.rb:12`
- Kanit: The `dims` variable is set to a size key from the `SIZES` constant, which could be an attacker-controlled input if `size_key` is manipulated by an attacker.
- Duzeltme: Validate and sanitize the `size_key` to ensure it only contains valid keys from the `SIZES` constant.

## 15. [HIGH] CWE-22 - Path Traversal via Upload ID
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite19/thumbnail_job.rb:13`
- Kanit: The `out_path` is constructed using `upload.id` which could be manipulated by an attacker to traverse directories or inject arbitrary paths.
- Duzeltme: Resolve the real path using `File.realpath` and ensure it stays within the expected directory structure.

## 16. [HIGH] CWE-78 - OS_Command_Injection
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite19/thumbnail_job.rb:15`
- Kanit: The command is built using user-controlled input (upload.id) and executed using system(cmd), which is vulnerable to OS Command Injection (CWE-78).
- Duzeltme: Use `subprocess.run` with a list of arguments instead of a single string. For example: `subprocess.run(['convert', upload.storage_path, dims, upload.original_filename, out_path])`.
