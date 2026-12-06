import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def create_tuzla_ad_group():
    client = get_google_ads_client()
    cid = '5413577815'
    camp_id = '24411438386'
    
    ad_group_service = client.get_service('AdGroupService')
    ad_group_ad_service = client.get_service('AdGroupAdService')
    ag_crit_service = client.get_service('AdGroupCriterionService')

    print("=== 1. TUZLA REKLAM GRUBU OLUŞTURULUYOR ===")
    op_ag = client.get_type('AdGroupOperation')
    ag = op_ag.create
    ag.name = 'Tuzla'
    ag.status = client.enums.AdGroupStatusEnum.ENABLED
    ag.campaign = f'customers/{cid}/campaigns/{camp_id}'
    ag.type_ = client.enums.AdGroupTypeEnum.SEARCH_STANDARD
    ag.cpc_bid_micros = 120000000  # 120 TL

    req_ag = client.get_type('MutateAdGroupsRequest')
    req_ag.customer_id = cid
    req_ag.operations.append(op_ag)
    resp_ag = ad_group_service.mutate_ad_groups(request=req_ag)
    ag_res_name = resp_ag.results[0].resource_name
    ag_id = ag_res_name.split('/')[-1]
    print(f"Tuzla reklam grubu başarıyla oluşturuldu! ID: {ag_id}")

    print("\n=== 2. TUZLA DUYARLI ARAMA REKLAMI (RSA) OLUŞTURULUYOR ===")
    op_ad = client.get_type('AdGroupAdOperation')
    aga = op_ad.create
    aga.ad_group = ag_res_name
    aga.status = client.enums.AdGroupAdStatusEnum.ENABLED

    ad = aga.ad
    ad.final_urls.append('https://marmaracekici.com/bolgeler/tuzla-oto-cekici')

    headlines = [
        'Tuzla Oto Çekici',
        'Tuzla Oto Kurtarıcı',
        '15 Dakikada Yanınızdayız',
        '7/24 Acil Yol Yardım',
        'En Yakın Nöbetçi Çekici',
        'İçmeler & Aydınlı Çekici',
        'Hemen Arayın Gelelim',
        'Konum Atın 15 Dk\'da Gelelim',
        'Kaskolu & Sigortalı Taşıma',
        'Tuzla Çekici Numarası',
        'Uygun Fiyatlı Çekici',
        'E-5 & Şifa Çekici',
        'Tepeören & Akfırat Çekici',
        'Kredi Kartı Geçerlidir',
        '7/24 Kesintisiz Hizmet'
    ]

    for text in headlines:
        h = client.get_type('AdTextAsset')
        h.text = text
        ad.responsive_search_ad.headlines.append(h)

    descriptions = [
        'Tuzla\'da yolda mı kaldınız? En yakın nöbetçi çekici 15 dakikada anında konumunuzda!',
        'Tuzla, İçmeler, Aydınlı, Şifa ve E-5 hattında 7/24 kaskolu, güvenilir oto çekici & yol yardım.',
        'Uygun fiyat garantisi, güvenli taşıma ve kredi kartı ile ödeme kolaylığı. Hemen arayın!',
        'Otomobil, hafif ticari ve motosiklet taşıma. 7/24 acil çekici için hemen arayın.'
    ]

    for text in descriptions:
        d = client.get_type('AdTextAsset')
        d.text = text
        ad.responsive_search_ad.descriptions.append(d)

    req_ad = client.get_type('MutateAdGroupAdsRequest')
    req_ad.customer_id = cid
    req_ad.operations.append(op_ad)
    resp_ad = ad_group_ad_service.mutate_ad_group_ads(request=req_ad)
    print(f"Tuzla RSA reklamı oluşturuldu: {resp_ad.results[0].resource_name}")

    print("\n=== 3. TUZLA ANAHTAR KELİMELERİ EKLENİYOR ===")
    keywords = [
        ('tuzla çekici', 'EXACT'),
        ('tuzla çekici', 'PHRASE'),
        ('tuzla oto çekici', 'EXACT'),
        ('tuzla oto çekici', 'PHRASE'),
        ('tuzla oto kurtarma', 'EXACT'),
        ('tuzla oto kurtarma', 'PHRASE'),
        ('tuzla oto kurtarıcı', 'EXACT'),
        ('tuzla oto kurtarıcı', 'PHRASE'),
        ('tuzla yol yardım', 'EXACT'),
        ('tuzla yol yardım', 'PHRASE'),
        ('tuzla acil çekici', 'EXACT'),
        ('tuzla acil çekici', 'PHRASE'),
        ('tuzla en yakın çekici', 'EXACT'),
        ('tuzla en yakın çekici', 'PHRASE'),
        ('tuzla çekici numarası', 'EXACT'),
        ('tuzla çekici numarası', 'PHRASE'),
        ('tuzla e5 oto çekici', 'EXACT'),
        ('tuzla e5 oto çekici', 'PHRASE'),
        ('tuzla tem oto çekici', 'EXACT'),
        ('tuzla tem oto çekici', 'PHRASE'),
        ('tuzla içmeler oto çekici', 'EXACT'),
        ('tuzla içmeler oto çekici', 'PHRASE'),
        ('tuzla aydınlı oto çekici', 'EXACT'),
        ('tuzla aydınlı oto çekici', 'PHRASE'),
        ('tuzla şifa oto çekici', 'EXACT'),
        ('tuzla şifa oto çekici', 'PHRASE'),
        ('tuzla tepeören oto çekici', 'EXACT'),
        ('tuzla tepeören oto çekici', 'PHRASE'),
        ('tuzla akfırat oto çekici', 'EXACT'),
        ('tuzla akfırat oto çekici', 'PHRASE'),
        ('tuzla oto çekici 7 24', 'EXACT'),
        ('tuzla oto çekici 7 24', 'PHRASE'),
        ('tuzla oto çekici fiyatları', 'EXACT'),
        ('tuzla oto çekici fiyatları', 'PHRASE')
    ]

    kw_ops = []
    for text, match in keywords:
        op = client.get_type('AdGroupCriterionOperation')
        agc = op.create
        agc.ad_group = ag_res_name
        agc.status = client.enums.AdGroupCriterionStatusEnum.ENABLED
        agc.keyword.text = text
        agc.keyword.match_type = getattr(client.enums.KeywordMatchTypeEnum, match)
        kw_ops.append(op)

    req_kw = client.get_type('MutateAdGroupCriteriaRequest')
    req_kw.customer_id = cid
    req_kw.operations.extend(kw_ops)
    resp_kw = ag_crit_service.mutate_ad_group_criteria(request=req_kw)
    print(f"Toplam {len(resp_kw.results)} adet Tuzla anahtar kelimesi başarıyla eklendi!")

if __name__ == '__main__':
    create_tuzla_ad_group()
