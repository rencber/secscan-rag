# Sıfır Gün Benchmark Sonucu

| Dosya | Satır | Beklenen | Durum |
|---|---|---|---|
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

## Eşleşmeyen bulgular
| Dosya | Satır | CWE | Tür |
|---|---|---|---|
| ProfileResource.java | 17 | CWE-611 | yanlis alarm |
| ProfileResource.java | 30 | CWE-611 | yanlis alarm |
| SessionRoutes.kt | 21 | CWE-347 | yanlis alarm |
| SessionRoutes.kt | 31 | CWE-862 | yanlis alarm |
| orders.py | 29 | CWE-89 | yanlis alarm |
| orders.py | 38 | CWE-639 | yanlis alarm |
| packet.c | 28 | CWE-787 | yanlis alarm |
| reports.rb | 18 | CWE-918 | yanlis alarm |
| reports.rb | 20 | CWE-78 | yanlis alarm |
| reports.rb | 29 | CWE-502 | yanlis alarm |
| uploads.go | 19 | CWE-22 | yanlis alarm |
| uploads.go | 27 | CWE-22 | yanlis alarm |
| webhook.ts | 25 | CWE-918 | yanlis alarm |
| webhook.ts | 32 | CWE-601 | yanlis alarm |
| admin_routes.ts | 34 | CWE-601 | yanlis alarm |
| invoice_export.py | 31 | CWE-367 | yanlis CWE |
| rawimg.c | 35 | CWE-416 | yanlis CWE |
| transfer.go | 36 | CWE-639 | yanlis CWE |
| transfer.go | 36 | CWE-1284 | yanlis CWE |
| transfer.go | 40 | CWE-1284 | yanlis alarm |
| transfer.go | 42 | CWE-1284 | yanlis alarm |
| AuthSetup.cs | 24 | CWE-347 | yanlis alarm |
| AuthSetup.cs | 25 | CWE-347 | yanlis alarm |
| AuthSetup.cs | 26 | CWE-347 | yanlis alarm |
| InvoiceImportController.java | 24 | CWE-611 | yanlis alarm |
| InvoiceImportController.java | 28 | CWE-611 | yanlis alarm |
| PasswordResetService.kt | 16 | CWE-338 | yanlis CWE |
| avatar_import.go | 28 | CWE-918 | yanlis alarm |
| avatar_import.go | 35 | CWE-22 | yanlis alarm |
| batch_decode.c | 30 | CWE-787 | yanlis alarm |
| orders_views.py | 22 | CWE-89 | yanlis alarm |
| orders_views.py | 32 | CWE-639 | yanlis alarm |
| profileRoutes.ts | 13 | CWE-915 | yanlis alarm |
| profileRoutes.ts | 24 | CWE-601 | yanlis alarm |
| reports_controller.rb | 12 | CWE-78 | yanlis alarm |
| reports_controller.rb | 19 | CWE-502 | yanlis alarm |
| reports_controller.rb | 20 | CWE-918 | yanlis alarm |

- **Recall (bulunan / zorunlu açık):** 15/15 = 100%
- **Precision (doğru bulgu / tüm bulgular):** 32%  (yanlış alarm: 32, doğru satır ama farklı CWE: 5)
- **Temiz dosyada yanlış alarm:** 1
