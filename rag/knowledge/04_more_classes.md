# More Vulnerability Classes and Language Sinks

## CWE-88: Argument Injection / Option Injection

**What it is:** The program avoids the shell (argument list, `execFile`, `exec.Command(name, args...)`), so classic `;` command injection does not work, but a user value is still passed as a command-line **argument**. If the value starts with `-`, the called tool parses it as an option. Many tools have options that execute commands or write files.

**Vulnerable examples:**
```python
subprocess.run(["git", "clone", repo_url, dest])        # repo_url = "--upload-pack=touch /tmp/pwned"
subprocess.run(["curl", user_url, "-o", out])           # user_url = "-o/var/www/shell.php"
```
```javascript
execFile('tar', ['czf', 'out.tgz', req.body.path]);     // path = "--checkpoint-action=exec=sh evil.sh"
spawn('find', [dir, '-name', req.query.pattern]);
```
```go
exec.Command("ssh", host).Run()                          // host = "-oProxyCommand=..."
```

**Dangerous options:** git `--upload-pack`, `-c core.sshCommand=`; tar `--checkpoint-action=exec=`, `--to-command`; ssh `-oProxyCommand`; curl/wget `-o`, `-O`, `--config`; find `-exec`; zip `-TT`; rsync `-e`; sendmail `-X`.

**Detection hints:** an argument list (no shell) that contains a variable derived from user input, and no `--` separator before it, and no check that the value does not start with `-`.

**Fix:** put `--` before user values (`["git", "clone", "--", url, dest]`), validate with an allow-list (e.g. URL must start with `https://`), reject values starting with `-`.

## CWE-98 / CWE-73: PHP File Inclusion (LFI / RFI)

**Vulnerable examples:**
```php
include $_GET['page'] . '.php';                         // page=../../../../etc/passwd%00 or php://filter/...
require_once("templates/" . $_REQUEST['tpl']);
include __DIR__ . '/pages/' . $page . '.php';           // $page from $_GET -> ../ traversal, php://filter, log poisoning
```

**Detection hints:** `include`, `include_once`, `require`, `require_once` whose path contains a variable that comes from `$_GET`, `$_POST`, `$_REQUEST`, `$_COOKIE`, or any user input. Prefix directories and suffixes like `.php` do not make it safe.

**Fix:** map the user value to a fixed allow-list: `$pages = ['home' => 'home.php']; include $pages[$p] ?? 'home.php';`

## CWE-347: JWT Algorithm Confusion and Unverified Tokens

**Vulnerable examples:**
```python
header = jwt.get_unverified_header(token)
jwt.decode(token, PUBLIC_KEY, algorithms=[header["alg"]])   # attacker picks HS256, signs with the PUBLIC key as HMAC secret
jwt.decode(token, options={"verify_signature": False})
```
```javascript
const claims = jwt.decode(token);                           // decode() never checks the signature
jwt.verify(token, publicKey);                               // old libs: no algorithms list -> HS256/RS256 confusion
```

**Detection hints:** the allowed algorithm list is taken from the token itself; `decode` used where `verify` is needed; no `algorithms=[...]` pinning; `none` allowed; claims (role, sub) trusted from an unverified token.

**Fix:** pin the algorithm server-side: `jwt.decode(token, key, algorithms=["RS256"])`; use `jwt.verify` with `{ algorithms: ['RS256'] }`.

## CWE-79 in Server-Side Languages: HTML Built by String Concatenation

**Vulnerable examples:**
```php
echo '<div>' . $row['body'] . '</div>';                  // stored XSS: body written by another user
echo "Hello " . $_GET['name'];
```
```java
resp.getWriter().println("<h1>Hello " + name + "</h1>");  // name from request or from parsed XML/JSON
```
```javascript
res.send(`<p>${req.query.q}</p>`);
```
```go
fmt.Fprintf(w, "<p>%s</p>", r.URL.Query().Get("q"))       // text/template or fmt does not escape
```

**Detection hints:** HTML markup concatenated with a variable that comes from the request, a database row, a file, or a parsed document. Data from the database is attacker-controlled if users wrote it (stored XSS).

**Fix:** `htmlspecialchars($x, ENT_QUOTES)`, OWASP Java Encoder, `html/template` in Go, auto-escaping templates.

## CWE-840: Business Logic: Negative and Boundary Values

**Vulnerable examples:**
```python
amount = float(request.json["amount"])
if amount > balance:                    # amount = -500 passes and moves money the wrong way
    return error
debit(sender, amount); credit(receiver, amount)

qty = int(request.form["qty"]); total = qty * price   # qty = -3 -> negative total / refund
```

**Detection hints:** numbers from the client (amount, quantity, price, discount, count, days) that are only checked against an upper bound; no `> 0` check; float used for money; balance checked and updated in separate statements without a transaction or row lock (race / double spend, CWE-362).

**Fix:** validate `0 < amount <= limit`, use integer cents or Decimal, do check-and-update atomically (`UPDATE ... SET balance = balance - ? WHERE id = ? AND balance >= ?`).

## CWE-191: Integer Underflow in Length Arithmetic

**Vulnerable example:**
```c
uint16_t len = read_u16(p);           // total length including a 4-byte header
uint16_t body = len - 4;              // len < 4 -> body wraps to ~65533
uint8_t *b = malloc(body);
memcpy(b, p + 4, len);                // also copies len, not body: always 4 bytes too many
```

**Detection hints:** subtraction of a header size, offset or 1 from a length that comes from input, without first checking `len >= header`; the size used for allocation differs from the size used for the copy; length never compared to the real input size.

## CWE-943: NoSQL Injection (MongoDB operator injection)
Pattern: a JSON request body is placed directly inside a query object.
`users.findOne({ username: req.body.username, password: req.body.password })`
An attacker sends `{"username":"admin","password":{"$ne":null}}`; the object becomes a
`$ne` operator and the password check is bypassed. Also `$gt`, `$regex`, `$where` (code execution).
Vulnerable when: a `req.body/query/params` value reaches `find/findOne/update/delete` without a type check.
Safe when: the value is cast with `String(...)`/`Number(...)`, validated with a schema
(joi/zod/express-validator), or the driver uses `sanitizeFilter` / mongo-sanitize.
Fix: cast to string, reject objects, compare password hashes in code (bcrypt.compare) not in the query.

## CWE-1284 / CWE-1285: Unchecked Size, Count or Index from Input
A number taken from the request or a packet (count, length, max_bytes, index, slot) is used
without an upper AND lower bound: huge allocations (memory DoS, CWE-789/770), negative sizes,
or out-of-bounds indexes (CWE-129/125). In Rust, `get_unchecked`, `from_raw_parts` and
pointer `add` inside `unsafe` skip the bounds check that normal indexing does.
Look for: `pkt[0] | pkt[1] << 8` → used as `arr[idx]`; `u16::from_be_bytes(..)` → `buf[3..3+len]`.
Fix: compare against the real container size (`idx < players.size()`, `3 + len <= buf.len()`),
clamp with min/max, use checked `.get()`.

## Language Sink Cheat-Sheet

| Class | Go | Java | PHP | JavaScript / Node |
|---|---|---|---|---|
| Command (CWE-78) | `exec.Command("sh","-c", x)` | `Runtime.exec(str)`, `ProcessBuilder("sh","-c",x)` | `system`, `exec`, `shell_exec`, backticks | `exec`, `execSync`, `spawn(..., {shell:true})` |
| Argument (CWE-88) | `exec.Command(tool, userArg)` | `ProcessBuilder(tool, userArg)` | `escapeshellcmd` (does not stop options) | `execFile(tool, [userArg])` |
| Path (CWE-22) | `os.Open(filepath.Join(base, x))`, `http.ServeFile` | `new File(base, x)`, `Paths.get(base, x)` | `fopen`, `file_get_contents`, `include` | `fs.readFile(path.join(base, x))`, `res.sendFile` |
| SQL (CWE-89) | `db.Query("..." + x)`, `fmt.Sprintf` into a query | `Statement.executeQuery("..." + x)` | `mysqli_query`, `$pdo->query("..." . $x)`, `sprintf` | template literals into `query()` |
| SSRF (CWE-918) | `http.Get(x)` | `new URL(x).openStream()`, `HttpClient` | `file_get_contents($url)`, `curl_exec` | `fetch(x)`, `axios.get(x)` |
| Deserialization (CWE-502) | `gob` from untrusted peers | `ObjectInputStream.readObject()` | `unserialize()` | `node-serialize`, `vm` |
| XXE (CWE-611) | (encoding/xml is safe) | `DocumentBuilderFactory` without `disallow-doctype-decl` | `LIBXML_NOENT` | `libxmljs` with `noent: true` |
| XSS (CWE-79) | `text/template`, `fmt.Fprintf(w, html)` | `getWriter().print(html + x)` | `echo $x` | `res.send(html + x)`, `innerHTML` |
