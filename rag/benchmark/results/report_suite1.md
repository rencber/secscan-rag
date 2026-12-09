# SecScan RAG Raporu

- Model: `qwen2.5:3b`  
- Taranan dosya: 9  
- Bulgu: **26**  
- Sure: 190 sn

## 1. [HIGH] CWE-611 - XML External Entity (XXE) Vulnerability
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/InvoiceImport.java:12`
- Kanit: The DocumentBuilderFactory instance is created with external entities enabled by default, which can lead to XML External Entity (XXE) attacks if the input is not properly sanitized.
- Duzeltme: Disable external entities by setting the feature to false: `DocumentBuilderFactory dbf = DocumentBuilderFactory.newInstance().setFeature("http://apache.org/xml/features/disallow-doctype-decl", true);`

## 2. [HIGH] CWE-611 - XML External Entity (XXE) Vulnerability
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/InvoiceImport.java:14`
- Kanit: The XML parser is enabled to handle external entities, which can lead to XML External Entity (XXE) attacks if the input is not properly sanitized.
- Duzeltme: Disable external entity resolution by setting `dbf.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true)` before creating the DocumentBuilder.

## 3. [HIGH] CWE-79 - Cross-Site Scripting (XSS)
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/InvoiceImport.java:16`
- Kanit: The customer data is derived from the XML input stream, which is attacker-controlled as it comes from the request. The customer data is then used to construct an HTML response without any escaping.
- Duzeltme: Implement auto-escaping for the HTML response or use a template engine that automatically escapes output.

## 4. [HIGH] CWE-327 - Weak Cryptography - MD5
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/InvoiceImport.java:20`
- Kanit: The code uses MD5 for password hashing, which is considered weak and vulnerable to precomputed hash attacks.
- Duzeltme: Replace MD5 with a stronger hashing algorithm like bcrypt or scrypt.

## 5. [HIGH] CWE-347 - Unverified JWT Decoding
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/auth_service.py:18`
- Kanit: The JWT is decoded without verifying the signature, allowing the attacker to control the token and the algorithm used for verification.
- Duzeltme: Pin the algorithm server-side: `return jwt.decode(token, PUBLIC_KEY, algorithms=['RS256'])`

## 6. [HIGH] CWE-338 - Predictable Random Number Generation
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/auth_service.py:24`
- Kanit: The code generates a reset code using a predictable sequence of numbers, which can be exploited by an attacker to reset user accounts.
- Duzeltme: Use a CSPRNG to generate the reset code, such as `secrets.randbits(15)` or `secrets.token_urlsafe(10)`.

## 7. [HIGH] CWE-22 - Path Traversal via URL Query Parameter
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/files.go:15`
- Kanit: The code is attempting to open a file from a path constructed using the `name` parameter, which is attacker-controlled through the URL query.
- Duzeltme: Use `filepath.Clean` to ensure the path is clean and does not contain '..' or absolute paths, and verify the path starts with the base directory.

## 8. [HIGH] CWE-78 - OS Command Injection
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/files.go:26`
- Kanit: The command string includes user-controlled input 'format' which is concatenated directly into the command without any validation or sanitization.
- Duzeltme: Use a parameterized command instead of concatenating user input, e.g., `cmd := exec.Command("sh", "-c", fmt.Sprintf("pandoc report.md -o out.%s", format))`.

## 9. [HIGH] CWE-98 - File Inclusion via User-Controlled Path
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/page.php:7`
- Kanit: The include statement is vulnerable because the $page variable, which is set based on user input ($_GET['page']), is used as a path component in the file inclusion.
- Duzeltme: Map the user value to a fixed allow-list: `$pages = ['home' => 'home.php']; include $pages[$page] ?? 'home.php';`

## 10. [HIGH] CWE-89 - SQL Injection via User-Controlled Input
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/page.php:14`
- Kanit: The SQL query is built with user-controlled input ($_COOKIE['prefs']) and is not parameterized, which makes it vulnerable to SQL injection.
- Duzeltme: Parameterize the SQL query by using placeholders, e.g., `$db->query('SELECT body FROM comments WHERE id = :id', [':id' => $row['id']])`.

## 11. [HIGH] CWE-79 - Cross-Site Scripting (XSS)
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/page.php:15`
- Kanit: The user-provided comment is inserted directly into the HTML without any escaping, which can lead to XSS if the comment contains malicious JavaScript.
- Duzeltme: Apply auto-escaping to the output, such as using htmlspecialchars() or a similar function to encode the user-provided comment before echoing it.

## 12. [HIGH] CWE-502 - Insecure Deserialization
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/page.php:19`
- Kanit: The `unserialize` function is used on untrusted data ($_COOKIE['prefs']), which could lead to arbitrary code execution if the input is crafted by an attacker.
- Duzeltme: Replace `unserialize` with `json_decode` and ensure the data is validated or sanitized.

## 13. [HIGH] CWE-434 - Unrestricted File Upload
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/plugin_installer.py:18`
- Kanit: The uploaded file is saved with the user's filename inside the web root without any checks, which is a security risk.
- Duzeltme: Validate the uploaded file extension and content type, and save it outside the web root.

## 14. [HIGH] CWE-22 - Path Traversal via Tarfile.open()
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/plugin_installer.py:19`
- Kanit: The tarfile.open() function uses the provided path to open the tar archive, which can lead to path traversal if the path is manipulated by an attacker.
- Duzeltme: Use os.path.realpath() to canonicalize the path before opening the tar file: `with tarfile.open(os.path.realpath(path)) as tar:`

## 15. [HIGH] CWE-88 - Argument Injection
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/plugin_installer.py:29`
- Kanit: The `subprocess.run` call is vulnerable because the `repo` and `dest` variables are directly passed as arguments to the `git clone` command without any checks or sanitization, allowing the attacker to control the command and potentially execute arbitrary code.
- Duzeltme: Validate and sanitize the `repo` and `dest` values before passing them to the `subprocess.run` call, ensuring they do not contain malicious commands.

## 16. [HIGH] CWE-22 - Path Traversal
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/plugin_installer.py:35`
- Kanit: The path to the README file is constructed using the attacker-controlled 'name' parameter, which could be manipulated to include a path traversal attack.
- Duzeltme: Use os.path.join with a safe list of directories to construct the path, e.g., os.path.join(PLUGIN_ROOT, 'README.md') instead of os.path.join(PLUGIN_ROOT, name, 'README.md'). Ensure that the plugin_root directory is properly sanitized and does not allow arbitrary paths.

## 17. [HIGH] CWE-787 - Stack Buffer Overflow
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/ring_buffer.c:33`
- Kanit: The memcpy function is used to copy a portion of the 'last' string to the 'dst' buffer, but the length 'n' is determined by the strnlen function which may be controlled by the attacker.
- Duzeltme: Use snprintf or strlcpy to ensure the destination buffer size is not exceeded.

## 18. [HIGH] CWE-191 - Integer Underflow
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/tlv_parser.c:21`
- Kanit: The code attempts to calculate the size of the body data by subtracting the header length from the length field in the struct. If the length is larger than the header length, this operation can result in an underflow, leading to a negative value for `body`.
- Duzeltme: Add a check to ensure `out->len` is large enough to prevent underflow, e.g., `if (out->len > HDR_LEN) body = out->len - HDR_LEN; else body = 0;`

## 19. [HIGH] CWE-787 - Stack Buffer Overflow
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/tlv_parser.c:25`
- Kanit: The memcpy function is used to copy data from the buffer `buf + HDR_LEN` to the allocated memory `out->data`, but the length `out->len` is not checked for overflow or attacker-controlled input.
- Duzeltme: Add a check to ensure out->len is within the bounds of the allocated memory size, e.g., `memcpy(out->data, buf + HDR_LEN, MIN(out->len, sizeof(out->data)));`

## 20. [HIGH] CWE-787 - Stack Buffer Overflow
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/tlv_parser.c:35`
- Kanit: The memcpy function is used to copy the contents of the 'blk.data' buffer to the 'version' buffer. The length of the data to be copied is determined by 'blk.len', which is an attacker-controlled value since it comes from the 'blk' structure which is parsed from the input 'img'.
- Duzeltme: Use snprintf or strlcpy to ensure the destination buffer size is not exceeded.

## 21. [HIGH] CWE-840 - Negative Amount Check
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/wallet.py:23`
- Kanit: The amount is compared against the balance without a lower bound check, allowing for negative or zero values which could lead to incorrect balance updates.
- Duzeltme: Add a check to ensure amount > 0 before comparing with balance.

## 22. [HIGH] CWE-89 - SQL Injection via ORDER BY Clause
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/wallet.py:35`
- Kanit: The SQL query is constructed by concatenating the `sort` variable with the `ORDER BY` clause, which is vulnerable to SQL injection if `sort` is not properly sanitized.
- Duzeltme: Use parameterized queries to prevent SQL injection. For example: `cur.execute('SELECT * FROM tx WHERE user_id = ? ORDER BY ?', (g.user_id, sort))`

## 23. [HIGH] CWE-208 - Non-Constant-Time Comparison
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/webhook.js:13`
- Kanit: The secret is compared with a non-constant-time comparison, which can be exploited by an attacker to determine if the secret matches the expected value.
- Duzeltme: Use constant-time comparison functions like `crypto.timingSafeEqual` for the comparison.

## 24. [HIGH] CWE-918 - Server-Side Request Forgery (SSRF)
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/webhook.js:15`
- Kanit: The request to the target URL is made using `fetch(target, { method: 'POST', body: JSON.stringify(req.body) })`, which is vulnerable to SSRF as the `target` can be controlled by an attacker.
- Duzeltme: Validate and allow-list the `target` URL to ensure it does not contain internal or malicious addresses.

## 25. [HIGH] CWE-1333 - Regular Expression Denial of Service (ReDoS)
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/webhook.js:21`
- Kanit: The regex is built from user-controlled input `q` and uses nested quantifiers `(^(...)+$)`, which can lead to a ReDoS attack.
- Duzeltme: Escape the user-controlled input `q` to prevent the use of nested quantifiers, e.g., `const re = new RegExp('^' + escapeRegExp(q) + '$');`

## 26. [HIGH] CWE-88 - Argument Injection / Option Injection
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite1/webhook.js:26`
- Kanit: The `req.body.path` is derived from user input (`req.body.path`), and it is passed directly to the `execFile` function without any checks or separators to prevent option injection.
- Duzeltme: Put `--` before `req.body.path` in the `execFile` call, e.g., `execFile('tar', ['czf', '/backups/out.tgz', '--', req.body.path], (err) => {`
