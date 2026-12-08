# Authentication, Authorization, Cryptography and Logic Flaws

## CWE-798 / CWE-259: Hard-coded Credentials and Secrets

**Vulnerable examples:**
```python
DB_PASSWORD = "Sup3rS3cret!"
API_KEY = "sk_live_51H..."
jwt.encode(payload, "secret", algorithm="HS256")
```
```java
Connection c = DriverManager.getConnection(url, "admin", "admin123");
```

**Detection hints:** string literals assigned to names like `password`, `passwd`, `secret`, `token`, `api_key`, `private_key`; PEM blocks (`-----BEGIN PRIVATE KEY-----`); default admin accounts; backdoor comparisons like `if user == "debug" and pw == "letmein"`.

**Fix:** environment variables or a secret manager; rotate leaked secrets.

## CWE-862 / CWE-863 / CWE-639: Missing Authorization and IDOR

**Vulnerable examples:**
```python
@app.route("/api/invoice/<int:invoice_id>")
@login_required
def invoice(invoice_id):
    return Invoice.query.get(invoice_id).to_json()   # any logged-in user reads any invoice (IDOR)

@app.route("/admin/delete_user", methods=["POST"])
def delete_user():                                   # no auth check at all
    User.query.filter_by(id=request.form["id"]).delete()
```
```javascript
app.get('/orders/:id', auth, async (req, res) => res.json(await Order.findById(req.params.id)));
```

**Detection hints:** object fetched by an ID from the request without checking it belongs to the current user (`owner_id == current_user.id`); admin or state-changing endpoints with no auth decorator/middleware; role taken from a client-controlled field (`req.body.role`, cookie `isAdmin=true`, hidden form field).

**Fix:** enforce ownership checks on every object access; server-side role checks; deny by default.

## CWE-287 / CWE-306: Broken or Missing Authentication

**Vulnerable examples:**
```python
if request.headers.get("X-Internal") == "1": return admin_panel()   # trust client header
token = jwt.decode(t, options={"verify_signature": False})
jwt.decode(t, key, algorithms=["HS256", "none"])
if hmac_given == hmac_expected:      # timing attack (CWE-208); use hmac.compare_digest
```
```javascript
jwt.decode(token)   // decode does NOT verify; use jwt.verify
```

**Detection hints:** JWT without signature verification or allowing `none`; comparing secrets with `==`; password reset tokens that are predictable or never expire; authentication by IP address or client headers; login without rate limiting (CWE-307).

## CWE-327 / CWE-328 / CWE-916: Broken or Weak Cryptography

**Vulnerable examples:**
```python
hashlib.md5(password.encode()).hexdigest()          # weak password hashing
hashlib.sha1(password).hexdigest()
AES.new(key, AES.MODE_ECB)                          # ECB mode leaks patterns
DES.new(key, DES.MODE_CBC, iv=b"\x00"*8)            # weak cipher, static IV
```
```java
Cipher.getInstance("DES/ECB/PKCS5Padding");
MessageDigest.getInstance("MD5");
```

**Detection hints:** MD5/SHA1 for passwords or signatures; DES, 3DES, RC4, ECB mode; fixed/zero IVs or nonces (CWE-329); keys shorter than 128 bits; RSA without OAEP padding; custom crypto.

**Fix:** bcrypt / scrypt / argon2 for passwords; AES-GCM with random nonce; standard libraries.

## CWE-330 / CWE-338: Insecure Randomness

**Vulnerable examples:**
```python
token = str(random.randint(100000, 999999))         # predictable reset code
session_id = hashlib.md5(str(time.time()).encode()).hexdigest()
```
```javascript
const resetToken = Math.random().toString(36).slice(2);
```
```c
srand(time(NULL)); int key = rand();
```

**Detection hints:** `random`, `Math.random`, `rand()`, `java.util.Random`, time-based seeds used for tokens, session IDs, passwords, OTPs, or crypto keys.

**Fix:** `secrets`, `crypto.randomBytes`, `SecureRandom`, `/dev/urandom`, `getrandom()`.

## CWE-295: Improper Certificate Validation

```python
requests.get(url, verify=False)
ssl._create_unverified_context()
```
```javascript
process.env.NODE_TLS_REJECT_UNAUTHORIZED = '0';
new https.Agent({ rejectUnauthorized: false })
```
Detection: TLS verification disabled; hostname verification disabled.

## CWE-352: Cross-Site Request Forgery (CSRF)

Detection: state-changing endpoints (POST/PUT/DELETE, or GET that changes state) using cookie authentication without CSRF tokens; `@csrf_exempt`; CORS with `Access-Control-Allow-Origin` reflecting the request origin and `Allow-Credentials: true` (CWE-942).

## CWE-601: Open Redirect

```python
return redirect(request.args.get("next"))
```
```javascript
res.redirect(req.query.returnUrl);
```
Detection: redirect target taken from user input without allow-listing relative paths.

## CWE-915 / CWE-1321: Mass Assignment and Prototype Pollution

```python
user = User(**request.json)          # attacker sets is_admin=True
for k, v in request.json.items(): setattr(user, k, v)
```
```javascript
Object.assign(user, req.body);
function merge(dst, src) {            // prototype pollution
  for (const k in src) {
    if (typeof src[k] === 'object') merge(dst[k] ??= {}, src[k]);
    else dst[k] = src[k];             // key "__proto__" pollutes Object.prototype
  }
}
_.merge({}, JSON.parse(body))         // old lodash
```
Detection: copying all request fields into a model; recursive merge/clone/set-by-path without blocking `__proto__`, `constructor`, `prototype`.

## CWE-434: Unrestricted File Upload

```python
f = request.files["file"]; f.save(os.path.join("static/uploads", f.filename))
```
```php
move_uploaded_file($_FILES['f']['tmp_name'], "uploads/" . $_FILES['f']['name']);
```
Detection: uploaded files saved with the user's filename, inside the web root, without extension/content checks; `.php`, `.jsp`, `.html`, `.svg` executable/rendered files accepted; checking only the `Content-Type` header.

## CWE-200 / CWE-209 / CWE-532: Information Exposure

```python
except Exception as e: return str(e), 500          # stack trace / SQL error to user
app.run(debug=True)                                # Werkzeug debugger = RCE
logger.info(f"user login {username} password {password}")
```
Detection: debug mode in production, verbose errors returned to clients, secrets or passwords written to logs.

## CWE-400 / CWE-770: Uncontrolled Resource Consumption

Detection: reading an entire request/file into memory without size limit; user-controlled loop counts, page sizes, or allocation sizes; zip bombs (decompressing without a size cap); no timeout on outbound requests; unbounded recursion on user-supplied nested JSON/XML.

## CWE-841 / CWE-840: Business Logic Flaws

**Examples:**
```python
if amount <= user.balance:            # negative amount increases balance
    user.balance -= amount
price = request.form["price"]         # price taken from client
coupon applied multiple times because usage is not recorded atomically
```
Detection: client-supplied prices, quantities, discounts or totals trusted by the server; missing checks for negative or zero values; multi-step workflows whose steps can be skipped; check-then-update without a transaction (race condition, double spend).
