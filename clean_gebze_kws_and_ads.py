import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client
from google.protobuf import field_mask_pb2

c = get_google_ads_client()
ga = c.get_service('GoogleAdsService')
ag_crit_svc = c.get_service('AdGroupCriterionService')
ad_svc = c.get_service('AdService')

cid = '8754671480'
camp = '24538258041'
ag_id = '199567527782'

# 1. Pause RARELY_SERVED keywords
q = f"""SELECT ad_group_criterion.criterion_id, ad_group_criterion.keyword.text,
               ad_group_criterion.keyword.match_type, ad_group_criterion.system_serving_status
        FROM keyword_view
        WHERE campaign.id = {camp} AND ad_group_criterion.status = 'ENABLED'"""

ops = []
paused_names = []
status_enum = c.enums.AdGroupCriterionStatusEnum.PAUSED
for r in ga.search(customer_id=cid, query=q):
    kc = r.ad_group_criterion
    if kc.system_serving_status.name != 'ELIGIBLE':
        op = c.get_type('AdGroupCriterionOperation')
        op.update.resource_name = f"customers/{cid}/adGroupCriteria/{ag_id}~{kc.criterion_id}"
        op.update.status = status_enum
        op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['status']))
        ops.append(op)
        paused_names.append(f"[{kc.keyword.match_type.name}] {kc.keyword.text}")

if ops:
    resp = ag_crit_svc.mutate_ad_group_criteria(customer_id=cid, operations=ops)
    print(f"[OK] {len(resp.results)} RARELY_SERVED kelime PAUSED yapildi.")
else:
    print("[INFO] PAUSED yapilacak RARELY_SERVED kelime yok.")

# 2. Update RSA Ads with exact search-intent headlines ("Gebze Oto Çekici" / "Hemen Ara")
def make_headline(text, pin=None):
    assert len(text) <= 30, f"Headline >30: {text} ({len(text)})"
    asset = c.get_type('AdTextAsset')
    asset.text = text
    if pin == 'H1':
        asset.pinned_field = c.enums.ServedAssetFieldTypeEnum.HEADLINE_1
    return asset

def make_desc(text):
    assert len(text) <= 90, f"Desc >90: {text} ({len(text)})"
    asset = c.get_type('AdTextAsset')
    asset.text = text
    return asset

# Ad 832657311263
h1_list = [
    ('Gebze Oto Çekici', 'H1'),
    ('Gebze 7/24 Acil Çekici', 'H1'),
    ('Gebze En Yakın Oto Çekici', 'H1'),
    ('{KeyWord:Gebze Oto Çekici}', 'H1'),
    ('Hemen Ara - 10 Dk Çekici', None),
    ("Hemen Arayın 10 Dk'da Gelelim", None),
    ('Gebze Çekici - Hemen Ara', None),
    ('Gebze Oto Kurtarma & Kurtarıcı', None),
    ('Gebze Yol Yardım 7/24', None),
    ('Otoyol & D-100 Acil Çekici', None),
    ('Telefonda Net Sabit Fiyat', None),
    ('Hasarsız Hidrolik Kayar Kasa', None),
    ('Gebze Çekici Numarası', None),
    ('Kapalı Otopark & Aparatlı', None),
    ('Konum Atın Hemen Gelelim', None),
]
d1_list = [
    "Gebze oto çekici için hemen arayın! 26 nöbetçi noktamızla 10-15 dakikada konumunuzdayız.",
    "Gebze Merkez, Osb, Otoyol ve D-100 hattında 7/24 hasarsız hidrolik kayar kasa çekici.",
    "Telefonda net sabit fiyat, sürpriz ek ücret yok! Otomobil, ticari ve motosiklet taşıma.",
    "Yetki belgeli filo, aparatlı & kapalı otopark çekici, yerinde akü takviye. Hemen arayın!",
]

# Ad 832657311266
h2_list = [
    ('Gebze Oto Çekici', 'H1'),
    ('Gebze Çekici - 10 Dk Varış', 'H1'),
    ('Gebze Oto Çekici Fiyatları', 'H1'),
    ('7/24 Nöbetçi Oto Kurtarıcı', 'H1'),
    ('Hemen Ara Anında Yola Çıkalım', None),
    ('Hemen Ara - En Yakın Çekici', None),
    ('Gebze Acil Oto Çekici', None),
    ('Gebze Oto Kurtarma 7/24', None),
    ('Sürpriz Ek Ücret Yok', None),
    ('Otomatik & Elektrikli Araç', None),
    ('Kilitli Şanzıman Aparatlı', None),
    ('7/24 Yerinde Akü Takviye', None),
    ('Ticari & Panelvan Çekici', None),
    ('Motosiklet Çekici Gebze', None),
    ('Yetki Belgeli Güvenilir Filo', None),
]
d2_list = [
    "Gebze oto çekici için hemen arayın! Otomatik, elektrikli ve 4x4 araçlara hasarsız taşıma.",
    "Alçak tavanlı kapalı otopark çekicisi ve kilitli şanzıman için aparatlı oto kurtarma.",
    "Gece farkı olmadan telefonda net sabit fiyat, fotoğraflı tutanakla güvenli teslimat!",
    "Gebze Merkez, Hacıhalil, Şekerpınar ve D-100 hattında 7/24 nöbetçi oto çekici.",
]

ad_ops = []
for ad_id, h_spec, d_spec in [('832657311263', h1_list, d1_list), ('832657311266', h2_list, d2_list)]:
    op = c.get_type('AdOperation')
    ad = op.update
    ad.resource_name = f"customers/{cid}/ads/{ad_id}"
    ad.responsive_search_ad.headlines.extend([make_headline(t, p) for t, p in h_spec])
    ad.responsive_search_ad.descriptions.extend([make_desc(d) for d in d_spec])
    op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['responsive_search_ad.headlines', 'responsive_search_ad.descriptions']))
    ad_ops.append(op)

resp_ads = ad_svc.mutate_ads(customer_id=cid, operations=ad_ops)
for res in resp_ads.results:
    print(f"[OK] Ad guncellendi: {res.resource_name}")

# Verify final active keyword count and ad strength
q_check = f"SELECT ad_group_criterion.criterion_id FROM keyword_view WHERE campaign.id = {camp} AND ad_group_criterion.status = 'ENABLED'"
active_cnt = sum(1 for _ in ga.search(customer_id=cid, query=q_check))
print(f"[VERIFY] Gebze kalan aktif kelime sayisi: {active_cnt}")
