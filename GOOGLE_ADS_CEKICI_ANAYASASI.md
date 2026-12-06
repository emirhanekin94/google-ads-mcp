# GOOGLE ADS ÇEKİCİ ANAYASASI
### Türkiye Oto Çekici · Oto Kurtarma · Yol Yardım — Google Ads Bağlayıcı Master Yönetmeliği

| Alan | Değer |
|---|---|
| Sürüm | `v1.0` |
| Yürürlük | 2 Aralık 2026 |
| Kapsam | Türkiye'de yayınlanan tüm çekici / oto kurtarma / yol yardım / akü takviye Google Ads hesapları (yeni + mevcut) |
| Bağlayıcılık | Hem insan operatörler hem AI agent'lar için **ZORUNLU** |
| Revizyon periyodu | Her 90 günde bir veya Google Ads'te kırıcı bir değişiklik (deprecation, politika güncellemesi) duyurulduğunda |

---

## MADDE 0 — ANAYASANIN KULLANIM KURALLARI (ÖNCE BUNU OKU)

**0.1 — Okuma Zorunluluğu.** Bir hesapta **tek bir değişiklik** (bütçe, teklif, kelime, negatif, reklam, öğe, hedefleme, dönüşüm, IP) yapılmadan önce bu belgenin ilgili bölümü okunur. Okunmadan yapılan değişiklik **geçersizdir** ve geri alınır.

**0.2 — Hiyerarşi.** Çatışma halinde öncelik sırası:
1. Google Ads resmi politikaları ve hesabın hukuki güvenliği (askı riski) →
2. Bu Anayasa →
3. Hesaba özel brifing (Bölüm 0) →
4. Google Ads arayüzündeki "Öneriler" (Recommendations) ve Google temsilcisi tavsiyeleri (**en düşük öncelik**).

**0.3 — Tek Nihai Hedef.** Her karar şu iki hedefe hizmet etmek zorundadır:
- **H1:** Hedef bölgede mobil aramada **Sayfanın En Üstü (Absolute Top)** pozisyonunu almak.
- **H2:** **Gerçek, iş bağlayan telefon araması** sayısını maksimize etmek.
Bu iki hedeften birine zarar veren hiçbir "optimizasyon" yapılmaz.

**0.4 — Çekici Sektörü Uygunluk Testi (ÇSUT).** Bu belgeye girmeyen yeni bir özellik/kural ile karşılaşıldığında 3 soru sorulur. **3'ünden biri bile HAYIR ise uygulanmaz:**
1. Yolda kalmış mobil sürücüye 1. sırada ulaşıp anında telefon çaldırıyor mu?
2. Yüksek TBM'li, küçük/orta bütçeli, ağır sahte tıklamalı Türkiye çekici açık artırmasında parayı koruyor mu?
3. 2025–2026 Google Ads altyapısında fiilen çalışıyor mu (depreke/kaldırılmış değil mi)?

**0.5 — Kanıt Etiketleri.** Belgedeki kurallar üç kanıt seviyesine göre etiketlenmiştir:
- `[RESMİ]` — Google Ads resmi dokümantasyonu / resmi duyuru ile doğrulanmış.
- `[SAHA]` — Global ve yerel acil servis (towing, locksmith, emergency plumber) saha pratiği ve açık artırma mekaniğinden türetilmiş bağlayıcı kural.
- `[UI-TEYİT]` — Hesap/ülke bazında değişebilen özellik; **uygulamadan önce Google Ads arayüzünde (UI) veya API'de fiilen doğrulanması ZORUNLUDUR.**

**0.6 — Değişiklik Günlüğü Zorunluluğu.** Her değişiklik şu formatla hesap günlüğüne (repo içinde `CHANGELOG_<hesap>.md` veya eşdeğeri) yazılır:
`TARİH | HESAP CID | KAMPANYA | DEĞİŞİKLİK | ESKİ DEĞER → YENİ DEĞER | GEREKÇE (Anayasa Madde No) | BEKLEME BİTİŞ TARİHİ`

**0.7 — "Hayal Etme" Yasağı (AI Agent'lar için).** Bir agent; Türkiye'de var olmayan bir özelliği (ör. Yerel Hizmet Reklamları/LSA, Google Yönlendirme Numarası doğrulanmadan çağrı süresi) **var sayarak** kurgu yapamaz. Emin olunmayan her özellik `[UI-TEYİT]` prosedürüne tabidir.

**0.8 — Geri Alınabilirlik.** Hiçbir değişiklik geri alma planı olmadan yapılmaz. Toplu (bulk) değişiklik öncesi mevcut durumun API ile tam yedeği (JSON/CSV) alınır.

---

## İÇİNDEKİLER

- **BÖLÜM 0** — Zorunlu Brifing Formu
- **BÖLÜM 1** — Çekici Sektöründe Yasaklı Genel Google Ads Kuralları (KARA LİSTE)
- **BÖLÜM 2** — 2025–2026 Kırılmaları, Hesap/MCC Mimarisi & Politika/Askı Kalkanı (Alan 1)
- **BÖLÜM 3** — Kafaya Oturma (1. Sıra Hakimiyeti) & Teklif Stratejisi Yaşam Döngüsü (Alan 2)
- **BÖLÜM 4** — Dönüşüm Mimarisi, Arama Süresi & Gerçek Çağrı Ölçümü (Alan 3)
- **BÖLÜM 5** — Kampanya, Reklam Grubu, Coğrafya, Cihaz & Dil Mimarisi (Alan 4)
- **BÖLÜM 6** — Anahtar Kelime Stratejisi & Türkiye Çekici Master Negatif Kalkanı (Alan 5)
- **BÖLÜM 7** — RSA, Pinleme, Psikoloji & SERP Kaplama (Alan 6)
- **BÖLÜM 8** — Kalite Puanı Gerçekçiliği & Açılış Sayfası Uyumu (Alan 7)
- **BÖLÜM 9** — Sahte Tıklama & Rakip Saldırı Savunma Anayasası (Alan 8)
- **BÖLÜM 10** — Otomasyon, AI Tuzakları, Kitleler & Demografi Kalkanı (Alan 9)
- **BÖLÜM 11** — Google Ads API / GAQL / MCP Denetim Standartları (Alan 10)
- **BÖLÜM 12** — Yeni Hesap Başlangıç Protokolü & Yayın Öncesi Sıfır-Hata Kapısı (Alan 11)
- **BÖLÜM 13** — Canlı Hesap Operasyon Ritimleri & `EĞER → YAP` Karar Matrisi (Alan 12)
- **BÖLÜM 14** — Birim Kârlılık Matematiği, Rakip Marka Politikası & Çağrı-Operasyon Senkronu (Alan 13)
- **BÖLÜM 15** — Ek Kritik Konular (Araştırmada Tespit Edilen)
- **EK A** — Doğrulama Durumu ve Kaynak Tablosu
- **EK B** — Terimler Sözlüğü (TR ↔ EN)

---

# BÖLÜM 0 — ZORUNLU BRİFİNG FORMU

**0-B.1 — Kural.** Bir agent veya operatör, aşağıdaki formun **`ZORUNLU`** işaretli alanlarının tamamı doldurulmadan yeni bir çekici hesabı/kampanyası **KURAMAZ**. Eksik alan varsa kullanıcıya sorulur; varsayım yapılması **KESİNLİKLE YASAKTIR**.

### 0-B.2 — İşletme & Hukuki Kimlik

| # | Alan | Zorunluluk | Not |
|---|---|---|---|
| 1 | Ticari unvan (vergi levhasındaki tam ad) | ZORUNLU | Reklamveren Doğrulaması ile birebir eşleşmeli |
| 2 | Vergi no / şahıs şirketi ise TCKN sahibi | ZORUNLU | Ödeme profili ile aynı kişi/şirket |
| 3 | Marka adı (reklamda görünecek, ≤ 25 karakter) | ZORUNLU | Domain veya doğrulanmış unvanla uyumlu olmalı (Madde 2.5) |
| 4 | Domain | ZORUNLU | Domain–marka uyumu kontrol edilir |
| 5 | Fiziksel adres (otopark/garaj/ofis — açık ilçe/mahalle) | ZORUNLU | Sanal ofis YASAK; GBP ve **site footer NAP** ile birebir eşleşmeli |
| 6 | Kurumsal e-posta adresi (`info@domain.com` vb.) & KVKK/Gizlilik Politikası veri sorumlusu | ZORUNLU | Site footer'da açık adres + e-posta + **KVKK/Gizlilik Politikası linki** bulunması Google Ads şeffaflık & onay kalkanı için zorunludur |
| 7 | Google İşletme Profili (GBP) linki ve doğrulama durumu | ZORUNLU | Yoksa "GBP yok" olarak kayıt altına alınır |
| 8 | Bu işletmenin daha önceki Google Ads hesapları (CID) ve askı geçmişi | ZORUNLU | Askılı hesap varken yeni hesap açmak YASAK (Madde 2.3) |
| 9 | Hesabı yöneten MCC (ajans) CID'si | ZORUNLU | |

### 0-B.3 — Telefon & Operasyon

| # | Alan | Zorunluluk | Not |
|---|---|---|---|
| 9 | Ana arama numarası (05XX / 0262 / 0216 / 0850) | ZORUNLU | Sitede ham HTML metin olarak bulunmalı |
| 10 | Numaraya bakan kişi sayısı, çağrı karşılama düzeni (tek kişi / santral / yönlendirme) | ZORUNLU | Madde 14.4 |
| 11 | Gece nöbeti: 00:00–06:00 arası telefonu 3 çalışta açacak operatör var mı? | ZORUNLU | EVET/HAYIR — Madde 3.9 |
| 12 | Hafta sonu / bayram çalışma durumu | ZORUNLU | |
| 13 | WhatsApp Business numarası | Opsiyonel | Sadece İKİNCİL dönüşüm |
| 14 | Çağrı kaydı / bulut santral / çağrı takip altyapısı var mı? | ZORUNLU | Madde 4.6 ve 4.8 |
| 15 | İş kaydı (CRM / Excel / defter) tutuluyor mu? (arayan no + saat + iş bağlandı mı + tutar) | ZORUNLU | Çevrimdışı dönüşüm (OCT) için |

### 0-B.4 — Coğrafya & Hizmet

| # | Alan | Zorunluluk | Not |
|---|---|---|---|
| 16 | Hizmet verilen ilçeler (öncelik sırasıyla: A = çekirdek, B = ikincil, C = fırsat) | ZORUNLU | |
| 17 | Kritik otoyol/gişe/OSB/köprü/havalimanı noktaları | ZORUNLU | ör. TEM Gebze gişeleri, Kuzey Marmara Otoyolu, Osmangazi Köprüsü, GOSB, Sabiha Gökçen |
| 18 | Kesinlikle gidilmeyen ilçe/iller | ZORUNLU | Hariç tutma + negatif listesi |
| 19 | Filo: kayar kasa / ahtapot / aparatlı (kapalı otopark) / ağır vasıta / motosiklet | ZORUNLU | Reklam grubu yapısını belirler |
| 20 | Sunulmayan hizmetler (lastik, tamir, ekspertiz vb.) | ZORUNLU | Negatif kalkan |
| 21 | Ortalama varış süresi (gerçek, dakika) | ZORUNLU | Reklamda yazılacak süre bundan **kısa olamaz** |
| 22 | Sigortalı taşıma / taşımacılık sigortası poliçesi var mı? | ZORUNLU | Yoksa "sigortalı taşıma" ifadesi YASAK |

### 0-B.5 — Ekonomi & Rekabet

| # | Alan | Zorunluluk | Not |
|---|---|---|---|
| 23 | Günlük reklam bütçesi (₺) ve aylık tavan | ZORUNLU | |
| 24 | Ortalama iş tutarı (₺) — şehir içi / uzun yol / ağır kurtarma ayrı | ZORUNLU | Madde 14.1 |
| 25 | Brüt katkı marjı (yakıt + şoför + amortisman sonrası, %) | ZORUNLU | |
| 26 | Gelen çağrıların yaklaşık yüzde kaçı işe dönüşüyor (kapanış oranı) | ZORUNLU | Bilinmiyorsa başlangıç varsayımı `%50` ve 14 günde ölçülür |
| 27 | Bilinen rakip çekici firma adları ve (biliniyorsa) ofis konumları | ZORUNLU | Negatif + fraud izleme |
| 28 | Daha önce yaşanan sahte tıklama şüphesi | Opsiyonel | |
| 29 | Site teknolojisi (statik HTML / WordPress / builder) ve kod erişimi | ZORUNLU | Etiket ve hız kuralları |
| 30 | KVKK aydınlatma metni / çerez politikası sitede var mı? | ZORUNLU | Madde 4.10, 9.3 |

---

# BÖLÜM 1 — ÇEKİCİ SEKTÖRÜNDE YASAKLI GENEL GOOGLE ADS KURALLARI (KARA LİSTE)

> **Kural 1.0:** Aşağıdaki maddeler Google Ads dünyasında yaygın olarak "en iyi uygulama" diye sunulur. Çekici sektöründe **ÇSUT'u geçemedikleri** için bu hesaplarda **uygulanmaları KESİNLİKLE YASAKTIR.** Bir Google temsilcisi, otomatik öneri veya agent bunlardan birini önerdiğinde öneri **reddedilir** ve günlüğe "KL-xx gereği reddedildi" yazılır.

### KL-01 — Geniş Eşleme (Broad Match) ve Kampanya Düzeyi Geniş Eşleme Ayarı
- **Genel Google Ads ne der?** "Akıllı Teklif + Geniş Eşleme en iyi performansı verir; kampanya düzeyinde geniş eşlemeyi açın."
- **Çekicide neden batırır?** Geniş eşleme `çekici` kelimesini "tır çekici satılık", "çekici oyunu", "çekici kadın/erkek", "araç çekildi yediemin", "kasko çekici hakkı" gibi sorgulara açar. ₺60–₺350 TBM'de her alakasız tık doğrudan zarardır. Küçük bütçe (₺400–₺2.500) Akıllı Teklif'in geniş eşlemeyi "eğitmesi" için gereken 30+ dönüşüm/ay hacmini üretmez. Ayrıca geniş eşleme konum niyetini kaydırır (ör. Gebze kampanyasına "Kartal çekici" sorgusu düşer).
- **Bizim yasamız:** Sadece `[Tam Eşleme]` + `"Sıralı Eşleme"` (Madde 6.1). Kampanya düzeyi `Geniş eşleme (Broad match)` ayarı **KAPALI**. Geniş eşleme kelime eklemek YASAK.

### KL-02 — Arama Ağı İş Ortakları (Search Partners)
- **Genel:** "Ek erişim için açık bırakın, ucuz tıklama sağlar."
- **Neden batırır?** İş ortağı sitelerde konum/pozisyon kontrolü yoktur, "1. sıra" kavramı yoktur, sahte tık ve bot oranı Google SERP'e göre belirgin yüksektir; panik halindeki sürücü üçüncü taraf bir arama sitesinde çekici aramaz.
- **Yasamız:** `Arama Ağı iş ortaklarını dahil et (Include Google search partners)` = **KAPALI** — her kampanyada, istisnasız.

### KL-03 — Görüntülü Reklam Ağı Genişletmesi (Display Expansion)
- **Genel:** "Arama kampanyanıza Display trafiği ekleyin, erişim artar."
- **Neden batırır?** Display'de kullanıcı **arama yapmıyordur**; acil niyet sıfırdır. Bütçeyi saniyeler içinde düşük kaliteli uygulama/oyun yerleşimlerine akıtır.
- **Yasamız:** `Görüntülü Reklam Ağı (Display Network)` = **KAPALI**.

### KL-04 — Performance Max (PMax) / Demand Gen'i Ana Arama Kampanyası Yerine Kullanmak
- **Genel:** "PMax tüm kanallarda AI ile en çok dönüşümü getirir."
- **Neden batırır?** PMax; Display, YouTube, Discover, Gmail ve Haritalar envanterine dağılır; arama terimi şeffaflığı ve pozisyon kontrolü sınırlıdır; tel: tıklaması gibi kolay tetiklenen dönüşümleri "çiftler" ve sahte/kazara tıkları dönüşüm sanarak optimize eder. Demand Gen ise talep **yaratır**; çekici talebi yaratılamaz, sadece yakalanır.
- **Yasamız:** Ana yapı **sadece Arama (Search) kampanyası**. PMax/Demand Gen **YASAK**. (İstisna: Faz 3'te, aylık ≥ 100 doğrulanmış OCT dönüşümü olan ve marka arama hacmi oluşmuş hesapta, Search'ü yamyamlaştırmadığı 14 günlük deneyle kanıtlanırsa ayrı bütçeli test — Madde 3.4.3.)

### KL-05 — Masaüstü ve Tablet Trafiğini Açık Bırakmak
- **Genel:** "Tüm cihazları açık tutun, Akıllı Teklif zaten optimize eder."
- **Neden batırır?** Yolda kalan sürücü masaüstünden arama yapmaz. Masaüstü trafiği rakip ofislerinden gelen sahte tıkın, bilgi amaçlı aramaların ve "çekici iş ilanı" türü sorguların ana kaynağıdır. Akıllı Teklif kısmi cihaz düzenlemelerini (ör. `-%50`) **yok sayar**; sadece `-%100` hariç tutmayı uygular `[RESMİ]`.
- **Yasamız:** `Bilgisayar (Computers) -%100`, `Tablet -%100`, `Mobil telefonlar (Mobile phones)` açık — Madde 5.4.

### KL-06 — Konum Seçeneğinde "Varlık veya İlgi" (Presence or Interest)
- **Genel:** Varsayılan ayardır; "daha fazla erişim sağlar."
- **Neden batırır?** "İlgi" seçeneği, hedef bölgede **olmayan** ama bölgeyle ilgili arama yapan kişilere reklam gösterir (ör. Ankara'da oturup "Gebze çekici" araştıran biri, veya 300 km uzaktaki rakip). Çekici hizmeti fiziksel mesafeye bağlıdır.
- **Yasamız:** `Hedef konumunuzda bulunan veya düzenli olarak bulunan kişiler — Varlık (Presence)` **ZORUNLU**. Hariç tutma da `Varlık (Presence)` ile — Madde 5.3.

### KL-07 — WhatsApp, Form, Sayfa Görüntüleme, Scroll gibi Mikro Olayları Birincil Dönüşüm Yapmak
- **Genel:** "Daha fazla dönüşüm sinyali = daha iyi Akıllı Teklif."
- **Neden batırır?** Algoritma en ucuz tetiklenen olayı optimize eder. `page_view`/`scroll` her ziyaretçide oluşur → algoritma "ziyaretçi" satın alır. WhatsApp mesajı çoğunlukla fiyat sorusudur, iş bağlama oranı aramadan çok düşüktür. Sonuç: dönüşüm sayısı artar, telefon çalmaz.
- **Yasamız:** Birincil (Primary) = **yalnızca telefon araması** dönüşümleri (+ Faz 2/3'te OCT "İş Bağlandı"). WhatsApp/form = **İkincil (Secondary)**. Soft GA4 olayları Google Ads'e **hiç** içe aktarılmaz veya aktarılmışsa İkincil — Madde 4.1.

### KL-08 — Arama Dönüşümü Eşiğini Varsayılan 60 Saniye Bırakmak
- **Genel:** Google varsayılanı `60 sn`.
- **Neden batırır?** Panik halindeki sürücü konum ve araç bilgisini 20–45 saniyede verip kapatır; operatör "geliyoruz, konum atın" der. 60 sn eşiği gerçek işlerin önemli bir kısmını dönüşüm saymaz → algoritma kazanan aramaları kaybeden sanır.
- **Yasamız:** Google Yönlendirme Numarası (GFN) ile süre ölçülebiliyorsa eşik **`20 sn`** — Madde 4.3. **Uyarı:** Türkiye'de GFN kullanılabilirliği `[UI-TEYİT]` gerektirir; süre ölçülemiyorsa bu eşik fiilen çalışmaz (Madde 4.2).

### KL-09 — "Mükemmel" Reklam Gücü İçin H1 Pinini Kaldırmak
- **Genel:** "Pinleme reklam gücünü düşürür; pinleri kaldırın, Mükemmel olsun."
- **Neden batırır?** Reklam Gücü (Ad Strength) **açık artırmayı ve Reklam Sıralamasını doğrudan etkilemeyen** bir tanı aracıdır `[RESMİ]`. Pin kaldırıldığında mobilde ilk satırda "Kayar Kasa Filo" gibi konumsuz bir başlık çıkar; sürücü "bu benim bölgemde mi?" sorusunun cevabını göremez, TO düşer, Beklenen TO bileşeni düşer.
- **Yasamız:** `Başlık 1`'e 3–4 adet `[İlçe] + Çekici + CTA/7-24` varyasyonu **pinli kalır**. Reklam Gücü "Ortalama/İyi" kabul edilir — Madde 7.2.

### KL-10 — Otomatik Uygulanan Öneriler (Auto-Apply) ve AI Max for Search'ü Açık Bırakmak
- **Genel:** "Zaman kazandırır, AI en iyisini bilir."
- **Neden batırır?** Auto-apply; geniş eşleme ekler, kelimeleri "gereksiz" diye siler, bütçe artırır, teklif stratejisini değiştirir, otomatik öğe ekler. AI Max; `Arama terimi eşleştirme` ile kelimesiz genişleme, `Metin özelleştirme` ile kontrolsüz başlık (ör. fiyat/kampanya vaatleri), `Nihai URL genişletme` ile ilçe trafiğini alakasız sayfaya (blog, hakkımızda, başka ilçe sayfası) yönlendirir.
- **Yasamız:** Tüm Auto-Apply kategorileri **KAPALI**, AI Max **KAPALI** — Madde 10.1, 10.2.

### KL-11 — Veri Yokken, Küçük Bütçede, TBM Tavansız "Dönüşümleri Artır"
- **Genel:** "Yeni kampanyada Dönüşümleri Artır ile başlayın."
- **Neden batırır?** Dönüşüm geçmişi olmayan algoritma ilk günlerde **keşif** için tek tıklamaya ₺400–₺900 teklif verebilir; ₺1.000'lik bütçe 2–3 tıkla biter. Standart kampanyada `Dönüşümleri Artır`'a **Maks. TBM tavanı konamaz** `[RESMİ]`.
- **Yasamız:** Faz 1'de `Hedef Gösterim Payı + Maks. TBM Tavanı` veya `Manuel TBM`; Faz 2'de **Portföy Hedef EBM + Maks. TBM tavanı** — Madde 3.4.

### KL-12 — "En Ucuz", "Fiyatları", "Uygun Fiyat" Başlık/Site Bağlantısı
- **Genel:** "Fiyat vurgusu TO'yu artırır."
- **Neden batırır?** Fiyat avcısını çeker: arar, fiyat sorar, kapatır, 5 firmayı daha arar. İş bağlama oranını düşürür, ortalama iş tutarını düşürür, operatörü meşgul eder. "En ucuz" ayrıca doğrulanamayan üstünlük iddiası olarak reddedilme riski taşır `[RESMİ]`.
- **Yasamız:** Fiyat ifadeleri başlık, açıklama, site bağlantısı ve fiyat öğesinde **YASAK**. Yerine: hız, yakınlık, güvence, ekipman — Madde 7.5.

### KL-13 — Optimizasyon Puanı %100 Kovalamak / Temsilci Önerilerini Sorgusuz Uygulamak
- **Genel:** "Optimizasyon puanını %100'e çıkarın."
- **Neden batırır?** Optimizasyon puanı, Google'ın önerilerini ne kadar uyguladığınızı ölçer; kârlılığı veya 1. sırayı ölçmez. Önerilerin büyük kısmı (geniş eşleme, bütçe artışı, AI Max, PMax, Search Partners) bu Kara Liste'dedir.
- **Yasamız:** Optimizasyon puanı **KPI değildir**, raporlanmaz. Her öneri ÇSUT'tan geçirilir; geçemeyen **"Kapat (Dismiss)"** edilir.

### KL-14 — Yeni Yapıyı "Yalnızca Telefon Aramalı Reklamlar" (Call-Only Ads) Üzerine Kurmak
- **Genel:** "Telefon hedefliyorsanız Call-Only en iyisidir."
- **Neden batırır?** Şubat 2026'dan itibaren yeni Call-Only reklam oluşturma/kopyalama UI ve API'de kapatılmıştır; **Şubat 2027'de mevcutlar tamamen yayından kalkar** `[RESMİ]`. Bugün kurulan Call-Only yapı birkaç ay içinde sıfır gösterime düşer.
- **Yasamız:** Standart = **RSA + Telefon Öğesi (Call Asset)** — Madde 2.1.

### KL-15 — Kalite Puanı 3/10 Diye Hızlı ve Dönüşen Siteyi Panikle Bozmak
- **Genel:** "Düşük KP = açılış sayfasını yeniden tasarlayın."
- **Neden batırır?** Çekici sitelerinde 4 saniyede aramaya basıp çıkan kullanıcı (pogo değil, **başarı**) ve rakip sahte tıkları, KP'yi yapay olarak baskılayabilir. Çalışan bir sayfayı içerik/pop-up/uzun metinle "zenginleştirmek" dönüşüm oranını düşürür.
- **Yasamız:** KP teşhisi **Madde 8.3 Teşhis Matrisi** ile yapılır; site sadece somut teknik/alaka eksikliğinde değiştirilir.

### KL-16 — Sadece Google'ın Yerleşik Geçersiz Tıklama Filtresine Güvenmek
- **Genel:** "Google geçersiz tıkları otomatik filtreler ve iade eder."
- **Neden batırır?** Google'ın filtresi botları, veri merkezi trafiğini ve kısa sürede çok tekrarlı tıkları büyük ölçüde yakalar; ancak gün içine yayılmış, farklı IP'lerden (uçak modu/CGNAT) yapılan **insan eliyle rakip tıklarını** güvenilir şekilde yakalayamaz.
- **Yasamız:** Çok katmanlı savunma (IP + parmak izi + kitle hariç tutma + iade protokolü) **ZORUNLU** — Bölüm 9.

### KL-17 — "Tıklamaları Artır" (Maximize Clicks) Stratejisini TBM Tavanı Olmadan veya Ana Strateji Olarak Kullanmak
- **Genel:** "Yeni kampanyada trafik toplamak için Tıklamaları Artır."
- **Neden batırır?** Algoritma **en ucuz** tıkları arar → düşük pozisyon, uzun kuyruk, zayıf niyetli sorgular. 1. sıra hedefiyle doğrudan çelişir.
- **Yasamız:** Yalnızca bütçe < `Ort. TBM × 8` olan istisnai hesaplarda, **zorunlu Maks. TBM tavanı** ile ve en fazla 14 gün kullanılabilir (Madde 3.4.1). Aksi halde YASAK.

### KL-18 — Kör SKAG Fanatizmi (Her Kelimeye Bir Reklam Grubu)
- **Genel (eski):** "Her kelime için ayrı reklam grubu açın."
- **Neden batırır?** 2018 sonrası yakın varyantlar Tam Eşlemede bile anlamca eşleşir; aynı niyetteki `[gebze çekici]` ile `[gebze oto çekici]`'yi ayırmak veriyi parçalar, Akıllı Teklif öğrenmesini yavaşlatır.
- **Yasamız:** **STAG** — Tek Tema + Tek Bölge reklam grubu (Madde 5.2).

### KL-19 — Geliştirilmiş TBM (eCPC) Bağımlılığı
- **Durum:** eCPC, Arama ve Görüntülü kampanyalarında **Mart 2025 itibarıyla kaldırılmış**, kalanlar Manuel TBM'ye çevrilmiştir `[RESMİ]`. eCPC'ye dayalı her eski kural **geçersizdir**.

### KL-20 — Genişletilmiş Metin Reklamları (ETA)
- **Durum:** Yeni ETA oluşturma 2022'de kapanmıştır. ETA tabanlı her şablon **geçersizdir**. Mevcut eski ETA'lar varsa duraklatılır, RSA ile değiştirilir.

### KL-21 — Yerel Hizmet Reklamları (LSA) Kurgulamak
- **Durum:** Local Services Ads **Türkiye'de mevcut değildir** `[RESMİ]`. Agent'ların LSA kurulumu, "Google Garantili" rozeti veya LSA bütçesi önermesi **YASAKTIR**.

### KL-22 — Demografide "Bilinmiyor" (Unknown) Grubunu Hariç Tutmak
- **Genel:** "Performansı belirsiz segmentleri kapatın."
- **Neden batırır?** Mobil gizlilik nedeniyle gerçek sürücülerin büyük kısmı "Bilinmiyor" olarak görünür. Kapatmak gösterim hacmini ciddi oranda düşürür.
- **Yasamız:** "Bilinmiyor" **ASLA** kapatılmaz — Madde 10.4.

### KL-23 — Pazar İçi / İlgi Alanı Kitleleriyle "Hedefleme (Targeting)" Modunda Daraltma
- **Genel:** "Otomotiv pazar içi kitlesine daraltın, daha nitelikli trafik."
- **Neden batırır?** Panik anındaki sürücü ilgi alanı kitlesinde olmak zorunda değildir. Daraltma = acil trafiği kaybetmek.
- **Yasamız:** Kitleler sadece **`Gözlem (Observation)`** modunda — Madde 10.3.

### KL-24 — Otomatik Oluşturulan Öğeler (Dinamik Site Bağlantıları, Otomatik Açıklama Metinleri, Otomatik Görseller)
- **Neden batırır?** Google sitedeki "Fiyatlar", "Blog", "Hakkımızda" gibi sayfaları site bağlantısı yapabilir; stok/AI görsel üretebilir; dikkat dağıtır ve fiyat avcısı çeker.
- **Yasamız:** Hesap düzeyinde `Otomatik oluşturulan öğeler (Automatically created assets)` = **KAPALI** — Madde 10.2.

### KL-25 — Akıllı Teklifte Saatlik/Konum Teklif Düzenlemesiyle Pozisyon Kontrol Edildiğini Sanmak
- **Gerçek:** Akıllı Teklif (Dönüşümleri Artır, Hedef EBM) zaman planı ve konum **teklif düzenlemelerini yok sayar** (sadece `-%100` cihaz hariç tutma ve zaman planı açık/kapalı penceresi uygulanır) `[RESMİ]`.
- **Yasamız:** Akıllı Teklifte kontrol; zaman planı **açık/kapalı penceresi**, ayrı kampanya ve Hedef EBM ile yapılır — Madde 3.9.

### KL-26 — Rakip Marka Adlarına Agresif Teklif Vermek
- **Genel:** "Rakip markalarına teklif verip müşterilerini çalın."
- **Neden batırır?** Düşük alaka → düşük KP → çok yüksek TBM; marka adı reklam metninde kullanılamaz; en önemlisi rakibi **karşılıklı tıklama savaşına** davet eder.
- **Yasamız:** Madde 14.3 — varsayılan **YASAK**.

### KL-27 — Mesaj (WhatsApp) Öğesi, Potansiyel Müşteri Formu Öğesi, Fiyat ve Promosyon Öğesi Eklemek
- **Neden batırır?** Mobil ilk ekrandaki sınırlı alanda telefon butonuyla **yarışırlar**; kullanıcının "ara" yerine "yaz/form doldur/fiyat bak" yolunu seçmesine neden olurlar (yamyamlaşma).
- **Yasamız:** Madde 7.8 — **YASAK**.

### KL-28 — Hesabı "Yeni Müşteri Edinme" (Customer Acquisition) Hedefine Ayarlamak
- **Neden batırır?** Çekicide tekrar eden müşteri listesi küçüktür, Customer Match verisi yoktur; ayar teklifleri tahmini "yeni müşteri" sinyallerine göre şişirir.
- **Yasamız:** `Müşteri edinme (Customer acquisition)` ayarı **KAPALI**.


---

# BÖLÜM 2 — 2025–2026 KIRILMALARI, HESAP/MCC MİMARİSİ & POLİTİKA/ASKI KALKANI

## Madde 2.1 — Call-Only Reklamların Emekliliği ve RSA + Telefon Öğesi Standardı `[RESMİ]`

**2.1.1 — Takvim.**
| Tarih | Olay | Etki |
|---|---|---|
| Şubat 2026 | Yeni Call-Only reklam oluşturma ve kopyalama UI + API'de kapatıldı | Yeni hesaplarda Call-Only **kurulamaz** |
| Şubat 2027 | Mevcut tüm Call-Only reklamlar yayından kalkar | Kalan Call-Only reklamlar **0 gösterim** alır |

**2.1.2 — Kural.** Bugünden itibaren her çekici reklam grubu en az **1 RSA** içerir ve kampanya/hesap düzeyinde **Telefon Öğesi (Call Asset)** bağlıdır. Call-Only reklamı olan mevcut hesaplarda:
1. Call-Only reklamın son 90 gün performansı (gösterim, telefon araması, TBM, dönüşüm) API ile yedeklenir.
2. Aynı reklam grubuna RSA + Telefon Öğesi eklenir ve **en az 14 gün paralel** çalıştırılır.
3. RSA'nın Abs. Top IS ve telefon dönüşümü Call-Only'nin `≥ %80`'ine ulaştığında Call-Only **duraklatılır**.
4. Son tarih: **31 Aralık 2026**. Bu tarihten sonra hiçbir hesapta aktif Call-Only kalmaz.

**2.1.3 — Telefon Öğesi Ayar Standardı.**
- Ülke: `Türkiye (TR)`; Numara: brifingdeki ana numara (sitede ham metin olarak bulunmalı).
- `Çağrı raporlama (Call reporting)`: **AÇIK** (kullanılabiliyorsa — Madde 4.2).
- `Dönüşüm eylemi`: hesap varsayılanı yerine doğrudan **"Reklamlardan Telefon Araması"** eylemi seçilir.
- `Öğe zaman planlaması`: telefonun açıldığı saatlerle **birebir**. Gece operatörü yoksa telefon öğesi 00:00–06:00 kapalı (Madde 3.9).
- Düzey: **Kampanya düzeyi** (hesap düzeyi telefon öğesi yalnızca tek markalı tek numaralı hesaplarda yedek olarak).

## Madde 2.2 — Reklamveren Doğrulaması & İşletme Operasyonları Doğrulaması `[RESMİ]` + `[SAHA]`

**2.2.1 — Gerçek.** Çekici/çilingir/garaj kapısı gibi acil yerel hizmetler, Google'ın dolandırıcılık ve sahte lead-gen geçmişi nedeniyle **yüksek risk** radarındadır. En sık askı nedenleri: `Sistemleri Atlatma (Circumventing Systems)`, `Kabul Edilemez İş Uygulamaları (Unacceptable Business Practices)`, `Yanlış Beyan (Misrepresentation)`, `Doğrulanmamış Hesap (Unverified)`.

**2.2.2 — Zorunlu Hijyen (Hepsi PASS olmadan yayına çıkılmaz):**
| # | Kontrol | Eşik |
|---|---|---|
| 1 | Ödeme profili adı = Vergi levhası unvanı = Reklamveren doğrulama adı | **%100 birebir** (harf/kısaltma farkı dahil) |
| 2 | Kart/hesap sahibi = Ödeme profili sahibi | Birebir |
| 3 | Sitede: unvan, açık adres, telefon (ham metin), e-posta, KVKK/gizlilik politikası | Hepsi mevcut, footer'da |
| 4 | GBP adı/adresi/telefonu = Site = Ödeme profili | Birebir (NAP tutarlılığı) |
| 5 | Sanal ofis / posta kutusu adresi | **YASAK** |
| 6 | Resmi kurum (Karayolları, Emniyet, Belediye), sigorta şirketi, kasko asistans firması, otomobil markası **taklidi** (logo, renk, "resmi yetkili", "kasko anlaşmalı" ifadesi — sözleşme yoksa) | **KESİNLİKLE YASAK** |
| 7 | Doğrulama talebi geldiğinde yanıt süresi | Talep tarihinden itibaren **≤ 3 iş günü** (Google'ın tanıdığı süre genellikle 30 gün; beklemek yasak) |
| 8 | Aynı belgeleri tutarsız biçimde tekrar tekrar göndermek | **YASAK** — tek seferde eksiksiz paket |

**2.2.3 — Doğrulama Belgeleri Paketi (hazır tutulur):** vergi levhası, ticaret sicil gazetesi / esnaf sicil kaydı, imza sahibinin kimliği, adres kanıtı (kira sözleşmesi/fatura), araç ruhsatları (çekici olduğunu gösteren), varsa yetki belgesi (ör. K belgesi / taşımacılık yetki belgesi — işletmeye uygun olan).

**2.2.4 — Askı Durumunda Kural:** Askı geldiğinde **yeni hesap açmak KESİNLİKLE YASAKTIR** (Sistemleri Atlatma → kalıcı ban + bağlı tüm hesaplar). Tek yol: politika merkezinden belgeli itiraz. İtiraz metni Türkçe/İngilizce, kısa, belge ekli; ihlal düzeltildikten **sonra** gönderilir.

## Madde 2.3 — Çifte Sunum (Double Serving), Çoklu Hesap ve Ajans Yasası `[RESMİ]` + `[SAHA]`

**2.3.1 — 2025 Güncellemesi.** Google, Nisan 2025'te "Haksız Avantaj (Unfair Advantage)" politikasını güncelledi: aynı işletmenin **farklı reklam konumlarında** (ör. üst blok + alt blok) aynı SERP'te görünmesi artık mümkündür; **aynı reklam konumunda** aynı işletmenin birden fazla reklamı yine **YASAKTIR**. Bu güncelleme **aynı işletme için çoklu hesap açma izni değildir.**

**2.3.2 — Kesin Kurallar:**
1. **Bir işletme = bir Google Ads hesabı = bir domain = bir ana telefon.** Aynı işletme için ikinci hesapla aynı kelimelere teklif vermek **YASAK**.
2. Aynı patronun **farklı tüzel kişiliklerle** iki markası varsa: ayrı vergi no, ayrı ödeme profili, ayrı domain, ayrı telefon, ayrı GBP, ayrı fiziksel adres **ZORUNLU**; aksi halde aynı işletme sayılır.
3. Bir ajans, **aynı ilçede birbirine rakip iki farklı çekici müşterisini** yönetiyorsa: her müşteri ayrı tüzel kişilik, ayrı ödeme profili; aynı landing page şablonu kullanılabilir ama **metin, görsel, telefon, adres, logo %100 farklı** olmalıdır. Aynı numarayı/aynı WhatsApp'ı iki markada kullanmak **toplu askı nedenidir**.
4. Aynı domain'in alt sayfalarını (ör. `/gebze` ve `/tuzla`) **farklı hesaplarda** final URL olarak kullanmak **YASAK**.
5. MCC altında ödeme profili paylaşımı: farklı tüzel kişilikler arasında **YASAK**.
6. Bir hesap askıya alındığında, aynı MCC altındaki hesaplarda o hesapla ortak olan her öğe (telefon, domain, ödeme yöntemi, yönetici e-postası) **24 saat içinde** denetlenir.

## Madde 2.4 — Yeni Hesap Olgunlaşma Kısıtları (Account Maturity) `[RESMİ]` + `[SAHA]`

**2.4.1 — Resim Öğeleri Kilidi.** Arama kampanyalarında `Resim öğeleri (Image assets)` için koşullar: hesap **≥ 60 gün** açık, temiz politika geçmişi, aktif metin reklamlı arama kampanyası, son 30 günde arama harcaması > 0, uygun sektör. Bu koşullar oluşmadan resim öğesi eklenemez; agent'ların "resim ekleyemiyoruz, hata var" diye uğraşması YASAK — takvime yazılır (Gün 61 görevi).

**2.4.2 — Yeni Hesap Isınma Protokolü (`[SAHA]`):**
| Dönem | Kural |
|---|---|
| Gün 0 | Reklamveren Doğrulaması başlatılmış, ödeme profili hijyeni %100, ilk ödeme yapılmış |
| Gün 0–7 | Günlük bütçe brifing bütçesinin en az **%70**'i; ani 3× artış YASAK (inceleme tetikler) |
| Gün 0–14 | Toplu kelime/reklam yüklemesi tek seferde; günde onlarca kez reklam düzenlemek YASAK (her düzenleme yeniden inceleme) |
| Gün 0–30 | Sitede büyük yapısal değişiklik (domain değişimi, yönlendirme zinciri) YASAK |
| Gün 61+ | Resim öğeleri eklenir (Madde 7.7) |

## Madde 2.5 — İşletme Adı, Logo ve GBP Politikası `[RESMİ]`

**2.5.1 — İşletme Adı (Business Name) Öğesi:**
- Maks. **25 karakter**.
- Ad, **domain'deki marka** veya **doğrulanmış yasal unvan** ile eşleşmelidir. Domain'de "gebzecekici" yazıyorsa ve unvan "Ahmet Yılmaz Nakliyat Ltd." ise işletme adı olarak "Gebze Çekici" ya da yasal unvan kullanılabilir; alakasız üçüncü bir ad ("Marmara Kurtarma") **reddedilir**.
- Ret durumunda: `Yönetici > Hesap > İşletme bilgileri için marka doğrulaması (Brand verification)` akışı başlatılır.
- BÜYÜK HARF yazımı ("GEBZE ÇEKİCİ"), sembol, ünlem, emoji, telefon, "7/24", "En İyi" **YASAK**.

**2.5.2 — İşletme Logosu (Business Logo) Öğesi:**
- Oran **1:1**, önerilen **1200×1200 px**, min. 128×128, PNG/JPG, ≤ 5 MB.
- Logo **kenardan kenara**, beyaz/şeffaf gereksiz boşluk **SIFIR**; ana figür merkezde %80 güvenli alanda.
- Logo ile işletme adı görsel olarak tutarlı olmalı; stok ikon / harfsiz soyut figür / resmi kurum amblemi **YASAK**.

**2.5.3 — Telefon Doğrulama:** Telefon öğesindeki numara, final URL'de **ham HTML metin** olarak (`<a href="tel:+905XXXXXXXXX">0 5XX XXX XX XX</a>` ve görünür metin) bulunmalıdır. Numara sadece görselde veya JavaScript ile sonradan basılıyorsa Google tarayıcısı doğrulayamaz → öğe reddedilebilir.

**2.5.4 — GBP:** Yalnızca **gerçek fiziksel konumu** olan işletme için açılır. Hizmet alanı işletmesi (adres gizli + hizmet bölgesi) kuralına uyulur. Sahte/çoklu GBP açmak (her ilçeye bir GBP) **YASAK** ve hesap güvenliğini tehdit eder.

## Madde 2.6 — Yerel Hizmet Reklamları (LSA) `[RESMİ]`
LSA Türkiye'de **mevcut değildir**. KL-21 geçerlidir. Bunun yerine: Arama kampanyası + Konum Öğesi + GBP.

---

# BÖLÜM 3 — KAFAYA OTURMA (1. SIRA HAKİMİYETİ) & TEKLİF STRATEJİSİ YAŞAM DÖNGÜSÜ

## Madde 3.1 — Reklam Sıralaması (Ad Rank) Matematiği `[RESMİ]` + `[SAHA]`

**3.1.1 — Formül (kavramsal):**
$$\text{Ad Rank} = f(\text{Teklif},\ \text{Açık artırma anındaki Kalite},\ \text{Sayfa üstü eşikleri},\ \text{Rekabet},\ \text{Arama bağlamı},\ \text{Öğelerin beklenen etkisi})$$

Kalite = `Beklenen TO` + `Reklam Alaka Düzeyi` + `Açılış Sayfası Deneyimi` (açık artırma anında gerçek zamanlı hesaplanır; görünen 1–10 KP bunun **özet tanısıdır**).

**3.1.2 — Gerçek TBM:** Ödenen TBM ≈ (Altınızdaki rakibin Ad Rank'ı ÷ Sizin kalite faktörünüz) + küçük bir artım. **Sonuç:** Kaliteniz rakipten yüksekse, **daha düşük teklifle üstte** çıkar ve **daha az ödersiniz**.

**3.1.3 — Daha Düşük TBM ile Absolute Top Almanın 6 Kaldıracı (önem sırasıyla):**
1. **Beklenen TO:** Mobilde H1 = `[İlçe] + Çekici` (Madde 7.2). Sorguda geçen ilçe adının başlıkta kalın görünmesi TO'yu artırır.
2. **Öğe Etkisi:** Telefon + 6 Site Bağlantısı + 6–8 Açıklama Metni + Ek Açıklamalı Snippet + Konum + İşletme Adı/Logo (Madde 7.7). Öğeler Ad Rank'a doğrudan girer.
3. **Reklam Alaka Düzeyi:** STAG — ilçe reklam grubunda sadece o ilçenin kelimeleri; reklam metninde aynı ilçe.
4. **Açılış Sayfası:** İlçeye özel URL, LCP < 1,8 sn, ilk ekranda ilçe adı + ARA butonu (Madde 8.4).
5. **Bağlam:** Sadece mobil, sadece Varlık konum, gece/gündüz zaman planı.
6. **Teklif:** Son kaldıraç. Önce 1–5, sonra teklif.

## Madde 3.2 — Minimum Yaşayabilir Günlük Bütçe Formülü `[SAHA]`

**3.2.1 — Kampanya başına minimum günlük bütçe:**
$$B_{min} = \text{Ort. TBM} \times 10$$

**3.2.2 — Sağlıklı günlük bütçe (gün boyu açık kalmak için):**
$$B_{sağlıklı} = \text{Ort. TBM} \times \max\left(15,\ \frac{2}{\text{Çağrı TO}}\right)$$
Örnek: Ort. TBM ₺120, çağrı dönüşüm oranı %15 → `max(15, 13,3) = 15` → ₺1.800/gün.

**3.2.3 — Hedef EBM (tCPA) kampanyalarında ek kural:** Günlük bütçe ≥ **`2 × Hedef EBM`** (tercihen 3×). Altında algoritma bütçe kısıtına takılır.

**3.2.4 — Kampanya sayısı tavanı:**
$$N_{kampanya,maks} = \left\lfloor \frac{\text{Toplam Günlük Bütçe}}{\text{Ort. TBM} \times 10} \right\rfloor$$
Örnek: ₺1.200/gün, TBM ₺120 → **en fazla 1 kampanya**. Bu formülü aşan kampanya bölmesi **YASAK** (bütçe parçalanması → veri açlığı).

**3.2.5 — Bütçe B_min'in altındaysa (ör. ₺400/gün, TBM ₺100):** Coğrafya **tek çekirdek ilçeye** daraltılır, zaman planı **pik saatlere** (Madde 3.9.2) sıkıştırılır, kelime listesi sadece Altın kelimeler (Madde 6.2). Coğrafyayı geniş tutup bütçeyi ince yaymak YASAK.

## Madde 3.3 — Gösterim Payı ve Açık Artırma Analizi Eşikleri `[SAHA]`

Değerlendirme penceresi: **son 7 gün** (Faz 1) / **son 14 gün** (Faz 2+), yalnızca **çekirdek (A) ilçe kampanyaları/grupları** için. Metrik adları UI dil ayarına göre değişebilir; İngilizce adlar esastır.

| Metrik (EN / TR) | Hedef | Alarm | Aksiyon |
|---|---|---|---|
| `Search Abs. Top IS` / Arama En Üst Gösterim Payı | **≥ %60** | < %50 | Madde 13.2 Karar Matrisi #06 |
| `Search Top IS` / Arama Üst Gösterim Payı | **≥ %85** | < %75 | Kalite kaldıraçları + Maks. TBM tavanını +%10–15 |
| `Search Lost IS (Rank)` / Sıralama nedeniyle kaybedilen | **≤ %20** | > %30 | Önce KP/öğe/alaka; sonra tavan +%10–15 |
| `Search Lost IS (Budget)` / Bütçe nedeniyle kaybedilen | **≤ %10** | > %20 (çekirdekte), > %35 (genel) | Bütçe +%20 **veya** coğrafya/zaman daraltma |
| `Search Lost Abs. Top IS (Rank)` | ≤ %30 | > %40 | Tavan / kalite |
| `Impr. (Abs. Top) %` / Mutlak üst gösterim oranı (kendi reklamınız) | **≥ %60** | < %45 | Teklif/kalite |
| `Impr. (Top) %` / Üst gösterim oranı | **≥ %90** | < %80 | — |
| Auction Insights `Abs. top of page rate` (rakip kıyas) | Rakipten yüksek | Bir rakip sizi 7 gün üst üste geçiyor | Rakip analizi + Madde 9 fraud kontrolü |
| Auction Insights `Position above rate` / Konum üstü oranı (rakip sizin üstünüzde) | ≤ %25 | > %40 | Kalite + tavan |
| Auction Insights `Overlap rate` / Çakışma oranı | Bilgi amaçlı | Yeni rakip %30+ çakışma ile girdi | Fraud izleme listesine ekle |

**3.3.1 — Altın Kural:** `Lost IS (Budget)` yüksekken teklif artırmak **YASAK** (daha az tıkla daha erken biter). `Lost IS (Rank)` yüksekken bütçe artırmak **sonuç vermez**.

## Madde 3.4 — Teklif Stratejisi Yaşam Döngüsü (Fazlar ve Kesin Geçiş Eşikleri)

### 3.4.1 — FAZ 1: Soğuk Başlangıç (Yeni hesap / son 30 günde < 20 doğrulanmış telefon araması)

| Senaryo | ZORUNLU Strateji | Ayar |
|---|---|---|
| **1A — Standart:** Günlük bütçe ≥ `Ort. TBM × 15` | **Hedef Gösterim Payı (Target Impression Share)** | Konum: `Sayfanın en üstü (Absolute top of results page)`; Hedef: **%65–75**; `Maks. TBM teklif sınırı`: **ZORUNLU** = `min(Başabaş TBM, 1,5 × tahmini sayfa üstü TBM)` (Madde 14.1) |
| **1B — Orta bütçe:** `Ort. TBM × 10` ≤ bütçe < `× 15` | **Hedef Gösterim Payı** | Konum: `Sayfanın üstü (Top of results page)`; Hedef: **%80–85**; Maks. TBM sınırı ZORUNLU |
| **1C — Dar bütçe:** bütçe < `Ort. TBM × 10` | **Manuel TBM (Manual CPC)** | Kelime düzeyi teklif; Altın kelimeler teklifi = Anahtar Kelime Planlayıcı "sayfa üstü teklif (yüksek aralık)" × 1,0–1,2; zaman planı pik saatlere daraltılmış |
| **1D — Geçici (≤ 14 gün):** Gösterim alamayan, veri toplanamayan çok dar bütçe | **Tıklamaları Artır (Maximize Clicks)** | `Maks. TBM teklif sınırı` ZORUNLU; 14 gün sonunda 1C'ye dönüş |

**Faz 1 Kuralları:**
- Hedef Gösterim Payı'nda Maks. TBM sınırı **olmadan** kampanya çalıştırmak **KESİNLİKLE YASAK** (sınırsız TIS, ₺500+ TBM üretir).
- Faz 1'de `Dönüşümleri Artır` / `Hedef EBM` **YASAK** (KL-11).
- Faz 1'in amacı: **temiz dönüşüm verisi** + **1. sıra varlığı**. CPA optimizasyonu Faz 2'nin işidir.

### 3.4.2 — FAZ 2: Veri Olgunlaşması (Son 30 günde ≥ 30 doğrulanmış telefon dönüşümü, ölçüm altyapısı Madde 4 ile %100 PASS)

**Geçiş eşiği (hepsi sağlanmalı):**
1. Son 30 günde **≥ 30** Birincil telefon dönüşümü (minimum alt sınır 20; 20–29 arası yalnızca dönüşüm kalitesi OCT/çağrı kaydı ile doğrulanmışsa).
2. Dönüşümlerin **≥ %70**'i gerçek arama olarak doğrulanmış (çağrı kaydı / santral logu / OCT eşleşmesi).
3. Son 14 günde ölçüm altyapısında değişiklik **yok**.
4. Günlük bütçe ≥ `2 × hedeflenen EBM`.

**ZORUNLU Strateji:** **Portföy Teklif Stratejisi — Hedef EBM (Portfolio Target CPA) + Maks. TBM Teklif Sınırı**
- Kurulum: `Araçlar > Paylaşılan kitaplık > Teklif stratejileri > + > Hedef EBM` → kampanyalar seçilir → `Gelişmiş: Maks. teklif sınırı (Max. CPC bid limit)`.
- `Hedef EBM` başlangıç değeri = **son 30 günün gerçek EBM'si × 1,10** (asla daha düşük; düşük hedef hacmi boğar).
- `Maks. TBM teklif sınırı` = **Başabaş TBM** (Madde 14.1) veya geçmişte dönüşen aramaların ort. TBM'si × 2 — hangisi **düşükse**.
- `Min. TBM teklif sınırı`: boş bırakılır.
- **Neden portföy?** Standart kampanya düzeyi Hedef EBM / Dönüşümleri Artır'da Maks. TBM sınırı **konamaz**; portföy stratejide konabilir `[RESMİ]`. Bu sınır, rakip saldırısı veya algoritma keşfi kaynaklı ani ₺500+ TBM şoklarını keser.
- **"Teklif stratejisi tarafından sınırlandırıldı" uyarısı:** Portföy raporunda harcamanın > %30'u sınır nedeniyle kısıtlanıyorsa ve Abs. Top IS < %50 ise tavan **+%10** artırılır (7 gün arayla).

**Standart Dönüşümleri Artır (tavansız):** Yalnızca şu durumda izinli: Faz 2 eşiklerini sağlamış + son 60 günde ortalama TBM'nin 3 katını aşan tek tık **yok** + bütçe ≥ `3 × EBM`. Aksi halde **YASAK**.

**Faz 1 → Faz 2 Geçiş Protokolü:**
1. Geçişten önce 7 gün boyunca hiçbir yapısal değişiklik yapılmaz.
2. Geçiş **Salı veya Çarşamba** yapılır (hafta sonu trafik değişkenliğinden kaçınmak için).
3. Geçişten sonraki **14 gün** öğrenme dönemidir; Madde 3.6 müdahale yasağı uygulanır.
4. 14 gün sonunda EBM, Faz 1 son 30 gün EBM'sinin **%130'unu** aşıyorsa ve Abs. Top IS < %40 ise Faz 1 stratejisine **geri dönülür** ve nedeni günlüğe yazılır.

### 3.4.3 — FAZ 3: Yüksek Hacim / Çoklu İlçe Ölçekleme (Değer Bazlı Teklif)

**Geçiş eşiği:** Son 30 günde **≥ 50 OCT ile doğrulanmış "İş Bağlandı" dönüşümü** + iş tutarlarında anlamlı fark (ör. şehir içi ₺2.500 vs. uzun yol/kazalı ağır kurtarma ₺8.000+) + OCT yüklemesi **≥ 30 gündür kesintisiz** (en geç 24 saat gecikme ile).

**Strateji:** `Dönüşüm Değerini Artır + Hedef ROAS (Portföy, Maks. TBM sınırlı)`.
- Değer şeması (örnek, işletme verisiyle güncellenir): Şehir içi standart çekici = `1x`; akü takviye/yerinde müdahale = `0,5x`; kapalı otopark/aparatlı = `1,5x`; uzun yol (> 100 km) / kazalı ağır kurtarma / ticari = `3x`.
- **Küçük veride YASAK:** < 50 değerli dönüşüm/ay olan hesapta VBB, algoritmayı birkaç yüksek değerli işe aşırı uydurur (overfitting), hacmi çökertir.
- tROAS başlangıcı: son 30 günün gerçek ROAS'ı × 0,9.

## Madde 3.5 — Teklif Stratejisi Seçim Özeti

| Strateji | Faz 1 | Faz 2 | Faz 3 | Not |
|---|---|---|---|---|
| Hedef Gösterim Payı + Maks. TBM | ✅ Varsayılan | ⚠️ Sadece marka/savunma kampanyası | ❌ | Tavan zorunlu |
| Manuel TBM | ✅ Dar bütçe | ⚠️ İstisna | ❌ | eCPC artık yok |
| Tıklamaları Artır + Maks. TBM | ⚠️ ≤ 14 gün | ❌ | ❌ | KL-17 |
| Dönüşümleri Artır (tavansız) | ❌ | ⚠️ Sadece 3.4.2 şartıyla | ❌ | KL-11 |
| **Portföy Hedef EBM + Maks. TBM** | ❌ | ✅ **Varsayılan** | ⚠️ | Altın standart |
| Portföy Hedef ROAS + Maks. TBM | ❌ | ❌ | ✅ | OCT değerli veri şart |

## Madde 3.6 — Öğrenme Dönemi & Müdahale Disiplini `[RESMİ]` + `[SAHA]`

**3.6.1 — %20 Kuralı:** Akıllı Teklifli kampanyada **bütçe** veya **Hedef EBM/ROAS** değişikliği tek seferde **maks. ±%20**; iki değişiklik arası **min. 7 gün**.

**3.6.2 — Öğrenmeyi sıfırlayan değişiklikler (öğrenme dönemi ≈ 7 gün / ~50 dönüşüm / 3 dönüşüm döngüsü):** teklif stratejisi türü değişimi, Birincil dönüşüm eylemi ekleme/çıkarma, dönüşüm sayım/süre ayarı değişimi, büyük kelime/reklam grubu yapı değişimi, hedefleme (konum) büyük değişimi.

**3.6.3 — Bekleme Kuralını BOZAN (anında müdahale gerektiren) acil durumlar:**
1. Tek bir günde TBM, Maks. TBM sınırının üstüne çıkıyor veya ortalama TBM 7 günlük ortalamanın **2 katını** aşıyor.
2. Sahte tıklama patlaması (Madde 9.9 tetikleyicileri).
3. Telefon dönüşümleri **0** yazıyor ama sitede/santralde arama var (ölçüm kırığı — Madde 4.11).
4. Reklam/öğe/hesap politika reddi.
5. Konum/cihaz/dil ayarının yanlışlıkla değiştiği tespit edildi.
6. Alakasız sorgu (satılık tır, yediemin vb.) harcamanın **> %15**'ine ulaştı.
7. Operasyon duruşu (filo dolu, operatör yok) → kampanya/zaman planı duraklatılır.

**3.6.4 — Yasak:** Öğrenme dönemindeki kampanyada "dönüşüm gelmiyor" diye 48 saat içinde strateji değiştirmek **YASAK** (acil durumlar hariç).

## Madde 3.7 — Bütçe Dağılımı ve Gün İçi Tükenme `[SAHA]`

**3.7.1 —** Bütçe **11:00'den önce** tükeniyorsa (öğleden önce), sırasıyla:
1. Lost IS (Budget) ve tükenme saatini doğrula (saatlik rapor).
2. Coğrafyayı çekirdek (A) ilçelere daralt **veya** C ilçelerini ayrı düşük öncelikli kampanyaya al.
3. Zaman planını pik saatlere sıkıştır (Madde 3.9.2).
4. Hedef Gösterim Payı hedefini %75 → %65'e indir **veya** Maks. TBM tavanını %10 düşür.
5. Bunların hiçbiri mümkün değilse bütçe +%20.
**YASAK:** `Hızlandırılmış teslim (Accelerated delivery)` — Arama kampanyalarında zaten kaldırılmıştır; agent'lar bunu önermez.

**3.7.2 — Günlük bütçe aşımı gerçeği:** Google günlük bütçenin **2 katına kadar** harcayabilir; aylık toplamda `günlük bütçe × 30,4` aşılmaz `[RESMİ]`. Yağmurlu/yoğun günlerde 2× harcama **normaldir**, panik yapılmaz.

## Madde 3.8 — Paylaşılan Bütçe (Shared Budget) `[SAHA]`
Paylaşılan bütçe **YASAK**, tek istisna: aynı faz/aynı strateji/aynı TBM bandındaki 2–3 küçük B ilçesi kampanyası. Çekirdek (A) ilçe kampanyası **asla** paylaşılan bütçeye bağlanmaz (bütçeyi ucuz kampanya yer).

## Madde 3.9 — Zaman Planlaması, Gece Nöbeti & Mevsimsellik

**3.9.1 — Gece Kuralı (00:00–06:00):**
| Durum | Kural |
|---|---|
| Brifing #11 = HAYIR (telefonu 3 çalışta açacak operatör yok) | 00:00–06:00 kampanya **KAPALI** + Telefon öğesi **KAPALI**. İstisnasız. |
| Brifing #11 = EVET | Gece **AÇIK**. Gece rekabeti düşüktür → aynı tavanla daha yüksek Abs. Top IS. Manuel/TIS stratejide gece için ayrı teklif düzenlemesi `+%0` ile başlar; veri sonrası karar. |
| Gece açık ama cevapsız çağrı oranı > %20 (Madde 14.4) | Gece **anında KAPATILIR**. |

**3.9.2 — Küçük Bütçe Pik Saat Yasası:** Bütçe öğlene bitiyorsa ve daraltma (3.7.1) yeterli değilse; trafik ve dönüşüm saatlik raporundan **en yüksek dönüşüm/TBM oranlı** saat blokları seçilir. Veri yoksa başlangıç pik blokları: **07:00–10:00** (sabah işe gidiş, akü/çalışmama arızaları), **16:00–20:00** (akşam dönüş, otoyol yoğunluğu), Cuma/Pazar akşamı (hafta sonu dönüşü). Gün boyu bütçeyi "eşit yaymak" adına kritik saatlerde görünmemek **YASAK**.

**3.9.3 — Akıllı Teklif Gerçeği:** Dönüşümleri Artır / Hedef EBM / Hedef ROAS, zaman planı **teklif düzenlemelerini** yok sayar; sadece **açık/kapalı pencere** uygulanır `[RESMİ]`. Gece/gündüz için farklı agresiflik gerekiyorsa: ayrı kampanya (ör. "Gebze — Gece") + ayrı portföy stratejisi.

**3.9.4 — Mevsimsellik & Ani Talep Patlamaları:**
| Olay | Kural |
|---|---|
| Kar, yoğun yağmur, fırtına, sel uyarısı (Meteoroloji turuncu/kırmızı) | Olaydan **önceki akşam** bütçe +%30–50 (geçici, olay bitince geri). Akıllı Teklifte (Hedef EBM/ROAS) olay süresince `Mevsimsellik düzenlemesi (Seasonality adjustment)` — dönüşüm oranı **+%20 ile +%50** — süre **1–7 gün** `[RESMİ]`. |
| Bayram arifesi + bayram dönüşü (Kurban/Ramazan) | Arife ve dönüş günü bütçe +%30; otoyol/köprü/gişe reklam gruplarında teklif/tavan +%15 (manuel/TIS). Akıllı teklifte mevsimsellik düzenlemesi +%20–30, 1–4 gün. |
| Pazar 15:00–23:00 dönüş trafiği | Zaman planında bu blok **asla kapatılmaz**. |
| Ölçüm arızası günleri | `Veri istisnası (Data exclusion)` ile o günler Akıllı Teklif öğrenmesinden çıkarılır `[RESMİ]`. |
**Kural:** Mevsimsellik düzenlemesi; Manuel TBM, Hedef Gösterim Payı ve Tıklamaları Artır'da **çalışmaz**; yalnızca Hedef EBM/ROAS (ve bunlara dayalı Dönüşümleri Artır) için kullanılır. 7 günü aşan düzenleme **YASAK**.

---

# BÖLÜM 4 — DÖNÜŞÜM MİMARİSİ, ARAMA SÜRESİ & GERÇEK ÇAĞRI ÖLÇÜMÜ

## Madde 4.1 — Dönüşüm Eylemi Hiyerarşisi (Kesin Tablo)

| Dönüşüm Eylemi | Tür (API) | Birincil/İkincil | Sayım | Pencere | Not |
|---|---|---|---|---|---|
| Reklamlardan Telefon Araması | `AD_CALL` | **Birincil** | `Bir (One)` | 7 gün | GFN varsa süre ≥ 20 sn (Madde 4.3) |
| Web Sitesi `tel:` Tıklaması (Ara butonu) | `WEBPAGE` (Google tag) | **Birincil** (Faz 1–2) | `Bir (One)` | 7 gün | Madde 4.5 |
| Web Sitesi Çağrı Dönüşümü (DNI) | `WEBSITE_CALL` | Birincil (varsa, tel: tıklamanın yerine) | `Bir` | 7 gün | GFN gerekir — `[UI-TEYİT]` |
| OCT — "Gerçek Arama (≥20 sn, doğrulanmış)" | `UPLOAD_CLICKS` | **Birincil** (Faz 2 sonrası, tel: tıklamanın yerine geçebilir) | `Bir` | 7 gün | Madde 4.8 |
| OCT — "İş Bağlandı (Dispatched/Paid)" | `UPLOAD_CLICKS` | İkincil (Faz 2) → **Birincil** (Faz 3, değerli) | `Bir` | 30 gün | Madde 4.8 |
| WhatsApp Tıklaması | `WEBPAGE` | **İkincil** | `Bir` | 7 gün | Asla Birincil |
| Form Gönderimi | `WEBPAGE` | **İkincil** | `Bir` | 7 gün | Asla Birincil |
| GA4 `page_view`, `scroll`, `session_start`, `user_engagement` | GA4 içe aktarma | **İçe aktarılmaz** | — | — | KL-07 |
| Yol tarifi / Konum öğesi tıklaması | Otomatik | İkincil | — | — | |

**4.1.1 — Hedef (Goal) Düzeyi Kural:** Kampanya ayarında `Dönüşüm hedefleri (Conversion goals)` → **yalnızca "Telefon araması potansiyel müşterisi (Phone call lead)"** hedefi kullanılır (hesap varsayılanı yerine kampanyaya özel hedef). WhatsApp/form farklı kategoriye (ör. "İletişim / Contact") atanır ve kampanya hedefinden çıkarılır.

**4.1.2 — Çift Sayım Yasağı:** Aynı arama hem `AD_CALL` hem `tel:` tıklaması olarak sayılamaz (biri reklamdaki butondan, diğeri sitedeki butondan gelir; doğal olarak ayrışır). Ancak aynı sayfada iki ayrı tel: etiketi (header + sticky buton) **tek** dönüşüm eylemine bağlanmalıdır.

## Madde 4.2 — Türkiye GFN (Google Yönlendirme Numarası) Gerçeği ve Doğrulama Kapısı `[UI-TEYİT]` — HAYATİ

**4.2.1 — Bulgu.** Google Yönlendirme Numaraları ve buna bağlı çağrı süresi/çağrı kaydı/AI çağrı analizi özellikleri **yalnızca desteklenen ülkelerde** çalışır. 2025–2026 kaynaklarının büyük kısmı **Türkiye'nin GFN destekli ülkeler listesinde olmadığını** bildirmektedir. GFN yoksa:
- Reklamdaki telefon butonuna basılması sadece bir **"telefon araması tıklaması"** olarak kaydedilir; aramanın gerçekten yapılıp yapılmadığı, ne kadar sürdüğü **ölçülemez**.
- `phone_call_duration_seconds` (çağrı süresi eşiği) ayarı API'de kabul edilse bile **fiilen uygulanamaz**.
- Çağrı kaydı (Call recording) ve AI çağrı özetleri **kullanılamaz**.
- Web Sitesi Çağrı Dönüşümleri (DNI) **kullanılamaz**.

**4.2.2 — Zorunlu Doğrulama Testi (her hesap için kurulumda ve her 90 günde bir):**
1. UI: `Yönetici > Hesap ayarları > Çağrı raporlama (Call reporting)` — seçenek var mı, açılabiliyor mu?
2. UI: Telefon öğesi düzenleme ekranında "Google yönlendirme numarası kullan" / çağrı raporlama seçeneği aktif mi?
3. API (son 30 gün):
```sql
SELECT call_view.caller_country_code, call_view.call_duration_seconds,
       call_view.call_status, call_view.start_call_date_time, campaign.name
FROM call_view
WHERE segments.date DURING LAST_30_DAYS
```
4. **Sonuç yorumu:**
   - `call_view` satır döndürüyor ve `call_duration_seconds` dolu → **GFN AKTİF**. Madde 4.3 (20 sn eşiği) uygulanır.
   - `call_view` boş ama `segments.click_type = 'CALLS'` (Telefon araması tıklamaları) ile tıklama var → **GFN YOK**. Madde 4.4 uygulanır.

**4.2.3 — Kural:** Doğrulama testi yapılmadan "20 saniye eşiği ayarlandı, çağrılar filtreleniyor" demek **YASAKTIR** (0.7 Hayal Etme Yasağı).

## Madde 4.3 — Minimum Arama Süresi Eşiği (GFN AKTİF ise)

**4.3.1 — Kural: Eşik = `20 sn`.**

| Eşik | Değerlendirme |
|---|---|
| < 15 sn | Google raporlama alt sınırının altı; yanlış arama, cep cebinde arama, 3–8 sn'lik kapatmalar dönüşüm olur → **YASAK** |
| 15 sn | Kabul edilebilir alt sınır; sadece çağrı kaydı denetimiyle kanıtlanmış hesaplarda |
| **20 sn** | **STANDART.** Yanlış aramaları (3–8 sn) ve "fiyat ne kadar?–kapat" (10–15 sn) aramaların önemli kısmını eler; konum verip "geliyoruz" diye 20–45 sn'de biten gerçek acil aramaları yakalar |
| 30 sn | Sadece çağrı kaydı analizi gerçek işlerin %90+'ının 30 sn'yi aştığını gösteriyorsa |
| 60 sn (varsayılan) | **YASAK** (KL-08) — gerçek kısa acil aramaları kaçırır |

**4.3.2 — Kalibrasyon:** 30 gün sonra çağrı kaydı / santral logu ile "iş bağlanan aramaların süre dağılımı" çıkarılır. İş bağlanan aramaların **%10'uncu yüzdelik** süresi eşik olarak alınır (15–30 sn aralığına kırpılır).

**4.3.3 — AI Destekli Çağrı Dönüşümleri:** Google'ın çağrı içeriğini AI ile niteleyen yeni modeli (çağrı kaydı + transkript gerektirir) GFN + çağrı kaydı olan ülkelerde kullanılabilir. Türkiye'de kullanılabilirliği `[UI-TEYİT]`; kullanılabiliyorsa: çağrı kaydı **AÇIK**, arayan bilgilendirme mesajı KVKK'ya uygun, AI nitelikli dönüşüm Birincil, süre eşiği yedek sinyal.

**4.3.4 — Hizmet Şartları:** Telefon öğesi/çağrı raporlama/çağrı kaydı ilk kez etkinleştirilirken çıkan **Çağrı Reklamları Ek Şartları (Call Ads Supplemental Terms / Tıkla ve Ara ek hizmet şartları)** hesap yöneticisi tarafından **UI'da kabul edilir**. Kabul edilmezse çağrı metrikleri boş/0 kalabilir. Bu adım API ile yapılamaz → Launch Gate maddesidir.

## Madde 4.4 — GFN YOK ise (Türkiye'de Muhtemel Varsayılan Durum) Ölçüm Yasası

**4.4.1 —** Reklamdaki telefon butonu dönüşümü (`AD_CALL` / "Reklamlardan sesli arama") **tıklama bazlıdır**: kazara dokunma ve 3 sn'lik aramalar da dönüşüm sayılır. Bu nedenle:
1. `AD_CALL` Birincil kalır (başka sinyal yok) **ama** Faz 2 geçişi için "doğrulanmış arama" sayısı santral/operatör çağrı logu ile **ayrıca** sayılır (Madde 3.4.2 şartı #2).
2. Ana çözüm: **Çevrimdışı Dönüşüm Aktarımı (OCT)** ile "Gerçek Arama (≥ 20 sn)" ve "İş Bağlandı" geri beslemesi (Madde 4.8).
3. Ara çözüm: Üçüncü taraf/yerel **çağrı takip sağlayıcısı (DNI)** — Türk numaralı sanal havuz, oturum başına numara, GCLID eşleştirmesi, süre ve kayıt; Google Ads'e API/OCT ile aktarım. Kullanılırsa: numaralar **yerel** (0262/0216 veya 05XX) olmalı, **0850** havuzu çekirdek reklamda kullanılmaz (Madde 4.7).

**4.4.2 — Hesaplanan "Gerçek Arama Oranı":**
$$\text{GAO} = \frac{\text{Santral/operatör logundaki ≥20 sn reklam kaynaklı arama}}{\text{Google Ads Birincil telefon dönüşümü}}$$
GAO < %50 → Birincil dönüşüm sinyali kirli → Akıllı Teklife (Faz 2) geçiş **YASAK**, önce OCT kurulur.

## Madde 4.5 — Web Sitesi `tel:` Tıklama Takibi — Teknik Standart

**4.5.1 — Kurallar:**
1. Etiket: doğrudan **`gtag.js`** (Google tag). GTM yalnızca site yönetimi gerektiriyorsa; tek amaç tel: takibiyse GTM **YASAK** (ek gecikme + konteyner yükü).
2. Tetikleme anı: tıklama (`click`) olayı. Dönüşüm sinyali, telefon arama ekranına geçişten **önce bekletmeden** gönderilir: `transport_type: 'beacon'` (navigator.sendBeacon) **ZORUNLU**.
3. `event_callback` + `setTimeout` ile aramayı geciktirmek **YASAK** (kullanıcı 300 ms bile beklememeli).
4. Bir sayfadaki tüm `tel:` linkleri **tek** dönüşüm etiketine (aynı `send_to`) bağlanır.
5. `Sayım (Count)` = **`Bir (One)`** — panik halindeki kullanıcı 2–4 kez butona basar; `Her (Every)` çift/üçlü sayar → Akıllı Teklif şişer.
6. `Dönüşüm penceresi (Click-through conversion window)` = **7 gün**. Gerekçe: acil hizmette arama dakikalar içinde olur; 30 gün penceresi, numarayı kaydedip haftalar sonra arayan tekrar müşteriyi reklama yazar ve teklif sinyalini bulandırır. 1 gün çok dar (gece tıklayıp sabah arayan kaçar).
7. `Görüntüleme sonrası pencere (View-through)`: Arama kampanyasında uygulanmaz/göz ardı.
8. `İlişkilendirme (Attribution)` = **Veriye dayalı (Data-driven)** — Google'ın tek desteklenen çok dokunuşlu modeli; yalnızca arama kampanyalı hesapta pratik fark minimaldir, değiştirilmez.
9. `Dönüşüm İlişkilendirmesi > Gelişmiş Dönüşümler`: Hesap düzeyinde **AÇIK** (Madde 4.8 için ön koşul).
10. Dönüşüm bağlayıcı (Conversion linker) / `_gcl_aw` çerezi: Consent Mode ile uyumlu (Madde 4.10).

**4.5.2 — Referans Kod (statik site):**
```html
<!-- HEAD: Google tag (gtag.js) — async, sayfa render'ını bloklamaz -->
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-XXXXXXXXX"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  // Consent Mode v2 varsayılanları (Madde 4.10)
  gtag('consent', 'default', {
    ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied',
    analytics_storage: 'denied', wait_for_update: 500
  });
  gtag('js', new Date());
  gtag('config', 'AW-XXXXXXXXX');
</script>

<!-- BODY SONU: tüm tel: linkleri için tek dinleyici -->
<script>
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="tel:"]');
    if (!a) return;
    gtag('event', 'conversion', {
      send_to: 'AW-XXXXXXXXX/TEL_LABEL',
      transport_type: 'beacon'
    });
    // Varsayılan davranış ENGELLENMEZ: arama ekranı anında açılır.
  }, { passive: true });
</script>
```

**4.5.3 — Doğrulama:** Kurulumdan sonra (a) Google Tag Assistant ile mobil emülasyonda tetik kontrolü, (b) gerçek telefondan test tıklaması → Google Ads'te dönüşüm eylemi durumu "Kaydediliyor (Recording conversions)" (≤ 24–48 saat), (c) test tıklamaları sonrası IP'nin kendi kampanyalarda zaten hariç olduğundan emin olunur (kendi tıklarınız fraud sinyaline karışmasın).

## Madde 4.6 — Çağrı Kaydı ve Santral Altyapısı `[SAHA]`
Her hesapta, Google Ads'ten bağımsız olarak, işletmenin telefon hattında **arayan no + başlangıç zamanı + süre + cevaplandı/cevapsız** bilgisini tutan bir kayıt **ZORUNLUDUR** (bulut santral, operatör çağrı detay kaydı, akıllı telefon arama geçmişi dışa aktarımı — en az biri). Bu kayıt olmadan Faz 2 geçişi, Madde 14.4 cevapsız çağrı denetimi ve OCT yapılamaz.

## Madde 4.7 — Numara Türü Yasası (05XX / Sabit / 0850) `[SAHA]`

| Numara | Reklam Telefon Öğesinde | Not |
|---|---|---|
| **Yerel mobil (05XX)** | ✅ **Tercih edilen** | Türkiye'de çekici sektöründe "gerçek usta / yakında" algısı; WhatsApp ile aynı numara olabilir; doğrudan şoföre ulaşır |
| Yerel sabit (0262, 0216, 0212…) | ✅ Kabul | Kurumsal güven; ancak gece yönlendirmesi santral gerektirir |
| 0850 | ⚠️ Yalnızca santral zorunluysa | "Çağrı merkezi/aracı firma" algısı; bazı tarifelerde ücret algısı → TO ve arama oranı düşebilir |
| 0800 / 444 | ⚠️ | Kurumsal zincirler için; yerel küçük işletmede kullanılmaz |
| Kişisel GSM ama sitede/GBP'de yazmayan | ❌ YASAK | Doğrulama reddi |
Numara değişikliği kararı **A/B testsiz** yapılamaz; ve numara her zaman site + GBP + öğede aynı anda güncellenir.

## Madde 4.8 — Gelişmiş Dönüşümler (Potansiyel Müşteriler için) & Çevrimdışı Dönüşüm Aktarımı (OCT) Mimarisi

**4.8.1 — Amaç:** Akıllı Teklifi "butona basan" kişiye değil, **gerçek iş bağlanan** aramaya eğitmek.

**4.8.2 — Problem:** Telefon aramasında GCLID telefona geçmez. Çözüm üç yoldan biridir (öncelik sırasıyla):

| Yöntem | Ne zaman | Eşleştirme |
|---|---|---|
| **A — DNI çağrı takip sağlayıcısı** | Bütçe ≥ ₺1.500/gün veya çok ilçeli hesap | Oturuma özel numara ↔ GCLID → arama gelince GCLID ile `UploadClickConversions` |
| **B — Zaman Penceresi Eşleştirmesi (ZPE)** | Küçük/orta hesap, tek numara | Sitede tel: tıklamasında sunucuya `{gclid, zaman, sayfa, parmak izi}` kaydedilir; santral logunda **±120 sn** içinde gelen arama ile eşleştirilir; aynı pencerede tek aday varsa eşleşme geçerli, birden fazla aday varsa **eşleştirme yapılmaz** |
| **C — GFN çağrı dönüşümü içe aktarma** | Sadece GFN aktifse (Madde 4.2) | Arayan numarası + çağrı başlangıç zamanı ile "Call conversions import" |

**4.8.3 — GCLID Yakalama Standardı:** Açılış sayfasında URL'deki `gclid` (ve iOS için `gbraid`/`wbraid`) parametreleri **ilk yüklemede** okunup birinci taraf çerezine/`localStorage`'a (90 gün) yazılır; tel: ve WhatsApp tıklamasında sunucuya gönderilir. `Otomatik etiketleme (Auto-tagging)` hesap düzeyinde **AÇIK** (zorunlu).

**4.8.4 — Geri Beslenecek Dönüşümler:**
| OCT Eylemi | Kriter | Değer |
|---|---|---|
| `Gerçek Arama` | Eşleşen arama ≥ 20 sn, cevaplanmış, spam/yanlış numara değil | Sabit 1 (Faz 2) |
| `İş Bağlandı` | Araç çıkışı yapıldı (dispatched) veya ödeme alındı | Gerçek iş tutarı (₺) (Faz 3) |
**Asla geri beslenmeyenler:** yanlış numara, "fiyat sorup kapatan", sigorta/kasko yönlendirmesi soran, rakip yoklama araması, iş ilanı soran, hizmet bölgesi dışı.

**4.8.5 — Yükleme Ritmi:** En geç **24 saat** içinde (günlük otomatik). Zaman damgası formatı `yyyy-mm-dd hh:mm:ss+03:00`. Tıklama tarihinden 90 günü geçen GCLID yüklenmez.

**4.8.6 — Gelişmiş Dönüşümler (Enhanced Conversions for Leads):** Telefon araması akışında arayanın numarası tıklama anında bilinmediği için ECL'nin klasik form-tabanlı kullanımı **sınırlıdır**. Uygulama: (a) form ve WhatsApp akışında telefon/e-posta (SHA-256 hashli) etiketle gönderilir; (b) OCT yüklemelerinde `user_identifiers` (hashli telefon, E.164 `+905XXXXXXXXX`) eklenir — GCLID kaybolan durumlarda eşleştirme oranını artırır. KVKK aydınlatma metni bu işlemeyi kapsamalıdır.

**4.8.7 — OCT Birincil Yapılma Şartı:** OCT "Gerçek Arama" eylemi, **30 gün boyunca kesintisiz** yüklendikten ve hacmi tel: tıklama dönüşümünün ≥ %40'ına ulaştıktan sonra Birincil yapılır; aynı gün tel: tıklama İkincil'e alınır (aynı hedefe iki Birincil sinyal kalmaz). Geçiş = öğrenme sıfırlaması (Madde 3.6).

## Madde 4.9 — GA4 Entegrasyonu `[SAHA]`
- GA4 mülkü Google Ads'e **bağlanır** (gözlem, kitle oluşturma, hız/etkileşim analizi).
- GA4'ten içe aktarılan **hiçbir** soft olay (`page_view`, `scroll`, `session_start`, `first_visit`, `user_engagement`) Birincil yapılamaz (KL-07). En fazla İkincil; tercihen içe aktarılmaz.
- GA4'teki `tel_click` olayı ile Google Ads tag'i **aynı tıklamayı** sayıyorsa, Google Ads tarafında yalnızca Google Ads tag'i Birincil kalır (GA4 kopyası içe aktarılmaz) — çift sayım yasağı.
- GA4 "Ortalama etkileşim süresi" düşük diye panik yapılmaz: başarılı çekici ziyareti 4–10 sn'dir.

## Madde 4.10 — Consent Mode v2 & Türkiye Mevzuatı `[SAHA]` + `[RESMİ]`
- Consent Mode v2 (AEA/İngiltere için zorunlu) Türkiye trafiğinde **hukuken Google tarafından zorunlu tutulmasa da**, KVKK açık rıza/çerez yükümlülükleri nedeniyle uygulanması **ZORUNLUDUR**.
- Çerez bannerı: alt kısımda ince şerit; **ARA butonunu ve telefon numarasını asla kapatmaz**; tam ekran modal **YASAK**.
- "Reddet" sonrası Consent Mode **gelişmiş (advanced)** modda çerezsiz ping ile modellenmiş dönüşüm korunur.
- Etiket yükü: toplam üçüncü taraf script ≤ **2** (Google tag + fraud koruma scripti). Sohbet widget'ları, ısı haritaları, ağır piksel yığınları **YASAK** (LCP ve ARA butonu erişimi).

## Madde 4.11 — Ölçüm Kırığı Teşhis Protokolü
| Belirti | Olası Neden | Aksiyon |
|---|---|---|
| Sitede tıklama var, Google Ads'te tel: dönüşümü 0 | Etiket kaldırılmış, Consent bannerı tetik engelliyor, yanlış label, CSP | Tag Assistant testi; etiketi düzelt; o günleri `Veri istisnası` ile işaretle |
| Telefon çalıyor, `AD_CALL` 0 | Telefon öğesi onaysız/zaman planı dışı; Ek Şartlar kabul edilmemiş; dönüşüm eylemi kampanya hedefinde değil | Öğe durumu + Ek Şartlar + hedef ayarı (Madde 4.3.4) |
| Dönüşüm sayısı birden 3× arttı | Sayım `Her` yapılmış, ikinci etiket eklenmiş, fraud | Sayım = Bir; etiket tekilleştir; fraud kontrolü |
| Dönüşüm var, telefon çalmıyor | tel: linki yanlış numara; kazara dokunmalar; bot tıklaması | Linki test et; GAO hesapla (4.4.2); fraud kontrolü |


---

# BÖLÜM 5 — KAMPANYA, REKLAM GRUBU, COĞRAFYA, CİHAZ & DİL MİMARİSİ

## Madde 5.1 — Kampanya Bölme Stratejisi `[SAHA]`

**5.1.1 — Varsayılan:** **Tek kampanya + çoklu ilçe/nokta reklam grubu.** Gerekçe: Akıllı Teklif verisi tek havuzda toplanır, bütçe parçalanmaz.

**5.1.2 — Ayrı kampanya (ayrı bütçe) ŞU DURUMLARDA ZORUNLUDUR:**
1. Çekirdek (A) ilçe, toplam harcamanın **%50'sinden fazlasını** hak ediyor ve diğer ilçeler bütçesini yiyor (bütçe garantisi gerekli).
2. İlçeler arası TBM farkı **≥ 2×** (ör. Tuzla ₺250, Dilovası ₺90) → tek tavanla yönetilemez.
3. Gece kampanyası farklı strateji gerektiriyor (Madde 3.9.3).
4. Faz farkı: bir bölge Faz 2'ye hazır, diğeri Faz 1'de.
5. Marka/savunma kampanyası (Madde 14.3).

**5.1.3 — Sınır:** Her durumda Madde 3.2.4 kampanya sayısı tavanı geçerlidir.

**5.1.4 — İsimlendirme Standardı:**
`[Marka]_[Bölge/Kapsam]_[Tür]_[Strateji]_[Faz]` → ör. `GEBZEOTO_Gebze-Cayirova_SRCH_TIS-AbsTop70_F1`
Reklam grubu: `[İlçe|Nokta]_[Niyet]` → ör. `Gebze_Cekici`, `TEM-Gebze-Gise_Cekici`, `Gebze_AkuTakviye`.

## Madde 5.2 — Reklam Grubu Mimarisi (STAG — Tek Tema + Tek Bölge)

**5.2.1 — Bölge İzolasyonu:** Her **A ve B ilçesi** ayrı reklam grubu. C ilçeleri tek "Çevre İlçeler" grubunda birleştirilebilir (TBM düşük, hacim düşükse).

**5.2.2 — Nokta İzolasyonu:** Hacmi olan özel noktalar ayrı reklam grubu: otoyol (`tem çekici`, `kuzey marmara otoyolu çekici`), gişe (`gebze gişeler çekici`), köprü (`osmangazi köprüsü çekici`), OSB (`gosb çekici`, `tosb çekici`), havalimanı (`sabiha gökçen çekici`). Bu gruplara özel **açılış sayfası** ve **reklam metni** zorunludur.

**5.2.3 — Niyet İzolasyonu Kararı:**
| Niyet | Karar | Gerekçe |
|---|---|---|
| Oto Çekici + Oto Kurtarma + Yol Yardım (çekici bağlamlı) | **BİRLEŞİK** grup | Aynı niyet, aynı sayfa, yakın varyantlar zaten birleştirir |
| Akü Takviye | **AYRI** grup (filo destekliyorsa) | Farklı mesaj ("aküsü biten araca takviye"), farklı sayfa, daha düşük iş tutarı |
| Kapalı Otopark / Aparatlı / Ahtapot Çekici | **AYRI** grup | Özel ekipman; rakip azlığı → yüksek TO, yüksek iş tutarı |
| Motosiklet Taşıma | AYRI (hizmet varsa), aksi halde NEGATİF | Farklı ekipman |
| Ticari / Ağır Vasıta / Kamyon Çekici | AYRI (filo varsa), aksi halde NEGATİF | Yanlış iş = boşa çağrı |
| Elektrikli Araç Çekici | AYRI (kayar kasa varsa) | Yükselen niyet, düşük rekabet |
| Şehirlerarası / Uzun Yol Araç Taşıma | AYRI (hizmet varsa) | Planlı niyet, yüksek tutar ama acil değil |

**5.2.4 — Reklam grubu başına kelime sayısı:** **5–20** kelime. 20'yi aşıyorsa tema bölünür.

**5.2.5 — Çapraz Negatifleme (Cross-Negative) ZORUNLULUĞU:**
- Her ilçe reklam grubuna, **aynı kampanyadaki diğer tüm ilçe adları** `"Sıralı eşleme"` negatif olarak eklenir (Türkçe + ASCII varyantları — Madde 6.3).
  - Örnek: `Gebze_Cekici` grubuna negatif: `"tuzla"`, `"çayırova"`, `"cayirova"`, `"darıca"`, `"darica"`, `"dilovası"`, `"dilovasi"`, `"şekerpınar"`, `"sekerpinar"`…
- Nokta grupları (TEM, gişe) ile ilçe grubu çakışıyorsa: ilçe grubuna nokta kelimeleri (`"tem"`, `"gişe"`, `"gise"`, `"otoyol"`) negatif; nokta grubunda ilçe adı **negatif DEĞİL** (ör. "gebze tem çekici" nokta grubuna gitmeli).
- Niyet grupları arası: `Gebze_Cekici` grubuna `"akü"`, `"aku"`, `"takviye"`, `"kapalı otopark"`, `"kapali otopark"`, `"aparatlı"`, `"aparatli"` negatif.
- Kampanyalar arası çakışma: ayrı kampanyadaki ilçeler için **kampanya düzeyi** çapraz negatif.
- **Denetim:** Haftalık arama terimleri raporunda bir terimin **yanlış reklam grubundan** eşleşmesi = çapraz negatif eksik → aynı gün düzeltilir.

## Madde 5.3 — Coğrafi Hedefleme Hassasiyeti

**5.3.1 — Konum Seçeneği:** `Dahil et: Varlık (Presence) — Hedef konumlarınızda bulunan veya düzenli olarak bulunan kişiler` **ZORUNLU**. `Hariç tut: Hariç tutulan konumlarınızda bulunan kişiler (Presence)` **ZORUNLU**.

**5.3.2 — Hedefleme Yöntemi Seçimi:**
| Durum | Yöntem |
|---|---|
| İlçenin Google Ads'te Geo ID'si var (Gebze, Tuzla, Çayırova, Darıca, Dilovası, Pendik…) | **İlçe (Geo ID)** hedeflemesi — birincil yöntem |
| Alt mahalle/semt için Geo ID yok (ör. Şekerpınar, Güzelyalı, Aydınlı) | Üst ilçe Geo ID (ör. Çayırova) **ayrı kampanyada değilse** + mahalle merkezine **yarıçap pin (2–5 km)**; reklam grubu kelimeleri mahalle adlı (`[şekerpınar çekici]`) |
| Otoyol koridoru (TEM, Kuzey Marmara, D-100) | Koridor üzerindeki kritik noktalara **3–5 km yarıçap pinleri** (gişe, kavşak, köprü ayağı) — koridor ilçe dışına taşıyorsa |
| Havalimanı / OSB | Tesis merkezine **2–4 km yarıçap** |
| Hizmet verilmeyen komşu bölgeler | **Konum hariç tutma** (ör. Gebze kampanyasında Kartal, Pendik hizmet yoksa) |

**5.3.3 — Yarıçap Kuralı:** Yarıçap pini ≤ **10 km** (şehir içi), ≤ **15 km** (otoyol/kırsal). 20 km+ yarıçap **YASAK** (varış süresi vaadini bozar, alakasız ilçelere taşar).

**5.3.4 — Mobil Baz İstasyonu / Operatör IP Sapması Gerçeği `[RESMİ]` + `[SAHA]`:**
- Google, kullanıcı konumunu belirlemek için **GPS, Wi-Fi, baz istasyonu, IP ve cihaz konum geçmişi** sinyallerini birlikte kullanır. Konum izni açık mobil cihazlarda GPS/Wi-Fi sinyali, operatör IP'sinden **önceliklidir**.
- Türk mobil operatörlerinin trafiği merkezi ağ geçitlerinden (İstanbul/Ankara/İzmir) çıkabilir; bu nedenle üçüncü taraf IP-konum araçları (fraud araçları dahil) Gebze'deki sürücüyü "İstanbul" veya "Ankara" gösterebilir. **Bu, Google'ın reklam sunumundaki konumla aynı şey değildir.**
- **YASALAR:**
  1. Fraud aracındaki IP-şehir bilgisine dayanarak bir **ili/ilçeyi Google Ads'te hariç tutmak KESİNLİKLE YASAKTIR** (ör. "tıklamalar Ankara'dan geliyor, Ankara'yı hariç tut" — gerçek Gebze sürücüsünü dışlamaz ama mantık hatasıdır; asıl tehlike: İstanbul'u hariç tutmak Tuzla/Pendik sınırındaki gerçek sürücüleri dışlar).
  2. Konum doğruluğu Google Ads'in **`Konumlar > Eşleşen konumlar (Matched locations)` / `user_location_view` ve `click_view.location_of_presence`** verisiyle değerlendirilir; IP-konum ile değil.
  3. Hariç tutma yalnızca: (a) hizmet verilmeyen bölge, (b) Google Ads konum raporunda harcama yapıp sıfır dönüşüm getiren **ve** hizmet alanı dışında kalan bölge için yapılır.
  4. Hedef ilçenin **sınırına bitişik** ilçeleri hariç tutmak, ancak o ilçede kesinlikle hizmet yoksa yapılır (sınır bölgesi sürücüsü kaybı riski).

**5.3.5 — Hedef Konumda Yer Alanlar Raporu:** Haftalık `Konumlar > Eşleşen konum (Matched location)` raporu kontrol edilir. Hedef dışı konumlardan harcama **> %10** → konum seçeneği `Varlık` mı kontrol edilir; değilse anında düzeltilir.

**5.3.6 — Tam Kırmızı Alan Kalkanı (Sıfır-Sızıntı Hariç Tutma Protokolü) `[SAHA]`:**
- **1. 79 İl Hariç Tutma Zorunluluğu:** Hizmet verilen il/iller (ör. İstanbul ve Kocaeli) hariç **Türkiye'nin kalan tüm illeri (79 il)** kampanya düzeyinde **Kırmızı (Hariç Tutulan)** yapılır. Hizmet verilen ilin **kendisi** ASLA bütün olarak kırmızı yapılmaz; çünkü Google Ads'te hariç tutma, dahil etmeyi ezer.
- **2. Karşı Yaka & Uzak İlçe Temizliği:** Hizmet verilmeyen tüm uzak ilçeler (ör. İstanbul Anadolu Yakası / Kocaeli kampanyalarında **tüm 26 Avrupa Yakası + Adalar ilçesi**, uzak Anadolu ilçeleri ve uzak Kocaeli ilçeleri) ilçe Geo ID'si ile Kırmızı yapılır.
- **3. Mavi ile Sıfır Çakışma & Sınır Tamponu Kuralı:**
  - Kırmızı hariç tutulan ilçeler ile Mavi hedef ilçeler veya otoyol/mahalle yarıçap pinleri (`PROXIMITY`) **ASLA çakışmamalıdır (`Mavi ∩ Kırmızı = ∅`)**.
  - Bir mavi pinin kenarının değdiği veya otoyol koridorunun içinden geçtiği komşu/sınır ilçeler **kırmızıya alınmaz — sınır tamponu olarak açık bırakılır** (aksi halde kırmızı kural mavi pini ezer ve gerçek sürücüleri engeller).
  - İl bazında yalnızca `Province` tipi hariç tutulur; hem `City` hem `District` bulunan ilçelerde doğru `District` Geo ID seçilir (API doğrulaması zorunludur).

## Madde 5.4 — Cihaz Hedefleme Yasası `[RESMİ]`

**5.4.1 — Ayar:** `Mobil telefonlar: açık (düzenleme yok)`, `Bilgisayarlar: -%100`, `Tabletler: -%100`, `TV ekranları: -%100` (gösteriliyorsa).

**5.4.2 — Teklif stratejisine göre davranış:**
| Strateji | `-%100` | Kısmi (ör. `-%50`, `+%20`) |
|---|---|---|
| Manuel TBM | ✅ Hariç tutar | ✅ Uygulanır |
| Hedef Gösterim Payı | ✅ Hariç tutar | ❌ Yok sayılır (bağımsız) |
| Tıklamaları Artır | ✅ Hariç tutar | ⚠️ Sınırlı |
| Dönüşümleri Artır (hedefsiz) | ✅ **Hariç tutar** | ❌ **Yok sayılır** |
| Hedef EBM / Dönüşümleri Artır + Hedef EBM | ✅ **Hariç tutar** | ⚠️ Hedef EBM'yi o cihaz için ölçekleyen "hedef düzenlemesi" gibi çalışır — **kullanılmaz** |
| Hedef ROAS | ✅ Hariç tutar | ❌ |

**5.4.3 — Kural:** Kısmi cihaz düzenlemesi **YASAK** (anlamsız veya öngörülemez). Sadece `-%100` veya `0`.

**5.4.4 — Denetim:** Haftalık `Cihazlar` raporunda bilgisayar/tablet gösterimi **> 0** ise ayar bozulmuş demektir → anında düzeltilir.

## Madde 5.5 — Dil Hedefleme Yasası `[SAHA]`

**5.5.1 — Kural: `Tüm diller (All languages)` STANDARTTIR.** Asgari kabul edilebilir alternatif: `Türkçe + İngilizce`.
**Gerekçe:**
- Telefon/Google arayüz dili İngilizce olan Türk sürücüler, `Yalnızca Türkçe` ayarında gösterim kaybına uğrayabilir.
- Otoyollarda (TEM, Kuzey Marmara, Osmangazi) yolda kalan gurbetçi (Almanca arayüz), yabancı turist/şoför (İngilizce, Arapça, Rusça arayüz) sürücüler hizmetin doğal müşterisidir.
- Dil ayarı geniş olsa da **trafik kapısı**: Türkçe kelimeler + Tam/Sıralı eşleme + `Varlık` konum + negatif kalkan. Dil genişliği alakasız trafik üretmez.

**5.5.2 — İngilizce Kelime Grubu (opsiyonel, otoyol/havalimanı bölgelerinde):** `[tow truck gebze]`, `"towing service istanbul"`, `[roadside assistance gebze]` — ayrı reklam grubu, İngilizce RSA, aynı açılış sayfasının İngilizce bölümü veya `/en/` sayfası. Yalnızca hacim kanıtlanırsa (Anahtar Kelime Planlayıcı veya arama terimleri raporu).

---

# BÖLÜM 6 — ANAHTAR KELİME STRATEJİSİ & TÜRKİYE ÇEKİCİ MASTER NEGATİF KALKANI

## Madde 6.1 — Eşleme Türleri ve Yakın Varyant Savunması `[RESMİ]` + `[SAHA]`

**6.1.1 — Kural:** Her Altın kelime hem `[Tam Eşleme]` hem `"Sıralı Eşleme"` olarak eklenir. Geniş eşleme **YASAK** (KL-01).

**6.1.2 — Yakın Varyant Gerçeği:** Tam Eşleme bile **aynı anlamdaki** sorgulara (çoğul, yazım hatası, sıra değişimi, işlev kelimeleri, eş anlamlılar, ima edilen kelimeler) eşleşir ve bundan **çıkış yoktur**. Örnek: `[gebze çekici]` → "gebzede çekici", "çekici gebze", "gebze oto çekici", olası olarak "gebze çekici fiyat" bile. Bu nedenle:
1. Negatif kalkan, **Tam Eşlemeyi de korumak için** zorunludur.
2. "Sıralı eşleme" kelimeleri ilçe adını **içermek zorundadır** (ör. `"gebze çekici"`); ilçe adı olmayan sıralı kelime (`"oto çekici"`) yalnızca `Varlık` konum + dar yarıçap varsa ve ayrı reklam grubunda izlenerek kullanılır.

**6.1.3 — Pozitif kelimede Türkçe karakter:** Pozitif kelimelerde Google yakın varyant uygular; `[gebze çekici]` ve `[gebze cekici]` genellikle eşleşir. Yine de **en yüksek hacimli ASCII yazımlar** (ör. `[cekici]` içeren) arama terimleri raporunda ayrı görünüyorsa Tam Eşleme olarak **ayrıca eklenir**.

## Madde 6.2 — Niyet Katmanları

| Katman | Örnek Kelimeler | Eşleme | Teklif/Öncelik | Kural |
|---|---|---|---|---|
| **K1 — Altın (İlçe + Hizmet)** | `[gebze çekici]`, `[gebze oto çekici]`, `[gebze oto kurtarma]`, `[gebze çekici çağır]`, `[gebze yol yardım çekici]`, `[gebze 7/24 çekici]` | Tam + Sıralı | **En yüksek** | Her A ilçesinde zorunlu |
| **K2 — Yakınlık** | `[en yakın çekici]`, `[yakınımdaki çekici]`, `[yakın oto çekici]`, `"çekici çağır"`, `[acil çekici]` | Tam (+ seçici Sıralı) | Yüksek | **Yalnızca** dar konum (ilçe Geo ID veya ≤ 10 km yarıçap) + `Varlık`. Geniş il hedeflemesinde **YASAK** |
| **K3 — Özel Ekipman/Sorun** | `[gebze kapalı otopark çekici]`, `[aparatlı çekici]`, `[ahtapot çekici]`, `[elektrikli araç çekici]`, `[şanzıman kilitli araç çekici]`, `[gebze akü takviye]`, `[akü bitti]`, `[araba çalışmıyor çekici]` | Tam + Sıralı | Yüksek (rekabet düşük) | Ayrı reklam grubu (Madde 5.2.3) |
| **K4 — Nokta** | `[tem çekici]`, `[gebze gişeler çekici]`, `[kuzey marmara otoyolu çekici]`, `[osmangazi köprüsü çekici]`, `[sabiha gökçen çekici]` | Tam + Sıralı | Yüksek | Ayrı reklam grubu + sayfa |
| **K5 — Riskli/Çöp Üretken** | `"yol yardım"`, `"kurtarıcı"`, `"oto kurtarıcı"`, `"çekici"` (tek kelime), `"kurtarma"` | Sadece Sıralı, ilçe adıyla birlikte | Düşük | Tek başına (ilçesiz) **YASAK**; `"yol yardım"` → kasko/ücretsiz asistans çöpü üretir, ağır negatif şart |
| **K6 — Bilgi/Fiyat** | `"çekici fiyatları"`, `"çekici ücreti"`, `"km başı çekici"` | — | — | **NEGATİF** (Madde 6.4 Kategori 4 istisnası hariç) |

**6.2.1 — Kelime ekleme yasağı:** "Anahtar Kelime Planlayıcı önerdi" diye kelime eklenmez; her yeni kelime K1–K4'ten birine ait olmalı ve ÇSUT'tan geçmelidir.

## Madde 6.3 — Türkçe Karakter & Ek Yasası (NEGATİFLERDE HAYATİ) `[RESMİ]` + `[SAHA]`

**6.3.1 — Gerçek:** Negatif anahtar kelimeler **yakın varyant genişlemesi YAPMAZ**: çoğul/tekil, ek, kök/türev, eş anlamlı **eşleşmez**. Büyük/küçük harf duyarsızdır. Türkçe karakter (`ç↔c, ğ↔g, ı↔i, ö↔o, ş↔s, ü↔u`) eşleştirmesine **güvenilmez**.

**6.3.2 — ZORUNLU Kural:** Her negatif kelime:
1. **Türkçe karakterli** hali + **ASCII** hali,
2. Kritik **ek varyasyonları** (çoğul `-lar/-ler`, iyelik `-ı/-i/-u/-ü`, `-sı/-si`, belirtme, `-da/-de`, `-dan/-den`, `-cı/-ci`, `-lık/-lik`),
ile ayrı ayrı girilir.

**6.3.3 — Kök Genişletme Şablonu (örnek):**
| Kök | Girilecek varyantlar (negatif geniş/sıralı) |
|---|---|
| satılık | `satılık`, `satilik`, `satılıkları`, `satiliklari`, `satış`, `satis`, `satışı`, `satisi`, `satan`, `satılır`, `satilir` |
| fiyat | `fiyat`, `fiyatı`, `fiyati`, `fiyatları`, `fiyatlari`, `fiyatlar`, `fiyatlarý` (bozuk kodlama), `fiyatlandırma`, `fiyatlandirma` |
| ücret | `ücret`, `ucret`, `ücreti`, `ucreti`, `ücretleri`, `ucretleri`, `ücretsiz`, `ucretsiz` |
| kiralık | `kiralık`, `kiralik`, `kiralama`, `kirala`, `kiralanır`, `kiralanir` |
| şoför | `şoför`, `sofor`, `şoförü`, `soforu`, `şoförlük`, `soforluk`, `şoföre`, `sofore` |

**6.3.4 — Negatif Eşleme Türü Seçimi:**
- **Negatif Geniş (`kelime`)** — Tek kelimelik ve her bağlamda zararlı kökler için (ör. `satılık`, `yediemin`, `oyun`). Sorguda kelime **tam olarak** geçerse bloklar.
- **Negatif Sıralı (`"kelime öbeği"`)** — Çok kelimeli kalıplar (ör. `"aracım çekildi"`, `"km başı"`, `"ne kadar"`).
- **Negatif Tam (`[kelime]`)** — Yalnızca belirli bir sorguyu bloklamak için (ör. `[çekici]` tek kelime sorgusunu bloklamak, ama "gebze çekici"yi bloklamamak).

**6.3.5 — Kendi Kendini Bloklama Kontrolü (ZORUNLU):** Negatif liste eklenmeden önce, her negatifin **hiçbir pozitif Altın kelimeyi** bloklamadığı kontrol edilir (UI `Çakışan negatif anahtar kelimeler` uyarısı + API çapraz kontrolü). Örnek tuzak: `çekici` kelimesi negatif listesine "tır çekici" bağlamında tek başına **eklenmez**; `tır` eklenir.

## Madde 6.4 — TÜRKİYE ÇEKİCİ MASTER NEGATİF KALKANI

> **Kullanım:** Aşağıdaki listeler **Paylaşılan Negatif Anahtar Kelime Listeleri** olarak oluşturulur (Madde 6.5). Her satır ayrı bir kelimedir. Satırda tırnak `"..."` = Sıralı, köşeli `[...]` = Tam, işaretsiz = Geniş negatif. Kullanmadan önce brifingdeki **sunulan hizmetlerle çakışma** kontrol edilir (ör. ağır vasıta hizmeti varsa `tır` kelimesi listeden **çıkarılır**).

### KATEGORİ 1 — Satış / Kiralama / İmalat / Tır-Çekici Araç (Liste adı: `NEG_01_SATIS_KIRALAMA_IMALAT`)
```
satılık
satilik
satış
satis
satışı
satisi
satan
satıyorum
satiyorum
sahibinden
sahibinden.com
letgo
arabam
arabam.com
ikinci el
2.el
2 el
ikinciel
kiralık
kiralik
kiralama
kirala
leasing
filo kiralama
alım
alim
alınır
alinir
alan yerler
tır
tir
tırı
tiri
tırlar
tirlar
dorse
dorseli
yarı römork
yari romork
römork
romork
lowbed
low bed
çekici kamyon
cekici kamyon
çekici tır
cekici tir
tır çekici
tir cekici
çekici araç fiyatları
cekici arac fiyatlari
scania
volvo fh
volvo
mercedes actros
actros
axor
man tgx
man tgs
daf
daf xf
iveco
renault trucks
ford cargo
ford f-max
bmc tuğra
bmc tugra
tuğra
tugra
kayar kasa imalatı
kayar kasa imalati
kayar kasa imalat
kayar kasa satılık
kayar kasa satilik
kayar kasa fiyat
kayar kasa yapımı
kayar kasa yapimi
çekici kasa imalatı
cekici kasa imalati
çekici üstü
cekici ustu
ahtapot kasa imalat
ahtapot imalat
platform imalatı
platform imalati
kasa yapan
üstyapı
ustyapi
üst yapı
ust yapi
hidrolik
vinç kiralama
vinc kiralama
vinç
vinc
forklift
kepçe
kepce
iş makinesi
is makinesi
"çekici sahibi"
"cekici sahibi"
"çekici al"
"cekici al"
"çekici almak"
"cekici almak"
"çekici kredisi"
"cekici kredisi"
"çekici bayi"
"cekici bayi"
bayi
bayii
galeri
"çekici modelleri"
"cekici modelleri"
```
> **Kendi kendini bloklama uyarısı (KAT 1, 3, 6):** `servis`, `motor`, `lastik`, `anadolu` gibi kelimeler **geniş negatif olarak bilerek eklenmemiştir**: "gebze çekici servisi", "motor arızası çekici", "lastik patladı çekici", "anadolu yakası çekici" gerçek acil sorgulardır. Bu tür kökler yalnızca Sıralı kalıp olarak negatiflenir.

### KATEGORİ 2 — Polis / Yediemin / Otopark / İcra (Liste adı: `NEG_02_YEDIEMIN_RESMI`)
```
yediemin
yed-i emin
yedi emin
yediemine
yedieminden
yediemin otopark
yediemin otoparkı
yediemin otoparki
"aracım çekildi"
"aracim cekildi"
"arabam çekildi"
"arabam cekildi"
"araç çekildi"
"arac cekildi"
"aracım nerede"
"aracim nerede"
"çekilen araç"
"cekilen arac"
"çekilen araçlar"
"cekilen araclar"
"çekilen aracım"
"cekilen aracim"
"araç sorgulama"
"arac sorgulama"
"plaka sorgulama"
"çekilen araç sorgulama"
"cekilen arac sorgulama"
trafik vakfı
trafik vakfi
trafikvakfi
"park yasağı"
"park yasagi"
"yasak park"
"hatalı park"
"hatali park"
otopark ücreti
otopark ucreti
"otopark cezası"
"otopark cezasi"
belediye
belediyesi
zabıta
zabita
emniyet
polis
jandarma
egm
trafik polisi
"trafik cezası"
"trafik cezasi"
ceza
cezası
cezasi
icra
icradan
haciz
hacizli
hacizli araç
hacizli arac
"icra otoparkı"
"icra otoparki"
muhafaza
mahkeme
"rehin"
rehinli
ihale
ihaleli
ihalesi
"araç ihalesi"
"arac ihalesi"
ispark
isbak
kocaeli büyükşehir
kocaeli buyuksehir
ibb
e-devlet
edevlet
turkiye.gov.tr
```

### KATEGORİ 3 — Sigorta / Kasko / Ücretsiz Asistans / Marka Yol Yardım (Liste adı: `NEG_03_SIGORTA_ASISTANS`)
```
kasko
kaskolu
kaskom
kaskomdan
kaskosu
kaskoya
"kasko yol yardım"
"kasko yol yardim"
"kasko çekici"
"kasko cekici"
sigorta
sigortası
sigortasi
sigortam
"trafik sigortası"
"trafik sigortasi"
"sigorta çekici"
"sigorta cekici"
asistans
assistance
asistan
"yol yardım hattı"
"yol yardim hatti"
"yol yardım numarası"
"yol yardim numarasi"
ücretsiz
ucretsiz
bedava
"ücretsiz çekici"
"ucretsiz cekici"
"çekici hakkı"
"cekici hakki"
allianz
axa
anadolu sigorta
"anadolu sigortası"
"anadolu sigortasi"
aksigorta
ak sigorta
sompo
mapfre
hdi
ray sigorta
neova
quick sigorta
türkiye sigorta
turkiye sigorta
zurich
groupama
generali
unico
bereket sigorta
doğa sigorta
doga sigorta
güneş sigorta
gunes sigorta
eureko
koru sigorta
magdeburger
orient
tur assist
turassist
tur assistance
inter assist
interassist
mondial
mondial assistance
europ assistance
ankara assistance
destek asistans
"axa assistance"
"renault yol yardım"
"renault yol yardim"
"fiat yol yardım"
"fiat yol yardim"
"ford yol yardım"
"ford yol yardim"
"toyota yol yardım"
"toyota yol yardim"
"volkswagen yol yardım"
"volkswagen yol yardim"
"vw yol yardım"
"vw yol yardim"
"hyundai yol yardım"
"hyundai yol yardim"
"opel yol yardım"
"opel yol yardim"
"peugeot yol yardım"
"peugeot yol yardim"
"citroen yol yardım"
"citroen yol yardim"
"bmw yol yardım"
"bmw yol yardim"
"mercedes yol yardım"
"mercedes yol yardim"
"audi yol yardım"
"audi yol yardim"
"skoda yol yardım"
"skoda yol yardim"
"dacia yol yardım"
"dacia yol yardim"
"honda yol yardım"
"honda yol yardim"
"kia yol yardım"
"kia yol yardim"
"nissan yol yardım"
"nissan yol yardim"
"seat yol yardım"
"seat yol yardim"
"togg yol yardım"
"togg yol yardim"
"tesla yol yardım"
"tesla yol yardim"
"byd yol yardım"
"byd yol yardim"
"chery yol yardım"
"chery yol yardim"
"mg yol yardım"
"mg yol yardim"
"garanti kapsamı"
"garanti kapsami"
"yetkili servis"
"bayi yol yardım"
"bayi yol yardim"
"kart yol yardım"
"kart yol yardim"
"kredi kartı yol yardım"
"kredi karti yol yardim"
bonus
maximum
axess
world
paraf
"hasar dosyası"
"hasar dosyasi"
eksper
"pert"
pert
"hasar kaydı"
"hasar kaydi"
```
> **Dikkat:** İşletme gerçekten bir sigorta/asistans firmasının **anlaşmalı tedarikçisi** ise ve bu belgeli ise, `kasko` ve ilgili marka negatifleri **çıkarılmaz**; ancak reklam metninde sigorta şirketi adı **asla** kullanılmaz (marka politikası).

### KATEGORİ 4 — Fiyat Avcısı / Bilgi Sorgusu (Liste adı: `NEG_04_FIYAT_BILGI`)
```
fiyat
fiyatı
fiyati
fiyatlar
fiyatları
fiyatlari
fiyatlandırma
fiyatlandirma
ücreti
ucreti
ücretleri
ucretleri
tarife
tarifesi
"ne kadar"
"ne kadardır"
"ne kadardir"
"kaç tl"
"kac tl"
"kaç para"
"kac para"
"kaç lira"
"kac lira"
"km başı"
"km basi"
"kilometre başı"
"kilometre basi"
"km ücreti"
"km ucreti"
hesaplama
hesapla
"fiyat hesaplama"
ucuz
ucuza
"en ucuz"
"uygun fiyat"
"uygun fiyatlı"
"uygun fiyatli"
"ekonomik çekici"
"ekonomik cekici"
indirim
indirimli
kampanya
kampanyalı
kampanyali
"2026 fiyat"
"2025 fiyat"
"güncel fiyat"
"guncel fiyat"
taban
"taban fiyat"
```
> **İstisna Protokolü (Kategori 4):** Fiyat sorguları **varsayılan NEGATİFTİR**. Yalnızca şu koşulların **hepsi** sağlanırsa 30 günlük test açılır: (a) hesap Faz 2+, (b) OCT ile iş bağlama oranı ölçülüyor, (c) ayrı kampanya + ayrı bütçe (toplam bütçenin ≤ %10'u), (d) Manuel TBM ile Altın kelime teklifinin **≤ %50**'si, (e) reklam metninde fiyat **yazılmaz**, "Ücretsiz bilgi için arayın" değil "Hemen fiyat bilgisi için arayın" gibi CTA. 30 gün sonunda iş başı maliyet (OCT) Altın kelimenin **≤ 1,3×**'i değilse test **kapatılır** ve kelimeler kalıcı negatife döner. `"en ucuz"`, `"bedava"` **istisnasız negatif** kalır.

### KATEGORİ 5 — İş İlanı / Eğitim / Belge / Oyun / Medya / Bilgi (Liste adı: `NEG_05_IS_EGITIM_MEDYA`)
```
iş ilanı
is ilani
iş ilanları
is ilanlari
"iş arıyorum"
"is ariyorum"
"eleman"
eleman
"eleman aranıyor"
"eleman araniyor"
personel
şoför
sofor
şoförü
soforu
şoförlük
soforluk
"şoför aranıyor"
"sofor araniyor"
operatör
operator
maaş
maas
maaşı
maasi
maaşları
maaslari
kariyer
kariyer.net
secretcv
indeed
linkedin
"iş başvurusu"
"is basvurusu"
ehliyet
ehliyeti
ehliyet sınıfı
ehliyet sinifi
"e sınıfı"
"e sinifi"
"c sınıfı"
"c sinifi"
src
src belgesi
src2
src4
psikoteknik
myk
"mesleki yeterlilik"
"k belgesi"
"k1 belgesi"
"k2 belgesi"
"yetki belgesi"
kurs
kursu
eğitim
egitim
sertifika
"nasıl olunur"
"nasil olunur"
"nasıl açılır"
"nasil acilir"
"çekici işi"
"cekici isi"
"çekici işletmesi"
"çekici kazancı"
"cekici kazanci"
"çekici kazancı ne kadar"
oyun
oyunu
oyunları
oyunlari
oyna
game
games
simulator
simülatör
simulatör
"truck simulator"
"ets2"
"euro truck"
"tow truck game"
oyuncak
oyuncağı
oyuncagi
lego
"hot wheels"
matchbox
"uzaktan kumandalı"
"uzaktan kumandali"
maket
çizgi film
cizgi film
"şimşek mcqueen"
"simsek mcqueen"
"mater"
cars
robocar
"paw patrol"
boyama
çizim
cizim
resim
resimleri
fotoğraf
fotograf
fotoğrafları
fotograflari
png
vektör
vektor
wallpaper
video
videoları
videolari
youtube
izle
dizi
film
şarkı
sarki
türkü
turku
nedir
"ne demek"
anlamı
anlami
"ne işe yarar"
"ne ise yarar"
nasıl
nasil
"nasıl yapılır"
"nasil yapilir"
"nasıl çekilir"
"nasil cekilir"
wiki
vikipedi
wikipedia
ekşi
eksi
"ekşi sözlük"
şikayet
sikayet
şikayetvar
sikayetvar
forum
donanımhaber
donanimhaber
yorum
yorumları
yorumlari
haber
haberleri
"kaza haberi"
tdk
"çekici kadın"
"cekici kadin"
"çekici erkek"
"cekici erkek"
"çekici kız"
"cekici kiz"
"çekici olmak"
"cekici olmak"
"çekici görünmek"
"cekici gorunmek"
"çekici sözler"
"cekici sozler"
"çekici koku"
"cekici koku"
parfüm
parfum
makyaj
"çekici kuvvet"
"cekici kuvvet"
mıknatıs
miknatis
fizik
"çekici pil"
"çekiç"
cekic
```

### KATEGORİ 6 — Sunulmayan Oto Hizmetleri (Liste adı: `NEG_06_SUNULMAYAN_HIZMET`) — *Brifing #20 ile kişiselleştirilir*
```
lastikçi
lastikci
"lastik tamiri"
"lastik tamircisi"
"lastik fiyatları"
"lastik fiyatlari"
"lastik değişimi"
"lastik degisimi"
"mobil lastik"
"yol lastik"
rot balans
rot
balans
tamirci
tamirhane
"oto tamir"
"oto tamiri"
sanayi
"oto sanayi"
"oto servis"
"özel servis"
"ozel servis"
"motor tamiri"
"motor yenileme"
şanzıman tamiri
sanziman tamiri
kaporta
kaportacı
kaportaci
boya
boyacı
boyaci
"oto boya"
"göçük düzeltme"
"gocuk duzeltme"
pdr
ekspertiz
expertiz
ekspertizi
"oto ekspertiz"
"araç muayene"
"arac muayene"
muayene
tüvtürk
tuvturk
egzoz
"egzoz emisyon"
çeki demiri
ceki demiri
"çeki demiri takma"
"ceki demiri takma"
"çeki kancası"
"ceki kancasi"
halat
"çekme halatı"
"cekme halati"
"çeki halatı"
"ceki halati"
"çeki kayışı"
"ceki kayisi"
"akü kablosu"
"aku kablosu"
"takviye kablosu"
"akü satış"
"aku satis"
"akü fiyat"
"aku fiyat"
"akü fiyatları"
"aku fiyatlari"
"mutlu akü"
"mutlu aku"
varta
inci akü
inci aku
oto yıkama
oto yikama
yıkama
yikama
"oto kuaför"
"oto kuafor"
detailing
seramik kaplama
pasta cila
cam filmi
"oto cam"
"oto elektrik"
"oto elektrikçi"
"oto elektrikci"
"oto klima"
"oto anahtar"
"oto çilingir"
"oto cilingir"
çilingir
cilingir
"anahtar kopyalama"
"yakıt getirme"
"yakit getirme"
"benzin getirme"
hurda
hurdacı
hurdaci
"hurda araç"
"hurda arac"
"hurdaya ayırma"
"hurdaya ayirma"
"araç alan"
"arac alan"
"hasarlı araç alan"
"hasarli arac alan"
"kazalı araç alan"
"kazali arac alan"
"pert araç alan"
"pert arac alan"
nakliyat
nakliye
"evden eve"
"ev taşıma"
"ev tasima"
"parça eşya"
"parca esya"
kurye
taksi
"taksi çağır"
"taksi cagir"
uber
bitaksi
martı
marti
"scooter"
"bisiklet"
"tekne"
"tekne çekici"
"tekne cekici"
"karavan"
```
> **Dikkat:** `motosiklet`, `kamyon`, `ticari`, `iş makinesi taşıma`, `karavan`, `tekne` gibi kelimeler **hizmet veriliyorsa** listeden çıkarılır. `akü takviye` hizmeti varsa `"akü takviye"` **negatiflenmez** (yalnızca akü satış/fiyat negatiflenir).

### KATEGORİ 7 — Rakip Marka İsimleri & Hizmet Dışı Coğrafya (Liste adı: `NEG_07_RAKIP_COGRAFYA`)
**7A — Rakip markalar:** Brifing #27'deki her rakip adı, Türkçe + ASCII + birleşik + ayrık yazımlarıyla (ör. `"yıldız oto kurtarma"`, `"yildiz oto kurtarma"`, `yildizotokurtarma`) Sıralı negatif olarak eklenir. Arama terimleri raporunda görülen her yeni rakip markası **aynı gün** eklenir. (Madde 14.3: rakip markalara teklif varsayılan YASAK.)

**7B — Hizmet dışı 81 il (hizmet verilen il(ler) listeden çıkarılır):**
```
adana
adıyaman
adiyaman
afyon
afyonkarahisar
ağrı
agri
aksaray
amasya
ankara
antalya
ardahan
artvin
aydın
aydin
balıkesir
balikesir
bartın
bartin
batman
bayburt
bilecik
bingöl
bingol
bitlis
bolu
burdur
bursa
çanakkale
canakkale
çankırı
cankiri
çorum
corum
denizli
diyarbakır
diyarbakir
düzce
duzce
edirne
elazığ
elazig
erzincan
erzurum
eskişehir
eskisehir
gaziantep
antep
giresun
gümüşhane
gumushane
hakkari
hatay
iğdır
igdir
ısparta
isparta
izmir
kahramanmaraş
kahramanmaras
maraş
maras
karabük
karabuk
karaman
kars
kastamonu
kayseri
kilis
kırıkkale
kirikkale
kırklareli
kirklareli
kırşehir
kirsehir
konya
kütahya
kutahya
malatya
manisa
mardin
mersin
içel
icel
muğla
mugla
muş
mus
nevşehir
nevsehir
niğde
nigde
ordu
osmaniye
rize
sakarya
adapazarı
adapazari
samsun
siirt
sinop
sivas
şanlıurfa
sanliurfa
urfa
şırnak
sirnak
tekirdağ
tekirdag
tokat
trabzon
tunceli
uşak
usak
van
yalova
yozgat
zonguldak
```
> **Dikkat:** Kocaeli/İstanbul sınırında hizmet veren hesaplarda `kocaeli`, `istanbul`, `izmit`, `sakarya`, `yalova`, `bursa` **kontrollü** değerlendirilir (listeden çıkarılması gerekenler brifinge göre çıkarılır) (ör. `yalova` Osmangazi Köprüsü güzergâhı nedeniyle hizmet içi olabilir). Ankara/İzmir negatifleri, sadece kelime **sorguda geçiyorsa** bloklar; IP-konum sapması (Madde 5.3.4) ile ilgisi yoktur.

**7C — Komşu ama hizmet dışı ilçeler:** Brifing #18'deki ilçeler Türkçe + ASCII olarak kampanya düzeyinde negatif + **konum hariç tutma** ile birlikte uygulanır.

### KATEGORİ 8 — Paylaşımlı Negatif Liste Mimarisi (Madde 6.5)

## Madde 6.5 — Negatif Liste Mimarisi ve Düzeyleri `[RESMİ]` + `[SAHA]`

| Düzey | İçerik | Limit / Not |
|---|---|---|
| **MCC (Yönetici hesap) paylaşılan listeleri** | NEG_01, NEG_02, NEG_03, NEG_04, NEG_05 (tüm çekici müşterilerde ortak evrensel çöp) | Tek yerden güncellenir, tüm alt hesap kampanyalarına uygulanır `[UI-TEYİT]` (MCC paylaşılan negatif listesi erişimi) |
| **Hesap düzeyi negatif kelimeler** | Markaya/işletmeye özgü kalıcı çöp (ör. kendi eski marka adı, işletmenin sunmadığı özel hizmet) | Hesap başına **1.000** kelime `[RESMİ]` |
| **Hesap paylaşılan listeleri** | NEG_06 (kişiselleştirilmiş), NEG_07 (rakip + coğrafya) | Liste başına 5.000 kelime; hesap başına 20 liste |
| **Kampanya düzeyi** | Kampanyalar arası coğrafi çapraz negatifler, hizmet dışı komşu ilçeler | Kampanya başına **10.000** negatif `[RESMİ]` |
| **Reklam grubu düzeyi** | İlçe/nokta/niyet çapraz negatifleri (Madde 5.2.5) | — |

**6.5.1 — Kural:** Aynı negatif kelime birden fazla düzeyde tekrarlanmaz (bakım karmaşası). Evrensel çöp → MCC/paylaşılan; bağlamsal → kampanya/grup.

## Madde 6.6 — Arama Terimleri Madenciliği ve Kelime Budama

**6.6.1 — Ritim:**
| Dönem | Sıklık |
|---|---|
| Gün 1–7 | **Günlük** (sabah 09:00'a kadar) |
| Gün 8–30 | Gün aşırı |
| Gün 31+ | **Haftalık** (Pazartesi) + harcama anomalisinde anında |

**6.6.2 — Her terim için karar:**
| Durum | Aksiyon |
|---|---|
| Alakasız (kategori 1–7'ye uyan) | Uygun paylaşılan listeye **kök + Türkçe/ASCII + ek** varyantlarıyla eklenir |
| Alakalı, doğru reklam grubunda, ≥ 2 dönüşüm (30 gün) | `[Tam Eşleme]` olarak **terfi** ettirilir (yoksa) |
| Alakalı ama yanlış reklam grubunda | Çapraz negatif eksiği düzeltilir (Madde 5.2.5) |
| Alakalı, ≥ 1,5 × Hedef EBM harcama, 0 dönüşüm | Sorgu Tam negatif + kelimenin TBM/teklifi gözden geçirilir |
| Hizmet dışı konum adı içeriyor | NEG_07 |

**6.6.3 — Gizli Arama Terimleri ("Diğer arama terimleri"):** Google gizlilik eşiği nedeniyle terimlerin bir kısmını göstermez. Görünmeyen terimlere giden harcama **> %30** ise: eşleme türleri Tam ağırlıklı mı, Sıralı kelimeler ilçe adı içeriyor mu, K5 kelimeleri var mı kontrol edilir; yüksek gizli harcamalı Sıralı kelimeler Tam'a çevrilir.

**6.6.4 — Kelime Budama Eşikleri:**
| Durum | Eşik | Aksiyon |
|---|---|---|
| `Düşük arama hacmi (Low search volume)` durumu | 30 gün | Kaldır (veya daha genel Tam varyantla değiştir) |
| KP `1/10–2/10` + 0 dönüşüm | 30 gün, ≥ 100 gösterim | Duraklat; Madde 8.3 teşhis |
| 0 dönüşüm + harcama ≥ **2 × Hedef EBM** (Faz 2) / ≥ **15 × Ort. TBM** (Faz 1) | — | Duraklat |
| Tek kelime harcamanın **> %50**'si | 7 gün | Kelimeyi ayrı reklam grubuna izole et, kendi teklif/tavanını ver; çöp sorgu sızıntısını kontrol et |
| Kopya kelimeler (aynı kelime iki grupta) | — | Yanlış grupta olan silinir |


---

# BÖLÜM 7 — DUYARLI ARAMA REKLAMLARI (`RSA`), PİNLEME, PSİKOLOJİ & SERP KAPLAMA

## Madde 7.1 — 2024–2026 RSA Kırılmaları ve Bağımsız Başlık Yasası `[RESMİ]`

**7.1.1 — Güncel SERP Davranışı:** Google Ads, 2024–2025 güncellemeleriyle RSA esnekliğini iki kritik noktada değiştirdi:
1. **Tek Başlık Gösterimi (Single-Headline Serving):** Google, performans artışı öngördüğünde 2 veya 3 başlık yerine **yalnızca 1 başlık** gösterebilir ve diğer başlıkları **açıklama satırının başına** çekebilir `[RESMİ]`.
2. **Başlıkların Site Bağlantısı Olarak Gösterilmesi (Headlines Serving as Sitelinks):** Pinlenmemiş ve ana başlıkta kullanılmayan **en fazla 2 RSA başlığı**, reklamın altındaki site bağlantısı alanında tıklanabilir link gibi gösterilebilir `[RESMİ]`.

**7.1.2 — ZORUNLU Bağımsız Başlık Yasası:**
- Her bir RSA başlığı **tek başına okunduğunda dilbilgisi ve anlam bakımından eksiksiz** olmak zorundadır.
- İki başlığı birbirine bağlayan yarım cümleler (`H1: "Yolda mı Kaldınız?"` + `H2: "Hemen Bizi Arayın"`) **KESİNLİKLE YASAKTIR** (tek başına gösterildiğinde anlamsızlaşır).
- `HEADLINE_1`, `HEADLINE_2` veya `DESCRIPTION_1` konumuna pinlenmiş öğeler o konumda kilitli kalır; site bağlantısı alanına veya açıklama başına çekilmez `[RESMİ]`.

## Madde 7.2 — `HEADLINE_1` Pinleme Yasası & Reklam Gücü (`Ad Strength`) Gerçeği `[RESMİ]` + `[SAHA]`

**7.2.1 — `Ad Strength` (Reklam Gücü) Resmi Gerçeği:** Reklam Gücü ("Zayıf / Ortalama / İyi / Mükemmel"), yalnızca reklam oluşturma sırasındaki **tanısal bir geri bildirim göstergesidir**; **Reklam Sıralamasına (`Ad Rank`), Kalite Puanına veya açık artırma kazanma olasılığına doğrudan GİRMEZ** `[RESMİ]`. Sırf "Mükemmel" görmek için `HEADLINE_1` pinini kaldırmak **YASAKTIR** (KL-09).

**7.2.2 — ZORUNLU Hibrit Pinleme Mimarisi:**
| Konum | Pinlenecek Başlık Sayısı | İçerik Kuralı | Amaç |
|---|---|---|---|
| **`Başlık 1 (HEADLINE_1)`** | **3–4 adet** (aynı değil, farklı varyasyonlar) | **MUTLAKA `[İlçe/Nokta] + Oto Çekici / Kurtarma + Acil/7-24 veya CTA`** | Mobilde tek başlık çıksa bile ilk 30 karakterde sürücünün bölgesini + hizmeti görmesi → maksimum Beklenen TO |
| **`Başlık 2 (HEADLINE_2)`** | **3–4 adet** | **Hız / Yakınlık / 7-24 Güven / Somut Müdahale** (ör. `15 Dakikada Konumunuzdayız`, `7/24 Kesintisiz Yol Yardım`, `Hemen Arayın, Yola Çıkalım`) | Panik anında "hemen geliyor" güveni + doğrudan arama dürtüsü |
| **`Başlık 3 / Serbest (Unpinned)`** | **7–9 adet** (pinsiz) | **Ekipman, filo, otoyol/OSB noktaları, güvence, marka adı** | Google'ın sorguya göre 3. başlık veya ek bağlantı alanında uyarlaması; Ad Strength'i "Ortalama/İyi" bandında tutmak |
| **`Açıklama 1 (DESCRIPTION_1)`** | **2 adet** (pinli) | `[İlçe]` + varış süresi + ekipman + net arama çağrısı | Mobilde kesilmeden görünen ilk 90 karakteri garantiye almak |
| **`Açıklama 2–4`** | **2 adet** (pinsiz) | Ek güvence, otoyol/kapalı otopark/kayar kasa detayı, 7/24 nöbet | Algoritmanın farklı niyetlere göre test etmesi |

**7.2.3 — Kural:** `HEADLINE_1`'e **tek** başlık pinlemek YASAK (en az 3 varyasyon pinlenir ki Google en yüksek TO veren bölge+CTA kalıbını seçebilsin). Tüm 15 başlığı pinlemek de YASAK (makine öğrenimini kör eder).

**7.2.4 — Karakter Sınırları (Mutlak Teknik Kural):**
- Başlıklar: maks. **30 karakter** (boşluk dahil; hedef **22–30 karakter** — ekran alanını doldurmak için 15 karakter altı kısa başlıklar tercih edilmez).
- Açıklamalar: maks. **90 karakter** (hedef **75–90 karakter**).
- Görünen URL Yolları (`Path 1` / `Path 2`): her biri maks. **15 karakter**, küçük harf/ASCII uyumlu (ör. `gebze` / `oto-cekici`).

## Madde 7.3 — Hazır Kopyalanabilir RSA 15 Başlık + 4 Açıklama + 2 URL Yolu Şablonu

> **Uyarlama Kuralı:** `[İlçe]` yerine hedef ilçenin adı yazılır (aşağıdaki karakter sayıları `Gebze` — 5 karakter — içindir; uzun ilçe adlarında ör. `Büyükçekmece` 12 karakter, metin 30 karakteri geçmeyecek şekilde kısaltılır). Brifing #21'deki gerçek varış süresi ve #22'deki sigorta durumu doğrulanmadan ilgili satır **olduğu gibi kullanılmaz**!

### A. 15 Başlık Şablonu (Örnek: `Gebze_Cekici` Reklam Grubu)

| # | Pin | Başlık Metni (Örnek: Gebze) | Karakter | Psikolojik Katman |
|---|---|---|---|---|
| H1 | `HEADLINE_1` | `Gebze 7/24 Acil Oto Çekici` | 26 | Bölge + 7/24 + Ana Hizmet |
| H2 | `HEADLINE_1` | `Gebze En Yakın Oto Çekici` | 25 | Bölge + Yakınlık |
| H3 | `HEADLINE_1` | `Gebze Oto Kurtarma - Hemen Ara` | 30 | Bölge + Hizmet + CTA |
| H4 | `HEADLINE_1` | `Gebze Çekici - 15 Dk Yanında` | 28 | Bölge + Somut Varış |
| H5 | `HEADLINE_2` | `15 Dakikada Konumunuzdayız` | 26 | Hız / Aciliyet |
| H6 | `HEADLINE_2` | `7/24 Hızlı ve Güvenilir Çekici` | 30 | Süreklilik + Güven |
| H7 | `HEADLINE_2` | `Hemen Arayın, Anında Çıkalım` | 28 | Net Arama Çağrısı |
| H8 | `HEADLINE_2` | `Gece Gündüz Acil Oto Kurtarma` | 29 | 7/24 Nöbet Güvencesi |
| H9 | *Pinsiz* | `Kayar Kasa Hasarsız Taşıma` | 26 | Ekipman / Araç Güvenliği |
| H10 | *Pinsiz* | `Kaskolu & Sigortalı Taşıma` *(Brifing #22 EVET ise)* | 26 | Risk Azaltma *(yoksa: `Profesyonel & Güvenli Taşıma`)* |
| H11 | *Pinsiz* | `TEM, E-5 ve OSB Hızlı Müdahale` | 30 | Yerel Hakimiyet |
| H12 | *Pinsiz* | `Kapalı Otopark Aparatlı Çekici` *(filo varsa)* | 30 | Özel Sorun Çözümü |
| H13 | *Pinsiz* | `Kaza, Arıza & Akü Yol Yardım` | 28 | Problem Eşleştirme |
| H14 | *Pinsiz* | `Doğrudan Şoföre Tek Tıkla Ulaş` | 30 | Aracısız / Hızlı Çözüm |
| H15 | *Pinsiz* | `[Marka Adı] Oto Kurtarma` | ≤ 30 | Marka Güvenilirliği |

### B. 4 Açıklama Şablonu (Maks. 90 Karakter)

| # | Pin | Açıklama Metni (Örnek: Gebze) | Karakter |
|---|---|---|---|
| D1 | `DESCRIPTION_1` | `Gebze ve çevresinde yolda mı kaldınız? En yakın çekicimiz 15 dk içinde yola çıkar. Arayın!` | 90 |
| D2 | `DESCRIPTION_1` | `Gebze 7/24 acil oto çekici & kurtarma. Kayar kasa filomuzla hasarsız taşıma. Hemen arayın.` | 90 |
| D3 | *Pinsiz* | `TEM, D-100, Kuzey Marmara ve OSB'lerde hızlı müdahale. Aracısız, doğrudan çekici ekibimiz.` | 90 |
| D4 | *Pinsiz* | `Kaza, motor arızası veya kapalı otoparkta mahsur kalan araçlar için aparatlı 7/24 destek.` | 89 |

> **Önemli Kontrol:** Yayına almadan önce her başlık ≤ 30, her açıklama ≤ 90 karakter olduğu script/UI ile doğrulanır; 91 karakter hata verir.

### C. Görünen URL Yolları (`Path 1` / `Path 2`)
- `Path 1`: `[ilce]` (ör. `gebze`, `tuzla`, `tem-otoyolu`) — maks. 15 karakter.
- `Path 2`: `7-24-cekici` veya `oto-kurtarma` — maks. 15 karakter.

## Madde 7.4 — Dinamik Anahtar Kelime (`DKI`) & Konum Ekleme (`Location Insertion`) Türkçe Yasaları `[RESMİ]` + `[SAHA]`

**7.4.1 — Konum Ekleme (`{LOCATION(City):Varsayılan}`):**
- Google Ads'in yerel konum ekleme aracı **doğrudan `District` (ilçe) düzeyi desteklemez**; yalnızca `Country`, `State`, `City` düzeylerini destekler `[RESMİ]`. Türkiye'de metropol ilçelerinde `City` etiketinin il mi ilçe mi döndüreceği tutarsızdır (ör. Gebze'de "Kocaeli" basabilir → sürücü "uzaktan gelecek" sanır).
- **Türkçe Ek Tuzağı:** `{LOCATION(City)}'da Çekici` yazıldığında sistem "İzmir'da", "Gebze'da" gibi bozuk Türkçe basar.
- **YASA:**
  1. **A ve B ilçelerinin STAG reklam gruplarında `{LOCATION(...)}` YASAKTIR** — statik ilçe adı (`Gebze Oto Çekici`) her zaman üstündür.
  2. Yalnızca çok-ilçeli C grubu ("Çevre İlçeler") veya il genelinde fallback grubunda, **eksiz isim tamlamasıyla** (`{LOCATION(City):Bölge} Oto Çekici`) ve **asla `'da/'de/'ta/'te` eki eklenmeden** kullanılabilir; bu durumda dahi 15 başlıktan en fazla **2 tanesinde** bulunur.

**7.4.2 — Dinamik Anahtar Kelime Ekleme (`{KeyWord:Varsayılan}`):**
- **Türkçe Büyük/Küçük Harf Bozulması:** `{KeyWord:...}` formatı İngilizce büyük harf kurallarını uygular; Türkçe `i → I`, `ı → I` dönüşümünde **"OTo ÇekIcI"** veya **"Gebze Cekici"** gibi bozuk görünümler üretebilir.
- **Alakasız Sorgu Sızıntısı:** Grupta sıralı eşleme veya uzun kelime varsa 30 karakteri aşıp varsayılana düşer ya da garip metin basar.
- **YASA:** Varsayılan olarak **KULLANILMAZ**. Yalnızca tamamen temiz, 5–8 kelimelik, tüm kelimeleri ≤ 25 karakter ve düzgün Türkçe yazılmış **Tam Eşleme** gruplarında, `HEADLINE_1`'de değil **pinsiz 1–2 başlıkta** A/B testi olarak denenebilir.

## Madde 7.5 — Acil Çekici İkna Psikolojisi & Yasaklı Reklam Taktikleri `[RESMİ]` + `[SAHA]`

**7.5.1 — Yüksek TO + Yüksek Arama Oranı Üreten 5 Psikolojik Sütun:**
1. **Anında Konum Eşleşmesi:** Sürücünün bulunduğu ilçe, gişe, otoyol veya OSB adı ilk 30 karakterde.
2. **Somut Süre:** "Çok hızlı" yerine gerçeğe dayalı `15 Dk İçinde Yola Çıkış` / `15–20 Dk Varış` (Brifing #21'den kısa olamaz).
3. **Araç Güvenliği:** Kayar kasa, aparatlı/ahtapot (şanzıman kilitli veya kapalı otopark için), hasarsız yükleme, (poliçe varsa) sigortalı/kaskolu taşıma.
4. **Aracısız & 7/24 Nöbet:** "Doğrudan çekici şoförüne ulaşın", "Gece gündüz açık".
5. **Tek ve Net Eylem:** "Hemen Arayın".

**7.5.2 — KESİNLİKLE YASAKLI Reklam Taktikleri (Red + Askı + Çöp Müşteri Sebebi):**
| Yasak Taktik | Neden Yasak? |
|---|---|
| Başlık/açıklamaya ham telefon numarası yazmak (`05XX...`) | Google Yazım Politikası ihlali → **otomatik ret** `[RESMİ]`. Telefon yalnızca **Telefon Öğesi** ile gösterilir. |
| `"En Ucuz"`, `"Bedava"`, `"₺500'den Başlayan"`, `"Fiyatları"`, `"Uygun Fiyat"` | Fiyat avcısı çeker (KL-12) + doğrulanamayan üstünlük iddiası reddi. |
| `"En İyi"`, `"1 Numara"`, `"#1"`, `"%100 Garantili"` | Üçüncü taraf kanıtsız üstünlük iddiası → politika reddi `[RESMİ]`. |
| Aşırı BÜYÜK HARF (`HEMEN ARA ÇEKİCİ`), tekrarlı ünlem (`!!!`), emoji/sembol (`🚗📞★`) | Yazım/stil politikası reddi `[RESMİ]`. Açıklamada en fazla 1 ünlem; başlıkta ünlem **YASAK**. |
| Rakip firma adı veya sigorta şirketi / Karayolları / Emniyet adı yazmak | Marka hakkı & yanlış beyan ihlali → reklam reddi / hesap askısı. |
| Gerçek dışı varış süresi (gerçek 25 dk iken "5 dk'da yanınızda") | Müşteri hayal kırıklığı, iptal ve olumsuz GBP yorumu. |

## Madde 7.6 — Reklam Grubu Başına RSA Sayısı, A/B Test & Reklam Rotasyonu `[RESMİ]` + `[SAHA]`

**7.6.1 — Standart:** Reklam grubu başına **1 adet yüksek kaliteli RSA** (15 başlık + 4 açıklama, tüm pinler ve öğeler eksiksiz).
- **Neden 2 veya 3 değil?** Küçük/orta çekici bütçelerinde 2 RSA aynı grupta veriyi ikiye böler; RSA'nın kendi içinde zaten yüzlerce başlık/açıklama kombinasyonu vardır.

**7.6.2 — Ne Zaman 2. RSA Açılır (Kontrollü A/B Testi)?**
- Yalnızca şu durumda: grup son 30 günde **≥ 500 gösterim** ve **≥ 50 tıklama** üretiyorsa ve **tek bir hipotez** test ediliyorsa (ör. H1'de "15 Dk Yanında" vs "7/24 Hemen Ara" vurgusu).
- **Test süresi:** min. **14 gün** ve her iki reklamda ≥ 100 tıklama (veya istatistiksel ayrışma). Kazanan kalır, kaybeden duraklatılır → tekrar **1 RSA**'ya dönülür. Aynı grupta **3 aktif RSA YASAKTIR**.

**7.6.3 — Reklam Rotasyonu (`Ad Rotation`) Gerçeği:**
- Akıllı Teklifte (`Hedef EBM`, `Dönüşümleri Artır`, `Hedef ROAS`) Google, `"Optimize etme (Do not optimize)"` ayarını **otomatik olarak yok sayar** ve `"Optimize et (En iyi performans gösteren reklamları tercih et)"` kullanır `[RESMİ]`.
- Bu nedenle Faz 2+'da iki reklamı eşit bölmek için kampanya içi 2. RSA yerine **Google Ads Denemeleri (`Experiments / Custom Experiment`)** %50/%50 trafik bölmesi kullanılır `[RESMİ]`.
- Faz 1 (Manuel TBM / TIS) testlerinde reklam rotasyonu `"Optimize et"` varsayılan bırakılır; yalnızca 14 günlük kontrollü A/B testinde geçici olarak `"Optimize etme"` seçilebilir.

**7.6.4 — Aylık Öğe Performans Temizliği (`Asset Report`):** 30 gün ve ≥ 200 gösterim sonunda RSA öğe raporunda **`Düşük (Low)`** etiketli başlık/açıklamalar yenileriyle değiştirilir; **`En İyi (Best)`** ve **`İyi (Good)`** etiketlilere **dokunulmaz**.

## Madde 7.7 — Mobil İlk Ekranı Tek Başına Kaplayan Zorunlu Öğe (`Asset`) Mimarisi `[RESMİ]` + `[SAHA]`

> **Amaç:** 1. sıradaki (`Absolute Top`) reklamın mobil ekranın **%65–80'ini** kaplayarak 2. sıradaki rakibi ekran dışına (*below the fold*) itmesi ve `Ad Rank`'ın "Öğelerin Beklenen Etkisi" bileşenini maksimize etmesi.

| # | Öğe Türü (TR / EN) | Zorunluluk | Adet / Spesifikasyon | Çekici Standardı & Kural |
|---|---|---|---|---|
| 1 | **Telefon Öğesi (`Call Asset`)** | **MUTLAK ZORUNLU** | 1 ana numara (kampanya düzeyi) | Sitede ham HTML metin olarak doğrulanmalı; gece operatörü yoksa 00:00–06:00 kapalı; dönüşüm eylemi = Telefon Araması (Madde 2.1.3). |
| 2 | **Site Bağlantıları (`Sitelinks`)** | **MUTLAK ZORUNLU** | **Min. 6 adet** (hepsi 2 açıklamalı — her açıklama ≤ 35 chr, başlık ≤ 25 chr) | **Acil hizmet ve bölge odaklı:** (1) `7/24 Acil Oto Çekici`, (2) `Kapalı Otopark Çekici`, (3) `TEM & Otoyol Kurtarma`, (4) `Akü Takviye Yol Yardım`, (5) `Kayar Kasa Araç Taşıma`, (6) `[Komşu A/B İlçe] Çekici`. **URL:** her biri ilgili alt sayfaya veya benzersiz `#anchor`'a gider. **YASAK:** "Fiyatlarımız", "Hakkımızda", "Blog", "İletişim Formu", "KVKK". |
| 3 | **Açıklama Metinleri (`Callouts`)** | **MUTLAK ZORUNLU** | **6–8 adet** (her biri ≤ 25 chr) | Somut, kanıtlanabilir güven/hız maddeleri: `15 Dakikada Yola Çıkış`, `7/24 Kesintisiz Hizmet`, `Kayar Kasa Modern Filo`, `Hasarsız Yükleme`, `Aracısız Doğrudan Ekip`, `Kapalı Otopark Aparatlı`, `Sigortalı Taşıma` *(poliçe varsa)*, `Gece Nöbetçi Ekip` *(varsa)*. |
| 4 | **Ek Açıklamalı Snippet (`Structured Snippets`)** | **ZORUNLU** | 1 set (`Hizmet kataloğu / Service catalog`), **5–8 değer** (her biri ≤ 25 chr) | `Oto Çekici`, `Oto Kurtarma`, `Kayar Kasa Taşıma`, `Aparatlı Çekici`, `Otoyol Yol Yardım`, `Akü Takviye` *(varsa)*, `Kaza Kurtarma`. |
| 5 | **Konum Öğesi (`Location Asset`)** | **ZORUNLU** *(GBP varsa)* | Doğrulanmış GBP hesaba bağlanır | Harita pini + mesafe (ör. `2,4 km uzaklıkta`) mobil sürücüde en yüksek yerel güven sinyalidir. Hizmet dışı bölgelerdeki şubeler (varsa) konum grubuyla filtrelenir. |
| 6 | **İşletme Adı (`BUSINESS_NAME`)** | **ZORUNLU** | 1 adet (≤ 25 chr) | Domain veya doğrulanmış yasal unvanla %100 uyumlu (Madde 2.5.1). |
| 7 | **İşletme Logosu (`BUSINESS_LOGO`)** | **ZORUNLU** | 1 adet, `1:1`, **1200×1200 px**, PNG/JPG | Sıfır boşluklu, merkez %80 güvenli alan, marka adıyla görsel tutarlılık (Madde 2.5.2). |
| 8 | **Resim Öğeleri (`AD_IMAGE`)** | **GÜN 61+ ZORUNLU** *(Madde 2.4.1)* | En az **3 adet `1:1` (1200×1200)** + **2 adet `1.91:1` (1200×628)** | **Gerçek saha çekici fotoğrafları:** gece/gündüz kayar kasa çekici yükleme anı, temiz araç filosu. **YASAK:** üzerinde metin/telefon/logo bulunan görsel, filigranlı stok foto, AI bozuk araç görseli, kanlı/ağır kaza görüntüsü (şok edici içerik reddi). |

**7.7.1 — Kampanya vs Reklam Grubu Öğe Kuralı:** `Callout`, `Structured Snippet`, `Location`, `Business Name/Logo`, `Call` → kampanya/hesap düzeyi. `Sitelinks` → birden fazla ilçe aynı kampanyadaysa **reklam grubu düzeyinde** ilçe-özel site bağlantıları verilir (ör. Gebze grubunda Gebze OSB / Gebze Gişeler site bağlantıları; Tuzla grubunda Tuzla OSB / İçmeler site bağlantıları).

## Madde 7.8 — Yasaklı / Dikkatli Öğeler Analizi (Telefon Yamyamlaşma Kalkanı)

| Öğe Türü (TR / EN) | Karar | Kesin Gerekçe |
|---|---|---|
| **Mesaj / WhatsApp Öğesi (`Message Asset`)** | **KESİNLİKLE YASAK** *(KL-27)* | 2025–2026'da yeniden aktifleşen WhatsApp mesaj öğesi, mobilde doğrudan Telefon Öğesi ile **aynı aksiyon alanını paylaşır ve aramayı yamyamlaştırır**. WhatsApp'a yönelen kullanıcı konum atar, fiyat sorar, 3 firmadan teklif bekler → iş bağlama oranı telefonun çok altındadır. WhatsApp **yalnızca** açılış sayfasında ikincil ve daha küçük bir buton olarak yer alabilir. |
| **Potansiyel Müşteri Formu (`Lead Form Asset`)** | **KESİNLİKLE YASAK** *(KL-27)* | Yolda kalmış sürücü form doldurup geri aranmayı beklemez; form dolduranlar genelde ileri tarihli fiyat araştırmacıları veya spam'dir. |
| **Fiyat Öğesi (`Price Asset`)** | **KESİNLİKLE YASAK** *(KL-12, KL-27)* | Çekici fiyatı mesafe, saat, araç durumu, kapalı otopark/kaza koşuluna göre değişir; sabit fiyat yazmak ya yüksek kalıp tıklamayı öldürür ya düşük kalıp ("başlayan fiyat") müşteri tartışması/şikayet yaratır. Fiyat avcısı çeker. |
| **Promosyon Öğesi (`Promotion Asset`)** | **KESİNLİKLE YASAK** *(KL-12, KL-27)* | "%20 İndirim" acil hizmette güven yerine "ucuz/kalitesiz" algısı yaratır ve fiyat avcısı çeker. |
| **Uygulama Öğesi (`App Asset`)** | Uygulanmaz / **YASAK** | Çekici müşterisi acil anda uygulama indirmez. |

---

# BÖLÜM 8 — KALİTE PUANI (`QUALITY SCORE`) GERÇEKÇİLİĞİ & AÇILIŞ SAYFASI (`LANDING PAGE`) UYUMU

## Madde 8.1 — 3 Bileşen ve Gerçek Açık Artırmadaki Rolü `[RESMİ]`

**8.1.1 — Resmi Gerçek (Mit Kırıcı):**
1. Arayüzde kelimenin yanında görünen **`1–10` Kalite Puanı (`Quality Score`)**, açık artırmada doğrudan **KULLANILMAZ** `[RESMİ]`. Bu sayı, son ~90 günün verisine dayanan **geriye dönük tanısal bir özettir**.
2. Gerçek açık artırma anında `Ad Rank`, **canlı kalite sinyalleri** (cihaz, konum, tam arama sorgusu, saat, anlık rekabet) ile gerçek zamanlı hesaplanır `[RESMİ]`.
3. **GA4 Hemen Çıkma Oranı Miti:** Google, `Açılış Sayfası Deneyimi` puanını hesaplarken **GA4 hemen çıkma oranını (`Bounce Rate`) veya oturum süresini KULLANMAZ** `[RESMİ]`. Bunun yerine kendi tarayıcı/sayfa hızı/mobil uyumluluk/içerik alaka sinyallerini ve **pogo-sticking** (kullanıcının reklamı tıklayıp birkaç saniyede **geri tuşuyla SERP'e dönüp başka bir ilana tıklaması**) davranışını kullanır `[RESMİ]`.

**8.1.2 — 3 Tanısal Bileşen ve Çekicideki Pratik Ağırlığı:**
| Bileşen (TR / EN) | Değerler | Açık Artırmaya Gerçek Etki | Çekici Sektöründeki Ana Kaldıraç |
|---|---|---|---|
| **Beklenen TO (`Expected CTR`)** | Ort. Altı / Ortalama / Ort. Üstü | **En yüksek** (~%40) | `HEADLINE_1` ilçe+acil pinleme, 1. sıra pozisyonu, eksiksiz öğeler |
| **Açılış Sayfası Deneyimi (`Landing Page Experience`)** | Ort. Altı / Ortalama / Ort. Üstü | **Yüksek** (~%35–40) | Mobil LCP < 1,8 sn, ilçe-özel sayfa, anında görünür telefon, fraud/pogo temizliği |
| **Reklam Alaka Düzeyi (`Ad Relevance`)** | Ort. Altı / Ortalama / Ort. Üstü | **Orta** (~%20–25) | STAG mimarisi (kelime = H1 ilçe + hizmet) |

## Madde 8.2 — Acil Çekici Kalite Puanı Paradoksu `[SAHA]`

Hızlı, temiz ve `%15–25` arama dönüşümü üreten bir çekici sitesinde dahi jenerik `[ilçe] çekici` kelimelerinin `3/10 – 5/10` görünmesi **sık karşılaşılan bir olgudur**. Bunun **4 gerçek sebebi** vardır:

1. **4 Saniyelik Başarı Çıkışı & Yanlış Pogo Algısı:** Sürücü ilana tıklar, 4 saniyede `HEMEN ARA`ya basar, telefon uygulaması açılır, tarayıcı arka plana düşer. Eğer operatör 3 çalışta açmazsa sürücü geri dönüp 2. ilana tıklar → **gerçek pogo-sticking oluşur** ve Google bunu "kötü açılış sayfası" olarak cezalandırır!
2. **Rakip Sahte Tıklarının Hızlı Çıkışları:** Rakip çekiciler ilana tıklayıp 1–2 saniyede geri çıkar ve sonraki ilana/aynı aramaya döner → `Açılış Sayfası Deneyimi` ve `Beklenen TO` sinyalleri yapay olarak aşağı çekilir.
3. **Yeni Hesap / Yetersiz Gösterim Geçmişi:** İlk 30 günde veya düşük hacimli ilçelerde Google'ın yeterli tarihsel verisi yoktur; başlangıçta muhafazakâr `5/10` veya `3/10–4/10` raporlar.
4. **Düşük Başlangıç Pozisyonu:** 3.–4. sırada başlayan yeni kampanyanın TO'su doğası gereği düşük kalır; Google pozisyona göre normalize etse de acil serviste ilk ekran dışı reklamların TO'su ortalamanın altına çöker.

**8.2.1 — Anayasa Kuralı:** `3/10 – 5/10` KP görüldüğünde **TEK BAŞINA** bu sayıya bakarak çalışan, yüksek dönüşümlü açılış sayfasını bozmak **KESİNLİKLE YASAKTIR** (KL-15). Önce Madde 8.3 Teşhis Matrisi çalıştırılır.

## Madde 8.3 — Kalite Puanı Teşhis Matrisi (Ne Zaman Nereye Dokunulur?)

| Beklenen TO | Reklam Alakası | Açılış Sayfası | Dönüşüm Oranı (CVR) | Kök Neden | KESİN AKSİYON |
|---|---|---|---|---|---|
| **Ort. Altı** | Ort. / Üstü | Ort. / Üstü | Normal | H1 zayıf, öğeler eksik veya Abs. Top IS < %50 | **SİTEYE DOKUNMA!** H1 pinlerini güçlendir (ilçe + hız + CTA), eksik öğeleri tamamla, pozisyonu yukarı çek. |
| Ort. / Üstü | **Ort. Altı** | Ort. / Üstü | Normal | Reklam grubunda fazla farklı tema/ilçe karışmış | **SİTEYE DOKUNMA!** STAG'a böl, çapraz negatif ekle, kelime kökünü H1/D1'e koy. |
| Ort. / Üstü | Ort. / Üstü | **Ort. Altı** | **≥ %12** (yüksek!) | **KP Paradoksu:** Rakip sahte tık hızlı çıkışı **veya** cevapsız çağrı pogo-sticking'i **veya** LCP > 2,5 sn | **Sayfa tasarımını BOZMA!** (1) PageSpeed/LCP kontrol et, (2) Fraud logunu + cevapsız çağrı oranını (Madde 14.4) denetle, (3) H1 metninin sayfa `<h1>`'inde birebir geçtiğini doğrula. |
| Ort. / Üstü | Ort. / Üstü | **Ort. Altı** | **< %6** (düşük!) | **Gerçek açılış sayfası sorunu** (yavaş yükleme, yanlış ilçe sayfası, gizli telefon, mobil kırık) | **SİTEYİ DÜZELT:** Madde 8.4 standartlarını eksiksiz uygula. |
| **Ort. Altı** | **Ort. Altı** | **Ort. Altı** | < %5 | Yapısal felaket (geniş eşleme çöpü, yanlış URL, kötü reklam) | Kelimeyi/grubu duraklat; STAG + doğru ilçe URL'i + yeni RSA ile baştan kur. |
| Herhangi | Herhangi | Herhangi | Gösterim < 100 | Yetersiz veri | **HİÇBİR ŞEY YAPMA** — veri birikmesini bekle. |

## Madde 8.4 — Zorunlu Açılış Sayfası (`Landing Page`) Ads & Teknik Standartları `[SAHA]` + `[RESMİ]`

Her çekici açılış sayfası yayından önce aşağıdaki **12 maddelik teknik kapıdan %100 PASS** almak zorundadır:

| # | Kriter | ZORUNLU Eşik / Standart |
|---|---|---|
| 1 | **Mobil LCP (Largest Contentful Paint)** | **< 1,8 sn** (4G mobil simülasyonda PageSpeed Insights; 2,5 sn üzeri **FAIL**) |
| 2 | **CLS (Cumulative Layout Shift)** | **`0,00`** (en fazla `0,02` — kullanıcı `HEMEN ARA`ya basarken buton kayarsa yanlış yere basar!) |
| 3 | **INP (Interaction to Next Paint)** | **< 200 ms** (butona dokunulduğu an gecikmesiz tepki) |
| 4 | **İlk Ekran (`Above-the-Fold`, 360×640 / 390×844 mobil)** | Kaydırmadan **tek bakışta** görünmesi ZORUNLU 4 öğe: (1) `<h1>` içinde **ilçe/bölge adı + Oto Çekici**, (2) **devasa tek-tık `HEMEN ARA` butonu** (min. 56 px yükseklik, yüksek kontrast, numara buton içinde okunur), (3) **gerçek varış süresi + 7/24 güvence rozeti**, (4) **ham metin telefon numarası**. |
| 5 | **Birebir İlçe URL Eşleşmesi** | Her A/B ilçe ve nokta reklam grubunun kendi URL'i olur: `/bolgeler/[ilce]-cekici.html` veya `/[ilce]-oto-cekici/` — tüm grupları ana sayfaya (`/`) göndermek **YASAK** (tek ilçeli işletme hariç). |
| 6 | **Mesaj Uyumu (`Message Match`)** | Reklam `HEADLINE_1`'deki ilçe adı, sayfa `<title>`, `<h1>` ve ilk paragrafta **birebir** geçer. |
| 7 | **Sticky (Sabit) Alt Arama Çubuğu** | Mobil ekranın altında sabit `HEMEN ARA` çubuğu (tam genişlik veya %75 Ara + %25 ikincil küçük WhatsApp). |
| 8 | **Pop-Up / Sohbet Balonu / Yönlendirme Yasağı** | Arama butonunu kapatan pop-up, tam ekran çerez modalı, otomatik açılan canlı destek balonu, `HTTP → HTTPS` çoklu yönlendirme zinciri, ağır video/slider arka planı **KESİNLİKLE YASAK**. |
| 9 | **Ham HTML Telefon + NAP Tutarlılığı** | Numara `<a href="tel:+905XXXXXXXXX">0 5XX XXX XX XX</a>` biçiminde ham HTML'de (görselin içinde değil!). Footer'da ticari unvan, açık adres, telefon, e-posta, KVKK/Gizlilik politikası linki (Madde 2.2.2). |
| 10 | **Hız vs İçerik Dengesi (Thin Content Koruması)** | Sayfa ilk ekranda sade ve anında aramaya odaklı; ilk ekranın **altında** Google tarayıcısı için özgün, ilçeye özel **350–600 kelimelik** faydalı içerik (ilçedeki mahalleler, gişe/otoyol noktaları, hizmet türleri, gerçek çekici fotoğrafı, 3–4 kısa SSS). Sadece 2 satır metin + 1 butondan oluşan "boş kapı sayfası (doorway page)" **YASAK** (hem KP'yi hem askı riskini bozar!). |
| 11 | **Özgünlük (Çoklu İlçe Sayfalarında)** | Farklı ilçelerin sayfalarında yalnızca ilçe adını bul-değiştir yapmak (**doorway page** riski) YASAK; her ilçe sayfasında o ilçenin **gerçek mahalleleri, otoyol çıkışları, OSB/sanayi noktaları ve yerel rota bilgisi** yer alır. |
| 12 | **HTTPS + Temiz HTTP 200** | Geçerli SSL, kırık link/404 yok, `robots.txt` Googlebot / AdsBot-Google'ı **engellemez** (`User-agent: AdsBot-Google` → Allow). |

---

# BÖLÜM 9 — SAHTE TIKLAMA (`CLICK-FRAUD`) & RAKİP SALDIRI SAVUNMA ANAYASASI

## Madde 9.1 — Türkiye Çekici Sektörü Saldırı Vektörleri & Google Filtresinin Kör Noktaları `[SAHA]` + `[RESMİ]`

**9.1.1 — 4 Ana Saldırı Vektörü:**
1. **Rakip Ofis / Sabit Hat Saldırısı:** Rakip çekici ofisindeki ADSL/fiber/Wi-Fi hattından masaüstü veya telefonla sabah saatlerinde ilana tıklayıp çıkma (bütçe eritme).
2. **Uçak Modu Aç/Kapa (Mobil IP Rotasyonu):** Türkiye'de en yaygın saldırı biçimi. Rakip şoför/eleman cep telefonunda uçak modunu 5 sn açıp kapatır → mobil operatör CGNAT havuzundan **yepyeni bir IP** alır → gizli sekmede arayıp tekrar tıklar. Tekil IP kuralı bunu tek başına yakalayamaz.
3. **VPN / Proxy / Veri Merkezi Botları:** Ücretli veya ücretsiz VPN, konut proxy'si (residential proxy) veya headless tarayıcı botlarıyla otomatik tıklama.
4. **Koordineli Bütçe Tüketme Atağı (`Budget Depletion`):** Özellikle yağmurlu/karlı günlerde veya sabah 08:00–10:30 arasında rakiplerin 1. sıradaki ilanı 30–60 dakika içinde günlük bütçe tavanına ulaştırıp SERP'ten düşürmesi.

**9.1.2 — Google Yerleşik Geçersiz Trafik (`IVT`) Filtresinin Sınırları:**
- **Yakaladıkları:** Bilinen veri merkezi botları, aynı IP'den saniyeler/dakikalar içinde peş peşe çift tıklamalar, bilinen tıklama çiftlikleri.
- **Yakalayamadıkları (Kör Noktalar):** Gün içine yayılmış, gerçek Türk GSM hatlarından (uçak modu ile değişen IP'lerle) gerçek insanlarca yapılan tıklamalar; farklı rakiplerin günde 1–2 kez yaptığı koordineli tıklamalar; ilk tıklamada siteye 3 saniye bakıp çıkan rakip yoklamaları.
- **YASA:** Sadece Google'ın yerleşik filtresine güvenmek **YASAKTIR** (KL-16). Aşağıdaki 7 katmanlı savunma mimarisi **ZORUNLUDUR**.

## Madde 9.2 — Gerçek Zamanlı IP + Cihaz Kimliği (`deviceId`) Eşleştirmesi (Uçak Modu Savunması) `[SAHA]`

**9.2.1 — Zorunlu Toplama Sinyali:** Açılış sayfasında hafif (`< 15 KB`, async) birinci taraf tıklama izleme/fraud koruma scripti (veya güvenilir üçüncü taraf API entegrasyonlu sistem) her `gclid` içeren ziyarette aşağıdaki paketi sunucu günlüğüne yazar:
`{ timestamp_tr, gclid, ip, asn, isp_type, user_agent, device_id (first-party cookie + storage + tarayıcı parmak izi hash), referrer, landing_url, dwell_ms, tel_clicked, wa_clicked }`

**9.2.2 — Uçak Modu Zincirleme Bloklama Kuralı:**
- Aynı `device_id`, **24 saat içinde ≥ 2 farklı `gclid` ile** (farklı IP'lerden bile gelse!) reklama tıkladıysa **ve** `tel_clicked == false` ise:
  1. Cihaz **`ŞÜPHELİ / RAKİP`** olarak işaretlenir.
  2. Bu `device_id`'nin kullandığı **eski IP + mevcut yeni IP + bundan sonra geleceği her yeni IP** Google Ads API üzerinden **`/32`** olarak **anında (≤ 5 dk)** engellenir.
  3. Aynı cihaz **`540 Gün Şüpheli Tıklayıcılar`** kitle hariç tutma etiketini tetikler (Madde 9.7 — IP değişse bile Google reklam sunumunu durdurur!).

**9.2.3 — Tekrarlı IP Eşiği (Cihaz Değişse Bile):**
| Olay | Eşik | Aksiyon |
|---|---|---|
| Aynı IP, dönüşümsüz (`tel_clicked = false`) | 24 saatte **≥ 2** farklı `gclid` | `/32` anında IP blok + Kitle işaretleme |
| Aynı IP, dönüşümsüz | 7 günde **≥ 3** farklı `gclid` | `/32` IP blok |
| Bilinen headless/bot sinyali (`webdriver=true`, 0 ms dwell, geçersiz UA) | **1** tıklama | `/32` (ISP ise) veya `/24` (veri merkezi ise) anında blok |
| Rakip ofis/şahıs teyitli IP (çağrı/saha kanıtlı) | **1** tıklama | **Kalıcı (Pinned) `/32` blok** — FIFO rotasyonundan muaf |

## Madde 9.3 — Sabit Hat / Wi-Fi / ADSL / Fiber ISP Politikası & Dönüşüm Koruma Kalkanı `[SAHA]`

**9.3.1 — Saha Gerçeği:** Yolda kalan sürücülerin **%95+'ı mobil şebeke (4.5G/5G — Turkcell, Vodafone TR, Türk Telekom Mobil ASN'leri)** üzerinden arama yapar. Sabit hat / ADSL / fiber ISP'lerden (Türk Telekom Sabit, Superonline Fiber, Kablonet, TurkNet vb.) gelen çekici tıklamalarının büyük kısmı rakip ofisler, evden fiyat araştıranlar veya botlardır.

**9.3.2 — Sabit ISP (Ev/Ofis Wi-Fi) 2 Aşamalı Sert Kuralı:**
- Yolda kalan sürücü mobil veridedir; sabit hat / ADSL / fiber Wi-Fi (`FIXED_WIFI`) üzerinden gelen reklam tıklamaları çekici sektöründe %90+ rakip ofis / fiyat kontrolüdür.
- **1. Tıklama (`FIXED_WIFI`):** Anında **Katman 2** uygulanır → **tüm bağlı hesaplarda kalıcı IP ban** + **tüm bağlı hesaplarda 30 Gün Tarayıcı Kilidi (`ads_guard_tier2_30d`)**.
- **90 Gün İçinde 2. Tıklama (Aynı Sabit Wi-Fi — Aynı VEYA Farklı Cihazdan):** Anında **Katman 3 (Çelik Kasa)** uygulanır → **540 Gün Tarayıcı Kilidi (`ads_guard_tier3_540d`)** + **tüm bağlı hesaplarda kalıcı IP ban** (`auto-unban` kapalı).

**9.3.3 — `tel:` Dönüşüm Koruma Kalkanı & 3 Kırmızı Çizgi (WhatsApp/Form Dokunulmazlık İptali):**
- **Yalnızca `tel:` (Telefon Araması) dokunulmazlık verir:** Siteye girip (1 saniyede bile olsa) `Hemen Ara` (`tel:`) butonuna basan müşterinin hızlı kaçış sayacı anında iptal edilir (`leaveSent = true`) ve **Katman 0 (Gerçek Müşteri)** olarak korunur; hat düşmesi ihtimaline karşı **10 dakika içinde** 2. kez tıklayıp tekrar `tel:` basması da korunur.
- **WhatsApp & Form kuralı:** WhatsApp veya teklif formuna basmak sahte `<3 sn` hızlı kaçış sayılmasını engeller (`leaveSent = true`), **ANCAK dokunulmazlık (`converted`) VERMEZ!** Rakip WhatsApp'a basıp mesaj atmadan çıkıp tekrar reklama tıklarsa normal mükerrer tıklama sayılır ve banlanır.
- **`tel:` Dokunulmazlığının 3 Kırmızı Çizgisi (Herhangi biri aşılırsa dokunulmazlık İPTAL → direkt Katman 3 / 540 Gün):**
  1. İlk `tel:` basışından **24 saat geçtikten sonra** tekrar reklama tıklayıp **aramadan** çıkması,
  2. **90 gün içinde toplam ≥ 3 kez** reklama tıklaması *(gerçek müşteri 3. kez Google reklamına tıklamaz)*,
  3. `tel:` basmış olsa bile **uçak modu / ≥ 2 farklı IP** ile tekrar reklama tıklaması.

## Madde 9.4 — Subnet Güvenliği: Türkiye CGNAT Yasası, IPv6 `/64` & Apple iCloud Private Relay Kalkanı `[RESMİ]` + `[SAHA]`

**9.4.1 — CGNAT & IPv6 `/64` Kuralı (TARTIŞMASIZ YASA):**
Türkiye'deki tüm mobil operatörler (Turkcell, Vodafone TR, Türk Telekom Mobil) ve birçok yerel sabit ISP **CGNAT (Carrier-Grade NAT)** kullanır; tek bir IPv4 `/24` bloğunu (256 IP) aynı anda binlerce gerçek sürücü paylaşır.
- **TÜRKİYE MOBİL VE YEREL ISP AĞLARINDA IPv4 `/24` (WILDCARD `x.x.x.*`) BLOKLAMAK KESİNLİKLE YASAKTIR!** IPv4'te yalnızca tekil **`/32`** IP bloklanır (ör. `178.233.152.80/32`).
- **IPv4 `/24` BLOKLAMA YALNIZCA** ASN'i doğrulanmış **veri merkezi, hosting, VPN veya cloud proxy sağlayıcısı** (DigitalOcean, Hetzner, OVH, AWS, Azure, M247, NordVPN/Surfshark vb.) olan IP'lerde aynı `/24` bloğundan ≥ 3 IP görüldüğünde kullanılır.
- **IPv6 `/64` ZORUNLULUĞU:** Mobil cihazlar IPv6 Privacy Extensions ile son 64 biti her bağlantıda değiştirir; tekil **`/128`** IPv6 banlamak etkisizdir ve 500 IP kotasını çöple doldurur. Tüm IPv6 engelleri Google Ads'in resmi desteklediği **`/64` abonelik bloğu** (ör. `2a00:1d34:202f:f300::/64`) olarak uygulanır!
- **CGNAT 5 Saniye Müşteri Koruması:** Mobil bir IP 90 gün içinde **farklı bir cihazda (`deviceId`)** tekrar görülürse, yeni gelen kişi siteye girer girmez **5 saniye içinde `tel:` (`Hemen Ara`)** basarsa gerçek müşteri olarak aklanır (30g listesine atılmaz, IP banı açılır); aramazsa 5. saniyede hem IP ban hem 30g kilidi tüm hesaplara uygulanır.

**9.4.2 — Apple iCloud Private Relay Tuzağı (`[RESMİ]`):**
- iPhone Safari kullanıcılarının önemli bir kısmında **iCloud Private Relay** açıktır; bu trafik **Cloudflare, Akamai veya Fastly** ASN'lerinden çıkış yapar.
- Otomatik fraud sistemleri Cloudflare/Akamai ASN'sini "veri merkezi / VPN" zannedip `/24` bloklarsa, ilçedeki **gerçek iPhone sahibi sürücülerin tamamına yakınını** reklamlardan dışlar!
- **YASA:**
  1. Fraud motoru, Apple'ın resmi çıkış listesini (`https://mask-api.icloud.com/egress-ip-ranges.csv`) **haftalık** indirip önbelleğe alır `[RESMİ]`.
  2. Bu listede yer alan bir IP **ASLA "VPN/Datacenter" olarak sınıflandırılmaz** ve **ASLA `/24` bloklanmaz**; yalnızca kendi `device_id` veya tekrarlı davranış kuralını (Madde 9.2) ihlal ederse tekil `/32` (geçici, 7 gün) + kitle hariç tutma ile işlenir.
  3. Cloudflare/Akamai/Fastly ASN bloklarını toplu engellemek **KESİNLİKLE YASAKTIR**.

## Madde 9.5 — 500 IP Sınırı & Risk-Skorlu FIFO Rotasyon Yasası `[RESMİ]` + `[SAHA]`

**9.5.1 — Google Ads Resmi Limiti:** Kampanya başına maks. **500 IP/aralık** ve hesap düzeyinde maks. **500 IP/aralık** engellenebilir; ikisi birlikte uygulanır `[RESMİ]`.

**9.5.2 — Rotasyon & Kapasite Yasası:**
| Slot Dilimi | Kullanım | Kural |
|---|---|---|
| **Hesap Düzeyi (500 slot)** | **Kalıcı (`Pinned`) bloklar:** teyitli rakip ofis IP'leri, ajans çapraz karalistesi (Madde 9.6), kalıcı veri merkezi `/24` aralıkları | Manuel veya onaylı ortak liste; kolay silinmez |
| **Kampanya Düzeyi (500 slot)** | **Dinamik `/32` bloklar:** mobil CGNAT (uçak modu), geçici şüpheli ISP'ler | **480 slot** eşiğinde otomatik rotasyon devreye girer |

**9.5.3 — 3 Havuzlu Akıllı FIFO Rotasyon Önceliği (500 Kota Dolduğunda Önce Kim Düşer?):**
Otomatik 7 günlük kör mobil IP silme **YAPILMAZ**; bunun yerine 500 IP sınırı dolup yeni saldırgan ekleneceği zaman **3 havuzlu öncelik sırası** uygulanır:
1. **1. Havuz (İlk silinen):** En eski **Katman 1 Mobil IP'ler** *(geçici mobil IP'ler)*.
2. **2. Havuz (Yetmezse):** En eski **Katman 2 Mobil IP'ler** *(kişi zaten 30g tarayıcı listesinde kilitlidir)*.
3. **3. Havuz (En Korumalı / Kalıcı Kasa):** **Katman 3 IP'leri + Sabit Wi-Fi (`FIXED_WIFI`) + VPN/Sunucu (`VPN_DC`) + `/24` ve `/64` blokları** — üstteki mobil havuzlar tamamen tükenmeden bunlara asla dokunulmaz!

## Madde 9.6 — Ajans Çapraz Kalkanı (Çoklu Hesap Ortak Karalistesi) `[SAHA]`

Bir ajans/MCC aynı bölgede veya Türkiye genelinde birden fazla çekici hesabı yönetiyorsa:
1. Hesap A'da **teyitli saldırgan** (`≥ 3` dönüşümsüz tık veya bot veya teyitli rakip) olarak işaretlenen sabit IP / veri merkezi `/24` aralığı, ortak merkezi veritabanına yazılır ve ağdaki diğer tüm çekici hesaplarının **Hesap Düzeyi IP Engelleme** listesine (≤ 15 dk içinde) senkronize edilir.
2. **Dönüşüm Koruma İstisnası:** Ortak karalistede yer alan bir IP, Hesap B'de son 30 günde **doğrulanmış gerçek telefon dönüşümü** üretmişse Hesap B'ye **push edilmez** (yerel `WHITELIST` daima ortak karalisteden üstündür!).
3. Mobil CGNAT `/32` IP'leri ortak karalisteye yalnızca **24 saat TTL** ile dağıtılır (çapraz yanlış pozitif riskini sıfırlamak için).

## Madde 9.7 — Kitle Hariç Tutma (`Audience Exclusions`) — IP Değişse Bile Bloklayan Kalkan `[RESMİ]` + `[SAHA]`

**9.7.1 — Güncel Eşik Gerçeği:** Google Ads, Arama Ağı (Search Network) veri segmentleri ("Verileriniz / Your data segments") için minimum aktif kullanıcı eşiğini **1.000'den 100 aktif kullanıcıya (son 30 gün)** indirmiştir `[RESMİ]`. (Eski kılavuzlardaki 1.000 eşiği artık alt sınır değildir; ancak listeler 100 kullanıcıda aktifleşir, 1.000+ kullanıcıda en yüksek kapsama ulaşır.)

**9.7.2 — Zorunlu 2 Standart Hariç Tutma Kitlesi (Tüm Hesaplarda Ortak Havuz Etiketiyle):**
| Kitle Adı | Olay Kuralı (`event`) | Üyelik Süresi | Uygulama |
|---|---|---|---|
| **`Ads Guard — Katman 2 (30 Gün Hariç Tutma)`** | `event = "ads_guard_tier2_30d"` | **30 gün** | Tüm arama kampanyalarında **Hariç Tutma (`Exclusion`)** — 30 gün uslu duran otomatik düşer |
| **`Ads Guard — Katman 3 (540 Gün Çelik Kasa)`** | `event = "ads_guard_tier3_540d"` *(+ geriye dönük `suspected_click_fraud`, `bot_detected`, `bot_trap_triggered`)* | **540 gün** (1,5 yıl) | Tüm arama kampanyalarında **Hariç Tutma (`Exclusion`)** — kurtuluş YOK |

**9.7.3 — Ortak Havuz Etiketi (`Multi-Tag Broadcast`) & 100 Kişi Eşiğini Hızlı Aşma Yasası:**
- Rakip uçak modunu açıp kapattığında IP değişir; ancak telefonundaki Google hesabı / Chrome oturumu çoğunlukla aynı kalır. Kitle hariç tutma, **IP'den bağımsız** olarak reklamın o cihaza gösterilmemesini sağlar.
- **ZORUNLU ÇOKLU HESAP YAYINI & ÖN YÜKLEME (`Multi-AW Preload`):** `guard.js`, ücretli reklam tıklaması (`gclid` / `gbraid` / `wbraid` / `utm_medium=cpc`) algıladığı an **yönetilen TÜM çekici hesaplarının `AW-` etiket script'lerini (`https://www.googletagmanager.com/gtag/js?id=AW-...`) sayfaya önceden yükleyip `gtag('config', aw, { send_page_view: false })` ile başlatmak zorundadır** *(tek sitenin mevcut `G-`/`AW-` etiketiyle yetinilmez — aksi halde hızlı çıkışlarda diğer hesapların `AW-` kitle sinyalleri düşer)*. Bir saldırgan Katman 2 (`30g`) veya Katman 3 (`540g`) olarak yakalandığında *(çıkış `leave` olayındaki `keepalive fetch` yanıtı dahil)*, olay **yönetilen TÜM `AW-` etiketlerine aynı anda** ateşlenir (`send_to: 'AW-...'`). Böylece:
  1. Bir hesapta yakalanan rakip, diğer hesapların reklamını henüz aratmadan **tüm hesapların 30g/540g listelerine ortak girer**,
  2. `100 aktif kullanıcı` barajı tek hesap yerine **tüm sitelerin toplam yakaladığı saldırganlarla 3–5 kat hızlı** aşılır,
  3. Panel, Google Ads kitle ilerleme çubuğunda Arama Ağı (`size_for_search`) yanında Görüntülü (`size_for_display`) sayısını da gösterir *(Google Ads Arama Ağı gizlilik yuvarlaması nedeniyle farklı hesaplarda geçici eşik farkı oluşabileceği bilinmelidir)*.

## Madde 9.10 — Standart 3 Katmanlı Ortak Savunma Mimarisi (Tüm Hesaplarda Zorunlu) `[SAHA]`

Kurulacak **her yeni çekici Google Ads hesabı** aşağıdaki 3 Katmanlı Ortak Savunma Mimarisi ile ayağa kaldırılmak zorundadır. **Sabıka hafızası hem sunucuda (KV) hem tarayıcıda (`localStorage + IndexedDB`) `90 GÜN`** olarak tutulur.

| Katman | Mekanizma (Silah) | Kim Girer? | Kapsam | Kurtuluş |
|---|---|---|---|---|
| **🟢 Katman 0 (Masum Müşteri)** | 0 ceza | `tel:` basanlar (1 sn'de bile olsa `leaveSent=true`), 10 dk içi 2. `tel:`, F5 yenileme, mobil+bölge içi 1. normal (`≥3 sn`) ziyaret | — | Zaten müşteri |
| **🟡 Katman 1 (Dış — Anlık IP)** | **Sadece Ortak IP Ban** (IPv4 `/32`, IPv6 `/64`) — tarayıcıya 30g/540g yazılmaz | • **1. tıklamada `<3 sn` aramasız hızlı kaçış** (`0` kaydırma, `0` dokunma — **bölge içi dahil!**)<br>• Hesabın kendi **Saldırı Modu**'nda uzak şehir tek tıklama | **Tüm bağlı hesaplar** | Mobil IP değişince / 500 kota 1. havuzdan düşünce kurtulur; 90g'de sabıka silinir |
| **🟠 Katman 2 (Orta — 30 Gün)** | **Tüm Hesaplarda 30g Tarayıcı (`ads_guard_tier2_30d`) + Ortak IP Ban** | • **90 gün içinde 2. kez aramasız tıklama** *(aynı cihaz veya aynı IP; mobil farklı cihazda 5 sn `tel:` koruması)*<br>• **Sabit Wi-Fi (`FIXED_WIFI`) 1. tıklama**<br>• 2 saatte farklı sayfa/kelime gezme (`cross-hop`)<br>• Katman 1'deyken aynı IP ile tekrar aramasız tıklama | **Tüm bağlı hesaplar** | 30 gün uslu durursa listeden düşer (31.–90. gün tekrar saldırırsa direkt **Katman 3**; 90g uslu durursa temizlenir) |
| **🔴 Katman 3 (İç — 540 Gün Çelik Kasa)** | **Tüm Hesaplarda 540g Tarayıcı (`ads_guard_tier3_540d`) + Kalıcı Ortak IP Ban (3. havuz, silinmez)** | • **Bot / Headless / Honeypot / VPN / Yurt Dışı IP** (1. tık)<br>• **Uçak Modu / ≥ 2 farklı IP** (`deviceId` bazlı, 2. tık)<br>• **Aynı Sabit Wi-Fi'dan 90 gün içinde 2. tıklama** (aynı **veya farklı** cihaz!)<br>• **1 saat içinde 2 farklı hesabına aramasız tıklama** (hesaplar arası gezinti)<br>• **90 gün içinde 3. aramasız tıklama**<br>• **`tel:` Suistimali** (3 kırmızı çizgi, Madde 9.3.3)<br>• Katman 2'deyken tekrar saldıranlar | **Tüm bağlı hesaplar** | **KURTULAMAZ (540 gün / 1,5 yıl kilitli; `auto-unban` KAPALI)** |

**9.10.1 — Saldırı Modu (`Attack Mode`) İzolasyon Kuralı:**
- IP banları, 30g ve 540g listeleri tüm hesaplarda **ORTAK** çalışır; **ANCAK Saldırı Modu (`15 dk'da 3+ şüpheli tıklama → 1 saat boyunca eşik 60 → 45`) her hesapta AYRI AYRI (bağımsız)** çalışır. Bir hesaptaki geçici yoğunluk diğer hesabın hassasiyet eşiğini gereksiz düşürmez.

**9.10.2 — Zaten Banlı IP'de Katman Yükseltme Zorunluluğu:**
- Bir IP daha önce banlanmış (`ipRec.banned == true`) olsa dahi, 90 gün içinde yeni bir vukuatla daha üst katmana (`Katman 1 → 2` veya `Katman 2 → 3`, ör. aynı Sabit Wi-Fi'dan 2. cihaz!) ulaşırsa yükseltme işlemi **kesinlikle çalıştırılır**, tarayıcıya yeni katman (`tier: 3`) dönülür ve 540g etiketi ateşlenir.

**9.10.3 — İlk 100 Kişi Dolana Kadar Koruma:**
- 30g/540g kitleleri `100` aktif kullanıcıya ulaşana kadar tüm korumayı **(1) 0-beklemeli Ortak Anlık IPv4/IPv6 `/64` Ban**, **(2) Uçak Modu Zincirleme Yeni IP Banlama**, **(3) Ortak Havuz Etiketi (`Multi-AW Preload + Broadcast`) ile 100 barajını çoklu hesapla 3–5x hızlı doldurma** ve **(4) Hesap Bazlı Saldırı Modu** sağlar.

**9.10.4 — Panel Şeffaflık & Tek Gerçek Sebep Standardı:**
- Ads Guard panelinde her banlı/izlenen IP için **uzun birleşik metinler yerine en yüksek öncelikli tek gerçek sebep** gösterilir (`Normal Ziyaret (90g İzleme)` gibi eski temiz kayıt etiketleri banlı kayıtlara karışamaz; `leave`-only kayıtlarda tık sayısı `0x` değil en az `1x` görünür).
- **Uçak Modu / Çoklu IP kanıtı:** Aynı cihaz (`deviceId`) birden fazla IP ile yakalandığında, sebep satırının hemen altında **cihazın ilk girdiği IP ve kesin tarih/saati** (`İlk cihaz IP: <IP> (GG/AA SS:DD)`) görünür.
- **Mükerrer Tıklama (`2+` tık) kanıtı:** Aynı IP `2+` kez tıkladığında, sebep satırının hemen altında **ilk tıklama ve son tıklama zamanı** (`İlk tık: GG/AA SS:DD · Son: GG/AA SS:DD`) görünür.

## Madde 9.8 — Geçersiz Tıklama İade Protokolü (`Click Quality Investigation`) `[RESMİ]`

**9.8.1 — Kesin Süre Sınırı:** Google Ads Tıklama Kalitesi İnceleme Formu yalnızca **son 60 gün** içindeki tıklamaları kabul eder; 61. gün otomatik reddedilir `[RESMİ]`. Şüpheli saldırı dönemleri **14–30 günlük paketler** halinde en geç **45. gün** gönderilir.

**9.8.2 — Faturalandırılmış `GCLID` Çapraz Doğrulaması (ZORUNLU):**
Sunucu logundaki her sahte tıklamayı körü körüne göndermek formun reddedilmesine yol açar (Google bunların bir kısmını zaten gerçek zamanlı filtreleyip faturalandırmamış olabilir).
1. Google Ads API **`click_view`** kaynağından saldırı günleri **tek tek gün bazında** (Madde 11.1 Sorgu #7 — tek gün zorunluluğu, maks. 90 gün geriye dönük `[RESMİ]`) çekilir.
2. Sunucu logundaki şüpheli `gclid` listesi, API `click_view` içinde **gerçekten mevcut ve faturalandırılmış (`metrics.clicks > 0`)** olanlarla kesiştirilir.
3. Google'a **YALNIZCA bu kesişimdeki faturalandırılmış sahte `GCLID` kayıtları** gönderilir!

**9.8.3 — Zorunlu Kanıt Paketi (CSV/XLSX eki):**
- 10 haneli Müşteri Kimliği (`CID`), kesin tarih aralığı, etkilenen kampanya / reklam grubu / anahtar kelime adları.
- Tablo sütunları: `timestamp_tr (+03:00)`, `gclid`, `ip_address`, `asn_isp`, `user_agent`, `device_id_hash`, `landing_url`, `dwell_ms`, `repeat_count_24h`, `fraud_reason`.
- Kısa, duygusuz, veriye dayalı açıklama (İngilizce + Türkçe özet).

**9.8.4 — İade Takibi:** Google nakit kart iadesi yapmaz; onaylanan tutar **`Faturalandırma > İşlemler (Billing > Transactions)`** altında **`Geçersiz etkinlik (Invalid activity)` kredisi** olarak yansır `[RESMİ]`. Her ay sonunda alınan krediler `CHANGELOG`'a işlenir.

## Madde 9.9 — Acil Saldırı (Bütçe Tüketme) Anında Müdahale Protokolü

**Tetikleyici (herhangi biri gerçekleşirse KIRMIZI ALARM):**
- Normal günlük bütçenin **%50'si ≤ 2 saat** içinde harcandı **ve** telefon araması **0–1**.
- 1 saat içinde aynı ilçede **≥ 8 tıklama**, `tel_click == 0`, ortalama `dwell_ms < 4.000 ms`.
- Aynı `device_id` 1 saat içinde **≥ 3 farklı IP'den** geldi.

**Anında Aksiyon (≤ 15 dakika içinde):**
1. Saldıran tüm IP'ler (`/32` veya datacenter ise `/24`) API ile anında engellenir.
2. Saldırı saatlerinde sabit hat/ADSL/fiber ISP geçici sıkı kuralı (Madde 9.3.2 #3) aktif edilir.
3. Günlük bütçe **%40 geçici kısılır** (bütçe tamamen erimesin) — saldırı dinince (2–4 saat sonra) eski değerine döndürülür.
4. Saldırı logları `click_view` ile ertesi gün eşleştirilip İade Protokolü (Madde 9.8) paketine alınır.

---

# BÖLÜM 10 — OTOMASYON, AI TUZAKLARI, KİTLELER & DEMOGRAFİ KALKANI (2025–2026)

## Madde 10.1 — Otomatik Uygulanan Öneriler (`Auto-Apply Recommendations`) = `%100 KAPALI` `[RESMİ]`

**10.1.1 — YASA:** Her çekici hesabında `Öneriler > Otomatik uygulama (Recommendations > Auto-apply > Manage)` altındaki **TÜM kutucuklar (`Reklamlarınızı koruyun / Maintain your ads` ve `İşletmenizi büyütün / Grow your business`) %100 İŞARETSİZ (KAPALI)** bırakılır. Tek bir istisna bile **YASAKTIR**.

**10.1.2 — Kapatıldığı Tek Tek Doğrulanacak Kategoriler:**
- **Teklif Verme & Bütçe:** Teklif stratejinizi değiştirin (`Change your bid strategy`), Hedef EBM/ROAS'ı ayarlayın (`Adjust your target CPA/ROAS`), Bütçeyi artırın.
- **Anahtar Kelimeler & Hedefleme:** Yeni anahtar kelimeler ekleyin (`Add new keywords`), Geniş eşlemeli anahtar kelimeler kullanın (`Use broad match keywords`), Çakışan negatif anahtar kelimeleri kaldırın (`Remove conflicting negative keywords`), Gereksiz anahtar kelimeleri kaldırın (`Remove redundant keywords`), Hedefleme genişletme / kitle genişletme, Arama Ağı İş Ortaklarını dahil edin (`Expand reach with Google Search Partners`).
- **Reklamlar & Öğeler:** Optimize edilmiş reklam rotasyonunu kullanın (biz bunu manuel belirleriz), Duyarlı arama reklamlarını iyileştirin, Dinamik/otomatik öğeleri etkinleştirin.
- **Ölçüm:** Dönüşüm izlemeyi yükseltin / otomatik dönüşüm hedefleri.

**10.1.3 — `Geçmiş (History)` Sekmesi Denetimi:** Mevcut bir hesap devralındığında ve her ayın 1'inde `Otomatik uygulama > Geçmiş (History)` sekmesi kontrol edilir; Google tarafından otomatik yapılmış herhangi bir değişiklik varsa **anında geri alınır**.

## Madde 10.2 — `AI Max for Search` (2025–2026) & Otomatik Oluşturulan Öğeler Kalkanı `[RESMİ]`

**10.2.1 — Risk Analizi:** 2025–2026'da standart Arama kampanyalarına eklenen **`AI Max for Search`** paketi 3 bileşenden oluşur ve **üçü de çekici sektöründe hesabı bozar**:
1. **`Arama terimi eşleştirme (Search term matching)`:** Geniş eşleme + kelimesiz eşleştirme ile coğrafi ve niyet sınırlarını delip alakasız sorgulara harcama yapar.
2. **`Metin özelleştirme (Text customization)`** *(eski adıyla Otomatik Oluşturulan Öğeler / ACA)*: AI'ın kafasına göre ürettiği başlık/açıklamalar pinli ilçe yapısını bozar, "uygun fiyat" veya gerçeğe aykırı süre vaatleri üretebilir.
3. **`Nihai URL genişletme (Final URL expansion)`:** Gebze tıklamasını "Hakkımızda", "Blog" veya "Tuzla Çekici" sayfasına yönlendirip alaka ve dönüşümü parçalar.

**10.2.2 — KESİN YASA (UI + API Çift Kilit):**
- **UI (Her Kampanya):** `Kampanya Ayarları > AI Max` → **"Kampanyanızı AI Max ile optimize edin" = KAPALI (OFF)**. Alt kutucukların tamamı (`Arama terimi eşleştirme`, `Metin özelleştirme`, `Nihai URL genişletme`) **İŞARETSİZ**.
- **API (Her Kampanya — Programatik Zorunlu Ayar `[RESMİ]`):**
  - `campaign.ai_max_setting.enable_ai_max = False`
  - `campaign.asset_automation_settings`:
    - `TEXT_ASSET_AUTOMATION` → `OPTED_OUT`
    - `FINAL_URL_EXPANSION_TEXT_ASSET_AUTOMATION` → `OPTED_OUT`
- **Hesap Düzeyi Otomatik Öğeler (`Account-level automated assets` — UI-ONLY `[RESMİ]`):**
  - Yol: `Reklamlar ve öğeler > Öğeler > Daha fazla (...) > Hesap düzeyinde otomatik öğeler > Gelişmiş ayarlar` → **TÜMÜ KAPALI** (Dinamik site bağlantıları, dinamik açıklama metinleri, dinamik ek açıklamalı snippet'ler, otomatik satıcı derecelendirmeleri hariç değil — hepsi kapalı; sadece doğrulanmış kendi manuel öğelerimiz yayınlanır; Dinamik resimler kesinlikle KAPALI).
  - *Not:* API'de global kapatma anahtarı (`CustomerAssetSetting`) **yoktur** `[RESMİ]`; bu yüzden UI'dan kapatılır ve haftalık API denetiminde `asset.source = 'AUTOMATICALLY_CREATED'` taraması yapılıp çıkan varsa anında `PAUSED/REMOVED` edilir.

## Madde 10.3 — Kitleler (`Audiences`) Yasası `[SAHA]`

**10.3.1 — Mod:** Tüm kitleler **YALNIZCA `Gözlem (Observation)`** modunda eklenir. **`Hedefleme (Targeting)` moduna almak KESİNLİKLE YASAKTIR** (KL-23 — acil sürücülerin büyük kısmını siler).

**10.3.2 — Gözlem İçin Eklenecek Kitleler (Veri Toplama & Raporlama):**
- Pazar İçi (`In-Market`): `Otomobil Tamiri ve Bakımı`, `Otomotiv Parçaları ve Aksesuarları`, `Otomobil Sigortası`, `Motorlu Araçlar`
- Verileriniz (`Your data`): `Tüm Ziyaretçiler (30 Gün)`, `tel_click Dönüşenler (90 Gün)` (gözlem amaçlı; hariç tutulanlar Madde 9.7'de)

**10.3.3 — Teklif Düzenlemesi:** Gözlem kitlelerinde ilk 60 gün teklif düzenlemesi `%0` bırakılır. (Akıllı Teklifte zaten kitle teklif düzenlemesi yoksayılır, Google sinyali otomatik kullanır.)

## Madde 10.4 — Demografi (`Yaş / Cinsiyet / Hane Geliri`) Yasası `[SAHA]`

**10.4.1 — `Bilinmiyor (Unknown)` Dokunulmazlığı:**
- `Yaş > Bilinmiyor`, `Cinsiyet > Bilinmiyor` ve `Hane Geliri > Bilinmiyor` gruplarını hariç tutmak **KESİNLİKLE YASAKTIR** (KL-22). Mobil gizlilik, oturumsuz arama ve iOS kısıtları nedeniyle gerçek çekici sürücülerinin **%35–55'i** "Bilinmiyor" grubunda yer alır.

**10.4.2 — Yaş Grupları Kademeli Karar Eşikleri:**
| Yaş Grubu | Başlangıç Durumu | Hariç Tutma Eşiği (Sadece Veriye Dayalı) |
|---|---|---|
| `18–24` | **AÇIK** (genç sürücüler de yolda kalır) | Son 60–90 günde **≥ 30 tıklama** + **≥ 2 × Hedef EBM harcama** + **0 dönüşüm** (veya EBM'si hesap ortalamasının **≥ 2,5×**'i) → **Hariç tut** |
| `25–34`, `35–44`, `45–54`, `55–64` | **AÇIK** (çekirdek sürücü kitlesi) | Asla otomatik kapatılmaz |
| `65+` | **AÇIK** | Sadece ≥ 30 tıklama + 0 dönüşüm kanıtıyla değerlendirilir |
| `Bilinmiyor` | **AÇIK (KİLİTLİ)** | **ASLA KAPATILMAZ** |

**10.4.3 — Cinsiyet & Hane Geliri:** Türkiye'de Hane Geliri demografisi Google Ads'te desteklenmez (desteklenmeyen ülkede dokunulmaz). Cinsiyet (`Erkek / Kadın / Bilinmiyor`) her zaman **%100 AÇIK** kalır — her iki cinsiyet de sürücüdür.

---

# BÖLÜM 11 — GOOGLE ADS API / GAQL / MCP DENETİM STANDARTLARI (AI AGENT'LAR İÇİN)

> **Kural 11.0:** Bir AI agent (veya otomasyon scripti) bir Google Ads hesabına bağlandığında, **tek bir `mutate` (yazma) çağrısı yapmadan önce** Madde 11.1'deki salt okunur GAQL denetim paketini çalıştırmak ve çıktıyı Anayasa kurallarıyla karşılaştırmak **ZORUNDADIR**.

## Madde 11.1 — Salt Okunur Denetim Öncesi Zorunlu 8 GAQL Sorgusu

### Sorgu #1 — Kampanya Ayarları, Ağlar, Konum Seçeneği, Teklif & AI Max Denetimi
```sql
SELECT
  campaign.id,
  campaign.name,
  campaign.status,
  campaign.advertising_channel_type,
  campaign.bidding_strategy_type,
  campaign.bidding_strategy,
  campaign.campaign_budget,
  campaign_budget.amount_micros,
  campaign.network_settings.target_google_search,
  campaign.network_settings.target_search_network,
  campaign.network_settings.target_content_network,
  campaign.geo_target_type_setting.positive_geo_target_type,
  campaign.geo_target_type_setting.negative_geo_target_type,
  campaign.keyword_match_type,
  campaign.ai_max_setting.enable_ai_max,
  campaign.asset_automation_settings
FROM campaign
WHERE campaign.status != 'REMOVED'
```
*Kontrol:* `target_search_network = FALSE`, `target_content_network = FALSE`, `positive_geo_target_type = PRESENCE`, `negative_geo_target_type = PRESENCE`, `enable_ai_max = FALSE`, `TEXT_ASSET_AUTOMATION` ve `FINAL_URL_EXPANSION_TEXT_ASSET_AUTOMATION = OPTED_OUT`, `keyword_match_type != BROAD`. *(Not: API sürümüne göre `ai_max_setting` / `keyword_match_type` alan adı desteklenmiyorsa yalnızca desteklenen sütunlarla çalıştırılır.)*

### Sorgu #2 — Gösterim Payı (`Abs. Top IS`, `Lost IS`) ve Performans (Son 14 Gün)
```sql
SELECT
  campaign.id,
  campaign.name,
  metrics.impressions,
  metrics.clicks,
  metrics.ctr,
  metrics.average_cpc,
  metrics.cost_micros,
  metrics.conversions,
  metrics.cost_per_conversion,
  metrics.search_absolute_top_impression_share,
  metrics.search_top_impression_share,
  metrics.search_rank_lost_impression_share,
  metrics.search_budget_lost_impression_share,
  metrics.search_rank_lost_absolute_top_impression_share,
  metrics.absolute_top_impression_percentage,
  metrics.top_impression_percentage,
  metrics.phone_calls,
  metrics.phone_impressions
FROM campaign
WHERE campaign.status = 'ENABLED'
  AND segments.date DURING LAST_14_DAYS
```

### Sorgu #3 — Cihaz, Zaman Planı, Konum, Dil ve IP Kriterleri Denetimi
```sql
SELECT
  campaign.id,
  campaign.name,
  campaign_criterion.type,
  campaign_criterion.negative,
  campaign_criterion.bid_modifier,
  campaign_criterion.device.type,
  campaign_criterion.location.geo_target_constant,
  campaign_criterion.proximity.radius,
  campaign_criterion.proximity.radius_units,
  campaign_criterion.ad_schedule.day_of_week,
  campaign_criterion.ad_schedule.start_hour,
  campaign_criterion.ad_schedule.end_hour,
  campaign_criterion.language.language_constant,
  campaign_criterion.ip_block.ip_address
FROM campaign_criterion
WHERE campaign.status = 'ENABLED'
```
*Kontrol:* `DESKTOP` ve `TABLET` `bid_modifier = 0.0` (`-%100`), `IP_BLOCK` sayısı ≤ 480, hiçbir Türkiye mobil IP'sinde `/24` wildcard (`*`) yok!

### Sorgu #4 — Arama Terimleri & Eşleşme Kaynağı (Son 7 Gün)
```sql
SELECT
  campaign.name,
  ad_group.name,
  search_term_view.search_term,
  search_term_view.status,
  segments.keyword.info.text,
  segments.keyword.info.match_type,
  metrics.impressions,
  metrics.clicks,
  metrics.cost_micros,
  metrics.conversions
FROM search_term_view
WHERE segments.date DURING LAST_7_DAYS
ORDER BY metrics.cost_micros DESC
```
*Uyarı `[RESMİ]`:* `ai_max_search_term_ad_combination_view` ile `search_term_view` metrikleri **asla toplanmaz** (çift sayım!).

### Sorgu #5 — Dönüşüm Eylemleri Mimarisi Denetimi
```sql
SELECT
  conversion_action.id,
  conversion_action.name,
  conversion_action.type,
  conversion_action.category,
  conversion_action.status,
  conversion_action.primary_for_goal,
  conversion_action.counting_type,
  conversion_action.click_through_lookback_window_days,
  conversion_action.phone_call_duration_seconds,
  conversion_action.attribution_model_settings.attribution_model
FROM conversion_action
WHERE conversion_action.status != 'REMOVED'
```
*Kontrol:* `primary_for_goal = TRUE` olanlar **yalnızca** telefon araması / OCT gerçek arama; `counting_type = ONE_PER_CLICK`; `click_through_lookback_window_days = 7`; WhatsApp/form `primary_for_goal = FALSE`.

### Sorgu #6 — RSA, Öğeler (`Assets`) ve Politika Onay Durumları
```sql
SELECT
  campaign.name,
  ad_group.name,
  ad_group_ad.ad.id,
  ad_group_ad.ad.type,
  ad_group_ad.status,
  ad_group_ad.ad_strength,
  ad_group_ad.policy_summary.approval_status,
  ad_group_ad.policy_summary.policy_topic_entries,
  ad_group_ad.ad.responsive_search_ad.headlines,
  ad_group_ad.ad.responsive_search_ad.descriptions
FROM ad_group_ad
WHERE campaign.status = 'ENABLED'
  AND ad_group_ad.status != 'REMOVED'
```
*(Ek olarak `campaign_asset` ve `customer_asset` sorgulanır: `asset.source = 'AUTOMATICALLY_CREATED'` var mı, `policy_summary.approval_status != 'APPROVED'` olan öğe var mı, `CALL`, `SITELINK`, `CALLOUT`, `STRUCTURED_SNIPPET`, `BUSINESS_NAME`, `BUSINESS_LOGO` tam mı?)*

### Sorgu #7 — `click_view` (Tek Günlük Faturalandırılmış `GCLID` & Konum Denetimi)
```sql
SELECT
  click_view.gclid,
  campaign.id,
  ad_group.id,
  click_view.ad_group_ad,
  click_view.keyword_info.text,
  click_view.location_of_presence.city,
  click_view.location_of_presence.most_specific,
  segments.device,
  segments.click_type,
  metrics.clicks
FROM click_view
WHERE segments.date = 'YYYY-MM-DD'
```
*API Sınırı `[RESMİ]`:* `click_view` **yalnızca tek bir gün** (`segments.date = '...'` veya `DURING YESTERDAY`) sorgulanabilir ve geriye dönük **maks. 90 gün** saklanır. Çok günlük analiz için gün gün döngü yapılır.

### Sorgu #8 — `change_event` (Son 14 Gün Değişiklik & İzinsiz Müdahale Denetimi)
```sql
SELECT
  change_event.change_date_time,
  change_event.user_email,
  change_event.client_type,
  change_event.change_resource_type,
  change_event.resource_change_operation,
  change_event.changed_fields
FROM change_event
WHERE change_event.change_date_time >= 'YYYY-MM-DD 00:00:00'
ORDER BY change_event.change_date_time DESC
LIMIT 200
```
*Amaç:* Google Auto-Apply (`client_type` / sistem değişiklikleri) veya yetkisiz UI müdahalesi olup olmadığını yakalamak.

## Madde 11.2 — API ile Yapılamayan / Mutlaka UI'dan Doğrulanması Gereken `UI-ONLY` Matrisi `[RESMİ]`

Bir AI agent aşağıdaki ayarları **"API ile yaptım/doğruladım"** diye raporlayamaz; mutlaka insan operatörün UI'dan doğrulaması ve ekran görüntüsü/onay kaydı bırakması **ZORUNLUDUR**:

| # | Ayar / İşlem | Neden UI-Only? | UI Yolu |
|---|---|---|---|
| 1 | **Tıkla ve Ara / Çağrı Reklamları Ek Hizmet Şartları (`Call Ads Supplemental Terms`)** | Hukuki onay akışı API'de yok; onaylanmazsa çağrı raporlama/dönüşüm 0 kalabilir | `Yönetici > Hesap ayarları > Çağrı raporlama` veya Telefon Öğesi oluşturma |
| 2 | **Otomatik Uygulanan Öneriler (`Auto-Apply Recommendations`) Global Kapatma** | Tüm kutucukların kalıcı kapatılması ve `Geçmiş (History)` incelemesi UI'da yönetilir | `Kampanyalar > Öneriler > Otomatik uygulama > Yönet` |
| 3 | **Hesap Düzeyi Otomatik Oluşturulan Öğeler (`Account-level Automated Assets`) Global Kapatma** | `CustomerAssetSetting` API'de yoktur `[RESMİ]` (API sadece oluşanı sonradan duraklatabilir) | `Öğeler > Daha fazla (...) > Hesap düzeyinde otomatik öğeler > Gelişmiş ayarlar` |
| 4 | **Reklamveren Doğrulaması & İşletme Operasyonları Doğrulaması & Marka Doğrulaması** | Belge yükleme ve kimlik doğrulama sadece UI | `Faturalandırma > Reklamveren doğrulaması` / `Yönetici > Hesap` |
| 5 | **Türkiye GFN / Çağrı Raporlama & 20 sn Eşiği Fiili Aktiflik Kontrolü** | API `phone_call_duration_seconds = 20` kabul etse bile ülkede GFN yoksa fiilen çalışmaz (Madde 4.2) | `Hedefler > Dönüşümler > Özet` + `Yönetici > Hesap ayarları` |
| 6 | **Geçersiz Tıklama İade Başvurusu (`Click Quality Investigation Form`)** | Resmi destek formu sadece web UI + dosya ekleme | Google Ads Yardım > Geçersiz Tıklama İnceleme Formu |
| 7 | **Ödeme Profili Hijyeni, Kart/Unvan Eşleşmesi & Geçersiz Etkinlik Kredileri** | Ödeme profili yönetimi UI-only | `Faturalandırma > Ayarlar / İşlemler` |
| 8 | **Google Business Profile (GBP) Bağlantısı ve Doğrulama** | OAuth/sahiplik onayı UI gerektirir | `Araçlar > Veri Yöneticisi / Bağlı hesaplar` |

## Madde 11.3 — AI Agent API Yazma Güvenliği Protokolü

1. **Önce Yedek (`Snapshot`):** Toplu `mutate` öncesi hedef kaynakların JSON yedeği `backups/<cid>_<YYYYMMDD_HHMM>.json` dosyasına yazılır.
2. **Önce `validate_only = True`:** Büyük değişiklikler (≥ 5 operasyon: teklif, bütçe, reklam, negatif, IP) önce `validate_only=True` ile doğrulanır, sıfır hata alınınca uygulanır.
3. **Bütçe / Teklif Sert Sınırı (Guardrail):** Bir AI agent, insan onayı olmadan tek seferde günlük bütçeyi **+%20'den fazla artıramaz**, Maks. TBM tavanını **Başabaş TBM'nin (Madde 14.1) üzerine çıkaramaz**, kampanya/reklam **silemez (`REMOVE`)** (yalnızca `PAUSED` yapabilir), `Location = PRESENCE_OR_INTEREST` veya `Broad Match` **açamaz**.
4. **Hata Yutma Yasağı:** `GoogleAdsException` (ör. `AD_CALL` oluşturma veya `phone_call_duration_seconds` hatası) sessizce geçilmez; tam hata kodu loglanır ve operatöre `UI-ONLY` görevi olarak devredilir.
5. **Günlük Kaydı:** Her başarılı yazma işlemi Madde 0.6 formatında `CHANGELOG_<hesap>.md`'ye işlenir.

---

# BÖLÜM 12 — YENİ HESAP BAŞLANGIÇ PROTOKOLÜ & YAYIN ÖNCESİ SIFIR-HATA KAPISI (`LAUNCH GATE`)

## Madde 12.1 — Yeni Hesap Kurulum Sırası (Kesin İş Akışı)

Bir yeni çekici Google Ads hesabı aşağıdaki **10 adımlı sırayı bozmadan** kurulur. Kampanya **Adım 10'a kadar `DURAKLATILDI (PAUSED)`** tutulur:
1. **Brifing & Ekonomi:** Bölüm 0 eksiksiz alınır; Madde 14.1 ile `Başabaş TBM`, `Maks. TBM Tavanı` ve `Hedef EBM` hesaplanır.
2. **Hesap, Ödeme & Doğrulama Hijyeni:** Ödeme profili vergi levhasıyla birebir eşleştirilir; Reklamveren Doğrulaması başlatılır; MCC'ye bağlanır; `Otomatik etiketleme (Auto-tagging)` = AÇIK.
3. **Kilitler Önce Kapatılır:** Tüm `Auto-Apply Recommendations` = KAPALI (UI), `Hesap Düzeyi Otomatik Öğeler` = KAPALI (UI), `Müşteri Edinme` = KAPALI.
4. **Açılış Sayfaları & Ölçüm:** Madde 8.4'teki tüm ilçe sayfaları test edilir (LCP < 1,8 sn, CLS 0,00, ham HTML tel:); `gtag.js` + `beacon` `tel:` etiketi + Consent Mode v2 + GCLID yakalama + fraud scripti kurulur ve Tag Assistant ile doğrulanır.
5. **Dönüşüm Mimarisi:** Telefon dönüşümleri Birincil (`Sayım: Bir`, `7 gün`), WhatsApp/Form İkincil, GFN durumu kontrol edilir (Madde 4.2), Çağrı Ek Hizmet Şartları UI'da onaylanır.
6. **Master Negatif Kalkanı:** NEG_01–NEG_07 paylaşılan listeleri oluşturulur, işletme hizmetleriyle çakışma testi yapılır.
7. **Kampanya İskeleti (`PAUSED`):** Arama Ağı (Search) — Search Partners KAPALI, Display KAPALI, AI Max KAPALI, `Varlık (Presence)` konum, `Tüm diller`, Cihaz: Masaüstü/Tablet `-%100`, Zaman planı (gece nöbetine göre), Faz 1 Teklif Stratejisi + Maks. TBM Tavanı.
8. **STAG Reklam Grupları & Çapraz Negatifler:** İlçe/nokta/niyet grupları, K1–K4 Tam+Sıralı kelimeler, tüm çapraz negatifler, grup başına 1 RSA (15 başlık + 4 açıklama + H1/H2/D1 pinleri + ilçe URL'i).
9. **SERP Kaplama Öğeleri & Fraud Bağlantısı:** Telefon Öğesi, ≥ 6 Site Bağlantısı (2 açıklamalı), 6–8 Açıklama Metni, Ek Açıklamalı Snippet, Konum Öğesi (GBP), İşletme Adı, 1200×1200 Logo; Hesap Düzeyi IP Engelleme'ye bilinen rakip/kendi ofis IP'leri eklenir; kitleler `Gözlem` + hariç tutma listeleri bağlanır.
10. **Launch Gate Denetimi & Yayın:** Madde 12.2'deki **35 maddenin tamamı `PASS`** olduğunda reklamlar/öğeler onaylı hale gelince kampanya **`ETKİN (ENABLED)`** yapılır ve `CHANGELOG` ilk kaydı açılır.

## Madde 12.2 — Yayın Öncesi 35 Maddelik Kesin Denetim Kapısı (`LAUNCH GATE CHECKLIST`)

> **MUTLAK KURAL:** Aşağıdaki 35 maddeden **tek biri bile `FAIL`** ise kampanya **ETKİNLEŞTİRİLEMEZ**. Her kontrol, yanındaki `Doğrulama` kanalından bizzat teyit edilir.

### Grup A — Hesap, Politika & Doğrulama (Madde 2)
- [ ] **LG-01** `[UI]` Brifing Formu (Bölüm 0) tüm `ZORUNLU` alanları eksiksiz dolduruldu ve onaylandı.
- [ ] **LG-02** `[UI+SİTE]` Ödeme profili adı + kart sahibi + vergi levhası + **site footer NAP bilgileri (fiziksel adres/ilçe + telefon + e-posta + aktif KVKK/Gizlilik Politikası linki)** **%100 birebir** ve eksiksiz eşleşiyor.
- [ ] **LG-03** `[UI]` Reklamveren Doğrulaması başlatıldı/tamamlandı; bu işletmeye ait başka askılı hesap yok.
- [ ] **LG-04** `[UI]` `Otomatik etiketleme (Auto-tagging)` = **AÇIK**.
- [ ] **LG-05** `[UI]` `Otomatik Uygulanan Öneriler (Auto-Apply)` tüm kutucuklar **%100 KAPALI** (Madde 10.1).
- [ ] **LG-06** `[UI]` `Hesap Düzeyi Otomatik Oluşturulan Öğeler` global olarak **KAPALI** (Madde 10.2).

### Grup B — Kampanya Ağ, Konum, Cihaz, Dil & AI Kalkanı (Madde 5 & 10)
- [ ] **LG-07** `[API]` Kampanya türü = **Arama (Search)**; `Search Partners` = **KAPALI**; `Display Network` = **KAPALI**.
- [ ] **LG-08** `[API+UI]` `AI Max for Search` = **KAPALI**; `TEXT_ASSET_AUTOMATION` & `FINAL_URL_EXPANSION` = **`OPTED_OUT`**; kampanya düzeyi `Broad Match` = **KAPALI**.
- [ ] **LG-09** `[API]` Konum seçeneği = **`Varlık (Presence)`** (hem Dahil Et hem Hariç Tut); hedef ilçe/yarıçap ≤ 10 km; **hizmet dışı tüm iller (79 il) + karşı yaka + uzak ilçeler Kırmızı (Hariç Tutulan)** ve Mavi hedef/pinlerle **`0` çakışma** (Madde 5.3.6).
- [ ] **LG-10** `[API]` Cihazlar: **Bilgisayar `-%100`**, **Tablet `-%100`**, **Mobil `%0` (AÇIK)**.
- [ ] **LG-11** `[API]` Dil = **`Tüm diller (All languages)`** (veya en az `Türkçe + İngilizce`).
- [ ] **LG-12** `[API]` Zaman planı brifing gece nöbetine uygun (gece operatörü yoksa `00:00–06:00` **KAPALI**); `Müşteri edinme` = **KAPALI**.

### Grup C — Teklif & Bütçe Matematiği (Madde 3 & 14)
- [ ] **LG-13** `[API]` Birim kârlılık hesabından `Başabaş TBM` ve `Maks. TBM Tavanı` hesaplandı; bütçe ≥ `B_min` (Madde 3.2) veya pik saatlere daraltıldı.
- [ ] **LG-14** `[API]` Teklif stratejisi faza uygun (Faz 1: `Hedef Gösterim Payı + Maks. TBM Tavanı` veya `Manuel TBM`; Faz 2: `Portföy Hedef EBM + Maks. TBM Tavanı`). **Tavansız otomatik teklif YOK.**
- [ ] **LG-15** `[API]` Kampanya sayısı `N_kampanya,maks` (Madde 3.2.4) sınırını aşmıyor; çekirdek kampanyada paylaşılan bütçe YOK.

### Grup D — Dönüşüm & Ölçüm (Madde 4)
- [ ] **LG-16** `[API+UI]` Kampanya dönüşüm hedefi **yalnızca** `Telefon araması potansiyel müşterisi`; Birincil = yalnızca telefon araması (**`AD_CALL` [Reklamlardan Sesli Arama — ZORUNLU]** + `tel:` tıklaması). *(API üzerinden `AD_CALL` oluşturulamıyorsa panelden 1 tıkla manuel açılmadan kampanya tam onaylı sayılmaz!)*
- [ ] **LG-17** `[API]` WhatsApp, Form ve GA4 soft olayları **Birincil DEĞİL** (İkincil veya içe aktarılmamış).
- [ ] **LG-18** `[API]` Tüm telefon dönüşümlerinde `Sayım = Bir (One)`, `Pencere = 7 gün`, `İlişkilendirme = Veriye dayalı`.
- [ ] **LG-19** `[UI]` `Çağrı Reklamları Ek Hizmet Şartları` onaylandı; Türkiye GFN fiili durumu test edildi ve kayıt altına alındı (Madde 4.2 — aktifse eşik = **`20 sn`**).
- [ ] **LG-20** `[SİTE]` `gtag.js` + `transport_type: 'beacon'` `tel:` etiketi + Consent Mode v2 + `gclid` yakalama gerçek mobil cihazda & Tag Assistant'ta **PASS**; çift sayım YOK.

### Grup E — Anahtar Kelime & Negatif Kalkan (Madde 5 & 6)
- [ ] **LG-21** `[API]` STAG yapısı kuruldu; grup başına 5–20 kelime; eşleme **sadece `[Tam]` ve `"Sıralı"`** (sıfır Geniş Eşleme).
- [ ] **LG-22** `[API]` NEG_01–NEG_07 paylaşılan negatif listeleri (Türkçe + ASCII + ek varyantlarıyla) kampanyaya bağlandı; sunulan hizmetlerle çakışma (kendi kendini bloklama) **SIFIR**.
- [ ] **LG-23** `[API]` Tüm ilçe/nokta/niyet reklam grupları arası **çapraz negatifler** eksiksiz eklendi.

### Grup F — Reklamlar (`RSA`) & SERP Öğeleri (Madde 7)
- [ ] **LG-24** `[API]` Her reklam grubunda **1 adet aktif RSA** (15 bağımsız başlık ≤ 30 chr, 4 açıklama ≤ 90 chr, 2 URL yolu ≤ 15 chr); aktif eski Call-Only veya ETA YOK.
- [ ] **LG-25** `[API]` `HEADLINE_1`'de 3–4 adet `[İlçe] + Çekici + Acil/CTA` varyasyonu pinli; `HEADLINE_2`'de 3–4 hız/güven varyasyonu pinli; `DESCRIPTION_1`'de 2 açıklama pinli.
- [ ] **LG-26** `[API]` Başlık/açıklamada ham telefon, fiyat/en ucuz, üstünlük iddiası, aşırı büyük harf, emoji, rakip/resmi kurum adı **YOK**.
- [ ] **LG-27** `[API+UI]` **Telefon Öğesi** onaylı, numara sitede ham HTML metin, zaman planı gece kuralıyla birebir, dönüşüm eylemi bağlı.
- [ ] **LG-28** `[API]` Min. **6 Site Bağlantısı** (2 açıklamalı, acil/bölge odaklı, fiyat/blog YOK), **6–8 Açıklama Metni**, **Ek Açıklamalı Snippet**, **İşletme Adı** (domain/unvan uyumlu), **1200×1200 Logo** (boşluksuz) onaylı; GBP varsa **Konum Öğesi** bağlı.
- [ ] **LG-29** `[API]` Mesaj/WhatsApp Öğesi, Form Öğesi, Fiyat Öğesi, Promosyon Öğesi **YOK**.

### Grup G — Açılış Sayfası, Fraud & Kitle Kalkanı (Madde 8, 9, 10)
- [ ] **LG-30** `[SİTE]` Her reklam grubu kendi ilçe URL'ine gidiyor (HTTP 200, HTTPS, yönlendirme zinciri yok, `AdsBot-Google` serbest).
- [ ] **LG-31** `[SİTE]` Mobil `LCP < 1,8 sn`, `CLS ≤ 0,02`, `INP < 200 ms`; ilk ekranda `<h1>` ilçe + devasa `HEMEN ARA` + ham telefon görünür; arama butonunu kapatan pop-up/sohbet balonu YOK.
- [ ] **LG-32** `[SİTE+API]` Fraud izleme (`gclid + ip + device_id + dwell_ms + tel_clicked`) aktif; kendi ofis/test IP'leri ve bilinen rakip IP'leri Hesap Düzeyi IP Engelleme'ye eklendi; CGNAT `/24` yasağı & Apple Private Relay koruması aktif.
- [ ] **LG-33** `[API]` Kitleler yalnızca `Gözlem` modunda; `EXC_FRAUD_540D` & `EXC_NONCONV_REPEAT_14D` hariç tutma kitleleri tanımlandı; Demografi `Bilinmiyor` **AÇIK**.
- [ ] **LG-34** `[SİTE/OP]` İşletmede çağrı kaydı / santral logu aktif ve 3–4 çalışta (≤ 15 sn) cevaplama teyit edildi.
- [ ] **LG-35** `[REPO]` İlk snapshot yedeği alındı ve `CHANGELOG_<hesap>.md` açıldı.

---

# BÖLÜM 13 — CANLI HESAP OPERASYON RİTİMLERİ & `EĞER → YAP` KARAR MATRİSİ

## Madde 13.1 — Canlı Hesap Operasyon Takvimi

### 1. İlk 72 Saat — Acil İzleme (Yapısal Değişiklik YASAK, Sadece Güvenlik & Sızıntı)
- **Saat +2 / +6 / +24:** Gösterim başladı mı, tüm reklam/öğeler `ONAYLANDI` mı, ilk tıklamalarda `gclid` ve `tel:` dönüşüm etiketi ateşleniyor mu, cihaz raporunda Masaüstü/Tablet **0** mı?
- **Gün 1–3 her akşam:** Arama terimleri çöp sızıntısı (anında negatifle), TBM tavanı aşımı var mı, saldırı/fraud belirtisi var mı, telefon gerçekten çaldı mı ve kaç saniyede açıldı?
- **YASAK:** İlk 72 saatte "dönüşüm az" diye teklif stratejisi değiştirmek veya çalışan RSA'yı baştan yazmak!

### 2. İlk 14 Gün — Günlük Disiplin
- **Her sabah (09:00'a kadar):**
  1. Arama terimleri madenciliği (Gün 1–7 günlük, Gün 8–14 gün aşırı) → negatif kalkan + çapraz negatif kontrolü.
  2. Fraud logu + API `click_view` kontrolü → tekrarlı/saldırgan `/32` IP engelleme.
  3. Günlük bütçe tükenme saati + ortalama TBM + `Abs. Top IS` kontrolü.
  4. Operatör çağrı logu vs Google Ads dönüşüm karşılaştırması (`GAO` ve `Cevapsız Çağrı %` takibi).

### 3. Haftalık Rutin (Her Pazartesi 09:00–11:00)
1. Madde 11.1'deki GAQL Sorgu #1–#8'in tamamı çalıştırılır (`change_event` ile izinsiz/otomatik değişiklik kontrolü dahil).
2. Arama terimleri temizliği + kazanan terimlerin `[Tam Eşleme]`ye terfisi + gizli arama terimi oranı kontrolü (`≤ %30`).
3. Gösterim Payı (`Abs. Top IS ≥ %60`, `Lost IS Rank ≤ %20`, `Lost IS Budget ≤ %10–20`) & Auction Insights rakip kontrolü.
4. `Konumlar > Eşleşen konumlar` kontrolü (hedef dışı harcama `≤ %10`); `Cihazlar` (Masaüstü/Tablet `= 0`).
5. Fraud IP slot kapasitesi (480 eşiği / 7 günlük mobil CGNAT TTL temizliği) & kitle büyüklükleri (100 kullanıcı eşiği geçildiyse hariç tutma doğrulaması).
6. Çağrı kaydı denetimi: haftalık `Cevapsız Çağrı %`, ortalama iş bağlama oranı ve gerçek İş Başı Maliyet (`Cost / Dispatched Job`).
7. Hava durumu & bayram takvimi kontrolü (önümüzdeki 7 gün kar/fırtına/tatil varsa Madde 3.9.4 hazırlığı).

### 4. Aylık Rutin (Her Ayın 1. İş Günü)
1. **Teklif Fazı İncelemesi:** Faz 1 → Faz 2 (Madde 3.4.2) veya Faz 2 → Faz 3 (Madde 3.4.3) geçiş şartları oluştu mu?
2. **Birim Kârlılık (`Unit Economics`) Yeniden Hesaplama:** Gerçek son 30 gün `AOV`, `Close Rate`, `Call CVR` ile `Başabaş TBM` ve `Hedef EBM` güncellenir (Madde 14.1).
3. **RSA & Öğe Temizliği:** ≥ 200 gösterimli `Düşük (Low)` başlık/açıklamalar yenilenir; `Gün 61+` dolduysa Resim Öğeleri eklenir.
4. **Kelime & Demografi Budama:** Madde 6.6.4 ve Madde 10.4.2 eşikleri uygulanır.
5. **UI-Only Denetimi:** Auto-Apply `Geçmiş` sekmesi, Hesap Düzeyi Otomatik Öğeler, Ödeme/Geçersiz Etkinlik Kredileri kontrol edilir.
6. **Geçersiz Tıklama İade Paketi:** Son 30 günün faturalandırılmış sahte `GCLID` kanıtları 60 gün dolmadan gönderilir (Madde 9.8).

## Madde 13.2 — 25 Senaryoluk `EĞER → YAP` Kesin Karar Matrisi (Agent Karar Ağacı)

| # | `EĞER` (Gözlenen Durum / Metrik) | `YAP` (Kesin Aksiyon — Sırasıyla) |
|---|---|---|
| **01** | Yayından 24 saat sonra **Gösterim = 0** | (1) Fatura/ödeme & hesap askı durumu; (2) Reklam/öğe onay durumu; (3) Zaman planı şu an açık mı; (4) Negatif kalkan pozitif kelimeyi blokluyor mu (`Çakışan negatif`); (5) Maks. TBM tavanı veya Hedef EBM çok düşük mü → sayfa üstü tahminine çek; (6) Hedef konum/yarıçap çok dar mı (ör. 1 km)? |
| **02** | 72 saatte gösterim var ama **Tıklama = 0** veya aşırı düşük | (1) `Impr. (Top) %` ve `Abs. Top IS` kontrol et (sayfa altındaysan tık gelmez → tavan +%15); (2) H1'de ilçe + acil çağrı görünüyor mu kontrol et; (3) Telefon öğesi ve site bağlantıları onaylı mı? |
| **03** | Günlük bütçe **11:00'den önce bitiyor** | Madde 3.7.1: (1) Önce sahte tık/saldırı kontrol et (Madde 9.9); (2) C ilçelerini çıkar/ayır; (3) Zaman planını pik saatlere sıkıştır; (4) TIS hedefini %75→%65 veya tavanı -%10 indir; (5) Bütçe +%20 öner. |
| **04** | `Search Lost IS (Rank) > %30` (7–14 gün) | (1) `Lost IS (Budget)` düşükken bütçe artırma! (2) Önce H1 pinleri, eksik öğeler ve STAG alakasını düzelt; (3) Hâlâ `> %30` ise Maks. TBM tavanını (Başabaş TBM sınırında kalmak şartıyla) +%10–15 artır; 7 gün bekle. |
| **05** | `Search Lost IS (Budget) > %35` (çekirdek A ilçede `> %20`) | Teklif artırma YASAK! (1) Çöp arama terimlerini ve 0 dönüşümlü kelimeleri buda; (2) B/C ilçelerini ayrı kampanyaya al veya kapat; (3) Kârlı ise bütçeyi +%20 artır (Madde 3.6.1). |
| **06** | `Search Abs. Top IS < %50` (çekirdek ilçede, 7 gün) | (1) `Lost Abs. Top IS (Rank)` vs `(Budget)` ayrıştır; (2) Rank kaybıysa: tüm 7 zorunlu öğeyi tamamla + H1 güçlendir + Maks. TBM tavanını +%10–15 yükselt (Başabaş TBM altında); (3) Bütçe kaybıysa #05'i uygula. |
| **07** | Tıklama var (≥ 15 tık), **telefon hiç çalmıyor** | (1) Mobil cihazdan ilana/siteye girip `tel:` linkinin gerçekten doğru numarayı aradığını test et; (2) Arama terimlerini kontrol et (alakasız sorgu?); (3) Fraud logunu incele (rakip saldırısı?); (4) Mobil site hızı (LCP) ve ilk ekran `HEMEN ARA` görünürlüğünü kontrol et; (5) Cevapsız çağrı / operatör hattı meşgul mü? |
| **08** | Telefon gerçekten çalıyor ama **Google Ads'te Dönüşüm = 0** | Madde 4.11: (1) `AD_CALL` için Çağrı Ek Şartları onaylı mı, GFN durumu ne, Telefon Öğesi dönüşüm eylemine bağlı mı kontrol et; (2) `tel:` için Tag Assistant ile `gtag` + `beacon` + Consent Mode testi yap; (3) Arızalı günleri Akıllı Teklif için `Veri istisnası` işaretle. |
| **09** | Dönüşüm sayısı **aniden 2–3× fırladı** ama gerçek çağrı artmadı | (1) Dönüşüm `Sayım` ayarı `Her (Every)` olmuş mu → `Bir (One)` yap; (2) GA4'ten çift içe aktarma veya sitede çift etiket var mı kaldır; (3) WhatsApp/Form/scroll Birincil yapılmış mı → İkincil yap; (4) Bot/fraud tıklaması var mı kontrol et. |
| **10** | Ortalama TBM **7 günlük ortalamanın 2×'ine** çıktı veya tek tık Başabaş TBM'yi geçti | **Acil müdahale (bekleme kuralı bozulur):** (1) Kampanyada Maks. TBM tavanı kaldırılmış mı kontrol et — anında Portföy tavanı/TIS tavanı koy; (2) Auction Insights'ta yeni agresif rakip + fraud saldırısı kontrol et; (3) AI Max / Broad Match açılmış mı kontrol et → kapat. |
| **11** | Mobil TO **`< %5`** (7 gün, ≥ 200 gösterim) | (1) `Abs. Top IS` düşükse (altta çıkıyorsan TO düşer) → #06; (2) Arama terimleri kirliyse → negatif kalkanı sıkılaştır; (3) `HEADLINE_1` ilçe + acil CTA pinlerini yenile; (4) Eksik site bağlantısı/telefon/konum öğelerini tamamla. |
| **12** | **Tek kelime** haftalık bütçenin **`> %50`'sini** yiyor | (1) O kelimenin arama terimlerini aç: çöp sızıntısı varsa negatifle; (2) Alakalıysa ve dönüşümü düşükse ayrı reklam grubuna/kampanyaya izole edip kendi tavanını ver; (3) Dönüşümlü Altın kelimeyse diğer Altın kelimelerin bütçesini boğuyorsa teklifini dengele. |
| **13** | **Sahte tıklama / bütçe tüketme patlaması** (Madde 9.9 Kırmızı Alarm) | (1) ≤ 15 dk içinde saldıran IP'leri (`/32` veya datacenter `/24`) API ile blokla; (2) Sabit ISP geçici sıkı kuralını (72 saat) aç; (3) Günlük bütçeyi geçici %40 kıs; (4) Ertesi gün `click_view` ile faturalandırılmış `GCLID` paketini çıkarıp İade Formu'na ekle. |
| **14** | **Reklam / Telefon Öğesi / İşletme Adı / Logo reddedildi** | (1) Ret politikasını oku (Madde 11.1 Sorgu #6); (2) Telefon: sitede ham HTML metin doğrula; (3) İşletme Adı: domain/yasal unvan eşleştir veya Marka Doğrulaması başlat; (4) Logo: boşluksuz 1200×1200 PNG yükle; (5) Metin: üstünlük/telefon/büyük harf temizle; aynı hatayı düzeltmeden tekrar gönderme! |
| **15** | **Hesap askıya alındı** veya Doğrulama uyarısı geldi | **ASLA yeni hesap açma!** (Madde 2.2.4). (1) Askı gerekçesini tespit et; (2) Ödeme profili, site NAP, politika ihlalini tamamen düzelt; (3) Vergi levhası, sicil, adres, araç ruhsatı paketiyle tek seferde temiz itiraz gönder. Doğrulama uyarısında ≤ 3 iş gününde belge yükle. |
| **16** | Kalite Puanı **`3/10 – 4/10`** ama **`CVR ≥ %12`** | **SİTEYE DOKUNMA!** (KL-15, Madde 8.3). PageSpeed LCP, fraud hızlı çıkış oranı ve cevapsız çağrı pogo-sticking'ini kontrol et; H1/öğe iyileştir. |
| **17** | Kalite Puanı **`3/10 – 4/10`** ve **`CVR < %6`** (≥ 50 tık) | Gerçek açılış sayfası/alaka sorunu: (1) Madde 8.4'ün 12 kriterini denetle (LCP, ilk ekran ARA, doğru ilçe URL); (2) Reklam grubu STAG mı kontrol et; (3) Arama terimleri temiz mi kontrol et. |
| **18** | Son 30 günde **`≥ 30` doğrulanmış telefon aramasına** ulaşıldı | Faz 1 → Faz 2 hazırlığı (Madde 3.4.2): `GAO ≥ %70`, bütçe ≥ `2 × tCPA` ve son 14 gün ölçüm sabit ise → **Salı/Çarşamba** `Portföy Hedef EBM (gerçek EBM × 1,10) + Maks. TBM Tavanı`na geç; 14 gün dokunma. |
| **19** | Faz 2'de **14 gün sonunda EBM > Faz 1 EBM × 1,30** ve `Abs. Top IS < %40` | Portföy Hedef EBM'nin tavanı boğuyor mu kontrol et; boğmuyorsa ve veri kalitesi (`GAO`) düşükse Faz 1 (`TIS + Maks. TBM`) stratejisine geri dön, önce OCT kurulumunu tamamla. |
| **20** | Portföy Hedef EBM **"Teklif stratejisi tarafından sınırlandırıldı"** uyarısı veriyor | Harcamanın `> %30`'u Maks. TBM tavanına takılıyorsa ve `Abs. Top IS < %50` ise: tavan Başabaş TBM'nin altındaysa **+%10** artır (7 gün bekle). Tavan zaten Başabaş TBM'deyse **artırma** — kalite/KP kaldıraçlarıyla Ad Rank yükselt! |
| **21** | Gece `00:00–06:00` **Cevapsız Çağrı Oranı `> %20`** | Gece zaman planını ve Telefon Öğesi gece saatlerini **ANINDA KAPAT** (Madde 3.9.1). Operatör nöbeti kesinleşene kadar açma. |
| **22** | Meteoroloji **kar / fırtına / bayram dönüşü** uyarısı var | Olaydan önceki akşam: bütçe **+%30–50** (geçici); Faz 2+ Akıllı Teklifte `Mevsimsellik Düzenlemesi (+%20–50, 1–7 gün)`; otoyol/gişe grupları aktif ve bütçeli mi doğrula. Olay bitince bütçeyi normale çek. |
| **23** | Arama terimi **yanlış ilçe/nokta reklam grubundan** eşleşiyor | Çapraz negatif eksikliği (Madde 5.2.5): ilgili ilçe/nokta kelimesini yanlış gruba Türkçe + ASCII Sıralı negatif olarak **aynı gün** ekle. |
| **24** | Google Ads Temsilcisi / UI Önerisi **"Geniş Eşleme / AI Max / PMax / Auto-Apply açın"** diyor | **REDDET / KAPAT (Dismiss)** (Madde 0.2, KL-01, KL-04, KL-10, KL-13). `CHANGELOG`'a "Kara Liste gereği reddedildi" işle. |
| **25** | Son 30 günde **`≥ 50` OCT "İş Bağlandı"** (değerli) dönüşümüne ulaşıldı | Faz 2 → Faz 3 değerlendirmesi (Madde 3.4.3): iş tutarları arasında ≥ 2× fark (şehir içi vs uzun yol/ağır) varsa `Portföy Hedef ROAS (gerçek ROAS × 0,9) + Maks. TBM Tavanı`na kontrollü geçiş yap. |

---

# BÖLÜM 14 — BİRİM KÂRLILIK MATEMATİĞİ (`UNIT ECONOMICS`), RAKİP MARKA POLİTİKASI & ÇAĞRI-OPERASYON SENKRONİZASYONU

## Madde 14.1 — Maksimum Kârlı TBM & Hedef EBM Matematiksel Formülü `[SAHA]`

Hiçbir Maks. TBM tavanı veya Hedef EBM **"tahminle" belirlenemez**. Aşağıdaki değişkenler brifingten (#24, #25, #26) alınır ve her ay gerçek verilerle güncellenir:

- $AOV$: Ortalama iş tutarı (₺, KDV hariç net ciro)
- $M$: Brüt katkı marjı — yakıt, şoför primi, amortisman sonrası kalan oran (ör. `%55` → `0,55`)
- $CR_{close}$: Gerçek telefon çağrısının fiili işe dönüşme (kapanış) oranı (ör. `%50` → `0,50`)
- $CVR_{call}$: Reklam tıklamasının **gerçek telefon çağrısına** dönüşme oranı (ör. `%15` → `0,15`)
- $K$: Hedef reklam kâr güvenlik faktörü — başabaş noktasının ne kadarının reklama verileceği (**standart: `0,60` – `0,70`**, yani brüt kârın %30–40'ı işletmeye net kalır; agresif büyüme/pazar kapma döneminde en fazla `0,80`)

### Kesin Formüller
1. **İş Başına Brüt Katkı (₺):**
   $$G_{iş} = AOV \times M$$
2. **Başabaş Çağrı Maliyeti — Maksimum Dayanılabilir EBM (`CPA_be`):**
   $$CPA_{be} = G_{iş} \times CR_{close}$$
3. **Hedef Çağrı Maliyeti (`Target CPA` — Faz 2 Portföy Ayarı):**
   $$tCPA = CPA_{be} \times K$$
4. **Başabaş Maksimum TBM (`CPC_be` — Mutlak Kırmızı Çizgi):**
   $$CPC_{be} = CPA_{be} \times CVR_{call} = AOV \times M \times CR_{close} \times CVR_{call}$$
5. **Güvenli Maks. TBM Tavanı (`CPC_max` — Kampanya/Portföy Teklif Sınırı):**
   $$CPC_{max} = tCPA \times CVR_{call} \quad (\text{Açık artırma payı için üst sınır: } \le 1,15 \times CPC_{max} \text{ ve ASLA } > CPC_{be})$$

### Türkiye Çekici Sektörü Referans Hesap Tablosu (Örnek Senaryolar, $K = 0,65$)

| Senaryo | $AOV$ | Marj ($M$) | $G_{iş}$ | $CR_{close}$ | $CVR_{call}$ | Başabaş EBM ($CPA_{be}$) | **Hedef EBM ($tCPA$)** | Başabaş TBM ($CPC_{be}$) | **Önerilen Maks. TBM ($CPC_{max}$)** |
|---|---|---|---|---|---|---|---|---|---|
| **Küçük/Orta İlçe (Şehir İçi)** | ₺2.000 | %55 | ₺1.100 | %50 | %15 | ₺550 | **₺358** | ₺82,5 | **₺54 – ₺82** |
| **Metropol İlçe (Ör. Gebze/Tuzla)** | ₺3.000 | %55 | ₺1.650 | %55 | %18 | ₺908 | **₺590** | ₺163 | **₺106 – ₺163** |
| **Otoyol / Aparatlı / Kapalı Otopark** | ₺4.500 | %60 | ₺2.700 | %60 | %18 | ₺1.620 | **₺1.053** | ₺292 | **₺190 – ₺290** |
| **Uzun Yol / Kazalı Ağır Kurtarma** | ₺8.000 | %55 | ₺4.400 | %45 | %12 | ₺1.980 | **₺1.287** | ₺238 | **₺155 – ₺238** |

**14.1.1 — YASA:** Bir ilçede 1. sıra için gereken piyasa TBM'si, hesaplanan $CPC_{be}$'nin **üzerindeyse**:
1. Tavanı $CPC_{be}$'nin üstüne çıkarmak **YASAKTIR** (her tıklama zarar!).
2. Önce 3 kaldıraç düzeltilir: (a) $CVR_{call}$ artırma (açılış sayfası + fraud temizliği), (b) $CR_{close}$ artırma (telefon karşılama + fiyatlandırma), (c) Kalite/Ad Rank ile TBM düşürme.
3. Bunlara rağmen 30 gün boyunca piyasa TBM > $CPC_{be}$ ise **o ilçe/kelime duraklatılır** ve bütçe kârlı ilçeye/niş ekipman gruplarına (kapalı otopark, TEM gişe, gece nöbeti) kaydırılır.

## Madde 14.2 — Kampanya Kârlılık Kırmızı Çizgisi
Aylık gerçek `ROAS_iş = (Bağlanan İş Cirosu) / (Google Ads Harcaması)` hesaplanır:
- `ROAS_iş ≥ 4,0×` (veya `Net Katkı / Reklam Harcaması ≥ 2,0×`) → **Ölçekle** (bütçe +%20, komşu B ilçesi ekle).
- `2,5× – 3,9×` → **Optimize et** (arama terimi, fraud, açılış sayfası, çağrı kapanışı).
- **`< 2,0×` (üst üste 2 ay)** → **KIRMIZI ÇİZGİ:** Yapısal revizyon yapılmazsa ilgili ilçe/kampanya **duraklatılır**.

## Madde 14.3 — Rakip İsmine Teklif Verme (`Competitor Bidding`) Yasası — 3 Katlı Analiz `[RESMİ]` + `[HUKUK]` + `[SAHA]`

**14.3.1 — Neden Türkiye Çekici Sektöründe 3 Kat Yasaktır?**
1. **Türkiye Hukuku (`6769 sayılı Sınai Mülkiyet Kanunu` & `TTK Haksız Rekabet`):** Google Ads'in global platform politikası rakip markaya anahtar kelime olarak teklif vermeye izin verse de (reklam metninde şikayet üzerine yasaklar `[RESMİ]`), **Türk mahkemeleri ve Yargıtay içtihatları** rakibin tescilli markasına Google Ads'te anahtar kelime olarak teklif vermeyi **marka hakkına tecavüz ve haksız rekabet** sayabilmektedir! Üstelik geniş eşleme/otomasyon nedeniyle istemeden tetiklenmesinde bile reklamverenden **negatifleme yükümlülüğü** aranır.
2. **Açık Artırma Ekonomisi:** Rakip marka adını reklam metninde ve açılış sayfasında kullanamadığınız için Reklam Alakası ve Beklenen TO `Ortalamanın Altında` kalır → KP `1–3/10` → TBM **2–3×** fırlar, dönüşüm oranı çok düşüktür.
3. **Karşılıklı Tıklama Savaşı (`Click-Fraud War`):** Yerel çekici piyasasında rakip ismine reklam çıktığınızı gören rakip **aynı gün** tüm şoförlerine uçak moduyla sizin reklamınıza tıklama talimatı verir. 10 iş kazanayım derken aylık bütçenin %30'unu misilleme saldırısında kaybedersiniz.

**14.3.2 — KESİN YASA:**
- Rakip çekici firma isimlerine teklif vermek **KESİNLİKLE YASAKTIR** (KL-26). Bilinen tüm rakip marka isimleri **NEG_07** listesine negatiflenir (Madde 6.4).
- **Tek İstisna — Kendi Marka Savunma Kampanyası (`Brand Defense`):** Yalnızca bir rakip **sizin** marka adınıza reklam çıkıyorsa (Auction Insights veya canlı mobil SERP kanıtıyla):
  - Ayrı, küçük bütçeli (toplam bütçenin ≤ %5'i) `[Marka]_Savunma_SRCH` kampanyası açılır.
  - Sadece `[kendi marka adı]` Tam Eşleme kelimeler, `Hedef Gösterim Payı — Sayfanın En Üstü %95`, düşük Maks. TBM tavanı.
  - Eş zamanlı olarak Google Ads Marka Şikayet Formu (reklam metninde kullanıyorsa) ve tescilli marka varsa hukuki ihtar süreci işletmeye bildirilir.

## Madde 14.4 — Çağrı Karşılama & Çağrı Kaydı Denetimi (Operasyon–Reklam Senkronizasyonu) `[SAHA]`

**14.4.1 — 3–4 Çalış (10–15 Saniye) Yasası:**
1. sırada (`Absolute Top`) tıklama başına ₺150–₺350 ödenerek kazanılan panik halindeki sürücü, telefon **3–4 çalış (10–15 sn)** içinde açılmazsa anında kapatır, SERP'e geri döner ve **2. sıradaki rakibi arar**. Bu olay tek seferde **üç kayıp** yaratır: (1) kaybedilen iş (₺2.000–₺5.000), (2) boşa giden tıklama maliyeti, (3) Google'a giden **pogo-sticking negatif kalite sinyali**!

**14.4.2 — Cevapsız Çağrı (`Missed Call`) Eşikleri:**
| Cevapsız Çağrı Oranı (Haftalık) | Durum | KESİN AKSİYON |
|---|---|---|
| **≤ %5** | ✅ Sağlıklı | Standart izleme |
| `%6 – %10` | ⚠️ Uyarı | Cevapsız çağrıların saat dağılımı çıkarılır; 2. hat/yönlendirme (meşgulde yedek telefona düşme) kurulur |
| **`> %10`** | 🚨 **KIRMIZI ALARM** | **Reklam bütçesi artırılmaz!** İşletmeye yazılı operasyon raporu verilir; cevapsızlığın yoğunlaştığı saat blokları (özellikle gece) **hemen kapatılır**; 2. operatör / santral yönlendirmesi kurulmadan bütçe ölçeklenmez |

**14.4.3 — Reklam Performansı vs Operatör Performansı Ayrıştırma Matrisi:**
Çağrı kayıtları/santral logları haftalık (en az 10–15 örnek çağrı) dinlenerek/incelenerek sorun kaynağı kesin olarak ayrılır:

| Sorun Belirtisi | Kök Neden Kimin Sorumluluğunda? | Kesin Çözüm |
|---|---|---|
| Arayan "satılık çekici / yediemin / kasko ücretsiz / lastikçi / başka il" soruyor | **REKLAM (Agent / Ajans)** | Arama terimi madenciliği, NEG_01–NEG_07 genişletme, `Varlık` konum & çapraz negatif sıkılaştırma |
| Arayan doğru ilçede acil çekici istiyor ama **telefon açılmıyor / meşgul** | **OPERASYON (İşletme)** | Meşgulde yedek hatta yönlendirme, 3 çalışta açma, yoğun saatlerde ek operatör veya kampanya duraklatma |
| Arayan doğru ilçede acil çekici istiyor, telefon açılıyor ama **iş bağlanmıyor (`CR_close < %35`)** | **OPERASYON / FİYAT / SÜRE** | Operatör senaryosu düzeltilir: (1) İlk 10 sn'de "Hemen geliyoruz, tam konum neresi?" (fiyat tartışmasına girmeden güven), (2) Net varış süresi, (3) Piyasa dışı fahiş fiyat kontrolü, (4) Filo doluluğu takibi |
| Tıklama çok, telefon çalmıyor, arama terimleri temiz | **REKLAM / SİTE / FRAUD** | `tel:` link testi, LCP/ilk ekran testi, fraud saldırı temizliği |

---

# BÖLÜM 15 — EK KRİTİK KONULAR (2025–2026 İLERİ SEVİYE YASALAR)

## Madde 15.1 — Google Maps / GBP + Arama Reklamı Çift Ekran Hakimiyeti `[SAHA]`
Mobilde acil yerel aramalarda kullanıcı genellikle **1. sıradaki Arama Reklamı** ile hemen altındaki **Google Haritalar 3'lü Paketi (Local Pack)** arasında karar verir.
- Konum Öğesi ile bağlı GBP'nin **≥ 4,5 yıldız** ve **düzenli gerçek yeni yorumları** olması reklamın TO'sunu ve telefon araması güvenini doğrudan yükseltir.
- GBP birincil kategorisi **`Çekici Hizmeti (Towing Service)`**, çalışma saatleri kampanya zaman planıyla tutarlı, telefon numarası reklamla **birebir** olmalıdır.

## Madde 15.2 — Çalışan RSA'yı Gereksiz Düzenleme & İnceleme Sıfırlama Tuzağı `[SAHA]`
Aktif, onaylı ve yüksek performanslı bir RSA üzerinde sık sık küçük metin değişiklikleri yapmak reklamı yeniden politika incelemesine sokar ve makine öğrenimi kombinasyon geçmişini sarsar.
- **YASA:** Politika reddi, yanlış telefon/varış süresi veya ciddi TO çöküşü (`< %5`) olmadıkça bir RSA **30 günde 1 kereden fazla düzenlenmez**. Düzenleme yapılacaksa yalnızca `Düşük (Low)` etiketli başlık/açıklamalar değiştirilir; `En İyi (Best)` etiketliler korunur.

## Madde 15.3 — Operasyon Duruşu (Filo Dolu / Tatil): Duraklatma vs Bütçe Sıfırlama `[SAHA]`
Filo tamamen dolduğunda veya işletme geçici olarak kapalıysa:
- **≤ 48 saatlik duruş:** Kampanyayı `PAUSED` yapma yerine zaman planını o gün için kapatmak veya kısa süreli `PAUSED` kabul edilebilir (Akıllı Teklif öğrenmesini fazla bozmaz).
- **> 7 gün duraklatma:** Yeniden açıldığında Akıllı Teklifin **yeni öğrenme dönemine** gireceği hesaba katılır; ilk 7 gün bütçe eski değerin %80'iyle açılır.
- Günlük bütçeyi ₺10'a düşürerek "sözde kapatma" **YASAKTIR** (algoritma verisini bozar ve rastgele tek bir alakasız tıkla bütçe harcar).

## Madde 15.4 — Hesap, MCC, 2FA ve Mülkiyet Güvenliği `[RESMİ]` + `[SAHA]`
- Google Ads hesabına ve MCC'ye erişen **her kullanıcıda 2 Adımlı Doğrulama (2FA)** ZORUNLUDUR.
- Reklam hesabının **mülkiyeti ve faturalandırması daima çekici işletmesinin kendi tüzel kişiliğine** aittir; ajans MCC üzerinden yönetici bağlantısıyla erişir. Hesap askısı veya ajans ayrılığı durumunda işletme mülkiyeti kesintisiz korunur.
- Kullanılmayan eski kullanıcı e-postaları her çeyrekte temizlenir.

## Madde 15.5 — Google Ads API Sürüm & Politika Güncelleme Zorunluluğu `[RESMİ]`
Google Ads API sürümleri yılda ~3 kez yayınlanır ve eski sürümler ~12 ay sonra **gün batımına (sunset)** uğrar. Bu anayasayı kullanan otomasyon/MCP altyapısının API sürümü ve Google Ads politika değişiklikleri **her 90 günde bir** gözden geçirilir; yeni kırıcı değişiklik (deprecation, yeni zorunlu AI ayarı vb.) çıktığında bu belge revize edilir (`v1.1`, `v1.2`...).

---

# EK A — DOĞRULAMA DURUMU VE KAYNAK TABLOSU

| Konu / Kural | Kanıt Etiketi | 2025–2026 Doğrulama Özeti |
|---|---|---|
| Call-Only Ads emekliliği (Şub 2026 yeni oluşturma kapalı, Şub 2027 tamamen durdurma) | `[RESMİ]` | Google Ads resmi duyuru & destek dokümantasyonu |
| Enhanced CPC (eCPC) Arama/Display kaldırılması (Mart 2025 → Manuel TBM) | `[RESMİ]` | Google Ads resmi duyuru |
| AI Max for Search (Search term matching, Text customization, Final URL expansion) & API `AiMaxSetting` / `AssetAutomationSettings` (`OPTED_OUT`) | `[RESMİ]` | Google Ads & Google Ads API dokümantasyonu (2025–2026) |
| Account-level Automated Assets global opt-out'un yalnızca UI'da yapılabilmesi (`CustomerAssetSetting` yok) | `[RESMİ]` | Google Ads API dokümantasyonu |
| Çifte Sunum / Unfair Advantage güncellemesi (Nisan 2025 — farklı reklam konumları serbest, çoklu hesapla manipülasyon hâlâ yasak) | `[RESMİ]` | Google Ads Politikaları güncellemesi |
| RSA tek başlık gösterimi (2024) ve kullanılmayan başlıkların Site Bağlantısı olarak çıkması (2025) | `[RESMİ]` | Google Ads ürün güncellemeleri |
| Ad Strength'in Ad Rank / açık artırmayı doğrudan etkilememesi | `[RESMİ]` | Google Ads resmi dokümantasyonu & Google Ads Liaison beyanı |
| Akıllı Teklifte cihaz `-%100` hariç tutmanın çalışması; kısmi düzenlemelerin yoksayılması (tCPA hariç hedef ölçeklemesi) ve `Optimize etme` reklam rotasyonunun yoksayılması | `[RESMİ]` | Google Ads resmi teklif dokümantasyonu |
| Portföy Hedef EBM'de Maks. TBM teklif sınırı konulabilmesi (standart kampanya düzeyinde konamaması) | `[RESMİ]` | Google Ads resmi teklif dokümantasyonu |
| Negatif anahtar kelimelerde yakın varyant/çoğul/kök eşleşmesi olmaması | `[RESMİ]` | Google Ads negatif kelime dokümantasyonu |
| Negatif kelime limitleri (Kampanya 10.000, Hesap 1.000) & IP engelleme limitleri (Kampanya 500 + Hesap 500) | `[RESMİ]` | Google Ads limit dokümantasyonu |
| Arama Ağı Resim Öğeleri 60 gün hesap yaşı + politika geçmişi şartı | `[RESMİ]` | Google Ads resim öğeleri uygunluk dokümantasyonu |
| İşletme Adı (domain/yasal ad uyumu, ≤ 25 chr) & Logo (`1:1`, 1200×1200) & Metinde telefon/kanıtsız üstünlük yasağı | `[RESMİ]` | Google Ads İşletme Bilgileri & Yazım Politikası |
| Local Services Ads (LSA) Türkiye'de mevcut olmaması | `[RESMİ]` | Google LSA desteklenen ülkeler listesi |
| Türkiye Google Yönlendirme Numarası (GFN) & Çağrı Süresi fiili durumu | `[UI-TEYİT]` | Destek dokümanlarında Türkiye GFN yok; her hesapta `call_view` & UI kontrolü zorunlu |
| Arama Ağı Kitle (Your Data) minimum aktif kullanıcı eşiğinin 100'e inmesi | `[RESMİ]` | Google Ads kitle boyutu güncellemesi (2024–2025) |
| API `click_view` tek gün filtresi & maks. 90 gün saklama; Geçersiz Tıklama İnceleme Formu maks. 60 gün & hesap kredisi | `[RESMİ]` | Google Ads API & Click Quality dokümantasyonu |
| Apple iCloud Private Relay resmi egress CSV (`mask-api.icloud.com/egress-ip-ranges.csv`) | `[RESMİ]` | Apple resmi dokümantasyonu |
| 1–10 Kalite Puanının açık artırmada kullanılmayan tanısal özet olması & GA4 bounce rate'in kullanılmaması | `[RESMİ]` | Google Ads Kalite Puanı dokümantasyonu |
| Location Insertion'ın Türkiye'de doğrudan `District` (ilçe) desteklememesi & Türkçe ek uyumu | `[RESMİ]` + `[SAHA]` | Google Ads Location Insertion dokümantasyonu |
| Türkiye'de rakip markaya anahtar kelime teklifinde 6769 SMK / TTK haksız rekabet riski | `[HUKUK]` | Türk Sınai Mülkiyet Kanunu & Yargıtay içtihatları |
| Minimum bütçe, STAG, 20 sn çağrı eşiği, CGNAT `/32`, uçak modu `deviceId`, birim kârlılık ve 3–4 çalış çağrı kuralı | `[SAHA]` | Acil yerel hizmetler (çekici/yol yardım) saha standartları |

---

# EK B — TERİMLER SÖZLÜĞÜ (TR ↔ EN)

| Türkçe (Google Ads UI) | İngilizce (UI / API) | Kısa Tanım |
|---|---|---|
| Sayfanın en üstü gösterim payı | `Search Abs. Top IS` | 1. sırada görünme oranınız (ana pozisyon KPI'ı) |
| Sayfanın üstü gösterim payı | `Search Top IS` | Organik sonuçların üstündeki reklam bloğunda görünme oranı |
| Sıralama nedeniyle kaybedilen GP | `Search Lost IS (Rank)` | Düşük Ad Rank (teklif/kalite) yüzünden kaçırılan gösterimler |
| Bütçe nedeniyle kaybedilen GP | `Search Lost IS (Budget)` | Günlük bütçe yetmediği için kaçırılan gösterimler |
| Açık artırma bilgileri | `Auction Insights` | Rakiplerle çakışma, üstte olma ve konum üstü kıyas raporu |
| Reklam Sıralaması | `Ad Rank` | Açık artırmada konumu ve TBM'yi belirleyen canlı skor |
| Hedef Gösterim Payı | `Target Impression Share (TIS)` | Belirli bir konumda (En Üst / Üst) hedef yüzdeyle çıkma stratejisi |
| Portföy Teklif Stratejisi | `Portfolio Bid Strategy` | Çoklu kampanyada kullanılabilen ve tCPA'da Maks. TBM tavanı açan strateji |
| Hedef EBM | `Target CPA (tCPA)` | Hedef dönüşüm (arama) başı maliyet |
| Varlık (Konum seçeneği) | `Presence` | Yalnızca hedef bölgede fiziksel bulunan/düzenli bulunan kişiler |
| Varlık veya İlgi | `Presence or Interest` | Bölge dışından bölgeyle ilgilenenler dahil (**YASAK**) |
| Duyarlı Arama Reklamı | `Responsive Search Ad (RSA)` | 15 başlık + 4 açıklamalı standart arama reklamı |
| Telefon Öğesi | `Call Asset` | Reklama doğrudan arama butonu ekleyen öğe |
| Site Bağlantıları | `Sitelinks` | Reklam altında çıkan ek hizmet/bölge bağlantıları |
| Açıklama Metinleri | `Callouts` | Kısa tıklanamaz güven/hız maddeleri |
| Ek Açıklamalı Snippet'ler | `Structured Snippets` | Kategori bazlı hizmet listesi (`Hizmet kataloğu`) |
| Otomatik Uygulanan Öneriler | `Auto-Apply Recommendations` | Google'ın hesabı otomatik değiştirmesi (**%100 KAPALI**) |
| AI Max (Arama için) | `AI Max for Search` | Arama terimi genişletme + metin + URL genişletme paketi (**KAPALI**) |
| Çevrimdışı Dönüşüm Aktarımı | `Offline Conversion Tracking (OCT)` | Gerçek çağrı / iş bağlandı verisini `GCLID` ile Google'a geri besleme |
| Gelişmiş Dönüşümler | `Enhanced Conversions for Leads` | Hashli kullanıcı verisiyle dönüşüm eşleştirmeyi güçlendirme |
| Google Yönlendirme Numarası | `Google Forwarding Number (GFN)` | Arama süresini/kaydını ölçen geçici Google numarası (`[UI-TEYİT]`) |
| Dinamik Numara Ekleme | `Dynamic Number Insertion (DNI)` | Ziyaretçiye oturuma özel takip numarası gösteren 3. parti sistem |
| Mevsimsellik Düzenlemesi | `Seasonality Adjustment` | 1–7 günlük ani talep/CVR sıçramasını Akıllı Teklife bildirme |
| Veri İstisnası | `Data Exclusion` | Ölçüm arızası günlerini Akıllı Teklif öğrenmesinden çıkarma |
| Tek Temalı Reklam Grubu | `STAG (Single Theme Ad Group)` | Bir ilçe/nokta + tek hizmet niyetinden oluşan grup |
| CGNAT | `Carrier-Grade NAT` | Mobil operatörlerde binlerce kullanıcının IP bloğunu paylaşması |
| Geçersiz Etkinlik Kredisi | `Invalid Activity Credit` | İnceleme sonrası Google'ın faturaya yansıttığı sahte tık iadesi |
| Kapanış Oranı | `Close Rate` | Gerçek telefon çağrısının fiili işe dönüşme yüzdesi |

---

*Bu belge (`GOOGLE_ADS_CEKICI_ANAYASASI.md` v1.0), 2 Aralık 2026 itibarıyla yürürlüktedir. Tüm yeni kurulumlarda ve mevcut hesap optimizasyonlarında bağlayıcı üst kuraldır.*
