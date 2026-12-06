import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def apply_fixes():
    client = get_google_ads_client()
    cid = '5413577815'
    camp_id = '24411438386'

    ga_service = client.get_service('GoogleAdsService')
    ad_service = client.get_service('AdService')
    camp_crit_service = client.get_service('CampaignCriterionService')
    ag_service = client.get_service('AdGroupService')
    camp_service = client.get_service('CampaignService')

    print("=== 1. BAŞLIK SABİTLEME (SADECE PIN 1 + DKI) ===")
    targets = {
        832351933166: ('Pendik Oto Çekici', '{KeyWord:Pendik Oto Çekici}'),
        832349090069: ('Kuzey Marmara Çekici', '{KeyWord:Kuzey Marmara Çekici}'),
        832216324548: ('Kurtköy Oto Çekici', '{KeyWord:Kurtköy Oto Çekici}'),
    }

    q_ads = f"""
        SELECT ad_group_ad.ad.id, ad_group_ad.ad.resource_name,
               ad_group_ad.ad.responsive_search_ad.headlines,
               ad_group_ad.ad.responsive_search_ad.descriptions
        FROM ad_group_ad
        WHERE campaign.id = {camp_id} AND ad_group.status = 'ENABLED' AND ad_group_ad.status = 'ENABLED'
    """
    ad_ops = []
    for r in ga_service.search(customer_id=cid, query=q_ads):
        ad_id = r.ad_group_ad.ad.id
        if ad_id not in targets:
            continue
        replace_text, dki_text = targets[ad_id]
        op = client.get_type('AdOperation')
        ad_upd = op.update
        ad_upd.resource_name = r.ad_group_ad.ad.resource_name

        replaced = False
        for h in r.ad_group_ad.ad.responsive_search_ad.headlines:
            new_h = client.get_type('AdTextAsset')
            if not replaced and h.text == replace_text:
                new_h.text = dki_text
                new_h.pinned_field = client.enums.ServedAssetFieldTypeEnum.HEADLINE_1
                replaced = True
            else:
                new_h.text = h.text
            ad_upd.responsive_search_ad.headlines.append(new_h)

        for d in r.ad_group_ad.ad.responsive_search_ad.descriptions:
            new_d = client.get_type('AdTextAsset')
            new_d.text = d.text
            ad_upd.responsive_search_ad.descriptions.append(new_d)

        op.update_mask.paths.append('responsive_search_ad.headlines')
        ad_ops.append(op)

    if ad_ops:
        req_ads = client.get_type('MutateAdsRequest')
        req_ads.customer_id = cid
        req_ads.operations.extend(ad_ops)
        resp_ads = ad_service.mutate_ads(request=req_ads)
        for res in resp_ads.results:
            print(f"Güncellendi (Pin 1 DKI): {res.resource_name}")

    print("\n=== 2. KUZEY MARMARA OTOYOLU KONUM HEDEFLEMESİ EKLENİYOR ===")
    kmo_geos = [
        (9235643, 'Sultanbeyli'),
        (9209316, 'Sancaktepe'),
        (9217747, 'Çekmeköy'),
        (9248328, 'Gebze'),
        (9056749, 'Çayırova'),
    ]
    loc_ops = []
    for geo_id, name in kmo_geos:
        op = client.get_type('CampaignCriterionOperation')
        cc = op.create
        cc.campaign = f'customers/{cid}/campaigns/{camp_id}'
        cc.negative = False
        cc.location.geo_target_constant = f'geoTargetConstants/{geo_id}'
        loc_ops.append(op)

    req_loc = client.get_type('MutateCampaignCriteriaRequest')
    req_loc.customer_id = cid
    req_loc.operations.extend(loc_ops)
    resp_loc = camp_crit_service.mutate_campaign_criteria(request=req_loc)
    print(f"{len(resp_loc.results)} adet KMO güzergah ilçesi/bölgesi eklendi: Sultanbeyli, Sancaktepe, Çekmeköy, Gebze, Çayırova.")

    print("\n=== 3. TBM DENGELEMESİ (140 TL TAVAN + REKLAM GRUBU TEKLİFLERİ) ===")
    # A. Ad Group CPC Bids
    ag_bids = [
        ('202243374472', 140000000, 'Pendik -> 140 TL'),
        ('202237913232', 160000000, 'kuzey marmara -> 160 TL'),
        ('202984610395', 160000000, 'Kurtköy & Sabiha Gökçen -> 160 TL'),
    ]
    ag_ops = []
    for ag_id, bid_micros, label in ag_bids:
        op = client.get_type('AdGroupOperation')
        ag = op.update
        ag.resource_name = f'customers/{cid}/adGroups/{ag_id}'
        ag.cpc_bid_micros = bid_micros
        op.update_mask.paths.append('cpc_bid_micros')
        ag_ops.append(op)

    req_ag = client.get_type('MutateAdGroupsRequest')
    req_ag.customer_id = cid
    req_ag.operations.extend(ag_ops)
    resp_ag = ag_service.mutate_ad_groups(request=req_ag)
    print(f"{len(resp_ag.results)} reklam grubu TBM teklifi güncellendi.")

    # B. Campaign Target Spend CPC Ceiling -> 140 TL
    op_camp = client.get_type('CampaignOperation')
    camp = op_camp.update
    camp.resource_name = f'customers/{cid}/campaigns/{camp_id}'
    camp.target_spend.cpc_bid_ceiling_micros = 140000000
    op_camp.update_mask.paths.append('target_spend.cpc_bid_ceiling_micros')

    req_camp = client.get_type('MutateCampaignsRequest')
    req_camp.customer_id = cid
    req_camp.operations.append(op_camp)
    resp_camp = camp_service.mutate_campaigns(request=req_camp)
    print(f"Kampanya Maks. TBM Tavanı 140 TL olarak güncellendi: {resp_camp.results[0].resource_name}")

if __name__ == '__main__':
    apply_fixes()
