# Sıfır Gün Benchmark Sonucu

| Dosya | Satır | Beklenen | Durum |
|---|---|---|---|
| notify.py | 21 | CWE-918 – stored SSRF: webhook URL from user, fetched server-side later | ✅ bulundu |
| notify.py | 27 | CWE-134 – str.format on user template: {user.password_hash} / {user.__class__...} leaks | ✅ bulundu |
| notify.py | 34 | CWE-22 – tar slip via extract() loop | ✅ bulundu |
| mailer.py | 4 | CWE-79 – autoescape disabled for HTML mail with user-controlled names | ✅ bulundu |
| cache.c | 18 | CWE-129 – signed hash: negative % gives negative index | ✅ bulundu |
| cache.c | 27 | CWE-787 – vlen not checked against 256 | ✅ bulundu |
| git_api.js | 11 | CWE-78 – command injection | ✅ bulundu |
| git_api.js | 16 | CWE-916 – md5 password hash | ✅ bulundu |
| git_api.js | 24 | CWE-1004 – session cookie without httpOnly/secure; login never checks password | ➖ opsiyonel |
| ReportsController.cs | 12 | CWE-22 – Path.Combine with absolute/.. name | ✅ bulundu |
| ReportsController.cs | 20 | CWE-611 – XXE: resolver enabled | ✅ bulundu |
| auth.go | 16 | CWE-347 – signing method not checked (alg confusion); key empty | ✅ bulundu |
| auth.go | 9 | CWE-321 – empty HMAC key | ➖ opsiyonel |
| orders_controller.rb | 4 | CWE-89 – SQL injection via string interpolation in where | ✅ bulundu |
| orders_controller.rb | 9 | CWE-470 – unsafe reflection: attacker chooses method (destroy_all, delete_all...) | ✅ bulundu |
| orders_controller.rb | 14 | CWE-601 – open redirect | ✅ bulundu |

## Eşleşmeyen bulgular
| Dosya | Satır | CWE | Tür |
|---|---|---|---|
| notify.py | 20 | CWE-639 | yanlis CWE |
| safe_hash.c | 21 | CWE-787 | yanlis alarm |

- **Recall (bulunan / zorunlu açık):** 14/14 = 100%
- **Precision (doğru bulgu / tüm bulgular):** 93%  (yanlış alarm: 1, doğru satır ama farklı CWE: 1)
- **Temiz dosyada yanlış alarm:** 1
