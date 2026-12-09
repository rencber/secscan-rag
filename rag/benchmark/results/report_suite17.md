# SecScan RAG Raporu

- Model: `qwen2.5:3b`  
- Taranan dosya: 11  
- Bulgu: **15**  
- Sure: 139 sn

## 1. [HIGH] CWE-611 - XML_External_Entity_Injection
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite17/ImportController.java:22`
- Kanit: The DocumentBuilderFactory is instantiated with default settings which enable external entity resolution, making the XML parser vulnerable to XXE attacks.
- Duzeltme: Disable external entity resolution by setting the feature to false: `f.setFeature('http://apache.org/xml/features/disallow-doctype-decl', true);`

## 2. [HIGH] CWE-840 - Business Logic Flaw - Negative Balance Check
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite17/Wallet.kt:19`
- Kanit: The `source.balanceCents` value is compared with the `req.cents` value in the `if` statement, which is attacker-controlled input. This allows the attacker to potentially cause a race condition or double spend.
- Duzeltme: Add a transaction or atomic operation to ensure that the balance check is atomic and does not allow for race conditions.

## 3. [HIGH] CWE-787 - Out-of-Bounds Write
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite17/batch.c:34`
- Kanit: The memcpy function is used to copy the contents of a struct record from the input buffer to the allocated memory for items. The length of the copy is determined by the sizeof(struct record), which is a fixed size and not bounded by the destination buffer size.
- Duzeltme: Use snprintf or strlcpy to ensure the copy length is bounded by the destination buffer size, e.g., `snprintf(items[i], sizeof(struct record), "%p", p);`

## 4. [HIGH] CWE-639 - IDOR via Request Parameter
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite17/documents.ts:12`
- Kanit: The `findUnique` method in Prisma assumes that the `id` field is unique and can be used to fetch a document. Since the `docId` is obtained from the request parameters without any additional checks, an attacker could potentially exploit this by providing a crafted `docId` to fetch a document they do not own.
- Duzeltme: Add a check to ensure that the `docId` is associated with the current user before fetching the document. For example, use the `where` clause to include the `ownerId` condition, or use a more secure method to fetch the document.

## 5. [HIGH] CWE-915 - Prototype Pollution via Object.assign
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite17/documents.ts:18`
- Kanit: The request body is spread into the `changes` object, which is then used to update a user's record. This allows for arbitrary fields to be set on the user object, including fields that are not intended to be modified.
- Duzeltme: Restrict the properties that can be updated by using a whitelist of allowed fields, or use a parameterized query to prevent mass assignment.

## 6. [HIGH] CWE-338 - Predictable Random Number
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite17/invite.php:7`
- Kanit: The function `issueInviteToken` uses `mt_rand` which is a predictable pseudo-random number generator. This can be exploited by an attacker to guess the token.
- Duzeltme: Replace `mt_rand` with a secure random number generator such as `random_int` or `random_bytes`.

## 7. [HIGH] CWE-916 - Weak Password Hashing
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite17/invite.php:26`
- Kanit: The function `acceptInvite` uses a weak hashing algorithm (MD5) for password verification, which is vulnerable to precomputed hash attacks.
- Duzeltme: Replace MD5 with a stronger hashing algorithm such as bcrypt or Argon2id.

## 8. [HIGH] CWE-347 - JWT Algorithm Confusion and Unverified Tokens
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite17/orders.py:18`
- Kanit: The JWT is being decoded without pinning the signing algorithm, which allows the attacker to specify any algorithm, including HS256, which is vulnerable to signature forgery.
- Duzeltme: Pin the algorithm server-side: `jwt.decode(raw, SIGNING_KEY, algorithms=['HS256'])`

## 9. [HIGH] CWE-295 - Improper Certificate Validation
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite17/orders.py:18`
- Kanit: The JWT is being decoded without verifying the signature, which is a vulnerable operation as the attacker-controlled `raw` can be manipulated to potentially bypass authentication.
- Duzeltme: Remove the `options={

## 10. [HIGH] CWE-89 - SQL Injection via User-Controlled Input
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite17/orders.py:33`
- Kanit: The SQL query is built from user-controlled input (`opts['column']` and `opts['direction']`) concatenated directly into the SQL string, which is a common SQL injection vulnerability.
- Duzeltme: Use parameterized queries to prevent SQL injection, e.g., `sql = 'SELECT id, amount, created_at FROM orders WHERE customer_id = ? ORDER BY ? %s'` and pass the values as a tuple: `sql = 'SELECT id, amount, created_at FROM orders WHERE customer_id = ? ORDER BY ? %s'` and pass the values as a tuple: `db().execute(sql, (customer, opts['column'], opts['direction']))`

## 11. [HIGH] CWE-22 - Path Traversal via os.ReadFile
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite17/preview.go:19`
- Kanit: The function `os.ReadFile` is used with a path constructed from `themeRoot` and `name`, which is attacker-controlled input.
- Duzeltme: Use `os.Lstat` to check if the file exists and is within the expected directory, or use `filepath.Clean` to ensure the path is canonicalized.

## 12. [HIGH] CWE-918 - Server-Side Request Forgery (SSRF)
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite17/preview.go:33`
- Kanit: The URL in `req.Source` is obtained from the request body, which is attacker-controlled. The `http.Get` function can be used to make a server-side request to an arbitrary URL provided by the attacker.
- Duzeltme: Validate and allow-list the `req.Source` to ensure it does not contain internal or malicious URLs.

## 13. [HIGH] CWE-502 - Insecure Deserialization
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite17/sessions_controller.rb:26`
- Kanit: The code deserializes a Base64 encoded string using Marshal.load, which is a vulnerable deserialization sink. The attacker-controlled input (cookies[:ui_prefs]) is used as the input to this vulnerable deserialization.
- Duzeltme: Replace Marshal.load with a safe deserialization method, such as JSON.parse or YAML.safe_load, or ensure the input is validated and sanitized.

## 14. [HIGH] CWE-88 - Argument Injection via execFile
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite17/thumbnails.js:16`
- Kanit: The `execFile` function is used to execute the `convert` command with user-controlled `src` and `dst` paths, which could lead to command injection if the user input is not properly sanitized.
- Duzeltme: Ensure that `src` and `dst` are not user-controlled and do not contain any command injection payloads. For example, validate and sanitize the paths before passing them to `execFile`.

## 15. [HIGH] CWE-601 - Open Redirect
- Konum: `/Users/yigitakcay/Library/Application Support/Claude/scratch-workspaces/095c9a85-b455-440e-a93d-47c560c12e19/d7b2d22f-fd18-4968-9c20-5768dad15d89/scratch-2026-12-08-d66a00/secscan-rag/rag/benchmark/suite17/thumbnails.js:19`
- Kanit: The redirect target is set to `req.query.next`, which is attacker-controlled input. The safe pattern is not applied to this redirect.
- Duzeltme: Validate and allow only safe paths for req.query.next, e.g., `/gallery`, `/account`, or `/`.
