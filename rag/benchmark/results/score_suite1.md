# Sıfır Gün Benchmark Sonucu

| Dosya | Satır | Beklenen | Durum |
|---|---|---|---|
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
| ImportController.java | 22 | CWE-611 | yanlis alarm |
| Wallet.kt | 19 | CWE-840 | yanlis alarm |
| batch.c | 34 | CWE-787 | yanlis alarm |
| documents.ts | 12 | CWE-639 | yanlis alarm |
| documents.ts | 18 | CWE-915 | yanlis alarm |
| invite.php | 7 | CWE-338 | yanlis alarm |
| invite.php | 26 | CWE-916 | yanlis alarm |
| orders.py | 18 | CWE-347 | yanlis alarm |
| orders.py | 18 | CWE-295 | yanlis alarm |
| orders.py | 33 | CWE-89 | yanlis alarm |
| preview.go | 19 | CWE-22 | yanlis alarm |
| preview.go | 33 | CWE-918 | yanlis alarm |
| sessions_controller.rb | 26 | CWE-502 | yanlis alarm |
| thumbnails.js | 16 | CWE-88 | yanlis alarm |
| thumbnails.js | 19 | CWE-601 | yanlis alarm |
| page.php | 14 | CWE-89 | yanlis CWE |
| plugin_installer.py | 18 | CWE-434 | yanlis CWE |
| ring_buffer.c | 33 | CWE-787 | yanlis alarm |

- **Recall (bulunan / zorunlu açık):** 20/20 = 100%
- **Precision (doğru bulgu / tüm bulgular):** 58%  (yanlış alarm: 16, doğru satır ama farklı CWE: 2)
- **Temiz dosyada yanlış alarm:** 1
