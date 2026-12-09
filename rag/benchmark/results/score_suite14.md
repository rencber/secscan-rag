# Sıfır Gün Benchmark Sonucu

| Dosya | Satır | Beklenen | Durum |
|---|---|---|---|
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
| CommentList.tsx | 33 | CWE-79 | yanlis alarm |
| PasswordResetService.kt | 15 | CWE-798 | yanlis CWE |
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
| reports_controller.rb | 20 | CWE-918 | yanlis CWE |

- **Recall (bulunan / zorunlu açık):** 12/12 = 100%
- **Precision (doğru bulgu / tüm bulgular):** 26%  (yanlış alarm: 35, doğru satır ama farklı CWE: 2)
- **Temiz dosyada yanlış alarm:** 0
