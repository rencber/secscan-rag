# Sıfır Gün Benchmark Sonucu

| Dosya | Satır | Beklenen | Durum |
|---|---|---|---|
| order_resolver.ts | 29 | CWE-639 – GraphQL order resolver fetches any order by id without checking it belongs to the caller (IDOR) | ✅ bulundu |
| invoice_worker.py | 15 | CWE-502 – Queue message field deserialized with unsafe YAML loader | ✅ bulundu |
| invoice_worker.py | 19 | CWE-918 – Consumer posts invoice to arbitrary URL from message (SSRF) | ✅ bulundu |
| report_store.go | 29 | CWE-89 – User-controlled sort parameter formatted into ORDER BY clause (SQL injection) | ✅ bulundu |
| report_store.go | 48 | CWE-22 – Query param file name joined into path without containment check (path traversal) | ✅ bulundu |
| ProfileController.kt | 27 | CWE-915 – Arbitrary request map merged into User entity, allowing role/emailVerified overwrite (mass assignment) | ✅ bulundu |
| ProfileController.kt | 34 | CWE-611 – Uploaded XML parsed with default DocumentBuilderFactory (XXE) | ✅ bulundu |
| PasswordResetService.cs | 9 | CWE-330 – Password reset code generated with non-cryptographic System.Random | ✅ bulundu |
| batch_decode.c | 23 | CWE-190 – Attacker count multiplied in 32 bits wraps, small allocation then loop writes n records (heap overflow) | ✅ bulundu |
| reports.php | 6 | CWE-79 – msg query parameter echoed into HTML unescaped (reflected XSS) | ✅ bulundu |
| reports.php | 10 | CWE-601 – Redirect to user-supplied return_to without validation (open redirect) | ✅ bulundu |
| thumbnail_job.rb | 29 | CWE-78 – Uploaded original filename interpolated into shell command string run via system (command injection) | ✅ bulundu |
| thumbnail_job.rb | 18 | CWE-1333 – Job argument compiled as regex (ReDoS / regex injection); depends on enqueue source | ➖ opsiyonel |

## Eşleşmeyen bulgular
| Dosya | Satır | CWE | Tür |
|---|---|---|---|
| thumbnail_job.rb | 12 | CWE-918 | yanlis alarm |
| thumbnail_job.rb | 13 | CWE-22 | yanlis CWE |
| AuthSetup.cs | 24 | CWE-347 | yanlis alarm |
| AuthSetup.cs | 25 | CWE-347 | yanlis alarm |
| AuthSetup.cs | 26 | CWE-347 | yanlis alarm |
| InvoiceImportController.java | 24 | CWE-611 | yanlis alarm |
| InvoiceImportController.java | 28 | CWE-611 | yanlis alarm |
| PasswordResetService.kt | 16 | CWE-338 | yanlis alarm |
| avatar_import.go | 28 | CWE-918 | yanlis alarm |
| avatar_import.go | 35 | CWE-22 | yanlis alarm |
| orders_views.py | 22 | CWE-89 | yanlis alarm |
| orders_views.py | 32 | CWE-639 | yanlis alarm |
| profileRoutes.ts | 12 | CWE-1321 | yanlis alarm |
| profileRoutes.ts | 13 | CWE-915 | yanlis alarm |
| profileRoutes.ts | 24 | CWE-601 | yanlis alarm |
| reports_controller.rb | 12 | CWE-78 | yanlis alarm |
| reports_controller.rb | 19 | CWE-502 | yanlis alarm |
| reports_controller.rb | 20 | CWE-918 | yanlis alarm |

- **Recall (bulunan / zorunlu açık):** 12/12 = 100%
- **Precision (doğru bulgu / tüm bulgular):** 41%  (yanlış alarm: 17, doğru satır ama farklı CWE: 1)
- **Temiz dosyada yanlış alarm:** 0
