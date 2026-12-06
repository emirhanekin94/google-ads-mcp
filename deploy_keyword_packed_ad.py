import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def deploy_keyword_ad():
    client = get_google_ads_client()
    ad_group_ad_service = client.get_service('AdGroupAdService')
    cid = '3531125048'
    ag_id = '203854959529'
    old_ad_id = '831437140973'

    # 1. Create New High-Strength RSA
    op_create = client.get_type('AdGroupAdOperation')
    aga = op_create.create
    aga.ad_group = f'customers/{cid}/adGroups/{ag_id}'
    aga.status = client.enums.AdGroupAdStatusEnum.ENABLED

    ad = aga.ad
    ad.final_urls.append('https://mutfakdolabiniz.com.tr/mutfak-dolaplari.html')

    headlines = [
        ('{KeyWord:Mutfak Dolabı Fiyatı}', 'HEADLINE_1'),
        ('Mutfak Dolabı İmalatı', 'HEADLINE_1'),
        ('Mutfak Dolabı Fiyatları', 'HEADLINE_1'),
        ('WhatsApp\'tan 15 Dk\'da Fiyat', 'HEADLINE_2'),
        ('Mutfak Dolabı Maliyeti', None),
        ('Mdf Mutfak Dolabı Fiyatları', None),
        ('Lake Mutfak Dolabı Fiyatları', None),
        ('Akrilik Mutfak Dolabı Fiyatı', None),
        ('Membran Mutfak Dolabı', None),
        ('Marangoz Mutfak Dolabı', None),
        ('Mutfak Dolabı Yaptırma', None),
        ('Ümraniye Mutfak Dolabı', None),
        ('Metretül Mutfak Fiyatları', None),
        ('Leke Tutmayan Mutfak Dolabı', None),
        ('Atölyeden Aracısız Satış', None)
    ]

    for text, pin in headlines:
        h = client.get_type('AdTextAsset')
        h.text = text
        if pin:
            h.pinned_field = getattr(client.enums.ServedAssetFieldTypeEnum, pin)
        ad.responsive_search_ad.headlines.append(h)

    descriptions = [
        'Mutfak dolabı fiyatları için WhatsApp\'tan 15 dakikada doğrudan atölye teklifi alın.',
        'Lake, Akrilik, Membran ve MDF modeller. Aracı komisyonsuz atölyeden doğrudan imalat.',
        'Ümraniye atölyemizde mekana özel ölçü mutfak dolabı imalatı. Ücretsiz 3D çizim ve keşif.',
        'Kredi kartına vade farksız 6 taksit imkanı. Kaliteli 18mm MDF gövde ve Blum mekanizma.'
    ]

    for text in descriptions:
        d = client.get_type('AdTextAsset')
        d.text = text
        ad.responsive_search_ad.descriptions.append(d)

    # 2. Pause the old ad
    op_pause = client.get_type('AdGroupAdOperation')
    aga_old = op_pause.update
    aga_old.resource_name = f'customers/{cid}/adGroupAds/{ag_id}~{old_ad_id}'
    aga_old.status = client.enums.AdGroupAdStatusEnum.PAUSED
    op_pause.update_mask.paths.append('status')

    req = client.get_type('MutateAdGroupAdsRequest')
    req.customer_id = cid
    req.operations.extend([op_create, op_pause])

    resp = ad_group_ad_service.mutate_ad_group_ads(request=req)
    new_ad_resource = resp.results[0].resource_name
    print(f"YENİ REKLAM OLUŞTURULDU: {new_ad_resource}")
    print(f"Eski reklam duraklatıldı: {resp.results[1].resource_name}")

if __name__ == '__main__':
    deploy_keyword_ad()

