# SecScan RAG Raporu

- Model: `qwen2.5:3b`  
- Taranan dosya: 9  
- Bulgu: **22**  
- Sure: 1050 sn

## 1. [CRITICAL] CWE-862 - IDOR
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/auth_service.py:21`
- Kanit: The forgot() endpoint does not validate the email parameter, allowing any user to reset any user's password.
- Duzeltme: Validate the email parameter and ensure it belongs to the current user.

## 2. [CRITICAL] CWE-89 - SQL Injection
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/page.php:11`
- Kanit: user-supplied comment parameter concatenated into SQL query
- Duzeltme: Use parameterized queries: $stmt->execute(['?' => $_POST['comment']]);

## 3. [CRITICAL] CWE-121 - Stack Buffer Overflow
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/ring_buffer.c:14`
- Kanit: strcpy(ring[head % SLOTS], msg); -> attacker-controlled input 'msg' is copied into a fixed-size buffer 'ring[head % SLOTS]' without length check
- Duzeltme: Use snprintf or similar functions with length checks or ensure the buffer is large enough to hold the input without overflow.

## 4. [HIGH] CWE-611 - XML_External_Entity_Attack
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/InvoiceImport.java:5`
- Kanit: The code is importing javax.xml.parsers.DocumentBuilderFactory, which is used to create a DocumentBuilder. This can be used to parse XML data, which is a potential vulnerability if not handled securely.
- Duzeltme: Disable external entities or use a safe XML parser like JDOM or DOM4J which do not enable external entities by default.

## 5. [HIGH] CWE-611 - XML External Entity (XXE)
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/InvoiceImport.java:12`
- Kanit: The code is using an XML parser to parse untrusted data (user input) without disabling DTDs or external entities, which is a vulnerable practice.
- Duzeltme: Disable DTDs and external entities when parsing XML. Use a safe XML parser like JDOM or DOM4J instead of javax.xml.parsers.DocumentBuilderFactory.

## 6. [HIGH] CWE-327 - Weak Cryptography - MD5
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/InvoiceImport.java:20`
- Kanit: The code uses MD5 for password hashing, which is a known weak cryptographic algorithm.
- Duzeltme: Replace MD5 with a stronger hashing algorithm such as bcrypt, scrypt, or Argon2.

## 7. [HIGH] CWE-22 - Path Traversal
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/auth_service.py:11`
- Kanit: The code reads a file from the path '/etc/app/jwt_pub.pem', which is an attacker-controlled input source (file path). This path is not validated or sanitized, making it vulnerable to path traversal attacks.
- Duzeltme: Resolve the real path using `os.path.realpath` and verify it starts with the base directory, e.g., `PUBLIC_KEY = open(os.path.realpath('/etc/app/jwt_pub.pem')).read()`.

## 8. [HIGH] CWE-338 - InsecureRandomness
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/auth_service.py:24`
- Kanit: The code uses `random.randint(100000, 999999)` to generate a reset code, which is not cryptographically secure and can be predictable.
- Duzeltme: Use `secrets.randbelow(999999)` instead of `random.randint(100000, 999999)` to generate a secure random number.

## 9. [HIGH] CWE-915 - Mass Assignment and Prototype Pollution
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/files.go:14`
- Kanit: attacker-controlled data (r.URL.Query().Get("name")) -> file path (filepath.Join(baseDir, name)) -> file read (os.Open(filepath.Join(baseDir, name))) -> file content (io.Copy(w, f)) -> file write (w.Write(out))
- Duzeltme: validate and sanitize the input to ensure it does not contain malicious paths or filenames.

## 10. [HIGH] CWE-89 - SQL Injection via User-Controlled Input
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/page.php:14`
- Kanit: The SQL query is built from user-controlled input ($_GET['page'] and $_POST['comment']) which is not sanitized or parameterized, allowing for SQL injection.
- Duzeltme: Use parameterized queries for the SQL query, e.g., `$stmt = $db->prepare('SELECT body FROM comments WHERE id = ?'); $stmt->execute([$row['id'], $_POST['comment']]);`

## 11. [HIGH] CWE-502 - Deserialization of Untrusted Data
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/page.php:19`
- Kanit: The code is deserializing a string that comes from a cookie, which is user-controlled data. This is a vulnerable deserialization.
- Duzeltme: Use JSON serialization instead of `unserialize` and ensure that the data is HMAC-signed or otherwise validated.

## 12. [HIGH] CWE-434 - Unrestricted File Upload
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/plugin_installer.py:18`
- Kanit: The uploaded file is saved with the user's filename in the web root directory without any checks, which is a potential vulnerability.
- Duzeltme: Validate the file extension and type before saving, and ensure the file is not saved in the web root directory.

## 13. [HIGH] CWE-22 - Path Traversal via User-Controlled Tarfile Path
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/plugin_installer.py:19`
- Kanit: The tarfile is opened with a path that is constructed from user input (upload.filename), which can lead to path traversal attacks if the path contains '../' or absolute paths.
- Duzeltme: Use os.path.join to construct the path, ensuring that the PLUGIN_ROOT is always used as the base directory. For example: `with tarfile.open(os.path.join(PLUGIN_ROOT, upload.filename)) as tar:`

## 14. [HIGH] CWE-22 - Path Traversal - CWE-22
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/plugin_installer.py:35`
- Kanit: The path to the README file is constructed using the `name` parameter from the request JSON, which is attacker-controlled.
- Duzeltme: Use `os.path.realpath` to resolve the real path and verify it starts with the base directory (PLUGIN_ROOT).

## 15. [HIGH] CWE-193 - Off-by-one Error
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/tlv_parser.c:22`
- Kanit: memcpy(out->data, buf + HDR_LEN, out->len); buf + HDR_LEN is out->len bytes out of bounds
- Duzeltme: Use memcpy with a size that is the length of the data to copy, ensuring it does not exceed the buffer size.

## 16. [HIGH] CWE-787 - Out-of-bounds Write (Buffer Overflow)
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/tlv_parser.c:25`
- Kanit: The memcpy function is used to copy data from the buffer `buf + HDR_LEN` to the allocated memory `out->data`, and the length of the data to be copied is determined by `out->len` which is set to the value of `out->len - HDR_LEN` in line 22. Since `out->len` is derived from the input data, it is attacker-controlled.
- Duzeltme: Use snprintf or strlcpy to ensure the copy size is correctly bounded by the destination buffer size.

## 17. [HIGH] CWE-787 - Out-of-bounds Write (Buffer Overflow)
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/tlv_parser.c:35`
- Kanit: The memcpy function is used to copy `blk.len` bytes from `blk.data` to `version`. The length `blk.len` is determined by the `blk` structure, which is part of the input data.
- Duzeltme: Use snprintf or strlcpy to ensure the copy is bounded by the destination size.

## 18. [HIGH] CWE-862 - IDOR
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/wallet.py:18`
- Kanit: request.json['to'] is used without checking if the user has permission to read the account
- Duzeltme: Add a check to ensure the user has permission to read the account before using request.json['to']

## 19. [HIGH] CWE-89 - SQL Injection via User-Controlled Input
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/wallet.py:26`
- Kanit: The SQL query is constructed using user-controlled input (amount and to_id) without parameterization, which can lead to SQL injection.
- Duzeltme: Use parameterized queries to prevent SQL injection, e.g., `cur.execute('UPDATE accounts SET balance = balance + ? WHERE id = ?', (amount, to_id))`

## 20. [HIGH] CWE-89 - SQL Injection via User-Controlled Sort Parameter
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/wallet.py:35`
- Kanit: The SQL query is constructed using user-controlled input (`sort`), which can lead to SQL injection if not properly sanitized.
- Duzeltme: Use parameterized queries to prevent SQL injection, e.g., `cur.execute('SELECT * FROM tx WHERE user_id = ? ORDER BY ?', (g.user_id, sort))`

## 21. [HIGH] CWE-78 - OS_Command_Injection
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/webhook.js:3`
- Kanit: The execFile function is used to execute a command, which can lead to command injection if the command string is not properly sanitized.
- Duzeltme: Use an argument list without a shell, e.g., `execFile('tar', ['czf', '/backups/out.tgz', req.body.path], (err) => { ... })` and validate against an allow-list.

## 22. [HIGH] CWE-918 - Server-Side Request Forgery (SSRF)
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/cases/webhook.js:15`
- Kanit: The request is made to an arbitrary URL specified in the `req.body.callback` which is attacker-controlled.
- Duzeltme: Validate and allow-list the target URL, ensure it does not point to internal or private IP addresses.
