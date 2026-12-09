# Sıfır Gün Benchmark Sonucu

| Dosya | Satır | Beklenen | Durum |
|---|---|---|---|
| orders.py | 19 | CWE-89 – Unknown sort value falls back to raw user input and is formatted into ORDER BY clause (SQL injection) | ✅ bulundu |
| orders.py | 38 | CWE-639 – IDOR: invoice fetched by id without checking it belongs to the session user | ✅ bulundu |
| webhook.ts | 25 | CWE-918 – SSRF: user-supplied callback URL fetched server-side and response reflected (only scheme checked) | ✅ bulundu |
| webhook.ts | 32 | CWE-601 – Open redirect via unvalidated return_to query parameter | ✅ bulundu |
| uploads.go | 27 | CWE-22 – Path traversal: file query param joined unsanitized into avatar path and read | ✅ bulundu |
| ProfileResource.java | 30 | CWE-611 – XXE: DocumentBuilderFactory with DTDs/external entities enabled parses request body; entity content reflected | ✅ bulundu |
| SessionRoutes.kt | 21 | CWE-347 – JWT decoded without signature verification; subject and role trusted (forgeable admin) | ✅ bulundu |
| SessionRoutes.kt | 33 | CWE-862 – Admin disable-account endpoint only checks authentication, not admin role | ✅ bulundu |
| packet.c | 23 | CWE-190 – Attacker count multiplied in 32 bits wraps, passes length check, small malloc then loop over n overflows heap | ✅ bulundu |
| reports.rb | 20 | CWE-78 – OS command injection: report name (and cookie-derived format) interpolated into backtick shell command | ✅ bulundu |
| reports.rb | 29 | CWE-502 – Insecure deserialization: Marshal.load on client-controlled cookie | ✅ bulundu |
| WalletController.scala | 29 | CWE-840 – Business logic: negative transfer amount passes balance check and pulls money from the recipient | ✅ bulundu |
| WalletController.scala | 28 | CWE-362 – Race: non-atomic balance check then debit allows concurrent overdraft | ➖ opsiyonel |
| report_export.py | 11 | CWE-502 – Request body deserialized with full yaml.Loader (arbitrary object construction) | ✅ bulundu |
| report_export.py | 22 | CWE-78 – owner/title from YAML profile flow through two helpers into a shell string run by os.popen | ✅ bulundu |
| notify_worker.js | 20 | CWE-78 – JSON body fields stored on Job object, interpolated into command executed by promisified child_process.exec; quote-escaping does not stop $() / unquoted channel | ✅ bulundu |
| welcome.go | 6 | CWE-79 – HTML page rendered with text/template (no autoescaping); name query param reflected | ✅ bulundu |
| welcome.go | 27 | CWE-601 – Open redirect: 'next' only checked for leading '/', so //evil.com or /\evil.com passes | ✅ bulundu |
| RuleEngine.java | 17 | CWE-94 – User-supplied formula stored in map then evaluated by ScriptEngine.eval (code injection) | ✅ bulundu |
| RuleEngine.java | 32 | CWE-78 – sku parameter concatenated into sh -c command via Runtime.exec(String[]) | ✅ bulundu |
| record.c | 14 | CWE-193 – Off-by-one bounds check (> instead of >=) allows writing fields[16] | ✅ bulundu |
| record.c | 22 | CWE-190 – size_t length truncated to int for the size check/allocation while memcpy uses the full length -> heap overflow | ✅ bulundu |
| OrderController.kt | 23 | CWE-639 – IDOR: updateLine never checks order.ownerId against principal (get() does) | ✅ bulundu |
| OrderController.kt | 32 | CWE-20 – Negative/zero quantity accepted, producing negative order total | ✅ bulundu |
| feed_import.rb | 14 | CWE-78 – Attacker-controlled manifest 'source' passed to Kernel#open ('|cmd' executes a command, also arbitrary file read) | ✅ bulundu |
| TokenService.cs | 24 | CWE-347 – JWT with alg 'none' accepted without signature verification | ✅ bulundu |
| TokenService.cs | 32 | CWE-327 – AES in ECB mode used to protect card references | ✅ bulundu |
| image_proxy.ts | 12 | CWE-918 – SSRF: raw string prefix check bypassed with https://cdn.partner-images.com@169.254.169.254/ or .com.evil.net | ✅ bulundu |
| image_proxy.ts | 18 | CWE-117 – Untrusted src logged without neutralizing CR/LF (log injection) | ➖ opsiyonel |

## Eşleşmeyen bulgular
| Dosya | Satır | CWE | Tür |
|---|---|---|---|
| reports.rb | 18 | CWE-918 | yanlis CWE |
| export_v2.py | 37 | CWE-88 | yanlis alarm |
| notify_worker.js | 6 | CWE-78 | yanlis alarm |

- **Recall (bulunan / zorunlu açık):** 27/27 = 100%
- **Precision (doğru bulgu / tüm bulgular):** 93%  (yanlış alarm: 2, doğru satır ama farklı CWE: 1)
- **Temiz dosyada yanlış alarm:** 1
