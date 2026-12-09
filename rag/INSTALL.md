# SecScan RAG – Kurulum ve Kullanım (How to Implement)

Bu doküman, SecScan RAG'ın **internetsiz bir makinede** Ollama üzerinde nasıl çalıştırılacağını adım adım anlatır.
İki yol var, ikisi de aynı bilgi tabanını (`knowledge/`) kullanır:

| Yol | Ne için | Gereken |
|---|---|---|
| **A. Komut satırı tarayıcı** (önerilen) | Bir dosyayı/klasörü tarayıp satır numaralı zafiyet raporu almak | Ollama + Python 3.9+ + numpy |
| **B. Open WebUI** | Sohbet arayüzünden kod yapıştırıp sormak | Ollama + Open WebUI (Docker) |

Kullanılan modeller (CPU'da çalışır, toplam ~2.2 GB):

| Rol | Model | Boyut |
|---|---|---|
| LLM | `qwen2.5:3b` | ~1.9 GB |
| Embedding | `nomic-embed-text` | ~274 MB |

> 8 GB RAM'de rahat çalışır. Daha güçlü bir makinede `SECSCAN_LLM=qwen2.5:7b` veya `llama3.1:8b` verilebilir.
> 27B gibi büyük modeller ve kod-özel (codex tipi) modeller **kullanılmamalıdır**.

---

## 0. Modelleri internet varken bir kez indirme (offline hazırlık)

Değerlendirme makinesi internetsizse modeller önceden indirilip kopyalanır.

İnternetli makinede:

```bash
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
```

Modeller şu klasörde durur: Linux/WSL `~/.ollama/models` (servis olarak kuruluysa `/usr/share/ollama/.ollama/models`), macOS `~/.ollama/models`.
Bu klasörü USB ile hedef makinede aynı yere kopyalayın, ya da `OLLAMA_MODELS` ortam değişkeniyle gösterin:

```bash
OLLAMA_MODELS=/media/usb/ollama/models ollama serve
```

Doğrulama (internetsiz):

```bash
ollama list
```

Çıktıda `qwen2.5:3b` ve `nomic-embed-text` görünmelidir.

---

## A. Komut satırı tarayıcı (Ubuntu / WSL / macOS)

### A1. Ollama'yı kurma

**Ubuntu / WSL2 (Ubuntu 22.04+):**

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Bu adım internet ister. Offline makinede `ollama-linux-amd64.tgz` dosyası önceden indirilip `sudo tar -C /usr -xzf ollama-linux-amd64.tgz` ile kurulur.

**macOS:**

```bash
brew install ollama
```

Sunucuyu başlatın (ayrı bir terminalde açık kalsın). `OLLAMA_NO_CLOUD=1` Ollama'nın bulut özelliklerini kapatır, böylece hiçbir istek makineden dışarı çıkmaz:

```bash
OLLAMA_NO_CLOUD=1 ollama serve
```

WSL/Ubuntu'da kurulum betiği Ollama'yı bir systemd servisi olarak da başlatır. Servisi kullanmak isterseniz ayarı servise verin:

```bash
sudo systemctl edit ollama        # açılan dosyaya şunları yazın:
#   [Service]
#   Environment="OLLAMA_NO_CLOUD=1"
sudo systemctl restart ollama
```

macOS'ta dizüstü kapağı kapanırsa ya da harici diskteki modellerle çalışılıyorsa uyku taramayı keser; uykuyu engellemek için:

```bash
caffeinate -i env OLLAMA_NO_CLOUD=1 ollama serve
```

**İnternetsiz çalıştığını doğrulama.** Tarama sürerken başka bir terminalde:

```bash
# Linux / WSL
ss -tnp | grep -E "ollama|python"
# macOS
lsof -i -P | grep -E "ollama|python"
```

Yalnızca `127.0.0.1` bağlantıları görünmelidir (python ↔ ollama). Tarayıcı kodunda tek ağ adresi `http://localhost:11434` dir.

Ollama zaten Docker içinde çalışıyorsa (`ollama/ollama` imajı, port 11434) bu adım atlanır. Tarayıcı `http://localhost:11434` adresine bağlanır. Farklı bir adres için `OLLAMA_HOST` verin:

```bash
export OLLAMA_HOST=http://127.0.0.1:11434
```

### A2. Projeyi açma

```bash
unzip rag.zip
cd rag
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Tek bağımlılık `numpy`'dir. Offline makinede `pip download numpy -d wheels/` ile önceden indirilen wheel `pip install --no-index --find-links wheels/ numpy` ile kurulur.
Ubuntu'da `sudo apt install python3-numpy` da yeterlidir.

### A3. RAG'ı embed etme (indeks oluşturma)

```bash
python build_index.py
```

Beklenen çıktı:

```
[*] 6 dosya, 70 parca bulundu. Embedding modeli: nomic-embed-text
[+] Index yazildi: .../rag/index  (70 x 768, 5.2 sn)
```

Bu adım `knowledge/*.md` dosyalarını `## ` başlıklarından parçalara böler, her parçayı `nomic-embed-text` ile 768 boyutlu vektöre çevirir ve `index/vectors.npy` + `index/chunks.json` olarak kaydeder.
Ayrı bir vektör veritabanı gerekmez: 70 x 768'lik matris numpy ile bellekte tutulur, arama kosinüs benzerliğidir.

| Bilgi tabanı dosyası | İçerik |
|---|---|
| `00_methodology.md` | Kaynak → hedef (source → sink) yöntemi, raporlama, yanlış alarmdan kaçınma |
| `01_memory_safety.md` | C/C++: taşmalar, OOB okuma, integer overflow/underflow, UAF, double free, format string, TOCTOU, race |
| `02_injection.md` | SQLi, komut enjeksiyonu, kod/şablon enjeksiyonu, XSS, path traversal, SSRF, XXE, deserialization, ReDoS |
| `03_auth_crypto_logic.md` | Gömülü sır, yetki/IDOR, kimlik doğrulama, zayıf kripto, rastgelelik, TLS, CSRF, open redirect, mass assignment, upload, iş mantığı |
| `04_more_classes.md` | Argüman enjeksiyonu, PHP include, JWT algoritma karışıklığı, negatif değerler, NoSQL injection, kontrolsüz boyut/indeks, dil bazlı tehlikeli fonksiyon tablosu |
| `05_safe_vs_vulnerable.md` | 23 sınıf için yan yana **zafiyetli / güvenli** örnekler ve karar listesi ("şu kontrol varsa güvenli, yoksa zafiyet"), atlatılabilen sahte kontroller (`'..' not in name`, `startsWith('/')`, `url.startswith(trusted)`...). Her aday satır için modele önce bu bölüm verilir |
Zip içinde hazır bir indeks zaten vardır. Bilgi tabanını değiştirdiğinizde komutu tekrar çalıştırmanız yeterli.

### A4. Kod tarama

Tek dosya:

```bash
python scan.py samples/vuln_app.py
```

Bütün bir klasör, rapor dosyaya yazılarak:

```bash
python scan.py /path/to/test_kodlari --out rapor.md
```

Seçenekler:

| Bayrak | Anlamı |
|---|---|
| `--out rapor.md` | Markdown rapor + yanında `rapor.json` |
| `--fast` | HUNT turunu atla, sadece recon'un işaretlediği satırları kontrol et (daha hızlı) |
| `--no-verify` | HUNT adaylarının ikinci doğrulama turunu atla (daha hızlı, daha çok yanlış alarm) |
| `--window 80` | HUNT turundaki pencerenin satır sayısı |
| `-k 4` | HUNT turunda RAG'dan kaç parça getirileceği |

Model değiştirmek için:

```bash
SECSCAN_LLM=llama3.2:3b python scan.py samples/vuln_server.c
```

### A5. Örnek çalıştırma

```
$ python scan.py samples/vuln_app.py
[*] Model: qwen2.5:3b | 1 dosya | RAG: 38 parca

[RECON]   samples/vuln_app.py  (Python, 41 satir, 4 riskli nokta, 9 girdi kaynagi)
[CHECK]   satir   17 CWE-89    RAG=CWE-89    -> ZAFIYET (4 sn)
[VERIFY]  satir   17 CWE-89: ONAYLANDI - The SQL query at line 17 is built using user-controlled input (uid) without p...
[CHECK]   satir   24 CWE-78    RAG=CWE-78    -> ZAFIYET (5 sn)
[VERIFY]  satir   24 CWE-78: ONAYLANDI - The code at line 24 uses `os.popen` with a user-controlled `host` parameter, ...
[CHECK]   satir   31 CWE-22    RAG=CWE-22    -> ZAFIYET (5 sn)
[VERIFY]  satir   31 CWE-22: ONAYLANDI - The function `send_file` is used with an attacker-controlled filename, which ...
[CHECK]   satir   36 CWE-502   RAG=CWE-502   -> ZAFIYET (6 sn)
[VERIFY]  satir   36 CWE-502: ONAYLANDI - The `pickle.loads(request.data)` function directly deserializes data from th...
[HUNT]    satir 1-41: 3 yeni aday (11 sn)
[VERIFY]  satir   15 CWE-862: ONAYLANDI - The provided code at line 15 does not include any authorization checks to en...

# SecScan RAG Raporu

- Model: `qwen2.5:3b`  
- Taranan dosya: 1  
- Bulgu: **5**  
- Sure: 50 sn

## 1. [CRITICAL] CWE-862 - Missing Authorization / IDOR
- Konum: `samples/vuln_app.py:15`
- Kanit: request.args.get("id") without checking if the user is authorized to access the user with the provided id
- Duzeltme: Add ownership checks on every object access, such as checking if the user is the owner of the requested us...
...
```

Gerçek çıktıların tamamı `samples/expected/` klasöründedir (M2, 8 GB RAM, `qwen2.5:3b`):

| Örnek | İçindeki zafiyet | Bulunan | Süre |
|---|---|---|---|
| `vuln_app.py` (Flask) | SQLi, command injection, path traversal, pickle | 4/4 + 1 eksik yetkilendirme (CWE-862) | ~50 sn |
| `vuln_server.c` (paket ayrıştırıcı) | format string, stack overflow, OOB read, integer overflow | 4/4 | ~40 sn |
| `vuln_api.js` (Express) | prototype pollution, SSRF, IDOR | 3/3 + 1 mass assignment | ~35 sn |
| `safe_app.py` (aynı uygulamanın güvenli hali) | yok | 0 yanlış alarm | ~5 sn |

---

## B. Open WebUI ile kullanım (Docker)

Ollama ve Open WebUI zaten kuruluysa:

1. **Modeli oluşturun** (Ollama'nın çalıştığı makinede, `rag/` klasöründe):

   ```bash
   ollama create secscan -f Modelfile
   ```

   Ollama Docker içindeyse dosyayı container'a kopyalayın:

   ```bash
   docker cp Modelfile ollama:/tmp/Modelfile
   docker exec ollama ollama create secscan -f /tmp/Modelfile
   ```

2. **Embedding'i yerelde tutun:** *Admin Panel → Settings → Documents* bölümünde *Embedding Model Engine* = **Ollama**, model = **nomic-embed-text** seçin. Open WebUI'nin internetten model indirmemesi için Docker'ı `-e OFFLINE_MODE=true` ile başlatın.
3. **Bilgi tabanını yükleyin:** *Workspace → Knowledge → + Create* ile `SecScan KB` adlı bir koleksiyon açın ve `knowledge/` içindeki 6 `.md` dosyasını yükleyin. Open WebUI bunları otomatik embed eder.
4. **Modele bağlayın:** *Workspace → Models → + Create*. Base model = `secscan`, Knowledge = `SecScan KB`. Kaydedin.
5. **Kullanın:** Yeni sohbette `SecScan` modelini seçip kodu yapıştırın, örneğin: *"Bu koddaki güvenlik açıklarını satır numarasıyla bul"*.

Open WebUI'yi sıfırdan kurmak için (Ollama host makinede çalışırken):

```bash
docker run -d -p 3000:8080 --add-host=host.docker.internal:host-gateway \
  -e OLLAMA_BASE_URL=http://host.docker.internal:11434 -e OFFLINE_MODE=true \
  -v open-webui:/app/backend/data --name open-webui ghcr.io/open-webui/open-webui:main
```

Tarayıcıdan `http://localhost:3000` adresini açın.

> Satır numaralı, doğrulamalı ve klasör bazlı tarama için **A yolu** daha isabetlidir: recon ve doğrulama adımları yalnızca orada var.

---

## Mimari (agentic akış)

```
proje ──► 0. CALL GRAPH: hangi fonksiyon hangi dosyadan, hangi argümanla çağrılıyor
                     │        (girdi başka dosyada alınıp açık bu dosyadaysa model bunu görür)
                     ▼
kaynak kod ──► 1. RECON (araçlar, LLM yok):
                     │   - tek satır kuralları: ~70 tehlikeli fonksiyon kalıbı, 10+ dil
                     │   - çok satırlı kontroller: alt sınırı olmayan sayı, uzunluk - sabit,
                     │     bayttan çözülen indeks, döngüde free, snprintf birikimi,
                     │     işaretli char indeks, <= döngüsü, kilitsiz kontrol-sonra-değiştir,
                     │     fonksiyonlar arası UAF, sahiplik kontrolü unutulmuş handler,
                     │     yetki ara katmanı unutulmuş rota
                     │   - kesin güvenli kalıplar kodla elenir: sizeof sınırı, sabit argüman,
                     │     realpath/Clean + önek kontrolü, calloc, String() dönüşümü...
                     ▼
              2. RETRIEVE (nomic-embed-text): satırın CWE'sine ait bilgi tabanı
                     │        bölümü + en benzer kalıplar
                     ▼
              3. CHECK (qwen2.5:3b, JSON): her aday satır için tek odaklı soru
                     │        "Bu satır gerçekten sömürülebilir mi?" → bulgu
                     ▼
              4. HUNT: regex'in göremediği mantık / yetki / sıfır gün açıkları
                     │        için pencere bazlı açık uçlu tarama
                     ▼
              5. VERIFY: HUNT adayları şüpheci ikinci bir LLM çağrısıyla
                     │        onaylanır/reddedilir (saldırgan girdisi gösterilemezse ret)
                     ▼
              6. REPORT (Markdown + JSON)
```

Neden bu tasarım: 3B'lik küçük bir model bütün dosyayı tek seferde inceleyince açıkların çoğunu kaçırıyor. Aynı model **tek bir satır, o satırın CWE bilgisi ve girdi kaynakları** ile sorulduğunda isabetli cevap veriyor. Bu yüzden zor kısım (nereye bakılacağı) araçlara, karar kısmı RAG destekli modele bırakılır.

Sıfır gün tespiti neden çalışıyor: Bilgi tabanı CVE imzaları yerine **zafiyet sınıflarını** (kaynak → hedef akışı, tehlikeli fonksiyonlar, güvenli/güvensiz karşılaştırmaları) öğretir. Model daha önce hiç görülmemiş bir kodda aynı kalıbı tanır.

## Sıfır gün benchmark'ı (internetsiz)

`benchmark/` klasöründe 11 sıfır gün test seti var: 151 kaynak dosya, 191 zorunlu açık, 37 temiz kontrol dosyası, 13 dil (C, C++, C#, Go, Java, JavaScript, TypeScript, Kotlin, PHP, Python, Ruby, Rust, Swift). Ayrıca NIST Juliet'ten 39 dosyalık bir bilinen-açık seti var.
Açıkların hiçbiri gerçek bir CVE değil; hepsi bu proje için yazılmış, modelin eğitiminde görmüş olamayacağı kodlardır. Ayrıntı: `benchmark/README.md`.

```bash
python benchmark/evaluate.py --suite suite7
```

```
| DirectoryService.java | 23 | CWE-90 – LDAP injection: uid request param formatted into search filter | ✅ bulundu |
| DirectoryService.java | 34 | CWE-643 – XPath injection: X-Role header and resource param concatenated into XPath expression | ✅ bulundu |
...
- **Recall (bulunan / zorunlu açık):** 15/15 = 100%
- **Precision (doğru bulgu / tüm bulgular):** 94%
- **Temiz dosyada yanlış alarm:** 0

Kayıtlı bir raporu Ollama olmadan yeniden puanlamak için: `python benchmark/evaluate.py --suite suite7 --report benchmark/results/report_suite7_v11.json`
```

**Sonuçlar** (M2, 8 GB RAM, `qwen2.5:3b`, tamamen internetsiz). Her set önce **hiç görülmeden** bir kez çalıştırıldı ("ilk görüş"), sonra eksikleri kapatmak için kullanıldı. Gerçek başarıyı gösteren sütun "ilk görüş"tür; "son sürüm" sütunu o setlere bakılarak geliştirildiği için iyimserdir.

| Set | Zorunlu açık | İlk görüş (hold-out) | Son sürüm |
|---|---|---|---|
| suite1 | 20 | %45 | 20/20 |
| suite2 | 26 | – (RECON kuralları bu sete bakılarak yazıldı) | 26/26 |
| suite3 | 25 | %32 | 25/25 |
| suite4 (zor) | 23 | %70 | 23/23 |
| suite5 (çok zor) | 14 | %50 | 14/14 |
| suite6 (çok zor) | 14 | %36 | 14/14 |
| suite7 (kör yazıldı) | 15 | %53 | 15/15 |
| suite8 (kör yazıldı, en zor) | 15 | %40 | 15/15 |
| suite9 (kör yazıldı, günlük kod incelemesi karışımı) | 15 | **%60** | 15/15 |
| suite10 (kör yazıldı) | 12 | **%75** | 12/12 |
| suite11 (kör yazıldı) | 12 | **%50** | 12/12 |
| **Toplam** | **191** | | **191/191 (%100)** |

Son sürümde (v17) bulguların %95'i doğru (precision); 37 temiz kontrol dosyasında toplam 4 yanlış alarm var. 11 set bir arada yaklaşık 45 dakika sürer (M2, 8 GB RAM, şarjda).
suite7, suite8 ve suite9, tarayıcının kodunu ve diğer setleri hiç görmeyen ayrı bir yazar tarafından "kör" yazıldı. suite10 ve suite11 de aynı şekilde yazıldı. Bu setlerin ilk görüş sonuçları sırasıyla %53, %40, %60, %75 ve %50, tarayıcının gerçekten yeni koddaki başarısının en dürüst ölçüsüdür: **hiç görmediği kodda açıkların yarısı ile dörtte üçü arasını buluyor**. Bu oran düzenli artmıyor: suite10'da %75'e çıktı, farklı kalıplar içeren suite11'de %50'ye düştü. Yani tarayıcı tanıdığı kalıplarda iyi; yeni bir kalıpla karşılaştığında açıkların yaklaşık yarısını kaçırabiliyor. Her kör setten sonra eklenen RECON kuralları, sonraki setlerde aynı sınıftaki açıkları yakalamaya yardım ediyor; ama yeni bir açık sınıfı ya da kod kalıbı için önce bir kural gerekiyor.

### Ek değerlendirme: bilinen açıklar (NIST Juliet 1.3)

`benchmark/suite_juliet/`: NIST SARD Juliet Test Suite 1.3'ten (kamu malı) seçilen 39 test dosyası (25 C, 14 Java, 26 CWE). Cevabı ele veren tüm yorumlar (`FLAW`, `FIX`) ve `bad()` / `good()` adları silindi; her dosyada açıklı fonksiyonun yanında ona çok benzeyen güvenli varyantlar var ve bunlardaki bulgular yanlış alarm sayılır.
Bu set **sıfır gün testi değildir**: Juliet herkese açık olduğu için modelin eğitim verisinde olabilir. Setin oluşturulma betiği: `benchmark/build_juliet.py`.

| | Bulunan | Doğruluk (precision) |
|---|---|---|
| İlk görüş (v11) | 18/39 (%46) | %29 |
| v13 kurallarıyla (Juliet'e bakarak 5 genel kural eklendi) | 23/39 (%59) | %32 |
| v14–v15: derleme zamanı sabit boyut/yol filtreleri | 23/39 (%59) | %41 |

Juliet'te doğruluk düşük, çünkü her dosyada açıklı kodun neredeyse aynısı olan güvenli varyantlar var. Küçük model "veri nereden geliyor" farkını bu kadar ince ayırt etmekte zorlanıyor. Bu, tarayıcının en zayıf yanı ve geliştirmeye en açık alanı.
Juliet sonucu v15 ile ölçüldü (`run_juliet_v15.log`). v16, 1–10. setlerde modelle ölçüldü (`run_all_v16.log` + `run_suite10_v16.log`). v17 yalnızca yeni kurallar ve yanlış alarm filtreleri ekler: 9–11. setlerde modelle ölçüldü (`run_s9_s11_v17.log`: 39/39); 1–8. setlerde hiçbir açığın adayı kaybolmadı (statik kontrol). Birleşik rapor: `report_all_v17.json`.

**Dürüst değerlendirme.** Bilinen açık sınıflarının bilinen kalıplarında (SQLi, komut enjeksiyonu, path traversal, deserialization, XXE, SSRF, zayıf kripto) tarayıcı güvenilirdir. Daha önce hiç görmediği kalıplarda başarı %30–70 arasındadır.
Kaçırılan açıkların neredeyse tamamı RECON'un hiç aday çıkarmadığı satırlardır: 3B model aday satırı doğru değerlendiriyor ama açık uçlu HUNT turunda yeni açık bulması nadirdir.
Bu yüzden en etkili iyileştirme yolu bilgi tabanını ve RECON kalıplarını genişletmektir (aşağıya bakın).

## Bilgi tabanını genişletme

`knowledge/` klasörüne yeni bir `.md` dosyası ekleyin. Her zafiyet için bir `## CWE-xxx: Başlık` bölümü açın; içine tanım, zafiyetli örnek kod, tespit ipuçları ve düzeltmeyi yazın. Ardından indeksi yeniden oluşturun:

```bash
python build_index.py
```

## Sorun giderme

| Belirti | Çözüm |
|---|---|
| `Ollama'ya ulasilamadi` | `ollama serve` çalışıyor mu? `curl localhost:11434/api/version` |
| `model not found` | `ollama list` ile kontrol edin, modeli indirin veya kopyalayın (Adım 0) |
| `Index yok` | `python build_index.py` |
| Çok yavaş | `--fast` kullanın; diğer uygulamaları kapatın; `OLLAMA_NUM_THREAD` ayarlayın |
| WSL'den Windows'taki Ollama'ya bağlanma | `export OLLAMA_HOST=http://$(ip route show default \| awk '{print $3}'):11434` ve Windows'ta `OLLAMA_HOST=0.0.0.0` |
