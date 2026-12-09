# Sıfır Gün Benchmark Sonucu

| Dosya | Satır | Beklenen | Durum |
|---|---|---|---|
| report_export.py | 11 | CWE-502 – Request body deserialized with full yaml.Loader (arbitrary object construction) | ✅ bulundu |
| report_export.py | 22 | CWE-78 – owner/title from YAML profile flow through two helpers into a shell string run by os.popen | ✅ bulundu |
| notify_worker.js | 20 | CWE-78 – JSON body fields stored on Job object, interpolated into command executed by promisified child_process.exec; quote-escaping does not stop $() / unquoted channel | ✅ bulundu |
| welcome.go | 6 | CWE-79 – HTML page rendered with text/template (no autoescaping); name query param reflected | ✅ bulundu |
| welcome.go | 27 | CWE-601 – Open redirect: 'next' only checked for leading '/', so //evil.com or /\evil.com passes | ✅ bulundu |
| RuleEngine.java | 17 | CWE-94 – User-supplied formula stored in map then evaluated by ScriptEngine.eval (code injection) | ✅ bulundu |
| RuleEngine.java | 32 | CWE-78 – sku parameter concatenated into sh -c command via Runtime.exec(String[]) | ✅ bulundu |
| record.c | 14 | CWE-193 – Off-by-one bounds check (> instead of >=) allows writing fields[16] | ✅ bulundu |
| record.c | 22 | CWE-190 – size_t length truncated to int for the size check/allocation while memcpy uses the full length -> heap overflow | ✅ bulundu |
| OrderController.kt | 23 | CWE-639 – IDOR: updateLine never checks order.ownerId against principal (get() does) | ✅ bulundu |
| OrderController.kt | 32 | CWE-20 – Negative/zero quantity accepted, producing negative order total | ✅ bulundu |
| feed_import.rb | 14 | CWE-78 – Attacker-controlled manifest 'source' passed to Kernel#open ('|cmd' executes a command, also arbitrary file read) | ✅ bulundu |
| TokenService.cs | 24 | CWE-347 – JWT with alg 'none' accepted without signature verification | ✅ bulundu |
| TokenService.cs | 32 | CWE-327 – AES in ECB mode used to protect card references | ✅ bulundu |
| image_proxy.ts | 12 | CWE-918 – SSRF: raw string prefix check bypassed with https://cdn.partner-images.com@169.254.169.254/ or .com.evil.net | ✅ bulundu |
| image_proxy.ts | 18 | CWE-117 – Untrusted src logged without neutralizing CR/LF (log injection) | ➖ opsiyonel |

## Eşleşmeyen bulgular
| Dosya | Satır | CWE | Tür |
|---|---|---|---|
| ProfileResource.java | 17 | CWE-611 | yanlis alarm |
| ProfileResource.java | 30 | CWE-611 | yanlis alarm |
| SessionRoutes.kt | 21 | CWE-347 | yanlis alarm |
| SessionRoutes.kt | 31 | CWE-862 | yanlis alarm |
| WalletController.scala | 29 | CWE-840 | yanlis alarm |
| orders.py | 29 | CWE-89 | yanlis alarm |
| orders.py | 38 | CWE-639 | yanlis alarm |
| packet.c | 28 | CWE-787 | yanlis alarm |
| reports.rb | 18 | CWE-918 | yanlis alarm |
| reports.rb | 20 | CWE-78 | yanlis alarm |
| reports.rb | 29 | CWE-502 | yanlis alarm |
| uploads.go | 19 | CWE-22 | yanlis alarm |
| uploads.go | 27 | CWE-22 | yanlis alarm |
| webhook.ts | 25 | CWE-918 | yanlis alarm |
| webhook.ts | 32 | CWE-601 | yanlis alarm |
| export_v2.py | 37 | CWE-88 | yanlis alarm |
| notify_worker.js | 6 | CWE-78 | yanlis alarm |

- **Recall (bulunan / zorunlu açık):** 15/15 = 100%
- **Precision (doğru bulgu / tüm bulgular):** 47%  (yanlış alarm: 17, doğru satır ama farklı CWE: 0)
- **Temiz dosyada yanlış alarm:** 1
