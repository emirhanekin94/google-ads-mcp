import os
import re

DISTRICT_CONFIG = {
    "akfirat-oto-cekici.html": {
        "title": "AKFIRAT",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Akfırat Nöbetçi Filosu",
        "topbar": "Akfırat, Tepeören & Formüla Çevresinde Nöbetçi Çekici Noktaları",
        "aria": "Akfırat Yol Yardım Ana Sayfa"
    },
    "aydinli-oto-cekici.html": {
        "title": "AYDINLI",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Aydınlı Nöbetçi Filosu",
        "topbar": "Aydınlı, Deri OSB & Çevresinde Nöbetçi Çekici Noktaları",
        "aria": "Aydınlı Yol Yardım Ana Sayfa"
    },
    "aydintepe-oto-cekici.html": {
        "title": "AYDINTEPE",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Aydıntepe Nöbetçi Filosu",
        "topbar": "Aydıntepe, E-5 & İçmeler Çevresinde Nöbetçi Çekici Noktaları",
        "aria": "Aydıntepe Yol Yardım Ana Sayfa"
    },
    "bayramoglu-oto-cekici.html": {
        "title": "BAYRAMOĞLU",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Bayramoğlu Nöbetçi Filosu",
        "topbar": "Bayramoğlu, Darıca & Sahil Hattında Nöbetçi Çekici Noktaları",
        "aria": "Bayramoğlu Yol Yardım Ana Sayfa"
    },
    "cayirova-oto-cekici.html": {
        "title": "ÇAYIROVA",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Çayırova Nöbetçi Filosu",
        "topbar": "Çayırova, Şekerpınar & D-100 Hattında Nöbetçi Çekici Noktaları",
        "aria": "Çayırova Yol Yardım Ana Sayfa"
    },
    "d100-e5-oto-cekici.html": {
        "title": "E-5 & D-100",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Otoyol Acil Müdahale Filosu",
        "topbar": "D-100 (E-5) Karayolu Boyunca 7/24 Nöbetçi Acil Çekici Noktaları",
        "aria": "E-5 ve D-100 Yol Yardım Ana Sayfa"
    },
    "darica-oto-cekici.html": {
        "title": "DARICA",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Darıca Nöbetçi Filosu",
        "topbar": "Darıca, Bayramoğlu & Çevresinde Nöbetçi Çekici Noktaları",
        "aria": "Darıca Yol Yardım Ana Sayfa"
    },
    "esenyali-oto-cekici.html": {
        "title": "ESENYALI",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Esenyalı Nöbetçi Filosu",
        "topbar": "Esenyalı, Güzelyalı & E-5 Hattında Nöbetçi Çekici Noktaları",
        "aria": "Esenyalı Yol Yardım Ana Sayfa"
    },
    "eskihisar-oto-cekici.html": {
        "title": "ESKİHİSAR",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Feribot İskelesi Nöbetçi Filosu",
        "topbar": "Eskihisar Feribot İskelesi & Çevresinde Nöbetçi Çekici Noktaları",
        "aria": "Eskihisar Yol Yardım Ana Sayfa"
    },
    "gebze-oto-cekici.html": {
        "title": "GEBZE",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Gebze Nöbetçi Filosu",
        "topbar": "Gebze, OSB, E-5 & TEM Bağlantısında Nöbetçi Çekici Noktaları",
        "aria": "Gebze Yol Yardım Ana Sayfa"
    },
    "guzelyali-oto-cekici.html": {
        "title": "GÜZELYALI",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Güzelyalı Nöbetçi Filosu",
        "topbar": "Güzelyalı, Sahil & Tersaneler Çevresinde Nöbetçi Çekici Noktaları",
        "aria": "Güzelyalı Yol Yardım Ana Sayfa"
    },
    "icmeler-oto-cekici.html": {
        "title": "İÇMELER",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Sanayi & Köprü Nöbetçi Filosu",
        "topbar": "İçmeler Sanayi, E-5 Köprüsü & Çevresinde Nöbetçi Çekici Noktaları",
        "aria": "İçmeler Yol Yardım Ana Sayfa"
    },
    "istanbul-park-oto-cekici.html": {
        "title": "İSTANBUL PARK",
        "span": "ÇEKİCİ",
        "subtitle": "7/24 Pist & Fuar Nöbetçi Filosu",
        "topbar": "İstanbul Park Pisti & Akfırat Çevresinde Nöbetçi Çekici Noktaları",
        "aria": "İstanbul Park Yol Yardım Ana Sayfa"
    },
    "kurtkoy-oto-cekici.html": {
        "title": "KURTKÖY",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Kurtköy Nöbetçi Filosu",
        "topbar": "Kurtköy, Yenişehir & Sabiha Gökçen Çevresinde Nöbetçi Çekici Noktaları",
        "aria": "Kurtköy Yol Yardım Ana Sayfa"
    },
    "kuzey-marmara-otoyolu-oto-cekici.html": {
        "title": "K. MARMARA",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Otoyol Gişeler Nöbetçi Filosu",
        "topbar": "Kuzey Marmara Otoyolu ve Gişeler Çevresinde Nöbetçi Çekici Noktaları",
        "aria": "Kuzey Marmara Otoyolu Yol Yardım Ana Sayfa"
    },
    "orhanli-oto-cekici.html": {
        "title": "ORHANLI",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Lojistik & Sanayi Nöbetçi Filosu",
        "topbar": "Orhanlı Lojistik Vadisi & Sanayi Çevresinde Nöbetçi Çekici Noktaları",
        "aria": "Orhanlı Yol Yardım Ana Sayfa"
    },
    "pendik-oto-cekici.html": {
        "title": "PENDİK",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Pendik Nöbetçi Filosu",
        "topbar": "Pendik, Kurtköy, E-5 & Sahil Hattında Nöbetçi Çekici Noktaları",
        "aria": "Pendik Yol Yardım Ana Sayfa"
    },
    "sabiha-gokcen-havalimani-oto-cekici.html": {
        "title": "S. GÖKÇEN",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Havalimanı Nöbetçi Filosu",
        "topbar": "Sabiha Gökçen Havalimanı & Kurtköy Çevresinde Nöbetçi Çekici Noktaları",
        "aria": "Sabiha Gökçen Havalimanı Yol Yardım Ana Sayfa"
    },
    "sevindikli-oto-cekici.html": {
        "title": "SEVİNDİKLİ",
        "span": "YOL YARDIM",
        "subtitle": "7/24 KMO Nöbetçi Filosu",
        "topbar": "Sevindikli Gişeleri & Otoyol Çevresinde Nöbetçi Çekici Noktaları",
        "aria": "Sevindikli Yol Yardım Ana Sayfa"
    },
    "sifa-mahallesi-oto-cekici.html": {
        "title": "ŞİFA",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Şifa Mahallesi Nöbetçi Filosu",
        "topbar": "Şifa Mahallesi, E-5 Sınırı & Çevresinde Nöbetçi Çekici Noktaları",
        "aria": "Şifa Mahallesi Yol Yardım Ana Sayfa"
    },
    "tem-otoyolu-oto-cekici.html": {
        "title": "TEM OTOYOLU",
        "span": "YOL YARDIM",
        "subtitle": "7/24 TEM Acil Müdahale Filosu",
        "topbar": "TEM Otoyolu Tuzla, Pendik, Gebze Çıkışlarında Nöbetçi Çekici Noktaları",
        "aria": "TEM Otoyolu Yol Yardım Ana Sayfa"
    },
    "tepeoren-oto-cekici.html": {
        "title": "TEPEÖREN",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Sanayi & Lojistik Nöbetçi Filosu",
        "topbar": "Tepeören, Akfırat & Sanayi Çevresinde Nöbetçi Çekici Noktaları",
        "aria": "Tepeören Yol Yardım Ana Sayfa"
    },
    "tuzla-marina-oto-cekici.html": {
        "title": "TUZLA MARİNA",
        "span": "ÇEKİCİ",
        "subtitle": "7/24 Marina & Sahil Nöbetçi Filosu",
        "topbar": "Viaport Marina, Sahil Yolu & Çevresinde Nöbetçi Çekici Noktaları",
        "aria": "Tuzla Marina Yol Yardım Ana Sayfa"
    },
    "tuzla-oto-cekici.html": {
        "title": "TUZLA",
        "span": "YOL YARDIM",
        "subtitle": "7/24 Tuzla Merkez Nöbetçi Filosu",
        "topbar": "Tuzla Merkez, Marina, İçmeler & Çevresinde Nöbetçi Çekici Noktaları",
        "aria": "Tuzla Yol Yardım Ana Sayfa"
    }
}

BOLGELER_DIR = r"C:\Users\emirh\Desktop\iş\tuzla\tuzlayolyardim-website\bolgeler"

# Clean top bar and brand logo replacement patterns
def update_file(filename, config):
    filepath = os.path.join(BOLGELER_DIR, filename)
    if not os.path.isfile(filepath):
        print(f"Skipping {filename}: not found")
        return False

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Replace top-bar block cleanly
    topbar_pattern = re.compile(
        r'<div class="top-bar">.*?</div>\s*</div>\s*(?:</div>\s*)?</div>',
        re.DOTALL
    )
    new_topbar = f"""  <!-- Üst Acil Durum Bilgi Şeridi -->
  <div class="top-bar">
    <div class="container">
      <div class="top-bar-left">
        <span class="badge-247"><span class="pulse-dot"></span> 7/24 Kesintisiz Hizmet</span>
        <span>{config['topbar']}</span>
      </div>
    </div>
  </div>"""

    if topbar_pattern.search(content):
        content = topbar_pattern.sub(new_topbar, content, count=1)
    else:
        # Fallback simpler regex
        alt_pattern = re.compile(r'<div class="top-bar">.*?</div>\s*</div>', re.DOTALL)
        content = alt_pattern.sub(new_topbar, content, count=1)

    # 2. Replace brand-logo block
    brand_pattern = re.compile(
        r'<a href="\.\./index\.html" class="brand-logo"[^>]*>.*?</a>',
        re.DOTALL
    )
    new_brand = f"""<a href="../index.html" class="brand-logo" aria-label="{config['aria']}">
        <img src="/images/logo.webp" alt="{config['title']} Yol Yardım Logo" class="brand-logo-img" width="48" height="48">
        <div class="logo-text">
          <span class="brand-title">{config['title']} <span>{config['span']}</span></span>
          <span class="brand-subtitle">{config['subtitle']}</span>
        </div>
      </a>"""

    if brand_pattern.search(content):
        content = brand_pattern.sub(new_brand, content, count=1)
    else:
        print(f"Warning: brand pattern not found in {filename}")

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    
    print(f"Updated {filename} successfully -> {config['title']} {config['span']}")
    return True

if __name__ == "__main__":
    count = 0
    for filename, config in DISTRICT_CONFIG.items():
        if update_file(filename, config):
            count += 1
    print(f"\nTotal files updated: {count} / {len(DISTRICT_CONFIG)}")

