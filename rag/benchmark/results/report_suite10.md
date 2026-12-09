# SecScan RAG Raporu

- Model: `qwen2.5:3b`  
- Taranan dosya: 11  
- Bulgu: **15**  
- Sure: 182 sn

## 1. [CRITICAL] CWE-434 - Unrestricted File Upload
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite10/ReportController.java:25`
- Kanit: The file uploaded by the user is saved with the user's filename in the web root directory without any checks, which is a security risk.
- Duzeltme: Validate and sanitize the uploaded file before saving it, ensure it has a valid extension and is not executable, and save it in a non-web-root directory.

## 2. [HIGH] CWE-338 - InsecureRandomness
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite10/PasswordResetService.cs:11`
- Kanit: The random generator is used to create a token or session ID, which is a potential security risk if not properly secured.
- Duzeltme: Use a CSPRNG like `System.Security.Cryptography.RandomNumberGenerator` instead of `Random` for generating tokens and session IDs.

## 3. [HIGH] CWE-611 - XML External Entity (XXE) Vulnerability
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite10/ReportController.java:21`
- Kanit: The DocumentBuilderFactory is being used to create a DocumentBuilder, which will then parse the input file. This parsing process is vulnerable to XML External Entity (XXE) attacks if external entities are not disabled.
- Duzeltme: Disable external entities by setting the feature to false, e.g., `DocumentBuilderFactory dbf = DocumentBuilderFactory.newInstance(); dbf.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true);`

## 4. [HIGH] CWE-611 - XML External Entity (XXE) Attack
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite10/ReportController.java:23`
- Kanit: The XML parser is enabled to resolve external entities, which can lead to XML External Entity (XXE) attacks if the input is not properly sanitized.
- Duzeltme: Disable external entity resolution by setting `dbf.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true)` before creating the DocumentBuilder.

## 5. [HIGH] CWE-639 - IDOR (Insecure Direct Object Reference)
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite10/ReportController.java:31`
- Kanit: The object is fetched by an ID from the URL without checking if it belongs to the current user.
- Duzeltme: Enforce ownership checks on every object access; server-side role checks; deny by default.

## 6. [HIGH] CWE-918 - Server-Side Request Forgery (SSRF)
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite10/avatarProxy.js:8`
- Kanit: The `axios.get` request is made with the attacker-controlled `src` parameter, which can be manipulated to reach internal or external resources.
- Duzeltme: Validate and allow-list the `src` parameter to ensure it does not contain internal or external IP addresses or URLs.

## 7. [HIGH] CWE-79 - Cross-Site Scripting (XSS) via Unescaped URL
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite10/avatarProxy.js:26`
- Kanit: The `src` variable is used in an HTML string that will be sent to the client, which is a potential XSS vulnerability if `src` is not properly sanitized.
- Duzeltme: Sanitize the `src` variable before using it in the HTML string. For example, use a library like DOMPurify to sanitize the HTML content.

## 8. [HIGH] CWE-502 - Insecure Deserialization
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite10/cart_controller.rb:27`
- Kanit: The code deserializes a string that is Base64 decoded and passed in from the cookie, which is considered attacker-controlled input.
- Duzeltme: Replace the `Marshal.load` call with a JSON-based deserialization, such as `JSON.parse(Base64.decode64(raw))`.

## 9. [HIGH] CWE-89 - SQL built by string interpolation
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite10/invoice_export.py:24`
- Kanit: 
- Duzeltme: 

## 10. [HIGH] CWE-22 - Path Traversal via File Name
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite10/restore.go:20`
- Kanit: The `filepath.Join(dest, f.Name)` function concatenates the destination directory with the file name from the archive, which could lead to path traversal if the file name contains a path component that is not controlled by the application.
- Duzeltme: Use `filepath.Clean(f.Name)` to ensure the file name does not contain any path components before joining with the destination directory.

## 11. [HIGH] CWE-22 - Path Traversal via Label Parameter
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite10/restore.go:26`
- Kanit: The file path used in the `os.Create(target)` call is derived from the attacker-controlled input `r.URL.Query().Get("label")` combined with the `dest` directory, which can lead to path traversal if the `label` contains a path component.
- Duzeltme: Validate and sanitize the `label` parameter to ensure it does not contain any path components before using it in the file path.

## 12. [HIGH] CWE-78 - OS_Command_Injection
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite10/restore.go:32`
- Kanit: The command string includes user-controlled input (`label`), which is concatenated directly into the command without any validation or escaping.
- Duzeltme: Use a parameterized command string, e.g., `cmd := exec.Command("sh", "-c", fmt.Sprintf("tar czf /var/backups/snap.tgz -C %s . && logger restored %s", dest, label))`

## 13. [HIGH] CWE-787 - Stack Buffer Overflow
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite10/telemetry.c:29`
- Kanit: The `memcpy` function is used to copy `total` bytes from `buf` to `out->body`, but the length `total` is determined by the `recv` call which may be controlled by the attacker.
- Duzeltme: Use `strlcpy` or `snprintf` to ensure the copy does not overflow the destination buffer.

## 14. [HIGH] CWE-347 - Unverified JWT Decoding
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite10/webhookAuth.ts:18`
- Kanit: The JWT is decoded without verifying the signature, allowing an attacker to manipulate the token and bypass authentication.
- Duzeltme: Pin the algorithm server-side: `jwt.decode(token, key, algorithms=['RS256'])`

## 15. [LOW] CWE-798 - Hard-coded Credentials
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite10/PasswordResetService.cs:29`
- Kanit: The static tool flagged the line where the SMTP credentials are set. The attacker-controlled input sources in the file are not provided, so we assume no attacker-controlled input affects this line.
- Duzeltme: Use environment variables or a secure vault to store the SMTP credentials.
