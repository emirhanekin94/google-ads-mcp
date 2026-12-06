import os
import re
from pathlib import Path

site_dir = Path(r"C:\Users\emirh\Desktop\iş\tuzla\tuzlayolyardim-website")
bolgeler_dir = site_dir / "bolgeler"

preload_snippet = """  <!-- Kapak Fotoğrafı: Mobil ve masaüstü için optimize preload (PageSpeed 100) -->
  <link rel="preload" as="image" href="/images/kapak-fotografi-mobile.webp" type="image/webp" media="(max-width: 768px)" fetchpriority="high">
  <link rel="preload" as="image" href="/images/kapak-fotografi.webp" type="image/webp" media="(min-width: 769px)" fetchpriority="high">
"""

all_regions_options = """                <option value="Tuzla">📍 Tuzla (İçmeler, Aydınlı, Marina, E-5)</option>
                <option value="Pendik">📍 Pendik (Merkez, Sahil, Kaynarca, Çamlık)</option>
                <option value="Kurtköy">📍 Kurtköy & Sabiha Gökçen Havalimanı</option>
                <option value="Gebze">📍 Gebze (Merkez, GOSB, Otogar, Sanayi)</option>
                <option value="Çayırova">📍 Çayırova (Şekerpınar, TOSB)</option>
                <option value="Darıca">📍 Darıca & Bayramoğlu</option>
                <option value="TEM Otoyolu">🛣️ TEM Otoyolu (Kurtköy - Gebze Gişeler)</option>
                <option value="D-100 / E-5">🛣️ D-100 / E-5 Karayolu (Kartal - Tuzla - Gebze)</option>
                <option value="Kuzey Marmara Otoyolu">🛣️ Kuzey Marmara Otoyolu (Kurnaköy - Sevindikli)</option>"""

# Map filename to display name
names_map = {
    "akfirat-oto-cekici.html": "Akfırat",
    "aydinli-oto-cekici.html": "Aydınlı",
    "aydintepe-oto-cekici.html": "Aydıntepe",
    "bayramoglu-oto-cekici.html": "Bayramoğlu",
    "cayirova-oto-cekici.html": "Çayırova",
    "d100-e5-oto-cekici.html": "D-100 E-5",
    "darica-oto-cekici.html": "Darıca",
    "esenyali-oto-cekici.html": "Esenyalı",
    "eskihisar-oto-cekici.html": "Eskihisar",
    "gebze-oto-cekici.html": "Gebze",
    "guzelyali-oto-cekici.html": "Güzelyalı",
    "icmeler-oto-cekici.html": "İçmeler",
    "istanbul-park-oto-cekici.html": "İstanbul Park",
    "kurtkoy-oto-cekici.html": "Kurtköy",
    "kuzey-marmara-otoyolu-oto-cekici.html": "Kuzey Marmara Otoyolu",
    "orhanli-oto-cekici.html": "Orhanlı",
    "pendik-oto-cekici.html": "Pendik",
    "sabiha-gokcen-havalimani-oto-cekici.html": "Sabiha Gökçen Havalimanı",
    "sevindikli-oto-cekici.html": "Sevindikli",
    "sifa-mahallesi-oto-cekici.html": "Şifa Mahallesi",
    "tem-otoyolu-oto-cekici.html": "TEM Otoyolu",
    "tepeoren-oto-cekici.html": "Tepeören",
    "tuzla-marina-oto-cekici.html": "Tuzla Marina",
    "tuzla-oto-cekici.html": "Tuzla"
}

def process_file(html_file):
    filename = html_file.name
    if filename == "index.html" or filename.endswith(".bak"):
        return

    with open(html_file, "r", encoding="utf-8") as f:
        html = f.read()

    # If already updated, skip
    if "<!-- Hero (Giriş) Bölümü - Ultra Luxury Homepage Stili" in html:
        print(f"Already updated: {filename}")
        return

    start_marker = "</header>"
    end_marker = '<article class="region-feature-box">'

    s_idx = html.find(start_marker)
    e_idx = html.find(end_marker)

    if s_idx == -1 or e_idx == -1:
        print(f"Skipping {filename} - markers not found")
        return

    region_name = names_map.get(filename, filename.replace("-oto-cekici.html", "").replace("-", " ").title())

    # Preload
    if "kapak-fotografi-mobile.webp" not in html:
        css_idx = html.find('href="../css/style.css"')
        if css_idx != -1:
            line_start = html.rfind("<link", 0, css_idx)
            html = html[:line_start] + preload_snippet + html[line_start:]
            # Re-find markers after insertion
            s_idx = html.find(start_marker)
            e_idx = html.find(end_marker)

    h1_text = f'{region_name} Çekici & 7/24 <span class="highlight">{region_name} Oto Kurtarma</span> | En Yakın <span class="highlight">Oto Çekici</span>'
    sub_text = f"{region_name} oto çekici ve acil oto kurtarma filomuzla; donanımlı kayar kasa araçlarımızla 7 gün 24 saat ortalama 10-15 dakikada hasarsız araç taşıma ve yol yardım hizmeti veriyoruz."
    placeholder = f"Örn: {region_name}'den Sanayi Sitesine"

    sel_options = all_regions_options.replace(f'value="{region_name}"', f'value="{region_name}" selected')

    new_hero = f"""
  <!-- Hero (Giriş) Bölümü - Ultra Luxury Homepage Stili (PageSpeed 100 Uyumlu) -->
  <section class="hero-section">
    <!-- Anında & Beklemesiz Yüklenen Eager Hero Arka Planı -->
    <picture class="hero-bg-picture">
      <source media="(max-width: 768px)" srcset="/images/kapak-fotografi-mobile.webp" type="image/webp">
      <img src="/images/kapak-fotografi.webp" alt="{region_name} Oto Çekici ve Yol Yardım" class="hero-bg-img"
        fetchpriority="high" loading="eager" decoding="async" width="1280" height="720">
    </picture>
    <div class="hero-bg-overlay"></div>

    <div class="container hero-content">
      <div class="hero-text">
        <!-- Breadcrumb -->
        <nav aria-label="Breadcrumb" style="margin-bottom: 12px; font-size: 0.85rem; color: #94a3b8;">
          <a href="../index.html" style="color: #cbd5e1; text-decoration: none;">Ana Sayfa</a> / 
          <a href="../bolgeler/index.html" style="color: #cbd5e1; text-decoration: none;">Hizmet Bölgeleri</a> / 
          <span style="color: var(--primary);">{region_name}</span>
        </nav>

        <div class="urgent-badge">
          <span class="pulse-dot"></span>
          <span>{region_name} ve çevresinde ortalama varış süremiz 15 dakika!</span>
        </div>
        <h1 class="hero-title">
          {h1_text}
        </h1>
        <p class="hero-subtitle">
          {sub_text}
        </p>

        <!-- 2 Ana Çağrı Butonu (1 Arama + 1 WhatsApp) -->
        <div class="hero-buttons">
          <a href="tel:05516756624" class="btn btn-call btn-lg" id="hero-call-btn">
            <span class="svg-icon" style="width: 22px; height: 22px;"><svg viewBox="0 0 24 24" width="20" height="20"
                fill="currentColor">
                <path
                  d="M6.62 10.79a15.05 15.05 0 006.59 6.59l2.2-2.2a1 1 0 011.02-.24 11.72 11.72 0 003.68.59 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1 11.72 11.72 0 00.59 3.68 1 1 0 01-.24 1.02l-2.23 2.09z" />
              </svg></span>
            <span>0551 675 66 24 (Hemen Ara)</span>
          </a>
          <a href="#" class="btn btn-whatsapp btn-lg btn-send-location" id="hero-whatsapp-btn">
            <span class="svg-icon" style="width: 22px; height: 22px;"><svg viewBox="0 0 24 24" width="20" height="20"
                fill="currentColor">
                <path
                  d="M12.04 2c-5.46 0-9.91 4.45-9.91 9.91 0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0012.04 2m.01 1.67c2.2 0 4.26.86 5.82 2.42a8.23 8.23 0 012.41 5.83c0 4.54-3.7 8.24-8.24 8.24-1.48 0-2.93-.4-4.2-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.19 8.19 0 01-1.26-4.38c0-4.54 3.7-8.24 8.24-8.24m4.52 11.66c-.25-.13-1.47-.72-1.7-.81-.23-.08-.39-.13-.56.13-.17.25-.64.81-.79.97-.14.17-.29.19-.54.06-.25-.13-1.06-.39-2.01-1.24-.74-.66-1.25-1.48-1.39-1.73-.14-.25-.02-.39.11-.51.11-.11.25-.29.37-.44.13-.14.17-.25.25-.42.08-.17.04-.31-.02-.44-.06-.13-.56-1.34-.76-1.84-.2-.48-.4-.42-.56-.43h-.47c-.17 0-.44.06-.67.31-.23.25-.88.86-.88 2.1 0 1.24.9 2.44 1.03 2.61.13.17 1.77 2.7 4.29 3.79.6.26 1.07.41 1.43.53.6.19 1.15.16 1.58.1.48-.07 1.47-.6 1.68-1.18.21-.58.21-1.08.15-1.18-.06-.1-.23-.16-.48-.28z" />
              </svg></span>
            <span>WhatsApp Konum Gönder</span>
          </a>
        </div>

        <!-- 4 Cam Kart (Stats) -->
        <div class="hero-stats">
          <div class="stat-item">
            <span class="stat-number">15 <span>Dk</span></span>
            <span class="stat-label">Ortalama Ulaşım</span>
          </div>
          <div class="stat-item">
            <span class="stat-number">7/24 <span>Saat</span></span>
            <span class="stat-label">Nöbetçi Çekici</span>
          </div>
          <div class="stat-item">
            <span class="stat-number">%100 <span>Güven</span></span>
            <span class="stat-label">Kaskolu Taşıma</span>
          </div>
          <div class="stat-item">
            <span class="stat-number">5.0 <span>★</span></span>
            <span class="stat-label">Google Müşteri Puanı</span>
          </div>
        </div>
      </div>

      <!-- Doğrudan WhatsApp Teklif Formu -->
      <div class="hero-form-card" id="hero-form-card">
        <div class="form-card-header" id="hero-form-toggle">
          <div class="form-card-header-text">
            <h2 class="form-card-title">Hızlı Fiyat Teklifi Al</h2>
            <p class="form-card-subtitle">{region_name} ekibimizden anında WhatsApp fiyatı gelsin:</p>
          </div>
          <button type="button" class="form-card-toggle-btn" aria-label="Teklif Formunu Aç/Kapat">
            <span class="toggle-btn-text">Formu Aç</span>
            <svg class="toggle-chevron" viewBox="0 0 24 24" width="18" height="18" fill="currentColor">
              <path d="M7 10l5 5 5-5z" />
            </svg>
          </button>
        </div>

        <form class="wp-contact-form" id="hero-quote-form">
          <div class="wp-form-group">
            <label class="wp-form-label" for="hero-region-select">Bulunduğunuz Bölge / Güzergah *</label>
            <select name="region_select" id="hero-region-select" aria-label="Bulunduğunuz Bölge / Güzergah"
              class="wp-form-select" required>
{sel_options}
            </select>
          </div>

          <div class="wp-form-group">
            <label class="wp-form-label" for="hero-vehicle-select">Araç Tipi *</label>
            <select name="vehicle_type_select" id="hero-vehicle-select" aria-label="Araç Tipi" class="wp-form-select" required>
              <option value="Otomobil" selected>🚗 Otomobil (Binek / SUV / Sedan)</option>
              <option value="Motosiklet">🏍️ Motosiklet</option>
              <option value="Hafif Ticari">🚐 Minibüs / Hafif Ticari / Panelvan</option>
              <option value="Ağır Vasıta / Minibüs">🚛 Ağır Vasıta / Kamyonet</option>
            </select>
          </div>

          <div class="wp-form-group">
            <label class="wp-form-label" for="hero-note-input">Gidilecek Yer / Durum Notu</label>
            <input type="text" name="user_note" id="hero-note-input" placeholder="{placeholder}" class="wp-form-input">
          </div>

          <button type="submit" class="btn btn-whatsapp wp-submit-btn">
            <span class="svg-icon" style="width: 20px; height: 20px;"><svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor"><path d="M12.04 2c-5.46 0-9.91 4.45-9.91 9.91 0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0012.04 2m.01 1.67c2.2 0 4.26.86 5.82 2.42a8.23 8.23 0 012.41 5.83c0 4.54-3.7 8.24-8.24 8.24-1.48 0-2.93-.4-4.2-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.19 8.19 0 01-1.26-4.38c0-4.54 3.7-8.24 8.24-8.24m4.52 11.66c-.25-.13-1.47-.72-1.7-.81-.23-.08-.39-.13-.56.13-.17.25-.64.81-.79.97-.14.17-.29.19-.54.06-.25-.13-1.06-.39-2.01-1.24-.74-.66-1.25-1.48-1.39-1.73-.14-.25-.02-.39.11-.51.11-.11.25-.29.37-.44.13-.14.17-.25.25-.42.08-.17.04-.31-.02-.44-.06-.13-.56-1.34-.76-1.84-.2-.48-.4-.42-.56-.43h-.47c-.17 0-.44.06-.67.31-.23.25-.88.86-.88 2.1 0 1.24.9 2.44 1.03 2.61.13.17 1.77 2.7 4.29 3.79.6.26 1.07.41 1.43.53.6.19 1.15.16 1.58.1.48-.07 1.47-.6 1.68-1.18.21-.58.21-1.08.15-1.18-.06-.1-.23-.16-.48-.28z"/></svg></span>
            <span>WhatsApp ile Fiyat Al</span>
          </button>
        </form>
      </div>
    </div>
  </section>

  <!-- Ana İçerik Başlangıcı (Landmark) -->
  <main class="section" id="main-content">
    <div class="container" style="max-width: 1060px;">

      <!-- Bölge Güvence Rozetleri -->
      <div class="region-badge-bar" style="margin-bottom: 30px;">
        <div class="region-badge-pill"><svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M7 2v11h3v9l7-12h-4l4-8z"/></svg> Ortalama Varış: <strong>10 - 15 Dakika</strong></div>
        <div class="region-badge-pill"><svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4zm-2 16l-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z"/></svg> %100 Taşıma Kaskosu</div>
        <div class="region-badge-pill"><svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M11.8 10.9c-2.27-.59-3-1.2-3-2.15 0-1.09 1.01-1.85 2.7-1.85 1.78 0 2.44.85 2.5 2.1h2.21c-.07-1.72-1.12-3.3-3.21-3.81V3h-3v2.16c-1.94.42-3.5 1.68-3.5 3.61 0 2.31 1.91 3.46 4.7 4.13 2.5.6 3 1.48 3 2.41 0 .69-.49 1.79-2.7 1.79-2.06 0-2.87-.92-2.98-2.1h-2.2c.12 2.19 1.76 3.42 3.68 3.83V21h3v-2.15c1.95-.37 3.5-1.5 3.5-3.55 0-2.84-2.43-3.81-4.7-4.4z"/></svg> Sabit Fiyat Garantisi</div>
        <div class="region-badge-pill"><svg viewBox="0 0 24 24" width="24" height="24" fill="currentColor"><path d="M19 17h2c.55 0 1-.45 1-1v-3.5c0-.38-.21-.71-.53-.88l-2.02-1.01A1.99 1.99 0 0018.55 10H16V7a1 1 0 00-1-1H3a1 1 0 00-1 1v10h2a3 3 0 006 0h4a3 3 0 006 0zm-12 1a1 1 0 110-2 1 1 0 010 2zm10 0a1 1 0 110-2 1 1 0 010 2zM16 11.5h2.55l1.6 1.07V15H16v-3.5zM4 8h10v7H4V8z"/></svg> Aparatlı Sıfır Hasar Taşıma</div>
        <div class="region-badge-pill"><svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M11.99 2C6.47 2 2 6.48 2 12s4.47 10 9.99 10C17.52 22 22 17.52 22 12S17.52 2 11.99 2zM12 20c-4.42 0-8-3.58-8-8s3.58-8 8-8 8 3.58 8 8-3.58 8-8 8zm.5-13H11v6l5.25 3.15.75-1.23-4.5-2.67z"/></svg> 7/24 Kesintisiz Nöbetçi Filo</div>
      </div>
"""

    updated_html = html[:s_idx + len(start_marker)] + new_hero + html[e_idx:]

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(updated_html)

    print(f"Updated: {filename}")

count = 0
for f in bolgeler_dir.glob("*.html"):
    process_file(f)
    count += 1

print(f"Finished processing {count} files in bolgeler/")

