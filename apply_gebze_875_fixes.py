import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def main():
    client = get_google_ads_client()
    cid = '8754671480'
    camp_id = '24538258041'
    ad_id = '832657311263'

    ga = client.get_service('GoogleAdsService')
    camp_crit = client.get_service('CampaignCriterionService')
    ag_crit = client.get_service('AdGroupCriterionService')
    ad_srv = client.get_service('AdService')

    print("=== 1. 'oto sanayi' NEGATİF ÇAKIŞMASI KALDIRILIYOR ===")
    q_neg = f"""
        SELECT campaign_criterion.resource_name, campaign_criterion.keyword.text
        FROM campaign_criterion
        WHERE campaign.id = {camp_id} AND campaign_criterion.type = 'KEYWORD' AND campaign_criterion.negative = TRUE
    """
    rem_ops = []
    for r in ga.search(customer_id=cid, query=q_neg):
        if r.campaign_criterion.keyword.text.lower() == 'oto sanayi':
            op = client.get_type('CampaignCriterionOperation')
            op.remove = r.campaign_criterion.resource_name
            rem_ops.append(op)
    if rem_ops:
        req = client.get_type('MutateCampaignCriteriaRequest')
        req.customer_id = cid
        req.operations.extend(rem_ops)
        camp_crit.mutate_campaign_criteria(request=req)
        print("'oto sanayi' negatifi kaldırıldı (gebze oto sanayi çekici artık engellenmiyor).")

    print("\n=== 2. SEÇİCİ RARELY_SERVED TEMİZLİĞİ (ARAMA GELEBİLECEK KELİMELER KORUNUYOR) ===")
    # Only pause ultra-narrow niche / tiny-neighborhood dead keywords; keep ALL main Gebze, OSB, E5/TEM, and major neighborhood keywords!
    to_pause_texts = {
        'elektrikli araç çekici gebze',
        'gebze aparatlı çekici',
        'gebze hasarsız çekici',
        'gebze kapalı otopark çekici',
        'gebze ticari araç çekici',
        'gebze şehirlerarası çekici',
        'arapçeşme çekici',
        'barış mahallesi çekici',
        'kirazpınar çekici',
        'mevlana mahallesi çekici',
    }
    q_kw = f"""
        SELECT ad_group_criterion.resource_name, ad_group_criterion.keyword.text, ad_group_criterion.system_serving_status
        FROM ad_group_criterion
        WHERE campaign.id = {camp_id} AND ad_group_criterion.status = 'ENABLED'
          AND ad_group_criterion.type = 'KEYWORD' AND ad_group_criterion.negative = false
          AND ad_group_criterion.system_serving_status = 'RARELY_SERVED'
    """
    pause_ops = []
    paused_names = []
    for r in ga.search(customer_id=cid, query=q_kw):
        txt = r.ad_group_criterion.keyword.text.lower()
        if txt in to_pause_texts:
            op = client.get_type('AdGroupCriterionOperation')
            agc = op.update
            agc.resource_name = r.ad_group_criterion.resource_name
            agc.status = client.enums.AdGroupCriterionStatusEnum.PAUSED
            op.update_mask.paths.append('status')
            pause_ops.append(op)
            paused_names.append(txt)
    if pause_ops:
        req_p = client.get_type('MutateAdGroupCriteriaRequest')
        req_p.customer_id = cid
        req_p.operations.extend(pause_ops)
        resp_p = ag_crit.mutate_ad_group_criteria(request=req_p)
        print(f"{len(resp_p.results)} adet en dar ölü kelime duraklatıldı (Gebze OSB/Merkez/E5/TEM/mahalle kelimeleri KORUNDU).")

    print("\n=== 3. REKLAM 832657311263 — 1. POZİSYONDA TAM 3 BAŞLIK (DKI DAHİL), 2 VE 3 PİNSİZ ===")
    q_ad = f"""
        SELECT ad_group_ad.ad.resource_name,
               ad_group_ad.ad.responsive_search_ad.headlines,
               ad_group_ad.ad.responsive_search_ad.descriptions
        FROM ad_group_ad
        WHERE ad_group_ad.ad.id = {ad_id}
    """
    pin1_set = {'{KeyWord:Gebze Oto Çekici}', 'Gebze 7/24 Acil Çekici', 'Gebze En Yakın Oto Çekici'}
    for r in ga.search(customer_id=cid, query=q_ad):
        op_ad = client.get_type('AdOperation')
        ad_upd = op_ad.update
        ad_upd.resource_name = r.ad_group_ad.ad.resource_name
        for h in r.ad_group_ad.ad.responsive_search_ad.headlines:
            nh = client.get_type('AdTextAsset')
            nh.text = h.text
            if h.text in pin1_set:
                nh.pinned_field = client.enums.ServedAssetFieldTypeEnum.HEADLINE_1
            ad_upd.responsive_search_ad.headlines.append(nh)
        for d in r.ad_group_ad.ad.responsive_search_ad.descriptions:
            nd = client.get_type('AdTextAsset')
            nd.text = d.text
            ad_upd.responsive_search_ad.descriptions.append(nd)
        op_ad.update_mask.paths.append('responsive_search_ad.headlines')
        req_ad = client.get_type('MutateAdsRequest')
        req_ad.customer_id = cid
        req_ad.operations.append(op_ad)
        resp_ad = ad_srv.mutate_ads(request=req_ad)
        print("Reklam güncellendi:", resp_ad.results[0].resource_name)

if __name__ == '__main__':
    main()
