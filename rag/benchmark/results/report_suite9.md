# SecScan RAG Raporu

- Model: `qwen2.5:3b`  
- Taranan dosya: 13  
- Bulgu: **23**  
- Sure: 212 sn

## 1. [CRITICAL] CWE-798 - Hard-coded Credentials
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/PasswordResetService.kt:15`
- Kanit: The database credentials are hard-coded in the `connect` method, which is a direct sink for the attacker-controlled input.
- Duzeltme: Use environment variables or a secret manager to store the database credentials.

## 2. [HIGH] CWE-79 - Cross-Site Scripting (XSS) via Raw HTML
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/CommentList.tsx:33`
- Kanit: The `formatBody` function is not specified in the provided code snippet, but the `dangerouslySetInnerHTML` method is used to insert raw HTML content into the DOM, which is a known XSS vulnerability if the input is not properly sanitized.
- Duzeltme: Sanitize the `c.body` content before using it with `dangerouslySetInnerHTML` or use a trusted `formatBody` function that ensures the input is safe.

## 3. [HIGH] CWE-338 - Non-Cryptographic Random Generator
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/PasswordResetService.kt:19`
- Kanit: The `Random` object is used to generate a token, which is not cryptographically secure and can be predictable or biased.
- Duzeltme: Replace `Random` with a secure random generator such as `java.security.SecureRandom` or `java.util.concurrent.ThreadLocalRandom`.

## 4. [HIGH] CWE-611 - XML External Entity (XXE) Injection
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/ReportController.java:17`
- Kanit: The DocumentBuilderFactory is being used to create a DocumentBuilder, which will then parse the input stream from the MultipartFile. This parsing could potentially enable external entity attacks if not properly sanitized.
- Duzeltme: Disable external entity resolution by setting the feature to false: `DocumentBuilderFactory dbf = DocumentBuilderFactory.newInstance(); dbf.setFeature('http://apache.org/xml/features/disallow-doctype-decl', true); DocumentBuilder builder = dbf.newDocumentBuilder();`

## 5. [HIGH] CWE-611 - XML External Entity (XXE)
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/ReportController.java:20`
- Kanit: The XML parser is enabled by default, allowing external entities to be processed, which is a security risk.
- Duzeltme: Disable external entity resolution by setting `DocumentBuilderFactory.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true)` before creating the DocumentBuilder.

## 6. [HIGH] CWE-78 - Command Injection via Runtime.exec
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/ReportController.java:32`
- Kanit: The code is executing a shell command with user-controlled input, which is a potential command injection vulnerability.
- Duzeltme: Use ProcessBuilder with an argument list instead of a single string command. For example: `Process p = new ProcessBuilder("sh", "-c", "wkhtmltopdf --page-size $paper $src $dst").inheritIO().start();`

## 7. [HIGH] CWE-601 - OpenRedirect
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/admin_routes.ts:34`
- Kanit: The redirect target is set based on the attacker-controlled `next` query parameter. If the attacker-controlled `next` parameter is a redirect to an external site, it could be exploited to perform an open redirect attack.
- Duzeltme: Validate and allow only relative paths for the `next` parameter, ensuring it does not start with a double slash or contain an external origin.

## 8. [HIGH] CWE-347 - JWT Signature Verification
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/api_controllers.rb:10`
- Kanit: The JWT is decoded without verifying the signature, allowing the attacker to manipulate the token and bypass authentication.
- Duzeltme: Pin the algorithm server-side: `JWT.decode(token, key, algorithms=['RS256'])`

## 9. [HIGH] CWE-89 - SQL Injection via User-Controlled Inputs
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/invoice_export.py:19`
- Kanit: The SQL query is constructed by concatenating user-controlled inputs (sort and direction) with fixed strings, which can lead to SQL injection if the inputs are manipulated by an attacker.
- Duzeltme: Use parameterized queries to prevent SQL injection. For example: `text('SELECT * FROM users WHERE id = :id')` instead of concatenating user inputs.

## 10. [HIGH] CWE-367 - TOCTOU Race Condition
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/invoice_export.py:31`
- Kanit: The code checks if the file exists before attempting to read it, which can lead to a race condition where a file could be created between the check and the read, potentially leading to a race condition.
- Duzeltme: Use a lock or a file lock to ensure that the file is not modified between the check and the read.

## 11. [HIGH] CWE-22 - Path Traversal via send_file
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/invoice_export.py:33`
- Kanit: The path to the file being returned is constructed from the attacker-controlled `name` parameter, which can be manipulated to include arbitrary paths.
- Duzeltme: Use `os.path.abspath(full)` to ensure the full path is absolute and does not allow path traversal. Additionally, validate the `name` parameter to ensure it does not contain any malicious paths.

## 12. [HIGH] CWE-502 - Insecure Deserialization
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/notes.php:13`
- Kanit: The code is deserializing a string that comes from the `$_COOKIE` superglobal, which is attacker-controlled input.
- Duzeltme: Replace `unserialize` with `json_decode` and ensure the data is validated and sanitized.

## 13. [HIGH] CWE-134 - Uncontrolled Format String
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/rawimg.c:26`
- Kanit: The `syslog(LOG_INFO, hdr.label);` call uses the `hdr.label` variable as the format string, which is not a string literal. This means the format string is derived from user-controlled input (since `hdr.label` is set in line 25 with user data).
- Duzeltme: Replace `syslog(LOG_INFO, hdr.label);` with `syslog(LOG_INFO, "%s", hdr.label);`

## 14. [HIGH] CWE-190 - Integer Overflow in Image Header Calculation
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/rawimg.c:28`
- Kanit: The multiplication of hdr.width and hdr.height can result in an overflow, leading to a size that is too small for the allocation in line 33, resulting in a buffer overflow.
- Duzeltme: Use unsigned types for width and height, and ensure that the multiplication does not overflow by checking for overflow conditions.

## 15. [HIGH] CWE-416 - Use After Free
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/rawimg.c:35`
- Kanit: The function `free(pixels);` is called inside a loop where `fread` is used to read data into `pixels`. If the loop is not properly controlled and the data is read correctly, the `free` call might be vulnerable to a use-after-free if the loop is not properly guarded against the possibility of `fread` failing or not reading the expected amount of data.
- Duzeltme: Ensure that the loop is properly guarded against the possibility of `fread` failing or not reading the expected amount of data, and consider using a safe pattern like bounds checking or parameterized queries if applicable.

## 16. [HIGH] CWE-639 - IDOR via Request Body
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/transfer.go:26`
- Kanit: The object/account id is taken directly from the request body and used in a query without an ownership check, allowing any user to read any account balance.
- Duzeltme: Add an ownership check to ensure the account ID belongs to the current user before querying the balance.

## 17. [HIGH] CWE-1284 - Unchecked Client-Supplied Amount
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/transfer.go:31`
- Kanit: The client-supplied `req.Amount` is used as an index to access the `balance` variable without a positive value check, which could lead to negative balance updates and potential account manipulation.
- Duzeltme: Add a check to ensure `balance` is greater than `req.Amount` before accessing it, e.g., `if balance > req.Amount { ... }`.

## 18. [HIGH] CWE-639 - IDOR via Attacker-Controlled Account ID
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/transfer.go:36`
- Kanit: The account ID is taken directly from the request body, which is attacker-controlled, and no ownership check is performed before the query execution.
- Duzeltme: Add an ownership check before using the account ID in the SQL query, ensuring the account belongs to the current user.

## 19. [HIGH] CWE-1284 - Unchecked Client-Supplied Amount in SQL Query
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/transfer.go:36`
- Kanit: The client-supplied `req.Amount` is used in the SQL query without a positive value check, which is a potential risk for SQL injection and negative value issues.
- Duzeltme: Add a positive value check before using `req.Amount` in the SQL query, e.g., `if req.Amount > 0 { ... }`.

## 20. [HIGH] CWE-1284 - Unchecked Amount in SQL Query
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/transfer.go:40`
- Kanit: The amount is used in the SQL query without a positive value check, which could allow the attacker to provide a negative amount, leading to incorrect balance updates.
- Duzeltme: Add a positive value check before using the amount in the SQL query, e.g., `if req.Amount > 0 { ... }`

## 21. [HIGH] CWE-1284 - Unchecked Input Amount and Account IDs
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/transfer.go:42`
- Kanit: The amount and account IDs are used directly from the request without a positive value check, which could allow an attacker to provide negative amounts or account IDs, leading to invalid database operations.
- Duzeltme: Add a check to ensure that the amount is greater than zero and that the account IDs are valid and non-negative.

## 22. [HIGH] CWE-942 - CORS-Allow-Origin-Reflecting
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/webhooks.js:12`
- Kanit: The request origin is being set in the response headers, which can be manipulated by the attacker if they control the request.
- Duzeltme: Do not set 'Access-Control-Allow-Origin' based on the request header. Use an allow-list of trusted origins or a wildcard (*) if necessary.

## 23. [HIGH] CWE-918 - Server-Side Request Forgery (SSRF)
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite9/webhooks.js:35`
- Kanit: The `axios.post` call in line 35 sends an HTTP request to the `hook.url` which is provided by the user (`req.body.url` in line 25). This URL can be manipulated by an attacker to perform unintended actions.
- Duzeltme: Validate and allow-list the `hook.url` to ensure it does not contain internal or malicious URLs.
