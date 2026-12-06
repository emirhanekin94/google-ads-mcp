import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def main():
    client = get_google_ads_client()
    cid = '5413577815'
    camp_id = '24411438386'
    kmo_ad_id = '832349090069'

    ga = client.get_service('GoogleAdsService')
    camp_crit = client.get_service('CampaignCriterionService')
    ad_srv = client.get_service('AdService')

    print("=== 1. KAMPANYA NEGATİFLERİ EKLENİYOR (lastik, zorlu oto, oksijen) ===")
    q_neg = f"SELECT campaign_criterion.keyword.text FROM campaign_criterion WHERE campaign.id = {camp_id} AND campaign_criterion.type = 'KEYWORD' AND campaign_criterion.negative = TRUE"
    existing = {r.campaign_criterion.keyword.text.lower() for r in ga.search(customer_id=cid, query=q_neg)}
    new_negs = ['lastik', 'zorlu oto', 'oksijen']
    neg_ops = []
    for n in new_negs:
        if n not in existing:
            op = client.get_type('CampaignCriterionOperation')
            cc = op.create
            cc.campaign = f'customers/{cid}/campaigns/{camp_id}'
            cc.negative = True
            cc.keyword.text = n
            cc.keyword.match_type = client.enums.KeywordMatchTypeEnum.PHRASE
            neg_ops.append(op)
    if neg_ops:
        req = client.get_type('MutateCampaignCriteriaRequest')
        req.customer_id = cid
        req.operations.extend(neg_ops)
        resp = camp_crit.mutate_campaign_criteria(request=req)
        print(f"{len(resp.results)} adet negatif eklendi: {[op.create.keyword.text for op in neg_ops]}")
    else:
        print("Negatifler zaten ekli.")

    print("\n=== 2. KUZEY MARMARA REKLAMI (832349090069) GÜÇLENDİRİLİYOR ===")
    # 3 distinct keyword-matched headlines pinned to HEADLINE_1 (satisfies Pin 1 AND gives Google combinations for EXCELLENT)
    # Plus diverse, high-intent non-repetitive headlines covering every KMO/otoyol/otoban/kurnaköy keyword
    headlines = [
        ('{KeyWord:Kuzey Marmara Çekici}', True),
        ('Kuzey Marmara Otoyolu Çekici', True),
        ('KMO & Otoyol Acil Oto Çekici', True),
        ('Kuzey Marmara Yol Yardım', False),
        ('Kuzey Marmara Oto Kurtarma', False),
        ('Otoban & Otoyol Oto Çekici', False),
        ('KMO Çekici | 7/24 Nöbetçi', False),
        ('Kurnaköy & Mecidiye Çekici', False),
        ('15 Dakikada Otoyoldayız', False),
        ('Gişelere En Yakın Kurtarıcı', False),
        ('Hemen Arayın 15 Dk\'da Gelelim', False),
        ('Kaskolu & Hasarsız Taşıma', False),
        ('Telefonda Net Sabit Fiyat', False),
        ('Kayar Kasa Otoyol Kurtarıcı', False),
        ('Kredi Kartı & POS Geçerlidir', False),
    ]
    descriptions = [
        "Kuzey Marmara Otoyolu'nda yolda mı kaldınız? En yakın çekicimiz 15 dk'da yanınızda!",
        "KMO gişeleri, Kurnaköy, Mecidiye ve otoyol hattında 7/24 kaskolu acil oto kurtarma.",
        "Otoban ve otoyol çekici hizmeti: emniyet şeridinde güvenli yükleme, telefonda sabit fiyat.",
        "Otomobil, SUV ve hafif ticari araçlar için 7/24 kesintisiz Kuzey Marmara yol yardım."
    ]

    op_ad = client.get_type('AdOperation')
    ad_upd = op_ad.update
    ad_upd.resource_name = f'customers/{cid}/ads/{kmo_ad_id}'
    for txt, pin1 in headlines:
        h = client.get_type('AdTextAsset')
        h.text = txt
        if pin1:
            h.pinned_field = client.enums.ServedAssetFieldTypeEnum.HEADLINE_1
        ad_upd.responsive_search_ad.headlines.append(h)
    for txt in descriptions:
        d = client.get_type('AdTextAsset')
        d.text = txt
        ad_upd.responsive_search_ad.descriptions.append(d)
    op_ad.update_mask.paths.append('responsive_search_ad.headlines')
    op_ad.update_mask.paths.append('responsive_search_ad.descriptions')

    req_ad = client.get_type('MutateAdsRequest')
    req_ad.customer_id = cid
    req_ad.operations.append(op_ad)
    resp_ad = ad_srv.mutate_ads(request=req_ad)
    print("KMO Reklamı güncellendi:", resp_ad.results[0].resource_name)

    # Check updated Ad Strength
    q_chk = f"SELECT ad_group_ad.ad.id, ad_group_ad.ad_strength, ad_group_ad.policy_summary.approval_status FROM ad_group_ad WHERE ad_group_ad.ad.id = {kmo_ad_id}"
    for r in ga.search(customer_id=cid, query=q_chk):
        print(f"DOĞRULAMA -> Ad {r.ad_group_ad.ad.id} | Yeni Güç: {r.ad_group_ad.ad_strength.name} | Onay: {r.ad_group_ad.policy_summary.approval_status.name}")

if __name__ == '__main__':
    main()
