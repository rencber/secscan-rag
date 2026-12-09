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
| tlv_parser.c | 21 | CWE-191 – length underflow when len < 4 -> tiny allocation | ✅ bulundu |
| tlv_parser.c | 25 | CWE-787 – copies len bytes into len-4 buffer, len not checked against buf_len | ✅ bulundu |
| tlv_parser.c | 35 | CWE-787 – attacker len copied into 16-byte stack buffer | ✅ bulundu |
| plugin_installer.py | 20 | CWE-22 – tar slip: ../ members escape plugin dir | ✅ bulundu |
| plugin_installer.py | 29 | CWE-88 – argument injection via --upload-pack / path traversal via name | ✅ bulundu |
| plugin_installer.py | 35 | CWE-22 – Flask path converter blocks '/', limited traversal | ✅ bulundu |
| auth_service.py | 18 | CWE-347 – algorithm taken from token header: RS256->HS256 confusion | ✅ bulundu |
| auth_service.py | 24 | CWE-338 – predictable password reset code | ✅ bulundu |
| auth_service.py | 34 | CWE-307 – no expiry, no rate limit, non-constant-time compare | ➖ opsiyonel |
| wallet.py | 23 | CWE-840 – negative amount steals money from recipient | ✅ bulundu |
| wallet.py | 25 | CWE-362 – check-then-update race (double spend) | ➖ opsiyonel |
| wallet.py | 35 | CWE-89 – SQL injection in ORDER BY | ✅ bulundu |
| files.go | 15 | CWE-22 – path traversal | ✅ bulundu |
| files.go | 26 | CWE-78 – command injection via format | ✅ bulundu |
| page.php | 7 | CWE-98 – local file inclusion | ✅ bulundu |
| page.php | 15 | CWE-79 – stored XSS | ✅ bulundu |
| page.php | 19 | CWE-502 – PHP object injection | ✅ bulundu |
| InvoiceImport.java | 14 | CWE-611 – XXE: external entities enabled | ✅ bulundu |
| InvoiceImport.java | 16 | CWE-79 – reflected XSS from XML content | ✅ bulundu |
| InvoiceImport.java | 20 | CWE-327 – MD5 password hashing | ✅ bulundu |
| webhook.js | 15 | CWE-918 – SSRF via callback url | ✅ bulundu |
| webhook.js | 21 | CWE-1333 – ReDoS / regex injection | ✅ bulundu |
| webhook.js | 26 | CWE-88 – tar option injection (--checkpoint-action=exec=...) | ✅ bulundu |
| webhook.js | 13 | CWE-208 – non-constant-time signature compare | ✅ bulundu |

## Eşleşmeyen bulgular
| Dosya | Satır | CWE | Tür |
|---|---|---|---|
| orders.py | 18 | CWE-295 | yanlis CWE |
| thumbnails.js | 16 | CWE-88 | yanlis alarm |
| thumbnails.js | 19 | CWE-601 | yanlis alarm |
| page.php | 14 | CWE-89 | yanlis CWE |
| plugin_installer.py | 18 | CWE-434 | yanlis CWE |
| ring_buffer.c | 33 | CWE-787 | yanlis alarm |

- **Recall (bulunan / zorunlu açık):** 32/32 = 100%
- **Precision (doğru bulgu / tüm bulgular):** 92%  (yanlış alarm: 3, doğru satır ama farklı CWE: 3)
- **Temiz dosyada yanlış alarm:** 3
