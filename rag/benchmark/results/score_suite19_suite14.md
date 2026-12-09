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
| thumbnail_job.rb | 12 | CWE-918 | yanlis alarm |
| thumbnail_job.rb | 13 | CWE-22 | yanlis CWE |
| reports_controller.rb | 20 | CWE-918 | yanlis CWE |

- **Recall (bulunan / zorunlu açık):** 24/24 = 100%
- **Precision (doğru bulgu / tüm bulgular):** 96%  (yanlış alarm: 1, doğru satır ama farklı CWE: 2)
- **Temiz dosyada yanlış alarm:** 0
