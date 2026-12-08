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

Sunucuyu başlatın (ayrı bir terminalde açık kalsın):

```bash
ollama serve
```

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
[*] 4 dosya, 38 parca bulundu. Embedding modeli: nomic-embed-text
[+] Index yazildi: .../rag/index  (38 x 768, 3.4 sn)
```

Bu adım `knowledge/*.md` dosyalarını `## ` başlıklarından parçalara böler, her parçayı `nomic-embed-text` ile 768 boyutlu vektöre çevirir ve `index/vectors.npy` + `index/chunks.json` olarak kaydeder.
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
| `--no-verify` | İkinci doğrulama turunu atla (daha hızlı, daha çok yanlış alarm) |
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
3. **Bilgi tabanını yükleyin:** *Workspace → Knowledge → + Create* ile `SecScan KB` adlı bir koleksiyon açın ve `knowledge/` içindeki 4 `.md` dosyasını yükleyin. Open WebUI bunları otomatik embed eder.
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
kaynak kod ──► 1. RECON (araç: regex ile riskli satırlar + girdi kaynakları;
                     │        kesin güvenli kalıplar kodla elenir: sizeof sınırı,
                     │        sabit string kopyası, realpath + dizin kontrolü...)
                     ▼
              2. RETRIEVE (nomic-embed-text): satırın CWE'sine ait bilgi tabanı
                     │        bölümü + en benzer kalıplar
                     ▼
              3. CHECK (qwen2.5:3b, JSON): "Bu satır gerçekten sömürülebilir mi?"
                     │
                     ▼
              4. HUNT: regex'in göremediği mantık / yetki / sıfır gün açıkları
                     │        için açık uçlu tarama
                     ▼
              5. VERIFY: her aday ikinci bir LLM çağrısıyla onaylanır/reddedilir
                     ▼
              6. REPORT (Markdown + JSON)
```

Sıfır gün tespiti neden çalışıyor: Bilgi tabanı CVE imzaları yerine **zafiyet sınıflarını** (kaynak → hedef akışı, tehlikeli fonksiyonlar, güvenli/güvensiz karşılaştırmaları) öğretir. Model daha önce hiç görülmemiş bir kodda aynı kalıbı tanır.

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
