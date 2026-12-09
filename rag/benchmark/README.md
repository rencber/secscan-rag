# Sıfır gün benchmark'ı

Tarayıcının daha önce görmediği kodlardaki açıkları ne kadar bulduğunu ölçer. İnternet gerekmez.

Her `suiteN/` klasöründe zafiyetli kaynak dosyaları, en az bir **temiz kontrol dosyası** (`safe_*`) ve bir cevap anahtarı (`truth.json`) bulunur.
Cevap anahtarı her açığı satır numarasıyla değil **koddan benzersiz bir parçayla** tarif eder; değerlendirici satırı kendisi bulur ve ±2 satır toleransla eşleştirir.
Her açık için kabul edilen CWE listesi vardır (ör. tar slip için CWE-22 / CWE-23 / CWE-59). `"optional": true` olan açıklar bulunursa doğru sayılır, bulunmazsa ceza yoktur.

## Çalıştırma

```bash
python benchmark/evaluate.py --suite suite4            # tek set
python benchmark/evaluate.py --suite suite4 --suite suite5
python benchmark/evaluate.py                           # truth.json'u olan bütün setler
python benchmark/evaluate.py --suite suite4 --report results/report_suite4.json   # taramadan, var olan raporu puanla
```

Çıktı: her açık için ✅ / ❌, eşleşmeyen bulgular (yanlış alarm / doğru satır farklı CWE) ve özet:

- **Recall** = bulunan zorunlu açık / zorunlu açık
- **Precision** = doğru bulgu / (doğru bulgu + yanlış alarm)
- **Temiz dosyada yanlış alarm** = `safe_*` dosyalarında üretilen bulgu sayısı

Sonuçlar `results/score_<set>.md` ve `results/report_<set>.json|md` dosyalarına yazılır.

## Setler

| Set | İçerik | Dosya | Zorunlu açık |
|---|---|---|---|
| suite1 | TLV ayrıştırıcı, tar slip, JWT alg, negatif tutar, Go/PHP/Java/JS | 9 | 20 |
| suite2 | UAF, double free, SSTI, NoSQLi, prototype pollution, Rust unsafe... | 18 | 26 |
| suite3 | snprintf birikimi, işaretli char, FastAPI, C#, Ruby, PHP type juggling | 13 | 25 |
| suite4 (zor) | fonksiyonlar arası akış, allowlist atlatma, işaretli uzunluk, realloc, ECB/IV, Kotlin | 14 | 23 |
| suite5 (çok zor) | dosyalar arası SQLi, yanlış değişkeni temizleme, race, JWT kid, ReDoS, fonksiyonlar arası UAF | 12 | 14 |
| suite6 | saklanmış SSRF, str.format enjeksiyonu, autoescape kapalı, negatif hash indeksi, C# XXE, Rails public_send | 11 | 14 |
| suite7 | **kör yazıldı** (yazar tarayıcıyı ve diğer setleri görmedi): LDAP, XPath, prototype pollution, korumasız admin rotası, 32-bit boyut taşması, mass assignment, sabit-zamanlı olmayan karşılaştırma, Marshal.load, XXE | 13 | 15 |
| suite8 | **kör yazıldı**, en zor: veri 2–3 yardımcı fonksiyondan geçiyor; yaml.load, os.popen, promisify(exec), Go text/template, ScriptEngine.eval, Runtime.exec sh -c, off-by-one, size_t→int kesme, IDOR, eksi miktar, Ruby open pipe, JWT none, ECB, SSRF önek kontrolü | 13 | 15 |
| suite9 | **kör yazıldı**, günlük kod incelemesi karışımı: ORDER BY SQLi, send_file traversal, webhook SSRF, CORS + credentials, dangerouslySetInnerHTML, IDOR, eksi tutar, 32-bit taşma, syslog format, XXE, sh -c, unserialize, doğrulamasız JWT, gömülü DB parolası, java.util.Random | 13 | 15 |
| suite10 | **kör yazıldı** (v15 için hold-out): ORDER BY f-string SQLi, axios SSRF, hata sayfasında XSS, jwt.decode, zip slip, sh -c, XXE, IDOR, Marshal.load cookie, memcpy taşması, System.Random token, gömülü SMTP parolası | 11 | 12 |
| suite11 | **kör yazıldı** (v16 için hold-out): Go IDOR + callback SSRF, Ruby system() + açık yönlendirme, zaman tohumlu Random, PHP XXE, req.body mass assignment, uint32 taşma + off-by-one, C# LDAP, Jinja SSTI, gömülü SECRET_KEY | 11 | 12 |
| suite_juliet | NIST Juliet 1.3'ten 39 dosya (bilinen açıklar, sıfır gün değil); `build_juliet.py` ile üretildi | 39 | 39 |

## Dürüstlük notu

Setleri ve tarayıcıyı aynı kişi yazdı, bu yüzden bir set tarayıcıyı geliştirmek için kullanıldıktan sonra o setteki sonuç iyimserdir.
Bu nedenle her set **önce hiç görülmeden** bir kez çalıştırıldı ("hold-out" sonucu), ancak ondan sonra eksikleri kapatmak için kullanıldı.
Gerçek başarıyı gösteren sayı hold-out sonucudur.
