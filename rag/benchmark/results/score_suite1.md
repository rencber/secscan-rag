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
| page.php | 14 | CWE-89 | yanlis CWE |
| plugin_installer.py | 18 | CWE-434 | yanlis CWE |
| ring_buffer.c | 33 | CWE-787 | yanlis alarm |
| JobRunner.java | 11 | CWE-502 | yanlis alarm |
| JobRunner.java | 12 | CWE-502 | yanlis alarm |
| JobRunner.java | 19 | CWE-78 | yanlis alarm |
| JobRunner.java | 19 | CWE-89 | yanlis alarm |
| accounts.js | 12 | CWE-943 | yanlis alarm |
| accounts.js | 18 | CWE-347 | yanlis alarm |
| accounts.js | 24 | CWE-601 | yanlis alarm |
| chunked.c | 17 | CWE-787 | yanlis alarm |
| config_loader.c | 9 | CWE-22 | yanlis alarm |
| config_loader.c | 14 | CWE-416 | yanlis alarm |
| config_loader.c | 20 | CWE-416 | yanlis alarm |
| config_loader.c | 26 | CWE-416 | yanlis alarm |
| frame.rs | 13 | CWE-125 | yanlis alarm |
| frame.rs | 13 | CWE-125 | yanlis alarm |
| game_server.cpp | 14 | CWE-125 | yanlis alarm |
| game_server.cpp | 23 | CWE-787 | yanlis alarm |
| image_decoder.c | 15 | CWE-190 | yanlis alarm |
| model_server.py | 17 | CWE-502 | yanlis alarm |
| profile_views.py | 13 | CWE-915 | yanlis alarm |
| profile_views.py | 15 | CWE-601 | yanlis alarm |
| profile_views.py | 20 | CWE-639 | yanlis alarm |
| proxy.go | 11 | CWE-918 | yanlis alarm |
| proxy.go | 21 | CWE-1284 | yanlis alarm |
| report_builder.py | 12 | CWE-502 | yanlis alarm |
| report_builder.py | 14 | CWE-1336 | yanlis alarm |
| report_builder.py | 22 | CWE-22 | yanlis alarm |
| sessions.c | 27 | CWE-416 | yanlis alarm |
| settings_store.js | 12 | CWE-1321 | yanlis alarm |
| settings_store.js | 15 | CWE-1321 | yanlis alarm |
| settings_store.js | 20 | CWE-1321 | yanlis alarm |
| spool.py | 9 | CWE-367 | yanlis alarm |
| spool.py | 10 | CWE-22 | yanlis alarm |
| spool.py | 14 | CWE-377 | yanlis alarm |
| spool.py | 15 | CWE-22 | yanlis alarm |
| spool.py | 17 | CWE-78 | yanlis alarm |
| upload.php | 8 | CWE-434 | yanlis alarm |
| upload.php | 12 | CWE-89 | yanlis alarm |
| DiagController.cs | 11 | CWE-78 | yanlis alarm |
| DiagController.cs | 19 | CWE-502 | yanlis alarm |
| DiagController.cs | 20 | CWE-502 | yanlis alarm |
| UserController.java | 17 | CWE-89 | yanlis alarm |
| UserController.java | 22 | CWE-601 | yanlis alarm |
| admin.php | 5 | CWE-621 | yanlis alarm |
| admin.php | 7 | CWE-916 | yanlis alarm |
| admin.php | 7 | CWE-697 | yanlis alarm |
| admin.php | 14 | CWE-22 | yanlis alarm |
| backups_controller.rb | 5 | CWE-78 | yanlis alarm |
| backups_controller.rb | 10 | CWE-502 | yanlis alarm |
| backups_controller.rb | 15 | CWE-639 | yanlis alarm |
| charset.c | 11 | CWE-125 | yanlis alarm |
| converter.js | 13 | CWE-22 | yanlis alarm |
| converter.js | 17 | CWE-78 | yanlis alarm |
| converter.js | 17 | CWE-94 | yanlis alarm |
| converter.js | 23 | CWE-94 | yanlis alarm |
| log_format.c | 9 | CWE-787 | yanlis alarm |
| log_format.c | 10 | CWE-787 | yanlis alarm |
| log_format.c | 11 | CWE-787 | yanlis alarm |
| log_format.c | 17 | CWE-787 | yanlis alarm |
| log_format.c | 18 | CWE-787 | yanlis alarm |
| media_api.py | 16 | CWE-22 | yanlis alarm |
| media_api.py | 17 | CWE-22 | yanlis alarm |
| media_api.py | 18 | CWE-78 | yanlis alarm |
| media_api.py | 25 | CWE-22 | yanlis alarm |
| media_api.py | 26 | CWE-22 | yanlis alarm |
| media_api.py | 32 | CWE-22 | yanlis alarm |
| media_api.py | 37 | CWE-918 | yanlis alarm |
| media_api.py | 38 | CWE-22 | yanlis alarm |
| profile.go | 14 | CWE-89 | yanlis alarm |
| profile.go | 17 | CWE-79 | yanlis alarm |
| signup.py | 8 | CWE-798 | yanlis alarm |
| signup.py | 16 | CWE-916 | yanlis alarm |
| signup.py | 24 | CWE-208 | yanlis alarm |
| OrderReport.kt | 13 | CWE-89 | yanlis alarm |
| OrderReport.kt | 19 | CWE-78 | yanlis alarm |
| feed_import.py | 10 | CWE-611 | yanlis alarm |
| feed_import.py | 18 | CWE-840 | yanlis alarm |
| feed_import.py | 20 | CWE-94 | yanlis alarm |
| files_controller.rb | 6 | CWE-22 | yanlis alarm |
| files_controller.rb | 7 | CWE-22 | yanlis alarm |
| files_controller.rb | 12 | CWE-502 | yanlis alarm |
| files_controller.rb | 18 | CWE-94 | yanlis alarm |
| packet.c | 14 | CWE-787 | yanlis alarm |
| packet.c | 23 | CWE-787 | yanlis alarm |
| packet.c | 24 | CWE-787 | yanlis alarm |
| packet.c | 31 | CWE-193 | yanlis alarm |
| prefs.js | 23 | CWE-915 | yanlis alarm |
| prefs.js | 28 | CWE-915 | yanlis alarm |
| reset.php | 8 | CWE-697 | yanlis alarm |
| reset.php | 14 | CWE-601 | yanlis alarm |
| routes.go | 25 | CWE-78 | yanlis alarm |
| routes.go | 32 | CWE-306 | yanlis alarm |
| strbuf.c | 15 | CWE-787 | yanlis alarm |
| thumbnails.py | 14 | CWE-78 | yanlis alarm |
| thumbnails.py | 30 | CWE-918 | yanlis alarm |
| thumbnails.py | 32 | CWE-918 | yanlis alarm |
| thumbnails.py | 39 | CWE-918 | yanlis alarm |
| thumbnails.py | 41 | CWE-918 | yanlis alarm |
| vault.py | 9 | CWE-329 | yanlis alarm |
| vault.py | 13 | CWE-327 | yanlis alarm |
| vault.py | 18 | CWE-329 | yanlis alarm |
| vault.py | 23 | CWE-338 | yanlis alarm |
| AccountController.java | 16 | CWE-915 | yanlis alarm |
| catalog_api.py | 23 | CWE-22 | yanlis alarm |
| catalog_api.py | 28 | CWE-502 | yanlis alarm |
| catalog_api.py | 42 | CWE-862 | yanlis alarm |
| catalog_repo.py | 14 | CWE-89 | yanlis alarm |
| conn.c | 19 | CWE-134 | yanlis alarm |
| conn.c | 25 | CWE-416 | yanlis alarm |
| items.c | 25 | CWE-787 | yanlis alarm |
| ledger.go | 24 | CWE-362 | yanlis alarm |
| ledger.go | 36 | CWE-22 | yanlis alarm |
| ledger.go | 38 | CWE-22 | yanlis alarm |
| theme.php | 10 | CWE-98 | yanlis alarm |
| token_auth.js | 7 | CWE-1333 | yanlis alarm |
| token_auth.js | 11 | CWE-22 | yanlis alarm |
| token_auth.js | 31 | CWE-601 | yanlis alarm |
| ReportsController.cs | 12 | CWE-22 | yanlis alarm |
| ReportsController.cs | 13 | CWE-22 | yanlis alarm |
| ReportsController.cs | 20 | CWE-611 | yanlis alarm |
| auth.go | 16 | CWE-347 | yanlis alarm |
| cache.c | 18 | CWE-129 | yanlis alarm |
| cache.c | 27 | CWE-787 | yanlis alarm |
| git_api.js | 11 | CWE-78 | yanlis alarm |
| git_api.js | 16 | CWE-916 | yanlis alarm |
| mailer.py | 4 | CWE-79 | yanlis alarm |
| notify.py | 20 | CWE-639 | yanlis alarm |
| notify.py | 21 | CWE-918 | yanlis alarm |
| notify.py | 27 | CWE-1336 | yanlis alarm |
| notify.py | 32 | CWE-22 | yanlis alarm |
| orders_controller.rb | 4 | CWE-89 | yanlis alarm |
| orders_controller.rb | 9 | CWE-470 | yanlis alarm |
| orders_controller.rb | 14 | CWE-601 | yanlis alarm |
| safe_hash.c | 21 | CWE-787 | yanlis alarm |
| AccountController.cs | 38 | CWE-915 | yanlis alarm |
| AccountController.cs | 46 | CWE-208 | yanlis alarm |
| DirectoryService.java | 23 | CWE-90 | yanlis alarm |
| DirectoryService.java | 33 | CWE-643 | yanlis alarm |
| DirectoryService.java | 34 | CWE-90 | yanlis alarm |
| LinkPreview.kt | 14 | CWE-918 | yanlis alarm |
| LinkPreview.kt | 32 | CWE-611 | yanlis alarm |
| LinkPreview.kt | 33 | CWE-611 | yanlis alarm |
| backup.go | 15 | CWE-78 | yanlis alarm |
| backup.go | 28 | CWE-22 | yanlis alarm |
| backup.go | 31 | CWE-22 | yanlis alarm |
| download.php | 20 | CWE-22 | yanlis alarm |
| imgbuf.c | 18 | CWE-190 | yanlis alarm |
| imgbuf.c | 29 | CWE-367 | yanlis alarm |
| imgbuf.c | 30 | CWE-22 | yanlis alarm |
| imgbuf.c | 40 | CWE-22 | yanlis alarm |
| report_dao.py | 16 | CWE-89 | yanlis alarm |
| report_dao.py | 24 | CWE-338 | yanlis alarm |
| settings.js | 38 | CWE-1321 | yanlis alarm |
| settings.js | 42 | CWE-306 | yanlis alarm |
| webhook.rb | 12 | CWE-502 | yanlis alarm |
| webhook.rb | 16 | CWE-918 | yanlis alarm |
| webhook.rb | 16 | CWE-22 | yanlis alarm |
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

- **Recall (bulunan / zorunlu açık):** 20/20 = 100%
- **Precision (doğru bulgu / tüm bulgular):** 11%  (yanlış alarm: 176, doğru satır ama farklı CWE: 2)
- **Temiz dosyada yanlış alarm:** 1
