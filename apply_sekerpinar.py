"""
Şekerpınar'ı ayrı Ad Group + 4km PROXIMITY olarak kurar:
1. Kampanya 24538258041 -> Şekerpınar (40.8548, 29.3765) 4 km PROXIMITY
2. Gebze Oto Çekici (199567527782) -> 'şekerpınar çekici' PAUSED + AG negatif 'şekerpınar'/'sekerpinar'
3. Yeni Ad Group 'Şekerpınar Oto Çekici' (bid 100 TL) + 18 KW (EXACT+PHRASE) + 2 RSA Reklam
"""
import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client
from google.ads.googleads.errors import GoogleAdsException
from google.protobuf import field_mask_pb2

c = get_google_ads_client()
ga = c.get_service('GoogleAdsService')
camp_svc = c.get_service('CampaignService')
camp_crit_svc = c.get_service('CampaignCriterionService')
ag_svc = c.get_service('AdGroupService')
ag_crit_svc = c.get_service('AdGroupCriterionService')
ad_svc = c.get_service('AdGroupAdService')

cid = '8754671480'
camp_id = '24538258041'
old_ag_id = '199567527782'

# ==============================================================================
# 1. PROXIMITY: Şekerpınar 4 km
# ==============================================================================
print("=== 1. SEKERRPINAR 4 KM PROXIMITY ===")
q_prox = f"""SELECT campaign_criterion.criterion_id, campaign_criterion.proximity.radius,
                    campaign_criterion.proximity.geo_point.latitude_in_micro_degrees
             FROM campaign_criterion
             WHERE campaign.id = {camp_id} AND campaign_criterion.type = 'PROXIMITY'"""
existing_prox = list(ga.search(customer_id=cid, query=q_prox))
has_sekerpinar_prox = any(
    abs(r.campaign_criterion.proximity.geo_point.latitude_in_micro_degrees - 40854800) < 5000
    for r in existing_prox
)
if not has_sekerpinar_prox:
    op = c.get_type('CampaignCriterionOperation')
    cc = op.create
    cc.campaign = camp_svc.campaign_path(cid, camp_id)
    cc.proximity.geo_point.latitude_in_micro_degrees = 40854800
    cc.proximity.geo_point.longitude_in_micro_degrees = 29376500
    cc.proximity.radius = 4.0
    cc.proximity.radius_units = c.enums.ProximityRadiusUnitsEnum.KILOMETERS
    cc.proximity.address.city_name = 'Çayırova'
    cc.proximity.address.province_name = 'Kocaeli'
    cc.proximity.address.country_code = 'TR'
    resp = camp_crit_svc.mutate_campaign_criteria(customer_id=cid, operations=[op])
    print(f"  [OK] Şekerpınar 4km proximity eklendi: {resp.results[0].resource_name}")
else:
    print("  [SKIP] Şekerpınar proximity zaten var.")

# ==============================================================================
# 2. YENI AD GROUP: Şekerpınar Oto Çekici (veya mevcutsa onu kullan)
# ==============================================================================
print("\n=== 2. YENI AD GROUP: Şekerpınar Oto Çekici ===")
q_ag = f"SELECT ad_group.id, ad_group.name FROM ad_group WHERE campaign.id = {camp_id} AND ad_group.status != 'REMOVED'"
new_ag_id = None
for r in ga.search(customer_id=cid, query=q_ag):
    if r.ad_group.name == 'Şekerpınar Oto Çekici':
        new_ag_id = str(r.ad_group.id)
        print(f"  [SKIP] Ad group zaten var: {new_ag_id}")

if not new_ag_id:
    ag_op = c.get_type('AdGroupOperation')
    ag = ag_op.create
    ag.name = 'Şekerpınar Oto Çekici'
    ag.campaign = camp_svc.campaign_path(cid, camp_id)
    ag.status = c.enums.AdGroupStatusEnum.ENABLED
    ag.type_ = c.enums.AdGroupTypeEnum.SEARCH_STANDARD
    ag.cpc_bid_micros = 100_000_000  # 100 TL
    resp = ag_svc.mutate_ad_groups(customer_id=cid, operations=[ag_op])
    new_ag_rn = resp.results[0].resource_name
    new_ag_id = new_ag_rn.split('/')[-1]
    print(f"  [OK] Ad Group olusturuldu: {new_ag_rn}")

# ==============================================================================
# 3. ESKI AD GROUP (Gebze Oto Çekici): Şekerpınar KW pause + AG negatif ekle
# ==============================================================================
print("\n=== 3. ESKI GRUP TEMIZLIGI + AG NEGATIF ===")
q_old_kw = f"""SELECT ad_group_criterion.criterion_id, ad_group_criterion.keyword.text,
                      ad_group_criterion.keyword.match_type, ad_group_criterion.status
               FROM keyword_view
               WHERE ad_group.id = {old_ag_id} AND ad_group_criterion.status = 'ENABLED'"""
pause_ops = []
for r in ga.search(customer_id=cid, query=q_old_kw):
    kc = r.ad_group_criterion
    if 'şekerpınar' in kc.keyword.text.lower() or 'sekerpinar' in kc.keyword.text.lower():
        op = c.get_type('AdGroupCriterionOperation')
        op.update.resource_name = ag_crit_svc.ad_group_criterion_path(cid, old_ag_id, kc.criterion_id)
        op.update.status = c.enums.AdGroupCriterionStatusEnum.PAUSED
        op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['status']))
        pause_ops.append(op)
        print(f"  -> PAUSE: [{kc.keyword.match_type.name}] '{kc.keyword.text}'")
if pause_ops:
    ag_crit_svc.mutate_ad_group_criteria(customer_id=cid, operations=pause_ops)
    print(f"  [OK] Eski grupta {len(pause_ops)} Şekerpınar kelimesi PAUSED yapildi.")

# Add Ad Group level negatives to old AG
q_old_neg = f"""SELECT ad_group_criterion.keyword.text, ad_group_criterion.keyword.match_type
                FROM ad_group_criterion
                WHERE ad_group.id = {old_ag_id} AND ad_group_criterion.negative = TRUE"""
existing_neg = {(r.ad_group_criterion.keyword.text.lower(), r.ad_group_criterion.keyword.match_type.name)
                for r in ga.search(customer_id=cid, query=q_old_neg) if r.ad_group_criterion.keyword.text}
neg_ops = []
for nt in ['şekerpınar', 'sekerpinar']:
    if (nt, 'PHRASE') not in existing_neg:
        op = c.get_type('AdGroupCriterionOperation')
        cc = op.create
        cc.ad_group = ag_svc.ad_group_path(cid, old_ag_id)
        cc.negative = True
        cc.keyword.text = nt
        cc.keyword.match_type = c.enums.KeywordMatchTypeEnum.PHRASE
        neg_ops.append(op)
if neg_ops:
    ag_crit_svc.mutate_ad_group_criteria(customer_id=cid, operations=neg_ops)
    print(f"  [OK] Eski gruba {len(neg_ops)} Ad Group negatifi eklendi.")

# ==============================================================================
# 4. YENI GRUP: ANAHTAR KELIMELER (EXACT + PHRASE, 100 TL)
# ==============================================================================
print("\n=== 4. ŞEKERPINAR ANAHTAR KELIMELERI ===")
core_kws = [
    'şekerpınar çekici',
    'şekerpınar oto çekici',
    'şekerpınar oto kurtarıcı',
    'şekerpınar oto kurtarma',
    'şekerpınar yol yardım',
    'şekerpınar acil çekici',
    'en yakın çekici şekerpınar',
    'tem şekerpınar çekici',
    'çayırova şekerpınar çekici',
]
q_new_kw = f"SELECT ad_group_criterion.keyword.text, ad_group_criterion.keyword.match_type FROM keyword_view WHERE ad_group.id = {new_ag_id}"
existing_new_kws = {(r.ad_group_criterion.keyword.text.lower(), r.ad_group_criterion.keyword.match_type.name)
                    for r in ga.search(customer_id=cid, query=q_new_kw)}
kw_ops = []
for kw_text in core_kws:
    for mt in ['EXACT', 'PHRASE']:
        if (kw_text.lower(), mt) in existing_new_kws:
            continue
        op = c.get_type('AdGroupCriterionOperation')
        cc = op.create
        cc.ad_group = ag_svc.ad_group_path(cid, new_ag_id)
        cc.status = c.enums.AdGroupCriterionStatusEnum.ENABLED
        cc.cpc_bid_micros = 100_000_000
        cc.keyword.text = kw_text
        cc.keyword.match_type = getattr(c.enums.KeywordMatchTypeEnum, mt)
        kw_ops.append(op)
if kw_ops:
    resp = ag_crit_svc.mutate_ad_group_criteria(customer_id=cid, operations=kw_ops)
    print(f"  [OK] {len(resp.results)} yeni Şekerpınar kelimesi eklendi.")
else:
    print("  [SKIP] Kelimeler zaten mevcut.")

# ==============================================================================
# 5. YENI GRUP: 2 RSA REKLAM
# ==============================================================================
print("\n=== 5. ŞEKERPINAR 2 RSA REKLAM ===")
q_ads = f"SELECT ad_group_ad.ad.id FROM ad_group_ad WHERE ad_group.id = {new_ag_id} AND ad_group_ad.status != 'REMOVED'"
existing_ads = list(ga.search(customer_id=cid, query=q_ads))
if len(existing_ads) >= 2:
    print(f"  [SKIP] Zaten {len(existing_ads)} reklam mevcut.")
else:
    def mk_h(text, pin=None):
        assert len(text) <= 30, f"H > 30 ({len(text)}): {text}"
        a = c.get_type('AdTextAsset')
        a.text = text
        if pin == 'H1':
            a.pinned_field = c.enums.ServedAssetFieldTypeEnum.HEADLINE_1
        return a

    def mk_d(text):
        assert len(text) <= 90, f"D > 90 ({len(text)}): {text}"
        a = c.get_type('AdTextAsset')
        a.text = text
        return a

    rsa1_h = [
        ('Şekerpınar Oto Çekici', 'H1'),
        ('Şekerpınar 7/24 Acil Çekici', 'H1'),
        ('Şekerpınar En Yakın Çekici', 'H1'),
        ('{KeyWord:Şekerpınar Çekici}', 'H1'),
        ('Hemen Ara - 10-15 Dk Varış', None),
        ('Tem Şekerpınar Gişeleri', None),
        ('Banka Kampüsleri & Depolar', None),
        ('Kapalı Otopark & Aparatlı', None),
        ('Telefonda Net Sabit Fiyat', None),
        ('Hasarsız Kayar Kasa Filo', None),
        ('Ticari & Filo Araç Çekici', None),
        ('7/24 Yerinde Akü Takviye', None),
        ('Şekerpınar Oto Kurtarıcı', None),
        ('Sürpriz Ek Ücret Yok', None),
        ('Konum Atın Hemen Gelelim', None),
    ]
    rsa1_d = [
        'Şekerpınar oto çekici için hemen arayın! 10-15 dakikada kampüs ve gişelere ulaşım.',
        'Muhsin Yazıcıoğlu Cd., banka operasyon merkezleri ve lojistik depolara 7/24 çekici.',
        'Telefonda net sabit fiyat, sürpriz ek ücret yok! Otomobil, ticari ve filo taşıma.',
        'Alçak tavanlı kapalı otopark çekicisi, aparatlı kurtarma ve yerinde akü takviye.',
    ]

    rsa2_h = [
        ('Şekerpınar Çekici - 10 Dk', 'H1'),
        ('Şekerpınar Çekici Fiyatları', 'H1'),
        ('Çayırova Şekerpınar Çekici', 'H1'),
        ('Şekerpınar Oto Çekici', 'H1'),
        ('Hemen Ara Anında Yola Çıkalım', None),
        ('Taysad & Tosb Girişi Çekici', None),
        ('Otomatik & Elektrikli Araç', None),
        ('Kilitli Şanzıman Aparatlı', None),
        ('Kurumsal Filo Taşıma Hizmeti', None),
        ('7/24 Nöbetçi Oto Kurtarma', None),
        ('Yetki Belgeli Güvenilir Filo', None),
        ('Şekerpınar Yol Yardım 7/24', None),
        ('Tem Otoyolu Hızlı Kurtarıcı', None),
        ('5.0 Yıldız Müşteri Memnuniyeti', None),
        ('Gece Farkı Yok - Sabit Fiyat', None),
    ]
    rsa2_d = [
        'Çayırova Şekerpınar ve Tem gişelerinde 7/24 nöbetçi kayar kasa çekici! Hemen arayın.',
        'Filo araçları için fotoğraflı teslim tutanağı ile güvenli ve hızlı servis nakliyatı.',
        'Gece farkı olmadan net sabit fiyat! Panelvan, SUV, elektrikli ve binek araç taşıma.',
        'Banka otoparkları, lojistik antrepolar ve Şekerpınar çevresinde 10-15 dk intikal.',
    ]

    ad_ops = []
    for path2, hs, ds in [('oto-cekici', rsa1_h, rsa1_d), ('7-24-kurtarma', rsa2_h, rsa2_d)]:
        op = c.get_type('AdGroupAdOperation')
        aga = op.create
        aga.ad_group = ag_svc.ad_group_path(cid, new_ag_id)
        aga.status = c.enums.AdGroupAdStatusEnum.ENABLED
        aga.ad.final_urls.append('https://gebzecekici.tr/bolgeler/sekerpinar-cekici.html')
        aga.ad.responsive_search_ad.path1 = 'sekerpinar'
        aga.ad.responsive_search_ad.path2 = path2
        aga.ad.responsive_search_ad.headlines.extend([mk_h(t, p) for t, p in hs])
        aga.ad.responsive_search_ad.descriptions.extend([mk_d(d) for d in ds])
        ad_ops.append(op)

    resp = ad_svc.mutate_ad_group_ads(customer_id=cid, operations=ad_ops)
    for res in resp.results:
        print(f"  [OK] RSA eklendi: {res.resource_name}")

print("\n=== TAMAMLANDI ===")
