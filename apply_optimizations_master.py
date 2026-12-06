import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def run_master_optimizations():
    client = get_google_ads_client()
    cid = '3531125048'
    camp_id = '24364938919'
    ag_id = '203854959529'
    
    ga_service = client.get_service('GoogleAdsService')
    camp_crit_service = client.get_service('CampaignCriterionService')
    ag_crit_service = client.get_service('AdGroupCriterionService')

    print("==========================================================")
    print("1. SAATLİK DÖNÜŞÜM ZAMAN PLANLAMASI GÜNCELLENİYOR...")
    print("==========================================================")
    
    # Mevcut Ad Schedule kriterlerini bul
    query_sched = f"""
        SELECT campaign_criterion.resource_name, campaign_criterion.criterion_id
        FROM campaign_criterion
        WHERE campaign.id = {camp_id} AND campaign_criterion.type = 'AD_SCHEDULE'
    """
    resp_sched = ga_service.search(customer_id=cid, query=query_sched)
    remove_ops = []
    for row in resp_sched:
        op = client.get_type('CampaignCriterionOperation')
        op.remove = row.campaign_criterion.resource_name
        remove_ops.append(op)

    if remove_ops:
        req_rem = client.get_type('MutateCampaignCriteriaRequest')
        req_rem.customer_id = cid
        req_rem.operations.extend(remove_ops)
        camp_crit_service.mutate_campaign_criteria(request=req_rem)
        print(f"Eski {len(remove_ops)} zaman planı aralığı kaldırıldı.")

    # Yeni 3 aralık (08-11 %-25, 11-18 %+20, 18-22 %+15)
    days = ['MONDAY', 'TUESDAY', 'WEDNESDAY', 'THURSDAY', 'FRIDAY', 'SATURDAY', 'SUNDAY']
    new_sched_ops = []

    for day in days:
        day_enum = getattr(client.enums.DayOfWeekEnum, day)

        # 1. Aralık: 08:00 - 11:00 (Teklif %-25 -> 0.75)
        op1 = client.get_type('CampaignCriterionOperation')
        cc1 = op1.create
        cc1.campaign = f'customers/{cid}/campaigns/{camp_id}'
        cc1.ad_schedule.day_of_week = day_enum
        cc1.ad_schedule.start_hour = 8
        cc1.ad_schedule.start_minute = client.enums.MinuteOfHourEnum.ZERO
        cc1.ad_schedule.end_hour = 11
        cc1.ad_schedule.end_minute = client.enums.MinuteOfHourEnum.ZERO
        cc1.bid_modifier = 0.75
        new_sched_ops.append(op1)

        # 2. Aralık: 11:00 - 18:00 (Teklif %+20 -> 1.20) (Altın Saatler)
        op2 = client.get_type('CampaignCriterionOperation')
        cc2 = op2.create
        cc2.campaign = f'customers/{cid}/campaigns/{camp_id}'
        cc2.ad_schedule.day_of_week = day_enum
        cc2.ad_schedule.start_hour = 11
        cc2.ad_schedule.start_minute = client.enums.MinuteOfHourEnum.ZERO
        cc2.ad_schedule.end_hour = 18
        cc2.ad_schedule.end_minute = client.enums.MinuteOfHourEnum.ZERO
        cc2.bid_modifier = 1.20
        new_sched_ops.append(op2)

        # 3. Aralık: 18:00 - 22:00 (Teklif %+15 -> 1.15) (Akşam Trafiği)
        op3 = client.get_type('CampaignCriterionOperation')
        cc3 = op3.create
        cc3.campaign = f'customers/{cid}/campaigns/{camp_id}'
        cc3.ad_schedule.day_of_week = day_enum
        cc3.ad_schedule.start_hour = 18
        cc3.ad_schedule.start_minute = client.enums.MinuteOfHourEnum.ZERO
        cc3.ad_schedule.end_hour = 22
        cc3.ad_schedule.end_minute = client.enums.MinuteOfHourEnum.ZERO
        cc3.bid_modifier = 1.15
        new_sched_ops.append(op3)

    req_new_sched = client.get_type('MutateCampaignCriteriaRequest')
    req_new_sched.customer_id = cid
    req_new_sched.operations.extend(new_sched_ops)
    camp_crit_service.mutate_campaign_criteria(request=req_new_sched)
    print(f"Toplam {len(new_sched_ops)} adet yeni optimize edilmiş zaman dilimi başarıyla eklendi!")

    print("\n==========================================================")
    print("2. YÜKSEK NİYETLİ ALTIN KELİMELER EKLENİYOR...")
    print("==========================================================")
    
    # Mevcut kelimeleri kontrol et
    query_kw = f"""
        SELECT ad_group_criterion.keyword.text, ad_group_criterion.keyword.match_type
        FROM ad_group_criterion
        WHERE ad_group.id = {ag_id} AND ad_group_criterion.type = 'KEYWORD' AND ad_group_criterion.negative = false
    """
    resp_kw = ga_service.search(customer_id=cid, query=query_kw)
    existing_kws = {(r.ad_group_criterion.keyword.text.lower(), r.ad_group_criterion.keyword.match_type.name) for r in resp_kw}

    target_keywords = [
        ('lake mutfak dolabı m2 fiyatları', 'PHRASE'),
        ('akrilik mutfak dolabı m2 fiyatları', 'PHRASE'),
        ('mutfak dolabı metre fiyatı', 'PHRASE'),
        ('marangoz mutfak dolabı yapan yerler', 'PHRASE'),
        ('mutfak dolabı yenileme fiyatları', 'PHRASE'),
        ('anadolu yakası mutfak dolabı imalatı', 'PHRASE'),
        ('ümraniye mutfak dolabı yapan yerler', 'PHRASE'),
        ('özel ölçü mutfak dolabı fiyatları', 'PHRASE'),
        ('özel yapım mutfak dolabı fiyatları', 'PHRASE'),
        ('lake mutfak dolap fiyatları', 'PHRASE'),
        ('akrilik mutfak dolap fiyatları', 'PHRASE'),
        ('mutfak dolabı imalatı', 'EXACT')
    ]

    kw_ops = []
    for text, match in target_keywords:
        if (text.lower(), match) not in existing_kws:
            op = client.get_type('AdGroupCriterionOperation')
            agc = op.create
            agc.ad_group = f'customers/{cid}/adGroups/{ag_id}'
            agc.status = client.enums.AdGroupCriterionStatusEnum.ENABLED
            agc.keyword.text = text
            agc.keyword.match_type = getattr(client.enums.KeywordMatchTypeEnum, match)
            kw_ops.append(op)
        else:
            print(f"Zaten mevcut: [{match}] {text}")

    if kw_ops:
        req_kw = client.get_type('MutateAdGroupCriteriaRequest')
        req_kw.customer_id = cid
        req_kw.operations.extend(kw_ops)
        resp_kw_mutate = ag_crit_service.mutate_ad_group_criteria(request=req_kw)
        print(f"{len(resp_kw_mutate.results)} adet yeni altın anahtar kelime başarıyla eklendi!")
    else:
        print("Eklenecek yeni anahtar kelime bulunamadı, hepsi zaten mevcut.")

    print("\n==========================================================")
    print("3. NEGATİF KELİME KALKANI SIKILAŞTIRILIYOR...")
    print("==========================================================")

    # Mevcut negatifleri kontrol et
    query_neg = f"""
        SELECT campaign_criterion.keyword.text
        FROM campaign_criterion
        WHERE campaign.id = {camp_id} AND campaign_criterion.negative = TRUE
    """
    resp_neg = ga_service.search(customer_id=cid, query=query_neg)
    existing_negs = {r.campaign_criterion.keyword.text.lower() for r in resp_neg}

    new_negatives = [
        'nasıl boyanır',
        'boyama',
        'boyama fiyatları',
        'kendin yap',
        'diy',
        'çizim programı',
        'çizimi',
        'stajyer',
        'maaşları',
        'sahibinden',
        'letgo',
        'trendyol',
        'hepsiburada',
        'ikinci el',
        'çıkma dolap',
        'çıkma mutfak dolabı',
        'tekzen'
    ]

    neg_ops = []
    for neg_text in new_negatives:
        if neg_text.lower() not in existing_negs:
            op = client.get_type('CampaignCriterionOperation')
            cc = op.create
            cc.campaign = f'customers/{cid}/campaigns/{camp_id}'
            cc.negative = True
            cc.keyword.text = neg_text
            cc.keyword.match_type = client.enums.KeywordMatchTypeEnum.PHRASE
            neg_ops.append(op)
        else:
            print(f"Negatif zaten mevcut: {neg_text}")

    if neg_ops:
        req_neg = client.get_type('MutateCampaignCriteriaRequest')
        req_neg.customer_id = cid
        req_neg.operations.extend(neg_ops)
        resp_neg_mutate = camp_crit_service.mutate_campaign_criteria(request=req_neg)
        print(f"{len(resp_neg_mutate.results)} adet yeni negatif kelime başarıyla eklendi!")
    else:
        print("Tüm negatif kelimeler zaten mevcut.")

    print("\nMaster optimizasyonlar başarıyla tamamlandı!")

if __name__ == '__main__':
    run_master_optimizations()
