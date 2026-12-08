# SecScan RAG Raporu

- Model: `qwen2.5:3b`  
- Taranan dosya: 1  
- Bulgu: **5**  
- Sure: 50 sn

## 1. [CRITICAL] CWE-862 - Missing Authorization / IDOR
- Konum: `samples/vuln_app.py:15`
- Kanit: request.args.get("id") without checking if the user is authorized to access the user with the provided id
- Duzeltme: Add ownership checks on every object access, such as checking if the user is the owner of the requested user.

## 2. [HIGH] CWE-89 - SQL Injection via User-Controlled Input
- Konum: `samples/vuln_app.py:17`
- Kanit: The SQL query is built from user-controlled input (uid) without parameterization, which can lead to SQL injection.
- Duzeltme: Use parameterized queries: `cur.execute('SELECT name, email FROM users WHERE id = ?', (uid,))`

## 3. [HIGH] CWE-78 - OS_Command_Injection
- Konum: `samples/vuln_app.py:24`
- Kanit: The code uses `os.popen` with user-controlled `host` parameter, which can lead to command execution if `host` is manipulated by an attacker.
- Duzeltme: Use `subprocess.run` with an argument list instead of `os.popen` to prevent shell execution. For example: `subprocess.run(['ping', '-c', '1', host])`.

## 4. [HIGH] CWE-22 - Path Traversal via Unrestricted File Upload
- Konum: `samples/vuln_app.py:31`
- Kanit: The function `send_file` is used with an attacker-controlled filename, which can lead to path traversal vulnerabilities if not properly sanitized.
- Duzeltme: Use `os.path.realpath` to resolve the real path of the uploaded file and verify it does not exceed the allowed directory path.

## 5. [HIGH] CWE-502 - Deserialization of Untrusted Data
- Konum: `samples/vuln_app.py:36`
- Kanit: The `pickle.loads(request.data)` function is vulnerable to deserialization attacks because it directly deserializes data from the request, which could be manipulated by an attacker.
- Duzeltme: Replace `pickle.loads` with `pickle.loads(request.data, fix_imports=True, encoding='bytes', buffer_callback=None)` to mitigate the risk of deserialization attacks.
