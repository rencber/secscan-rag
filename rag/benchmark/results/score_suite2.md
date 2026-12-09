# Sıfır Gün Benchmark Sonucu

| Dosya | Satır | Beklenen | Durum |
|---|---|---|---|
| chunked.c | 17 | CWE-787 – negative chunk size passes the signed check, huge memcpy / no check against in_len | ✅ bulundu |
| image_decoder.c | 15 | CWE-190 – w*h*4 wraps, fread overflows the small heap buffer | ✅ bulundu |
| image_decoder.c | 12 | CWE-476 – malloc result not checked | ➖ opsiyonel |
| image_decoder.c | 21 | CWE-787 – row not checked against h | ➖ opsiyonel |
| config_loader.c | 13 | CWE-415 – line freed, then goto fail frees it again (double free) | ✅ bulundu |
| config_loader.c | 12 | CWE-476 – malloc result not checked | ➖ opsiyonel |
| sessions.c | 27 | CWE-416 – s freed inside the loop, then s->next read | ✅ bulundu |
| game_server.cpp | 14 | CWE-125 – player index from packet not checked against 64 | ✅ bulundu |
| game_server.cpp | 23 | CWE-787 – n up to 255 copied into 24-byte stack buffer | ✅ bulundu |
| game_server.cpp | 22 | CWE-191 – len - 1 underflows when len == 0 | ➖ opsiyonel |
| report_builder.py | 12 | CWE-502 – unsafe YAML loader on upload | ✅ bulundu |
| report_builder.py | 14 | CWE-1336 – SSTI: user title becomes template code | ✅ bulundu |
| report_builder.py | 22 | CWE-22 – path traversal in report name | ✅ bulundu |
| report_builder.py | 23 | CWE-79 – stored HTML from user | ➖ opsiyonel |
| profile_views.py | 13 | CWE-915 – mass assignment (is_admin, email_verified...) | ✅ bulundu |
| profile_views.py | 15 | CWE-601 – open redirect | ✅ bulundu |
| profile_views.py | 20 | CWE-639 – IDOR: any uid exported | ✅ bulundu |
| model_server.py | 17 | CWE-502 – pickle RCE through torch.load | ✅ bulundu |
| accounts.js | 12 | CWE-943 – NoSQL injection {$ne: null} login bypass | ✅ bulundu |
| accounts.js | 18 | CWE-347 – jwt.decode does not verify signature: forged admin | ✅ bulundu |
| accounts.js | 24 | CWE-601 – open redirect | ✅ bulundu |
| accounts.js | 12 | CWE-256 – plaintext password storage | ➖ opsiyonel |
| settings_store.js | 15 | CWE-1321 – prototype pollution via __proto__.x path | ✅ bulundu |
| upload.php | 8 | CWE-434 – user-chosen extension (.php) saved in web root | ✅ bulundu |
| upload.php | 12 | CWE-89 – SQL injection via sprintf | ✅ bulundu |
| proxy.go | 11 | CWE-918 – SSRF | ✅ bulundu |
| proxy.go | 22 | CWE-789 – attacker-sized allocation, negative n panics | ✅ bulundu |
| proxy.go | 13 | CWE-209 – internal error text returned | ➖ opsiyonel |
| JobRunner.java | 12 | CWE-502 – Java deserialization from network | ✅ bulundu |
| JobRunner.java | 19 | CWE-78 – argument / command injection | ✅ bulundu |
| frame.rs | 13 | CWE-125 – len from frame not checked: out-of-bounds read in unsafe | ✅ bulundu |
| spool.py | 9 | CWE-367 – setuid TOCTOU: access() then open() on a symlink | ✅ bulundu |
| spool.py | 14 | CWE-377 – insecure temp file (race, symlink) | ✅ bulundu |
| spool.py | 17 | CWE-78 – TMPDIR / PATH controlled in setuid context | ✅ bulundu |

## Eşleşmeyen bulgular
| Dosya | Satır | CWE | Tür |
|---|---|---|---|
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
| plugin_installer.py | 20 | CWE-22 | yanlis alarm |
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
| JobRunner.java | 19 | CWE-89 | yanlis CWE |
| config_loader.c | 9 | CWE-22 | yanlis alarm |
| config_loader.c | 26 | CWE-416 | yanlis alarm |
| spool.py | 15 | CWE-22 | yanlis CWE |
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

- **Recall (bulunan / zorunlu açık):** 26/26 = 100%
- **Precision (doğru bulgu / tüm bulgular):** 14%  (yanlış alarm: 167, doğru satır ama farklı CWE: 2)
- **Temiz dosyada yanlış alarm:** 0
