import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client
from google.protobuf import field_mask_pb2

c = get_google_ads_client()
ad_svc = c.get_service('AdService')
cid = '8754671480'

def mk_h(text, pin=None):
    assert len(text) <= 30, f"Headline >30: {text} ({len(text)})"
    a = c.get_type('AdTextAsset')
    a.text = text
    if pin == 'H1':
        a.pinned_field = c.enums.ServedAssetFieldTypeEnum.HEADLINE_1
    return a

# Ad 832657311263: add exact "Gebze Çekici" to HEADLINE_1
h1_list = [
    ('Gebze Çekici', 'H1'),
    ('Gebze Oto Çekici', 'H1'),
    ('Gebze 7/24 Acil Çekici', 'H1'),
    ('{KeyWord:Gebze Oto Çekici}', 'H1'),
    ('Gebze En Yakın Oto Çekici', None),
    ('Hemen Ara - 10 Dk Çekici', None),
    ("Hemen Arayın 10 Dk'da Gelelim", None),
    ('Gebze Çekici - Hemen Ara', None),
    ('Gebze Oto Kurtarma & Kurtarıcı', None),
    ('Gebze Yol Yardım 7/24', None),
    ('Otoyol & D-100 Acil Çekici', None),
    ('Telefonda Net Sabit Fiyat', None),
    ('Hasarsız Hidrolik Kayar Kasa', None),
    ('Gebze Çekici Numarası', None),
    ('Konum Atın Hemen Gelelim', None),
]

# Ad 832657311266: add exact "Gebze Oto Kurtarma" + "Gebze Çekici" to HEADLINE_1
h2_list = [
    ('Gebze Oto Kurtarma', 'H1'),
    ('Gebze Oto Çekici', 'H1'),
    ('Gebze Çekici - 10 Dk Varış', 'H1'),
    ('Gebze Oto Çekici Fiyatları', 'H1'),
    ('7/24 Nöbetçi Oto Kurtarıcı', None),
    ('Hemen Ara Anında Yola Çıkalım', None),
    ('Hemen Ara - En Yakın Çekici', None),
    ('Gebze Acil Oto Çekici', None),
    ('Gebze Oto Kurtarma 7/24', None),
    ('Sürpriz Ek Ücret Yok', None),
    ('Otomatik & Elektrikli Araç', None),
    ('Kilitli Şanzıman Aparatlı', None),
    ('7/24 Yerinde Akü Takviye', None),
    ('Ticari & Panelvan Çekici', None),
    ('Yetki Belgeli Güvenilir Filo', None),
]

ops = []
for ad_id, hs in [('832657311263', h1_list), ('832657311266', h2_list)]:
    op = c.get_type('AdOperation')
    op.update.resource_name = f"customers/{cid}/ads/{ad_id}"
    op.update.responsive_search_ad.headlines.extend([mk_h(t, p) for t, p in hs])
    op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['responsive_search_ad.headlines']))
    ops.append(op)

resp = ad_svc.mutate_ads(customer_id=cid, operations=ops)
for r in resp.results:
    print("[OK] Updated:", r.resource_name)
