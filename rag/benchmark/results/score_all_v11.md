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
| log_format.c | 10 | CWE-787 – snprintf returns the would-be length: off passes LINE_MAX, size wraps, next write overflows | ✅ bulundu |
| log_format.c | 16 | CWE-787 – strncat size must be the remaining space, not sizeof buf | ✅ bulundu |
| log_format.c | 18 | CWE-787 – unknown size of line | ✅ bulundu |
| charset.c | 11 | CWE-125 – signed char index is negative for bytes >= 0x80 | ✅ bulundu |
| media_api.py | 16 | CWE-22 – upload filename with ../ writes anywhere | ✅ bulundu |
| media_api.py | 18 | CWE-78 – filename quote breaks out of shell string | ✅ bulundu |
| media_api.py | 26 | CWE-22 – tar slip via unpack_archive | ✅ bulundu |
| media_api.py | 32 | CWE-22 – path traversal | ✅ bulundu |
| media_api.py | 37 | CWE-918 – SSRF | ✅ bulundu |
| signup.py | 8 | CWE-798 – hard-coded webhook secret | ✅ bulundu |
| signup.py | 16 | CWE-916 – fast unsalted password hash | ✅ bulundu |
| signup.py | 24 | CWE-208 – non-constant-time compare | ✅ bulundu |
| converter.js | 13 | CWE-22 – path traversal | ✅ bulundu |
| converter.js | 17 | CWE-78 – command injection | ✅ bulundu |
| converter.js | 23 | CWE-94 – vm is not a sandbox: RCE | ✅ bulundu |
| UserController.java | 17 | CWE-89 – SQL injection | ✅ bulundu |
| UserController.java | 22 | CWE-601 – open redirect | ✅ bulundu |
| profile.go | 14 | CWE-89 – SQL injection | ✅ bulundu |
| profile.go | 17 | CWE-79 – template.HTML disables escaping of stored bio | ✅ bulundu |
| admin.php | 5 | CWE-621 – extract() lets attacker set $is_admin | ✅ bulundu |
| admin.php | 7 | CWE-697 – loose == with 0e magic hash + MD5 | ✅ bulundu |
| admin.php | 14 | CWE-22 – path traversal | ✅ bulundu |
| backups_controller.rb | 5 | CWE-78 – command injection | ✅ bulundu |
| backups_controller.rb | 10 | CWE-502 – Ruby Marshal deserialization | ✅ bulundu |
| backups_controller.rb | 15 | CWE-639 – IDOR | ✅ bulundu |
| DiagController.cs | 11 | CWE-78 – command injection | ✅ bulundu |
| DiagController.cs | 20 | CWE-502 – BinaryFormatter deserialization | ✅ bulundu |
| thumbnails.py | 14 | CWE-78 – inter-procedural command injection: src from query reaches shell=True helper | ✅ bulundu |
| thumbnails.py | 30 | CWE-918 – prefix allowlist bypass: https://api.partner.com.evil.io / @evil | ✅ bulundu |
| thumbnails.py | 39 | CWE-918 – substring host check: cdn.example.com.evil.io | ✅ bulundu |
| vault.py | 13 | CWE-327 – ECB mode leaks patterns | ✅ bulundu |
| vault.py | 9 | CWE-329 – static zero IV | ✅ bulundu |
| vault.py | 23 | CWE-338 – share link id from non-crypto PRNG | ✅ bulundu |
| prefs.js | 13 | CWE-1321 – prototype pollution through recursive merge of req.body (__proto__) | ✅ bulundu |
| prefs.js | 28 | CWE-915 – mass assignment: user can set role/isAdmin | ✅ bulundu |
| packet.c | 11 | CWE-195 – signed length: negative len passes check, memcpy gets huge size_t | ✅ bulundu |
| packet.c | 19 | CWE-197 – sum truncated to 16 bits: small malloc, large copy | ✅ bulundu |
| packet.c | 31 | CWE-193 – off-by-one: writes tags[8] | ✅ bulundu |
| strbuf.c | 15 | CWE-416 – stale pointer after realloc | ✅ bulundu |
| routes.go | 32 | CWE-306 – admin route without requireAdmin | ✅ bulundu |
| routes.go | 25 | CWE-78 – command injection via sh -c | ✅ bulundu |
| routes.go | 12 | CWE-290 – role from client header | ➖ opsiyonel |
| feed_import.py | 10 | CWE-611 – XXE with lxml entity resolution and network | ✅ bulundu |
| feed_import.py | 20 | CWE-94 – eval with empty builtins is escapable | ✅ bulundu |
| OrderReport.kt | 13 | CWE-89 – Kotlin string template SQL | ✅ bulundu |
| OrderReport.kt | 19 | CWE-78 – sh -c with interpolated host | ✅ bulundu |
| reset.php | 8 | CWE-697 – strcmp(array) returns NULL == 0: reset bypass | ✅ bulundu |
| reset.php | 14 | CWE-601 – open redirect | ✅ bulundu |
| files_controller.rb | 6 | CWE-22 – path traversal on upload | ✅ bulundu |
| files_controller.rb | 12 | CWE-502 – unsafe YAML deserialization | ✅ bulundu |
| files_controller.rb | 18 | CWE-94 – eval of request param | ✅ bulundu |
| catalog_repo.py | 14 | CWE-89 – cross-file SQLi: term comes from /search in catalog_api.py | ✅ bulundu |
| catalog_api.py | 21 | CWE-22 – absolute path: os.path.join ignores EXPORTS when name starts with / (no .. needed) | ✅ bulundu |
| catalog_api.py | 28 | CWE-502 – pandas read_pickle = pickle deserialization | ✅ bulundu |
| catalog_api.py | 43 | CWE-862 – PUT has no owner check (GET has one) | ✅ bulundu |
| token_auth.js | 11 | CWE-22 – JWT kid path traversal: kid=../../../dev/null -> empty key | ✅ bulundu |
| token_auth.js | 7 | CWE-1333 – nested quantifier (x+)+ : catastrophic backtracking | ✅ bulundu |
| token_auth.js | 30 | CWE-601 – //evil.com passes startsWith('/') | ✅ bulundu |
| items.c | 18 | CWE-190 – 32-bit multiplication wraps: small malloc, loop writes count items | ✅ bulundu |
| conn.c | 25 | CWE-416 – cross-function UAF: handle_line frees c, caller writes c->bytes_in | ✅ bulundu |
| conn.c | 19 | CWE-134 – client line used as format string | ✅ bulundu |
| ledger.go | 21 | CWE-362 – unsynchronised check-then-act from concurrent goroutines: double spend | ✅ bulundu |
| ledger.go | 36 | CWE-22 – zip slip | ✅ bulundu |
| ledger.go | 20 | CWE-476 – nil account / negative amount | ➖ opsiyonel |
| AccountController.java | 16 | CWE-915 – entity binding: client sets role/balance/passwordHash | ✅ bulundu |
| AccountController.java | 23 | CWE-200 – returns full user incl. passwordHash | ➖ opsiyonel |
| theme.php | 10 | CWE-98 – sanitised $theme computed, raw $_GET used in include | ✅ bulundu |
| theme.php | 13 | CWE-79 – CSS injection inside style block | ➖ opsiyonel |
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
| report_dao.py | 11 | CWE-89 – SQL injection: owner query arg concatenated into WHERE clause by helper _where() | ✅ bulundu |
| report_dao.py | 24 | CWE-330 – Password reset token generated with non-cryptographic random module | ✅ bulundu |
| backup.go | 14 | CWE-78 – Command injection: label query param embedded in sh -c string passed via arg slice | ✅ bulundu |
| backup.go | 28 | CWE-22 – Zip slip: uploaded archive entry names joined to dest without containment check | ✅ bulundu |
| DirectoryService.java | 23 | CWE-90 – LDAP injection: uid request param formatted into search filter | ✅ bulundu |
| DirectoryService.java | 34 | CWE-643 – XPath injection: X-Role header and resource param concatenated into XPath expression | ✅ bulundu |
| settings.js | 15 | CWE-1321 – Prototype pollution: recursive merge of request body without __proto__/constructor filtering | ✅ bulundu |
| settings.js | 42 | CWE-306 – Admin route deleting sessions has no authentication/authorization middleware | ✅ bulundu |
| imgbuf.c | 18 | CWE-190 – Integer overflow in 32-bit size calc from file header -> undersized malloc -> heap overflow on fread | ✅ bulundu |
| AccountController.cs | 38 | CWE-915 – Mass assignment: model binding onto User entity lets caller set IsAdmin/CreditLimit | ✅ bulundu |
| AccountController.cs | 46 | CWE-208 – Service key compared with non-constant-time string equality | ✅ bulundu |
| download.php | 10 | CWE-22 – Path traversal: doc GET param joined to tenant dir two calls away, then readfile | ✅ bulundu |
| webhook.rb | 12 | CWE-502 – Insecure deserialization: Marshal.load on cookie value | ✅ bulundu |
| webhook.rb | 16 | CWE-918 – SSRF: user-supplied callback_url fetched server-side with open-uri | ✅ bulundu |
| LinkPreview.kt | 33 | CWE-611 – XXE: request body parsed with default DocumentBuilderFactory (DTDs/external entities enabled) | ✅ bulundu |
| imgbuf.c | 29 | CWE-367 – TOCTOU: access() check followed by fopen on same path | ✅ bulundu |
| download.php | 19 | CWE-113 – Header injection: name param placed in Content-Disposition unsanitized (PHP blocks raw CRLF, but quote injection possible) | ➖ opsiyonel |
| LinkPreview.kt | 15 | CWE-918 – SSRF bypass: host allowlist checked only on initial URL while client follows redirects | ✅ bulundu |

## Eşleşmeyen bulgular
| Dosya | Satır | CWE | Tür |
|---|---|---|---|
| page.php | 14 | CWE-89 | yanlis CWE |
| plugin_installer.py | 18 | CWE-434 | yanlis CWE |
| ring_buffer.c | 33 | CWE-787 | yanlis alarm |
| JobRunner.java | 19 | CWE-89 | yanlis CWE |
| config_loader.c | 9 | CWE-22 | yanlis alarm |
| config_loader.c | 26 | CWE-416 | yanlis alarm |
| spool.py | 15 | CWE-22 | yanlis CWE |
| converter.js | 17 | CWE-94 | yanlis CWE |
| media_api.py | 38 | CWE-22 | yanlis CWE |
| feed_import.py | 18 | CWE-840 | yanlis CWE |
| notify.py | 20 | CWE-639 | yanlis CWE |
| safe_hash.c | 21 | CWE-787 | yanlis alarm |
| DirectoryService.java | 34 | CWE-90 | yanlis CWE |
| imgbuf.c | 30 | CWE-22 | yanlis CWE |
| imgbuf.c | 40 | CWE-22 | yanlis alarm |
| webhook.rb | 16 | CWE-22 | yanlis CWE |

- **Recall (bulunan / zorunlu açık):** 137/137 = 100%
- **Precision (doğru bulgu / tüm bulgular):** 97%  (yanlış alarm: 5, doğru satır ama farklı CWE: 11)
- **Temiz dosyada yanlış alarm:** 2
