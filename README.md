# SecScan RAG – Offline Agentic Zero-day Tarayıcı

İnternetsiz bir makinede, CPU üzerinde, **Ollama + küçük açık kaynak LLM + RAG** ile kaynak koddaki sıfır gün açıklarını tespit eden agentic bir proje.

| | |
|---|---|
| **Ders** | Betik Dilleri / Güvenli Kodlama – SecScrProject2026 |
| **Grup No** | 1 |
| **Lisans** | [MIT](LICENSE) |

## Grup Üyeleri

| Ad Soyad | Öğrenci No | Rol |
|---|---|---|
| Yiğit Akçay | 24118080779 | Grup temsilcisi |

## Özet

- **LLM:** `qwen2.5:3b` (Qwen çekirdeği, ~1.9 GB, CPU'da çalışır). Alternatif olarak `llama3.2:3b` kullanılabilir.
- **Embedding:** `nomic-embed-text` (~274 MB)
- **Ticari ürün ve internet kullanılmaz.** Bütün çağrılar `localhost:11434` üzerinden yerel Ollama'ya gider.
- **Bağımlılık:** Python 3.9+ ve `numpy`. Vektör veritabanı yerine tek bir `.npy` dosyası kullanılır.
- **Agentic akış:** call graph (dosyalar arası çağrılar) → recon (regex + çok satırlı analiz araçları) → retrieve (RAG: güvenli/zafiyetli karşılaştırma + sınıf bilgisi) → check (LLM, satır bazlı) → hunt (LLM, mantık/yetki açıkları) → verify (hunt adayları için LLM ikinci tur) → report
- **Benchmark:** 11 sıfır gün seti (151 dosya, 191 açık, 13 dil) + NIST Juliet ek testi; kör yazılmış setlerde ilk denemede %40–75 (5 kör set: %53, %40, %60, %75, %50), son sürümde 191/191, %95 doğruluk (ayrıntı ve dürüstlük notu: [rag/INSTALL.md](rag/INSTALL.md#sıfır-gün-benchmarkı-internetsiz))

## Teslim İçeriği

```
rag.zip            ← teslim paketi (aşağıdaki rag/ klasörünün zip'i)
rag/
├── INSTALL.md     ← adım adım kurulum, embed ve örnek çalıştırma (How to implement)
├── Modelfile      ← Open WebUI / ollama create için "secscan" modeli
├── requirements.txt
├── ragcore.py     ← Ollama istemcisi, parçalama, vektör arama
├── build_index.py ← knowledge/*.md → index/ (embed)
├── scan.py        ← agentic tarayıcı
├── knowledge/     ← RAG eğitim seti (zafiyet sınıfları, CWE bazlı)
├── index/         ← hazır embed edilmiş indeks
├── samples/       ← örnek kodlar ve beklenen çıktılar
└── benchmark/     ← 6 sıfır gün test seti + cevap anahtarları + evaluate.py
```

## Hızlı Başlangıç

```bash
ollama pull qwen2.5:3b && ollama pull nomic-embed-text
OLLAMA_NO_CLOUD=1 ollama serve   # ayrı terminalde
unzip rag.zip && cd rag
pip install -r requirements.txt
python build_index.py
python scan.py samples/vuln_app.py
```

Ayrıntılar, offline kurulum ve Open WebUI entegrasyonu için: **[rag/INSTALL.md](rag/INSTALL.md)**

## Bilgi Tabanı (RAG eğitim seti)

| Dosya | Kapsam |
|---|---|
| `00_methodology.md` | Sıfır gün avlama yöntemi (kaynak → hedef), raporlama, yanlış alarm önleme |
| `01_memory_safety.md` | C/C++: buffer overflow, OOB read, integer overflow, off-by-one, UAF, double free, format string, NULL deref, TOCTOU, race |
| `02_injection.md` | SQLi, OS command, eval, SSTI, XSS, path traversal / Zip Slip, SSRF, XXE, deserialization, LDAP/XPath, log/CRLF, ReDoS |
| `03_auth_crypto_logic.md` | Hard-coded secret, IDOR / missing authz, JWT, zayıf kripto, zayıf random, TLS, CSRF, open redirect, mass assignment / prototype pollution, upload, bilgi sızıntısı, DoS, iş mantığı hataları |
| `04_more_classes.md` | Argüman enjeksiyonu, PHP include, JWT algoritma karışıklığı, negatif değerler, NoSQL injection, kontrolsüz boyut/indeks, dil bazlı tehlikeli fonksiyon tablosu |
| `05_safe_vs_vulnerable.md` | 23 sınıf için yan yana zafiyetli / güvenli örnekler, karar listeleri ve atlatılabilen sahte kontroller |

Bilgi tabanı CVE imzalarını değil **zafiyet sınıflarını** öğretir. Bu sayede model daha önce görülmemiş kodlardaki yeni zafiyetleri de tanıyabilir.

## Lisans

Bu proje [MIT Lisansı](LICENSE) ile lisanslanmıştır.
