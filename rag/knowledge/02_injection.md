# Injection Vulnerabilities (all languages)

General rule: untrusted **source** (HTTP params, headers, cookies, body, files, env, CLI args, database rows written by users, message queues) reaches a dangerous **sink** (interpreter, shell, file system, HTML output) without validation, escaping or parameterization. String concatenation, f-strings, template literals, `%` formatting and `.format()` into a sink are the key smell.

## CWE-89: SQL Injection

**Vulnerable examples:**
```python
cur.execute("SELECT * FROM users WHERE name = '%s'" % name)
cur.execute(f"SELECT * FROM users WHERE id = {request.args['id']}")
db.execute("DELETE FROM t WHERE id=" + str(item_id))
```
```javascript
db.query(`SELECT * FROM users WHERE email = '${req.body.email}'`);
```
```php
$r = mysqli_query($conn, "SELECT * FROM users WHERE id = " . $_GET['id']);
```
```java
stmt.executeQuery("SELECT * FROM users WHERE name='" + name + "'");
```

**Detection hints:** SQL keywords (`SELECT`, `INSERT`, `UPDATE`, `DELETE`, `WHERE`, `ORDER BY`) inside a string that is built with user data; ORM raw methods (`raw()`, `extra()`, `text()`, `sequelize.query`, `knex.raw`) with concatenation; `ORDER BY` / table names from input (cannot be parameterized, must be allow-listed); second-order injection where stored data is later concatenated.

**Fix:** parameterized queries (`cur.execute("... WHERE id = %s", (id,))`, `?` placeholders, `PreparedStatement`), allow-lists for identifiers.

## CWE-78: OS Command Injection

**Vulnerable examples:**
```python
os.system("ping -c 1 " + host)
subprocess.run(f"convert {filename} out.png", shell=True)
subprocess.Popen("tar xf " + archive, shell=True)
```
```javascript
const { exec } = require('child_process');
exec('nslookup ' + req.query.domain);
```
```php
system("ls " . $_GET['dir']);   shell_exec("whois $domain");
```
```c
char cmd[256]; snprintf(cmd, sizeof cmd, "grep %s log.txt", user); system(cmd);
```

**Detection hints:** `os.system`, `os.popen`, `subprocess.*(..., shell=True)`, `commands.getoutput`, `exec`/`execSync` in Node, `system`/`popen` in C, `Runtime.exec` with a single concatenated string, PHP `system`/`exec`/`passthru`/`shell_exec`/backticks. Any user data in the command string is a finding. Also argument injection: user value starting with `-` passed to `git`, `tar`, `curl`, `find -exec`.

**Fix:** pass an argument list without a shell (`subprocess.run(["ping", "-c", "1", host])`), validate against an allow-list, use `--` to end options.

## CWE-94 / CWE-95: Code Injection (eval)

**Vulnerable examples:**
```python
result = eval(request.args.get("expr"))
exec(user_code)
```
```javascript
const fn = new Function("return " + req.body.formula);
setTimeout(userString, 100);
vm.runInThisContext(code);
```
```php
eval('$x = ' . $_POST['v'] . ';');
preg_replace('/.*/e', $_GET['r'], $s);   // /e modifier
```

**Detection hints:** `eval`, `exec`, `compile`, `Function(...)`, `setTimeout/setInterval` with a string, `vm.run*`, Ruby `instance_eval`/`send` with user method names, `__import__` with user module names. `ast.literal_eval` is safe.

## CWE-1336: Server-Side Template Injection (SSTI)

**Vulnerable examples:**
```python
from flask import render_template_string
return render_template_string("Hello " + request.args["name"])   # {{7*7}} -> RCE
jinja2.Template(user_template).render()
```
```javascript
ejs.render(req.body.template, data);
```

**Detection hints:** user input used as the *template* rather than as template *data*.

**Fix:** pass user data as variables: `render_template_string("Hello {{n}}", n=name)`; sandboxed environments.

## CWE-79: Cross-Site Scripting (XSS)

**Vulnerable examples:**
```python
return f"<h1>Results for {request.args['q']}</h1>"           # reflected
return Markup(comment.body)                                     # disables escaping
```
```javascript
element.innerHTML = location.hash.slice(1);                     // DOM XSS
document.write(params.get("msg"));
res.send("<p>" + req.query.name + "</p>");
<div dangerouslySetInnerHTML={{__html: userBio}} />             // React
```
```php
echo "Hello " . $_GET['name'];
```
Templates: `{{ var | safe }}` (Jinja), `{!! $var !!}` (Blade), `<%- var %>` (EJS), `v-html` (Vue), `[innerHTML]` (Angular), `th:utext` (Thymeleaf).

**Detection hints:** user data written into HTML responses without escaping; sinks `innerHTML`, `outerHTML`, `document.write`, `insertAdjacentHTML`, jQuery `.html()`, `eval`; `href`/`src` attributes accepting `javascript:` URLs; stored XSS where user content saved in DB is rendered unescaped.

**Fix:** auto-escaping templates, `textContent`, contextual encoding, sanitizer (DOMPurify) for rich HTML, CSP.

## CWE-22: Path Traversal

**Vulnerable examples:**
```python
return open("/var/app/uploads/" + request.args["file"]).read()     # ../../etc/passwd
return send_file(os.path.join(BASE, filename))   # os.path.join drops BASE if filename is absolute
```
```javascript
res.sendFile(path.join(__dirname, 'public', req.params.name));
fs.readFile('./data/' + req.query.f, ...)
```
```java
new File(uploadDir, request.getParameter("name"));
```
```c
snprintf(p, sizeof p, "/srv/files/%s", name); fopen(p, "r");
```

**Detection hints:** a filename or path from input used to open/read/write/delete files; checks like `if ".." in name` that can be bypassed by encoding (`%2e%2e`, `..\`), absolute paths, or symlinks; archive extraction without checking member names (**Zip Slip**, CWE-22): `zipfile.extractall`, `tarfile.extractall` without filter, Java `ZipEntry.getName()` joined to a directory.

**Fix:** resolve the real path (`os.path.realpath`, `Path.resolve()`) and verify it starts with the base directory; use `secure_filename`; use `tarfile` `filter="data"`.

## CWE-918: Server-Side Request Forgery (SSRF)

**Vulnerable examples:**
```python
r = requests.get(request.args["url"])          # can reach http://169.254.169.254/ or localhost admin
urllib.request.urlopen(user_url)
```
```javascript
const resp = await fetch(req.body.webhook);
axios.get(req.query.image_url)
```

**Detection hints:** outbound HTTP/FTP/file requests where the URL, host or port comes from the user; URL "validation" done with string `startswith` (bypass with `http://trusted.com@evil.com`), or validated before DNS resolution (DNS rebinding); following redirects to internal addresses.

**Fix:** allow-list hosts, resolve and block private/link-local IP ranges, disable redirects.

## CWE-611: XML External Entity (XXE)

**Vulnerable examples:**
```python
from lxml import etree
etree.fromstring(data, etree.XMLParser(resolve_entities=True))
```
```java
DocumentBuilderFactory dbf = DocumentBuilderFactory.newInstance();
dbf.newDocumentBuilder().parse(userXml);   // external entities enabled by default
```
```php
simplexml_load_string($xml, 'SimpleXMLElement', LIBXML_NOENT);
```

**Detection hints:** XML parsing of untrusted data without disabling DTDs / external entities. Python stdlib `xml.etree` is safe against XXE but `xml.dom.minidom`/`xml.sax` with feature external_ges and lxml with `resolve_entities=True` or `load_dtd=True` are not; Java parsers need `disallow-doctype-decl`.

**Fix:** `defusedxml` in Python; disable DOCTYPE in Java; no `LIBXML_NOENT` in PHP.

## CWE-502: Insecure Deserialization

**Vulnerable examples:**
```python
obj = pickle.loads(request.data)
data = yaml.load(body)                       # without SafeLoader
obj = marshal.loads(blob); shelve / dill / joblib.load(untrusted_file)
torch.load(user_model_file)                  # pickle inside
```
```java
ObjectInputStream in = new ObjectInputStream(socket.getInputStream());
Object o = in.readObject();
```
```php
$o = unserialize($_COOKIE['prefs']);
```
```javascript
node-serialize unserialize(req.cookies.profile)
```

**Detection hints:** native object deserialization of bytes that come from network, cookies, uploads or files a user can modify.

**Fix:** use JSON; `yaml.safe_load`; HMAC-sign serialized data; Java look-ahead `ObjectInputFilter`.

## CWE-90 / CWE-643: LDAP and XPath Injection

```python
conn.search_s(base, ldap.SCOPE_SUBTREE, "(uid=" + username + ")")
tree.xpath("//user[name='" + name + "']")
```
Detection: filter/query strings built by concatenation. Fix: escape special characters (`ldap.filter.escape_filter_chars`), parameterized XPath.

## CWE-117 / CWE-93: Log Injection and CRLF / Header Injection

```python
logger.info("Login failed for " + username)        # username contains \n to forge log lines
response.headers["Location"] = request.args["next"] # \r\n splits headers
```
Detection: user data in log messages or HTTP headers without stripping `\r` `\n`.

## CWE-1333: Regular Expression Denial of Service (ReDoS)

```javascript
/^(a+)+$/.test(userInput);
new RegExp(req.query.pattern)          // user-controlled regex
```
Detection: nested quantifiers `(x+)+`, `(x*)*`, `(a|aa)+` applied to user input; regex compiled from user input.
