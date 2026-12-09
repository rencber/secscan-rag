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

## Eşleşmeyen bulgular
| Dosya | Satır | CWE | Tür |
|---|---|---|---|
| reports.rb | 18 | CWE-918 | yanlis CWE |
| CommentList.tsx | 33 | CWE-79 | yanlis alarm |
| PasswordResetService.kt | 15 | CWE-798 | yanlis alarm |
| PasswordResetService.kt | 19 | CWE-338 | yanlis alarm |
| ReportController.java | 17 | CWE-611 | yanlis alarm |
| ReportController.java | 20 | CWE-611 | yanlis alarm |
| ReportController.java | 32 | CWE-78 | yanlis alarm |
| admin_routes.ts | 34 | CWE-601 | yanlis alarm |
| api_controllers.rb | 10 | CWE-347 | yanlis alarm |
| invoice_export.py | 19 | CWE-89 | yanlis alarm |
| invoice_export.py | 31 | CWE-367 | yanlis alarm |
| invoice_export.py | 33 | CWE-22 | yanlis alarm |
| notes.php | 13 | CWE-502 | yanlis alarm |
| rawimg.c | 26 | CWE-134 | yanlis alarm |
| rawimg.c | 28 | CWE-190 | yanlis alarm |
| rawimg.c | 35 | CWE-416 | yanlis alarm |
| transfer.go | 26 | CWE-639 | yanlis alarm |
| transfer.go | 31 | CWE-1284 | yanlis alarm |
| transfer.go | 36 | CWE-639 | yanlis alarm |
| transfer.go | 36 | CWE-1284 | yanlis alarm |
| transfer.go | 40 | CWE-1284 | yanlis alarm |
| transfer.go | 42 | CWE-1284 | yanlis alarm |
| webhooks.js | 12 | CWE-942 | yanlis alarm |
| webhooks.js | 35 | CWE-918 | yanlis alarm |
| AuthSetup.cs | 24 | CWE-347 | yanlis alarm |
| AuthSetup.cs | 25 | CWE-347 | yanlis alarm |
| AuthSetup.cs | 26 | CWE-347 | yanlis alarm |
| InvoiceImportController.java | 24 | CWE-611 | yanlis alarm |
| InvoiceImportController.java | 28 | CWE-611 | yanlis alarm |
| PasswordResetService.kt | 16 | CWE-338 | yanlis alarm |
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

- **Recall (bulunan / zorunlu açık):** 11/12 = 92%
- **Precision (doğru bulgu / tüm bulgular):** 22%  (yanlış alarm: 39, doğru satır ama farklı CWE: 1)
- **Temiz dosyada yanlış alarm:** 0
