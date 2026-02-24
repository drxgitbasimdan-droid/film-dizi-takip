# Film Dizi Takip

M3U playlist ve TMDb API ile dizi takip uygulaması. Eksik bölümleri tespit eder, yayın takvimini gösterir.

## Kurulum

1. Sanal ortamı oluşturun (zaten oluşturulduysa atlayın):
   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. `.env` dosyası oluşturun (`.env.example` dosyasını kopyalayın):
   ```
   TMDB_API_KEY=your_tmdb_api_key_here
   M3U_URL=https://example.com/playlist.m3u
   DATABASE_URL=sqlite+aiosqlite:///./film_dizi_takip.db
   ```

3. [TMDb](https://www.themoviedb.org/settings/api) üzerinden ücretsiz API key alın.

## Çalıştırma

```bash
venv\Scripts\activate
uvicorn main:app --host 0.0.0.0 --port 8000
```

veya `run.bat` dosyasını çalıştırın.

Tarayıcıda: http://localhost:8000

## Özellikler

- **Dashboard**: Özet istatistikler, Yenile ve Link Kontrol Et butonları
- **Eksik Bölümler**: Popülerliğe göre sıralı eksik bölüm listesi
- **Haftalık Takvim**: Yaklaşan bölümler

## M3U Formatı

Desteklenen format: `Dizi Adı S01E05 1080p Dublaj` (S01E01, 720p/1080p, Dublaj/Altyazı).
