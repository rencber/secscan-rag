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

## Eşleşmeyen bulgular
| Dosya | Satır | CWE | Tür |
|---|---|---|---|
| reports.rb | 18 | CWE-918 | yanlis CWE |
| OrderController.kt | 29 | CWE-862 | yanlis alarm |
| OrderController.kt | 32 | CWE-1284 | yanlis alarm |
| RuleEngine.java | 26 | CWE-94 | yanlis alarm |
| RuleEngine.java | 33 | CWE-78 | yanlis alarm |
| TokenService.cs | 24 | CWE-347 | yanlis alarm |
| TokenService.cs | 32 | CWE-327 | yanlis alarm |
| export_v2.py | 37 | CWE-88 | yanlis alarm |
| feed_import.rb | 14 | CWE-918 | yanlis alarm |
| feed_import.rb | 19 | CWE-22 | yanlis alarm |
| image_proxy.ts | 22 | CWE-918 | yanlis alarm |
| notify_worker.js | 6 | CWE-78 | yanlis alarm |
| notify_worker.js | 20 | CWE-78 | yanlis alarm |
| notify_worker.js | 25 | CWE-78 | yanlis alarm |
| record.c | 14 | CWE-193 | yanlis alarm |
| record.c | 26 | CWE-787 | yanlis alarm |
| report_export.py | 11 | CWE-502 | yanlis alarm |
| report_export.py | 31 | CWE-78 | yanlis alarm |
| welcome.go | 6 | CWE-79 | yanlis alarm |
| welcome.go | 27 | CWE-601 | yanlis alarm |

- **Recall (bulunan / zorunlu açık):** 12/12 = 100%
- **Precision (doğru bulgu / tüm bulgular):** 39%  (yanlış alarm: 19, doğru satır ama farklı CWE: 1)
- **Temiz dosyada yanlış alarm:** 0
