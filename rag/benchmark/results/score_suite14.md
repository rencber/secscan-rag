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
| PasswordResetService.cs | 9 | CWE-338 | yanlis alarm |
| ProfileController.kt | 27 | CWE-915 | yanlis alarm |
| ProfileController.kt | 34 | CWE-611 | yanlis alarm |
| ProfileController.kt | 35 | CWE-611 | yanlis alarm |
| invoice_worker.py | 15 | CWE-502 | yanlis alarm |
| invoice_worker.py | 20 | CWE-918 | yanlis alarm |
| order_resolver.ts | 29 | CWE-639 | yanlis alarm |
| report_store.go | 29 | CWE-89 | yanlis alarm |
| report_store.go | 48 | CWE-22 | yanlis alarm |
| report_store.go | 49 | CWE-22 | yanlis alarm |
| reports.php | 6 | CWE-79 | yanlis alarm |
| reports.php | 21 | CWE-601 | yanlis alarm |
| thumbnail_job.rb | 12 | CWE-918 | yanlis alarm |
| thumbnail_job.rb | 13 | CWE-22 | yanlis alarm |
| thumbnail_job.rb | 15 | CWE-78 | yanlis alarm |
| reports_controller.rb | 20 | CWE-918 | yanlis CWE |

- **Recall (bulunan / zorunlu açık):** 12/12 = 100%
- **Precision (doğru bulgu / tüm bulgular):** 44%  (yanlış alarm: 15, doğru satır ama farklı CWE: 1)
- **Temiz dosyada yanlış alarm:** 0
