# Safe vs Vulnerable: Decision Checklists

## CWE-89: SQL Injection — safe vs vulnerable

VULNERABLE:
- py: `cur.execute(f"SELECT * FROM u WHERE id={uid}")`
- java: `st.executeQuery("SELECT * FROM u WHERE name='" + name + "'")`
- php: `$db->query("SELECT * FROM u ORDER BY " . $_GET['sort'])`

SAFE:
- py: `cur.execute("SELECT * FROM u WHERE id=%s", (uid,))`
- java: `ps = c.prepareStatement("SELECT * FROM u WHERE name=?"); ps.setString(1, name)`
- php: `$col = in_array($_GET['sort'], ['name','date'], true) ? $_GET['sort'] : 'name';`

DECIDE:
- SAFE only if the value is bound as a parameter (?, %s, :name, $1) and NOT concatenated/formatted into the SQL string; otherwise VULNERABLE.
- Identifiers (ORDER BY, table, column) cannot be bound: SAFE only if checked against a fixed allow-list.
- FAKE: prepareStatement/execute called on a string that was already built with + or f-string — still VULNERABLE.
- FAKE: escaping quotes (replace("'", "''"), addslashes) with numeric context `WHERE id=` + x — still VULNERABLE.
- int(uid) / (int)$id / parseInt checked for NaN before concatenation makes a numeric value SAFE.

## CWE-78 / CWE-77: OS Command Injection — safe vs vulnerable

VULNERABLE:
- py: `os.system("ping -c1 " + host)` / `subprocess.run(cmd_str, shell=True)`
- js: `child_process.exec("convert " + req.query.f + " out.png")`
- php: `system("nslookup " . $_GET['h']);`

SAFE:
- py: `subprocess.run(["ping", "-c1", "--", host])`
- js: `child_process.execFile("convert", ["--", f, "out.png"])`
- php: `system("nslookup " . escapeshellarg($_GET['h']));`

DECIDE:
- SAFE only if the program and arguments are passed as a list/array with no shell (shell=False, execFile, exec.Command(name, args...), ProcessBuilder(list)); otherwise VULNERABLE.
- A string through a shell (system, popen, exec, backticks, shell=True, `sh -c`, Runtime.exec("sh -c ...")) with user data is VULNERABLE unless every user part is escapeshellarg / shlex.quote'd.
- FAKE: escapeshellcmd (still allows extra args), blacklisting `;` and `|` only (`$()`, backticks, newline remain), quoting with "..." in the format string.
- A list form is still CWE-88 if the user value may start with "-".

## CWE-88: Argument / Option Injection — safe vs vulnerable

VULNERABLE:
- py: `subprocess.run(["git", "clone", url, dest])`  (url = "--upload-pack=sh x")
- js: `execFile("tar", ["czf", "o.tgz", req.body.path])`
- go: `exec.Command("ssh", host).Run()`  (host = "-oProxyCommand=...")

SAFE:
- py: `subprocess.run(["git", "clone", "--", url, dest])`
- js: `if (p.startsWith("-")) throw Error(); execFile("tar", ["czf", "o.tgz", "--", p])`
- go: `if strings.HasPrefix(host, "-") { return err }; exec.Command("ssh", "--", host)`

DECIDE:
- SAFE only if a `--` separator precedes the user value OR the value is rejected when it starts with "-" OR it matches a strict allow-list regex like `^https://`; otherwise VULNERABLE.
- shell=False / execFile does NOT protect against this class.
- FAKE: checking `if url:` or a length check; checking a trimmed copy but passing the untrimmed value.
- FAKE: `--` placed AFTER the user value.

## CWE-22: Path Traversal (incl. archive extraction) — safe vs vulnerable

VULNERABLE:
- py: `open(os.path.join(BASE, name))` with only `if '..' not in name`
- js: `res.sendFile(path.join(__dirname, "up", req.query.f))`
- py: `zipfile.ZipFile(z).extractall(dst)` / `tarfile.open(t).extractall(dst)` on uploaded archives
- java: `new File(dir, entry.getName())` in a ZipInputStream loop

SAFE:
- py: `p = os.path.realpath(os.path.join(BASE, name)); if not p.startswith(BASE_REAL + os.sep): abort()`
- js: `p = path.resolve(ROOT, f); if (!p.startsWith(ROOT + path.sep)) return 403`
- py: `tar.extractall(dst, filter="data")`; java: `f.getCanonicalPath().startsWith(dirCanon + File.separator)`

DECIDE:
- SAFE only if the FINAL path is canonicalised (realpath/resolve/getCanonicalPath) and checked to stay inside the base dir, or name is basename/allow-listed; otherwise VULNERABLE.
- FAKE: `'..' not in name` — os.path.join(BASE, "/etc/passwd") drops BASE (absolute path wins).
- FAKE: startsWith(BASE) without trailing separator ("/data2" passes "/data"); replace("../","") once ("....//").
- FAKE: checking normalized copy but opening the raw variable.

## CWE-918: Server-Side Request Forgery — safe vs vulnerable

VULNERABLE:
- py: `requests.get(request.args["url"])`
- js: `if (u.startsWith("https://api.trusted.com")) await fetch(u)`
- go: `http.Get(user.WebhookURL)`  (URL saved earlier by user, fetched later by a job)

SAFE:
- py: `h = urlparse(u).hostname; if h not in {"api.trusted.com"}: abort(); requests.get(u, allow_redirects=False)`
- js: `const h = new URL(u).hostname; if (!ALLOWED.has(h)) throw 400`
- go: resolve host, reject private/loopback/169.254.x IPs, dial that IP; re-check on every redirect

DECIDE:
- SAFE only if the parsed hostname is compared for EXACT equality against an allow-list (or URL is built from a fixed base + validated path id); otherwise VULNERABLE.
- FAKE: startswith("https://trusted.com") allows trusted.com.evil.io and trusted.com@evil.io; `"trusted" in url`; endswith("trusted.com") allows eviltrusted.com.
- FAKE: blocking the string "localhost"/"127.0.0.1" only (0x7f000001, [::1], DNS rebinding, redirects still work).
- Stored URLs (webhooks, avatars, feeds) fetched later are still attacker-controlled.

## CWE-601: Open Redirect — safe vs vulnerable

VULNERABLE:
- py: `return redirect(request.args.get("next"))`
- js: `if (n.startsWith("/")) res.redirect(n)`   (n = "//evil.com" or "/\evil.com")
- php: `header("Location: " . $_GET['url']);`

SAFE:
- py: `n = request.args.get("next", "/"); if urlparse(n).netloc or not n.startswith("/") or n.startswith("//"): n = "/"`
- js: `const u = new URL(n, BASE); if (u.origin !== BASE) n = "/"; res.redirect(u.pathname)`
- php: `$u = in_array($_GET['url'], $ALLOWED, true) ? $_GET['url'] : '/';`

DECIDE:
- SAFE only if the target is a fixed allow-list entry, or a relative path that starts with "/" AND not "//" or "/\", or its parsed origin equals our origin; otherwise VULNERABLE.
- FAKE: startsWith("/") alone (allows //evil.com); startswith("https://our.com") (allows our.com.evil.io); `"our.com" in url`.
- FAKE: checking the decoded value but redirecting to the raw parameter.
- Redirect to a constant or a server-built route (url_for, reverse) is SAFE.

## CWE-79: Cross-Site Scripting — safe vs vulnerable

VULNERABLE:
- py: `return f"<p>Hello {request.args['n']}</p>"` / `Markup(user)` / jinja `{{ x|safe }}` / `autoescape=False`
- js: `el.innerHTML = location.hash.slice(1)` / React `dangerouslySetInnerHTML={{__html: c}}`
- go: `template.HTML(r.FormValue("b"))`; ruby: `raw(params[:b])`, `.html_safe`; php: `echo $_GET['q'];`

SAFE:
- py: `render_template("p.html", n=n)` with autoescape on; `html.escape(n)` before building HTML
- js: `el.textContent = v`; React `{c}`
- go: html/template with plain string; ruby `<%= params[:b] %>`; php `echo htmlspecialchars($q, ENT_QUOTES, 'UTF-8');`

DECIDE:
- SAFE only if the value is escaped for the exact output context (HTML body, attribute with quotes, JS, URL) right before output; otherwise VULNERABLE.
- FAKE: htmlspecialchars inside a <script> block or an unquoted attribute; HTML-escape inside href (javascript: URL still runs).
- FAKE: any explicit bypass: |safe, Markup, mark_safe, raw, html_safe, template.HTML, v-html, autoescape off, text/template.
- FAKE: escaping one variable, then outputting a different unescaped one.

## CWE-94 / CWE-95 / CWE-1336: Code and Template Injection — safe vs vulnerable

VULNERABLE:
- py: `eval(expr, {"__builtins__": {}})` / `render_template_string("Hi " + name)` / `user_tpl.format(user=u)`
- js: `new Function("return " + q)()` / `vm.runInNewContext(code)` / `ejs.render(req.body.tpl)`
- php: `eval('$x=' . $_GET['v'] . ';');`; java: `SpelExpressionParser().parseExpression(s).getValue()`

SAFE:
- py: `ast.literal_eval(expr)` / `render_template_string("Hi {{n}}", n=name)`; template text is a constant
- js: `JSON.parse(q)`; a fixed dispatch table `OPS[name](a, b)`
- php: `$x = (int)$_GET['v'];`

DECIDE:
- SAFE only if user data is passed as DATA (a variable/context value) to a fixed code or template string; otherwise VULNERABLE.
- FAKE: eval with empty __builtins__ (escape via ().__class__.__mro__); node `vm` module is NOT a sandbox (this.constructor.constructor).
- FAKE: Python str.format on a user-supplied format string: "{user.__init__.__globals__}" leaks secrets.
- FAKE: regex blocklist of "import"/"__" before eval.

## CWE-502: Insecure Deserialization — safe vs vulnerable

VULNERABLE:
- py: `pickle.loads(data)` / `joblib.load(f)` / `torch.load(f)` / `pd.read_pickle` / `yaml.load(s, Loader=yaml.Loader)` / `jsonpickle.decode`
- java: `new ObjectInputStream(in).readObject()`; ruby: `Marshal.load(b)` / `YAML.unsafe_load`
- c#: `new BinaryFormatter().Deserialize(s)` / Json.NET `TypeNameHandling.All`; php: `unserialize($_COOKIE['c'])`

SAFE:
- py: `json.loads(data)` / `yaml.safe_load(s)` / `torch.load(f, weights_only=True)`
- java: Jackson to a fixed class, or ObjectInputFilter allow-list; ruby: `JSON.parse(b)` / `YAML.safe_load`
- c#: `System.Text.Json.JsonSerializer.Deserialize<Dto>(s)`; php: `json_decode($c, true)`

DECIDE:
- SAFE only if a data-only format (JSON, safe_load) or a strict class allow-list is used; otherwise VULNERABLE when bytes come from request, cookie, upload, socket, cache or queue.
- FAKE: base64-decoding or decompressing first; an HMAC check whose key is hard-coded or compared after loading.
- FAKE: try/except around pickle.loads; checking file extension (.pkl, .model) before loading.

## CWE-611: XML External Entity (XXE) — safe vs vulnerable

VULNERABLE:
- java: `DocumentBuilderFactory.newInstance().newDocumentBuilder().parse(in)` (defaults)
- c#: `new XmlDocument{XmlResolver = new XmlUrlResolver()}.LoadXml(x)` / `DtdProcessing.Parse`
- py: `lxml.etree.fromstring(x, etree.XMLParser(resolve_entities=True, no_network=False))`; php: `LIBXML_NOENT`

SAFE:
- java: `dbf.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true)` before newDocumentBuilder
- c#: `new XmlReaderSettings{DtdProcessing = DtdProcessing.Prohibit, XmlResolver = null}` (.NET 4.5.2+ XmlDocument default is safe)
- py: `defusedxml.ElementTree.fromstring(x)` / `etree.XMLParser(resolve_entities=False)`

DECIDE:
- SAFE only if DOCTYPE/external entities are disabled on the SAME factory/parser instance that parses the input; otherwise VULNERABLE for Java DocumentBuilder, SAXParser, XMLInputFactory, TransformerFactory.
- FAKE: setting the feature on a different factory, or after newDocumentBuilder() was already created.
- FAKE: setExpandEntityReferences(false) alone; validating the root tag name.
- Python stdlib xml.etree is safe from external entities (not from billion laughs).

## CWE-347: JWT Signature / Algorithm Verification — safe vs vulnerable

VULNERABLE:
- py: `jwt.decode(t, options={"verify_signature": False})` / `jwt.decode(t, key)` with no algorithms= (old PyJWT)
- js: `jwt.decode(token)` used for auth / `jwt.verify(t, key)` where key is RSA public key and algorithms not set
- go: `jwt.Parse(t, func(t *jwt.Token)(any,error){ return keys[t.Header["kid"].(string)], nil })` without method check

SAFE:
- py: `jwt.decode(t, key, algorithms=["RS256"])`
- js: `jwt.verify(token, pub, { algorithms: ["RS256"] })`
- go: `if _, ok := t.Method.(*jwt.SigningMethodRSA); !ok { return nil, errBad }; return pub, nil`

DECIDE:
- SAFE only if the signature is verified with a server-side key AND the algorithm is pinned to an explicit list; otherwise VULNERABLE.
- FAKE: decode()/parse-unverified then reading claims["sub"] or role; checking exp but not signature.
- FAKE: key or jku/x5u URL taken from the token header; kid used in a file path or SQL; accepting alg "none".
- FAKE: algorithms list containing both HS256 and RS256 with the same public key (key confusion).

## CWE-862 / CWE-639: Missing Authorization / IDOR — safe vs vulnerable

VULNERABLE:
- py: `doc = Doc.query.get(request.args["id"]); return doc.body`  (only @login_required)
- js: `app.delete("/api/inv/:id", auth, (q,r) => Inv.deleteOne({_id: q.params.id}))`
- java: `repo.findById(id)` in updateOrder() while getOrder() checks `o.getOwner().equals(user)`

SAFE:
- py: `doc = Doc.query.filter_by(id=i, owner_id=current_user.id).first_or_404()`
- js: `Inv.deleteOne({_id: q.params.id, owner: q.user.id})`
- java: `if (!o.getOwner().equals(user) && !user.isAdmin()) throw new AccessDenied();`

DECIDE:
- SAFE only if the object lookup or a check right after it ties the object to the current user/tenant/role (owner_id = session user); otherwise VULNERABLE.
- Authentication (login_required, auth middleware) is NOT authorization.
- Check EVERY handler: if get/view checks ownership but update/delete/export sibling does not, the sibling is VULNERABLE.
- FAKE: user id taken from the request body/query (`user_id=req.body.uid`) instead of the session; hiding the button in the UI; unguessable-looking but sequential ids.

## CWE-915 / CWE-1321: Mass Assignment and Prototype Pollution — safe vs vulnerable

VULNERABLE:
- py: `for k, v in request.json.items(): setattr(user, k, v)`
- ruby: `User.update(params[:user])` / `params.permit!`; js: `Object.assign(user, req.body)`
- js: `function merge(t, s){ for (k in s) typeof s[k]=="object" ? merge(t[k]??={}, s[k]) : t[k]=s[k] }`; `_.merge({}, req.body)` (old lodash); `obj[a][b] = v` with user a, b

SAFE:
- py: `for k in ("name", "email"): setattr(user, k, data[k])`
- ruby: `User.update(params.require(:user).permit(:name, :email))`; js: `const {name, email} = req.body`
- js: `if (k === "__proto__" || k === "constructor" || k === "prototype") continue;` / `Object.create(null)` / Map

DECIDE:
- SAFE only if fields are copied from an explicit allow-list (DTO, permit, pick); otherwise VULNERABLE when the model has role/is_admin/balance/owner fields.
- Recursive merge / deep set / path-based assign with user keys is VULNERABLE unless __proto__, constructor and prototype are rejected.
- FAKE: blocking only "__proto__" (constructor.prototype still works); a denylist of "role" only (isAdmin, admin remain).

## CWE-362 / CWE-367: Race Condition / Check-then-Act — safe vs vulnerable

VULNERABLE:
- py: `if acct.balance >= amt: acct.balance -= amt; db.commit()`  (two parallel requests)
- go: `if _, ok := cache[k]; !ok { cache[k] = v }`  (map shared between goroutines, no lock)
- c: `if (access(path, W_OK) == 0) fd = open(path, O_WRONLY);`; js: `if (!await Coupon.used(c)) await redeem(c)`

SAFE:
- py: `UPDATE acct SET bal = bal - %s WHERE id=%s AND bal >= %s` then check rowcount; or SELECT ... FOR UPDATE in a transaction
- go: `mu.Lock(); defer mu.Unlock()` around the check AND the write / sync.Map.LoadOrStore
- c: `fd = open(path, O_WRONLY | O_NOFOLLOW)` then `fstat(fd)`; js: unique index + atomic findOneAndUpdate({used:false})

DECIDE:
- SAFE only if check and update happen atomically (one SQL statement, row lock, mutex covering both, unique constraint); otherwise VULNERABLE.
- FAKE: a lock that covers only the write, not the read/check; a transaction at default isolation without FOR UPDATE.
- FAKE: checking file permissions by path, then opening by path (TOCTOU).

## CWE-787 / CWE-120: Buffer Overflow (C) — safe vs vulnerable

VULNERABLE:
- `char b[64]; strcpy(b, argv[1]);` / `sprintf(b, "%s", name);` / `gets(b);`
- `memcpy(b, pkt->data, pkt->len);`  (len from packet, no check)
- `strncpy(b, s, strlen(s));` / `for (i = 0; i <= n; i++) b[i] = s[i];`

SAFE:
- `snprintf(b, sizeof b, "%s", name);` / `fgets(b, sizeof b, stdin);`
- `if (pkt->len > sizeof b) return -1; memcpy(b, pkt->data, pkt->len);`
- `strncpy(b, s, sizeof b - 1); b[sizeof b - 1] = 0;` / `for (i = 0; i < n && i < sizeof b; i++)`

DECIDE:
- SAFE only if the copy length is bounded by the DESTINATION size (sizeof dst or its allocated size) and that check is on the same length variable used in the copy; otherwise VULNERABLE.
- FAKE: bound uses source length (strlen(src), pkt->len) instead of destination size.
- FAKE: sizeof(ptr) on a char* parameter (gives 8, not the buffer size); check with `<=` that allows one extra byte; signed len checked `< MAX` but negative.
- strcpy of a string LITERAL that fits is SAFE.

## CWE-190 / CWE-191 / CWE-197: Integer Overflow, Underflow, Truncation (C) — safe vs vulnerable

VULNERABLE:
- `buf = malloc(count * sizeof(item));`  (count from input: multiplication wraps)
- `size_t n = hdr_len - 4; memcpy(dst, p + 4, n);`  (hdr_len < 4 wraps to huge)
- `unsigned short l = strlen(s); char *d = malloc(l + 1); strcpy(d, s);`  (truncation)

SAFE:
- `if (count > SIZE_MAX / sizeof(item)) return -1;` or `calloc(count, sizeof(item))`
- `if (hdr_len < 4) return -1; size_t n = hdr_len - 4;`
- `size_t l = strlen(s);` same width for allocation and copy

DECIDE:
- SAFE only if the arithmetic is range-checked BEFORE it is computed (a/b division test, a < b test before a - b, __builtin_mul_overflow); otherwise VULNERABLE when the result sizes an allocation, copy or index.
- FAKE: checking the result after it wrapped (`if (count*sz < count*sz)`, `if (n > 0)` on size_t).
- FAKE: storing a size_t or long into int/short/uint16 before the check (truncation, CWE-197); signed int compared with a limit but negative.

## CWE-125 / CWE-129: Out-of-bounds Read / Unchecked Index — safe vs vulnerable

VULNERABLE:
- c: `return table[idx];` with `if (idx < N)` and `int idx` (negative passes)
- c: `char c = buf[i]; return map[c];`  (signed char >= 0x80 gives negative index)
- c: `x = arr[h % N];` with `int h` (negative % gives negative); `memcpy(out, pkt + off, len)` with off/len unchecked

SAFE:
- c: `if (idx < 0 || idx >= N) return -1; return table[idx];` or `size_t idx`
- c: `return map[(unsigned char)c];`
- c: `x = arr[(unsigned)h % N];`; `if (off > pkt_len || len > pkt_len - off) return -1;`

DECIDE:
- SAFE only if the index is checked for BOTH lower (>= 0) and upper (< length) bounds, or is unsigned and < length; otherwise VULNERABLE.
- FAKE: upper-bound check only on a signed int; `<=` length (off by one); checking against a constant different from the real array size.
- FAKE: `off + len <= total` (can overflow); check uses the claimed length from the packet, not the received byte count.

## CWE-416 / CWE-415: Use-After-Free / Double Free — safe vs vulnerable

VULNERABLE:
- `free(p); ... log("%s", p->name);`  / `free(p); if (err) free(p);`
- `destroy(s);  /* calls free(s->buf) */  use(s->buf);`  (freed inside a callee)
- `q = realloc(p, n); if (q) memcpy(p, src, n);`  (p is stale after realloc moved it)

SAFE:
- `log("%s", p->name); free(p); p = NULL;`
- `destroy(s); s->buf = NULL;` and no later use; or use before destroy
- `q = realloc(p, n); if (!q) { free(p); return -1; } p = q;`

DECIDE:
- A free() alone is NOT a bug. VULNERABLE only if the same pointer (or an alias/struct field) is read, written or freed again AFTER the free on some path.
- SAFE only if every path after the free sets the pointer to NULL or returns without touching it.
- Check callees: a function named close/destroy/release/cleanup/unref may free its argument; later use is VULNERABLE.
- FAKE: setting a local copy to NULL while another alias still points to freed memory; error path frees, then common cleanup frees again.

## CWE-134: Format String — safe vs vulnerable

VULNERABLE:
- c: `printf(user);` / `fprintf(log, msg);` / `syslog(LOG_ERR, buf);` / `snprintf(o, sz, name);`
- c: `char fmt[64]; sprintf(fmt, "Hello %s", name); printf(fmt);`  (user data inside a format)
- py: `log.info(user_fmt % args)` with user_fmt from input (crash/info only)

SAFE:
- c: `printf("%s", user);` / `fprintf(log, "%s", msg);` / `syslog(LOG_ERR, "%s", buf);`
- c: `printf("Hello %s", name);`
- py: `log.info("%s", user_value)`

DECIDE:
- SAFE only if the FORMAT argument (first argument of printf/syslog, second of fprintf/snprintf-like after size) is a string literal; otherwise VULNERABLE if it contains attacker data.
- User data in the later variadic arguments is SAFE.
- FAKE: format argument is a variable that was built by sprintf/strcat from user input; a "const char *" variable is not a literal.
- puts(user) / fputs(user, f) are SAFE (no format parsing).

## CWE-327 / CWE-329 / CWE-338 / CWE-916: Crypto Misuse — safe vs vulnerable

VULNERABLE:
- py: `AES.new(k, AES.MODE_ECB)` / `AES.new(k, AES.MODE_CBC, iv=b"0"*16)`; java: `Cipher.getInstance("AES")` (= ECB)
- js: `token = Math.random().toString(36)`; py: `random.choice(...)` for reset tokens / session ids
- php: `md5($pw)` / py: `hashlib.sha256(pw).hexdigest()` for passwords; go: `math/rand` for keys

SAFE:
- py: `AESGCM(k).encrypt(os.urandom(12), data, None)`; java: `Cipher.getInstance("AES/GCM/NoPadding")` with a fresh random IV
- js: `crypto.randomBytes(32).toString("hex")`; py: `secrets.token_urlsafe(32)`; go: `crypto/rand`
- php: `password_hash($pw, PASSWORD_DEFAULT)`; py: `bcrypt.hashpw(pw, bcrypt.gensalt())` / argon2 / scrypt / PBKDF2 >= 100k iters

DECIDE:
- SAFE only if mode is authenticated (GCM/ChaCha20-Poly1305) or CBC+HMAC with a RANDOM IV generated per message; otherwise VULNERABLE.
- Security tokens SAFE only from a CSPRNG (secrets, crypto.randomBytes, SecureRandom, crypto/rand).
- Passwords SAFE only with bcrypt/scrypt/argon2/PBKDF2; FAKE: sha256 + salt, md5 twice.
- FAKE: IV/nonce constant, derived from the key, or a counter reused across keys; seeded random with time.

## CWE-798: Hard-coded Secrets — safe vs vulnerable

VULNERABLE:
- py: `API_KEY = "sk_live_51H..."` / `jwt.encode(p, "secret123")`
- java: `DriverManager.getConnection(url, "admin", "P@ssw0rd")`
- js: `const secret = process.env.JWT_SECRET || "changeme"`; c: `if (!strcmp(pw, "backdoor42")) admin = 1;`

SAFE:
- py: `API_KEY = os.environ["API_KEY"]`
- java: password from a vault / env / config file outside the repo
- js: `const secret = process.env.JWT_SECRET; if (!secret) throw new Error("missing")`

DECIDE:
- SAFE only if the secret value comes from env, a secret manager or an untracked config at runtime with NO literal fallback; otherwise VULNERABLE.
- FAKE: env lookup with a hard-coded default (`getenv("K", "dev-key")`, `|| "changeme"`) — the default is used in production.
- FAKE: base64 or XOR "obfuscated" literal.
- NOT a secret: placeholders like "", "<your-key>", "xxx", test fixtures in test files, public keys, key names.

## CWE-697: PHP Loose Comparison / strcmp on Arrays — safe vs vulnerable

VULNERABLE:
- php: `if ($_POST['token'] == $stored)`  ("0e123" == "0e456" is true; 0 == "abc" true in PHP < 8)
- php: `if (strcmp($_GET['pw'], $pw) == 0)`  (pw[]=x makes strcmp return NULL, NULL == 0 is true)
- php: `if (md5($a) == md5($b))` / `in_array($role, ['admin'])` / `switch($id)` on mixed types

SAFE:
- php: `if (hash_equals($stored, (string)$_POST['token']))`
- php: `if (is_string($_GET['pw']) && hash_equals($pw, $_GET['pw']))`
- php: `if (md5($a) === md5($b))` / `in_array($role, ['admin'], true)`

DECIDE:
- SAFE only if security comparisons use === / !== / hash_equals / in_array(..., true) AND the input is checked to be a string; otherwise VULNERABLE.
- FAKE: `strcmp(...) == 0` or `!strcmp(...)` on request input (arrays bypass it).
- FAKE: casting only one side; comparing hashes with == (magic "0e" hashes).
- JS `==` on tokens is similar: prefer === and crypto.timingSafeEqual.

## CWE-1333: ReDoS (Regular Expression Denial of Service) — safe vs vulnerable

VULNERABLE:
- py: `re.match(r"^(a+)+$", s)` / `re.match(r"^([a-z0-9]+\.)*[a-z]+$", host)`
- js: `/^(\w+\s?)*$/.test(req.body.q)` / `new RegExp(req.query.pattern)`
- java: `Pattern.compile("(.*a){12}").matcher(s)`; py: `re.search(user_regex, text)`

SAFE:
- py: `re.match(r"^a+$", s)` / limit length first: `if len(host) > 253: abort()`
- js: `/^[\w\s]*$/.test(q)` / `new RegExp(escapeRegExp(q))` / RE2: `new RE2(p)`
- go: regexp package (RE2, linear time) is SAFE; java: input length cap + no nested quantifiers

DECIDE:
- SAFE only if the regex has no nested or overlapping quantifiers ((a+)+, (a|a)*, (\w+\s?)*, (.*x){n}) OR runs on a linear engine (RE2, Go regexp, Rust regex) OR input length is capped small; otherwise VULNERABLE on attacker input.
- A regex BUILT from user input is VULNERABLE unless escaped (re.escape, escapeRegExp, Pattern.quote).
- FAKE: a timeout only in the client; length check applied after the match.
