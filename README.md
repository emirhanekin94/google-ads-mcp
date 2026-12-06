# Google Ads MCP Server (Antigravity & Claude Entegrasyonu)

Bu proje, Google Ads Manager Account (MCC) altındaki tüm müşteri reklam hesaplarını yapay zeka asistanları (Antigravity ve Claude) üzerinden yönetmek ve analiz etmek için oluşturulmuş özel bir Model Context Protocol (MCP) sunucusudur.

---

## 🛠️ Yetenekler (Mevcut Araçlar)

1. **`list_accounts`**: MCC hesabına bağlı tüm alt müşteri hesaplarını (ID, isim, durum, para birimi) listeler.
2. **`get_campaign_performance`**: Seçilen müşteri hesabındaki kampanyaların harcama, tıklama, gösterim, dönüşüm, CPA ve ROAS metriklerini getirir.
3. **`get_search_terms`**: Reklamları tetikleyen arama terimlerini inceler (negatif anahtar kelime tespiti için).
4. **`update_campaign_status`**: Kampanyayı durdurur (`PAUSED`) veya başlatır (`ENABLED`).
5. **`update_campaign_budget`**: Kampanya günlük bütçesini günceller.
6. **`create_conversion_action`**: Müşteri hesabında yeni web dönüşüm hedefi tanımlar (Satın Alma, Form, vb.).
7. **`execute_gaql_query`**: Özel analizler için salt okunur (SELECT) Google Ads Query Language sorguları çalıştırır.

---

## 📁 Dosya Yapısı

* **`server.py`**: Standart `mcp` (Model Context Protocol) sunucusu. Google Ads Python SDK ile haberleşir.
* **`authenticate.py`**: Tek seferlik OAuth `refresh_token` üreten yetkilendirme scripti.
* **`run_auth.bat`**: Çift tıklayarak yetkilendirme scriptini başlatan kısayol.
* **`.env`**: API anahtarlarının ve token'ların güvenle saklandığı yerel dosya.

---

## ⚙️ Claude Desktop Entegrasyonu (`claude_desktop_config.json`)

`%APPDATA%\Claude\claude_desktop_config.json` dosyasına şu bloğu ekleyin:

```json
{
  "mcpServers": {
    "google-ads": {
      "command": "C:\\Users\\emirh\\google-ads-mcp\\venv\\Scripts\\python.exe",
      "args": ["C:\\Users\\emirh\\google-ads-mcp\\server.py"]
    }
  }
}
```

