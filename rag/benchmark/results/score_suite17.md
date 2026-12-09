# Sıfır Gün Benchmark Sonucu

| Dosya | Satır | Beklenen | Durum |
|---|---|---|---|
| orders.py | 18 | CWE-347 – JWT decoded without signature verification; forged sub claim impersonates any customer | ✅ bulundu |
| orders.py | 24 | CWE-89 – SQL injection via sort parameter falling through allowlist into ORDER BY string formatting | ✅ bulundu |
| preview.go | 19 | CWE-22 – Path traversal: JSON theme field joined to theme root and read | ✅ bulundu |
| preview.go | 33 | CWE-918 – SSRF: user-supplied source URL fetched server-side and response returned | ✅ bulundu |
| documents.ts | 12 | CWE-639 – IDOR: document fetched by id without owner check | ✅ bulundu |
| documents.ts | 18 | CWE-915 – Mass assignment: whole request body (role, isAdmin, etc.) written to user record | ✅ bulundu |
| ImportController.java | 22 | CWE-611 – XXE: uploaded XML parsed with default DocumentBuilderFactory, entity content echoed back | ✅ bulundu |
| sessions_controller.rb | 26 | CWE-502 – Insecure deserialization of client-controlled cookie with Marshal.load | ✅ bulundu |
| invite.php | 6 | CWE-338 – Predictable invite token from time-seeded mt_rand | ✅ bulundu |
| invite.php | 26 | CWE-916 – Password stored as fast unsalted-style MD5 hash | ✅ bulundu |
| batch.c | 26 | CWE-190 – Integer overflow in allocation size bypasses length check, loop overflows heap buffer | ✅ bulundu |
| Wallet.kt | 19 | CWE-20 – Negative transfer amount not rejected; attacker pulls money from target account | ✅ bulundu |
| Wallet.kt | 20 | CWE-362 – Non-atomic read-modify-write of balances allows double spend under concurrency | ➖ opsiyonel |

## Eşleşmeyen bulgular
| Dosya | Satır | CWE | Tür |
|---|---|---|---|
| orders.py | 18 | CWE-295 | yanlis CWE |
| thumbnails.js | 16 | CWE-88 | yanlis alarm |
| thumbnails.js | 19 | CWE-601 | yanlis alarm |
| InvoiceImport.java | 12 | CWE-611 | yanlis alarm |
| InvoiceImport.java | 14 | CWE-611 | yanlis alarm |
| InvoiceImport.java | 16 | CWE-79 | yanlis alarm |
| InvoiceImport.java | 20 | CWE-327 | yanlis alarm |
| auth_service.py | 18 | CWE-347 | yanlis alarm |
| auth_service.py | 24 | CWE-338 | yanlis alarm |
| files.go | 15 | CWE-22 | yanlis alarm |
| files.go | 26 | CWE-78 | yanlis alarm |
| page.php | 7 | CWE-98 | yanlis alarm |
| page.php | 14 | CWE-89 | yanlis alarm |
| page.php | 15 | CWE-79 | yanlis alarm |
| page.php | 19 | CWE-502 | yanlis alarm |
| plugin_installer.py | 18 | CWE-434 | yanlis alarm |
| plugin_installer.py | 19 | CWE-22 | yanlis alarm |
| plugin_installer.py | 29 | CWE-88 | yanlis alarm |
| plugin_installer.py | 35 | CWE-22 | yanlis alarm |
| ring_buffer.c | 33 | CWE-787 | yanlis alarm |
| tlv_parser.c | 21 | CWE-191 | yanlis alarm |
| tlv_parser.c | 25 | CWE-787 | yanlis alarm |
| tlv_parser.c | 35 | CWE-787 | yanlis alarm |
| wallet.py | 23 | CWE-840 | yanlis alarm |
| wallet.py | 35 | CWE-89 | yanlis alarm |
| webhook.js | 13 | CWE-208 | yanlis alarm |
| webhook.js | 15 | CWE-918 | yanlis alarm |
| webhook.js | 21 | CWE-1333 | yanlis alarm |
| webhook.js | 26 | CWE-88 | yanlis alarm |

- **Recall (bulunan / zorunlu açık):** 12/12 = 100%
- **Precision (doğru bulgu / tüm bulgular):** 30%  (yanlış alarm: 28, doğru satır ama farklı CWE: 1)
- **Temiz dosyada yanlış alarm:** 2
