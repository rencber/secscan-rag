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
| WalletController.scala | 29 | CWE-840 – Business logic: negative transfer amount passes balance check and pulls money from the recipient | ❌ kaçırıldı |
| WalletController.scala | 28 | CWE-362 – Race: non-atomic balance check then debit allows concurrent overdraft | ➖ opsiyonel |
| invoice_export.py | 15 | CWE-89 – SQL injection: user-controlled sort param concatenated into ORDER BY of raw text() query | ✅ bulundu |
| invoice_export.py | 30 | CWE-22 – Path traversal: <path:name> joined to account export dir and sent without containment check | ✅ bulundu |
| webhooks.js | 35 | CWE-918 – SSRF: user-supplied webhook URL fetched server-side with response body reflected back | ✅ bulundu |
| webhooks.js | 12 | CWE-942 – CORS misconfig: any request Origin reflected together with Allow-Credentials true | ✅ bulundu |
| CommentList.tsx | 33 | CWE-79 – Stored XSS: comment body turned into HTML by regex markup (no escaping) and injected via dangerouslySetInnerHTML | ✅ bulundu |
| transfer.go | 26 | CWE-639 – IDOR: source account taken from request body, never checked to belong to the authenticated user | ✅ bulundu |
| transfer.go | 31 | CWE-20 – Business logic: negative/zero amount not rejected, negative transfer pulls money from the destination account | ✅ bulundu |
| transfer.go | 36 | CWE-362 – Race condition: read-check-write of balance without transaction/row lock (and unchecked second update) allows double spend | ➖ opsiyonel |
| rawimg.c | 28 | CWE-190 – Integer overflow in 32-bit width*height*4 allocation size from file header leads to heap buffer overflow during row reads | ✅ bulundu |
| rawimg.c | 26 | CWE-134 – Format string: label from file header passed as syslog format | ✅ bulundu |
| ReportController.java | 20 | CWE-611 – XXE: uploaded XML parsed with default DocumentBuilderFactory (DTDs/external entities enabled) | ✅ bulundu |
| ReportController.java | 33 | CWE-78 – OS command injection: request param 'paper' concatenated into sh -c command line | ✅ bulundu |
| notes.php | 13 | CWE-502 – Insecure deserialization: PHP unserialize() of attacker-controlled cookie (object injection) | ✅ bulundu |
| api_controllers.rb | 10 | CWE-347 – Broken JWT auth: token decoded with verification disabled, any forged 'sub' is accepted | ✅ bulundu |
| PasswordResetService.kt | 15 | CWE-798 – Hard-coded production database credentials | ✅ bulundu |
| PasswordResetService.kt | 19 | CWE-330 – Password reset token generated with non-cryptographic java.util.Random (predictable) | ✅ bulundu |
| orders_views.py | 12 | CWE-89 – Django raw SQL: user-controlled sort direction concatenated into ORDER BY | ✅ bulundu |
| orders_views.py | 32 | CWE-639 – IDOR: order fetched by id without checking it belongs to request.user | ✅ bulundu |
| avatar_import.go | 28 | CWE-918 – Gin SSRF: server fetches arbitrary user-supplied URL | ✅ bulundu |
| avatar_import.go | 35 | CWE-22 – Path traversal: user filename joined into storage path and created | ✅ bulundu |
| profileRoutes.ts | 12 | CWE-915 – Mass assignment: entire request body merged onto user entity (role/admin fields) | ✅ bulundu |
| profileRoutes.ts | 19 | CWE-601 – Open redirect via unvalidated next query parameter | ✅ bulundu |
| InvoiceImportController.java | 24 | CWE-611 – XXE: uploaded XML parsed with default DocumentBuilderFactory (DTD/external entities enabled) | ✅ bulundu |
| PasswordResetService.kt | 16 | CWE-330 – Password reset token from java.util.Random seeded with current time | ✅ bulundu |
| AuthSetup.cs | 26 | CWE-347 – JWT signature verification bypassed: custom SignatureValidator accepts any token, unsigned tokens allowed | ✅ bulundu |
| AuthSetup.cs | 32 | CWE-1004 – Auth cookie readable by script and SameSite=None | ➖ opsiyonel |
| batch_decode.c | 24 | CWE-190 – Integer overflow in count*size allocation, then loop copies count records into undersized heap buffer | ✅ bulundu |
| reports_controller.rb | 27 | CWE-78 – Rails command injection: params[:paper] interpolated into shell command string | ✅ bulundu |
| reports_controller.rb | 19 | CWE-502 – Unsafe YAML deserialization of unsigned client cookie | ✅ bulundu |

## Eşleşmeyen bulgular
| Dosya | Satır | CWE | Tür |
|---|---|---|---|
| reports.rb | 18 | CWE-918 | yanlis CWE |
| admin_routes.ts | 34 | CWE-601 | yanlis alarm |
| invoice_export.py | 31 | CWE-367 | yanlis CWE |
| rawimg.c | 35 | CWE-416 | yanlis CWE |
| transfer.go | 36 | CWE-639 | yanlis CWE |
| transfer.go | 36 | CWE-1284 | yanlis CWE |
| transfer.go | 40 | CWE-1284 | yanlis alarm |
| transfer.go | 42 | CWE-1284 | yanlis alarm |
| reports_controller.rb | 20 | CWE-918 | yanlis CWE |

- **Recall (bulunan / zorunlu açık):** 38/39 = 97%
- **Precision (doğru bulgu / tüm bulgular):** 93%  (yanlış alarm: 3, doğru satır ama farklı CWE: 6)
- **Temiz dosyada yanlış alarm:** 1
