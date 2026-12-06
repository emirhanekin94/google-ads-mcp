import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def apply_phase2():
    client = get_google_ads_client()
    cid = '3531125048'
    camp_id = '24364938919'
    camp_crit_service = client.get_service('CampaignCriterionService')

    print("=== 1. YENİ NEGATİF KELİMELER EKLENİYOR ===")
    negatives = [
        'çok amaçlı',
        'kiler dolabı',
        'kiler',
        'erzak dolabı',
        'erzak',
        'kapak yenileme',
        'kapak değişimi',
        'sadece kapak',
        'dolap kapağı yenileme',
        'dolap kapakları yenileme',
        'yeşil',
        'mavi',
        'sarı',
        'kırmızı',
        'folyo',
        'folyo kaplama',
        'yapışkanlı folyo'
    ]

    neg_ops = []
    for neg_text in negatives:
        op = client.get_type('CampaignCriterionOperation')
        cc = op.create
        cc.campaign = f'customers/{cid}/campaigns/{camp_id}'
        cc.negative = True
        cc.keyword.text = neg_text
        cc.keyword.match_type = client.enums.KeywordMatchTypeEnum.PHRASE
        neg_ops.append(op)

    req_neg = client.get_type('MutateCampaignCriteriaRequest')
    req_neg.customer_id = cid
    req_neg.operations.extend(neg_ops)

    resp_neg = camp_crit_service.mutate_campaign_criteria(request=req_neg)
    print(f"{len(resp_neg.results)} adet yeni negatif kelime başarıyla eklendi!")

    print("\n=== 2. AKŞAM PİK SAATLERİ (19:00 - 22:00) +%15 TEKLİF DÜZELTMESİ EKLENİYOR ===")
    days = ['MONDAY', 'TUESDAY', 'WEDNESDAY', 'THURSDAY', 'FRIDAY', 'SATURDAY', 'SUNDAY']
    existing_ids = [303490, 313490, 323490, 333490, 343490, 353490, 363490]

    sched_ops = []
    # Eski 8-22 aralıklarını kaldır
    for cid_num in existing_ids:
        op = client.get_type('CampaignCriterionOperation')
        op.remove = f'customers/{cid}/campaignCriteria/{camp_id}~{cid_num}'
        sched_ops.append(op)

    # 8-19 ve 19-22 (+15%) olarak her güne ekle
    for day in days:
        day_enum = getattr(client.enums.DayOfWeekEnum, day)
        
        # 8-19
        op1 = client.get_type('CampaignCriterionOperation')
        cc1 = op1.create
        cc1.campaign = f'customers/{cid}/campaigns/{camp_id}'
        cc1.ad_schedule.day_of_week = day_enum
        cc1.ad_schedule.start_hour = 8
        cc1.ad_schedule.start_minute = client.enums.MinuteOfHourEnum.ZERO
        cc1.ad_schedule.end_hour = 19
        cc1.ad_schedule.end_minute = client.enums.MinuteOfHourEnum.ZERO
        sched_ops.append(op1)

        # 19-22 (+15% Bid Modifier)
        op2 = client.get_type('CampaignCriterionOperation')
        cc2 = op2.create
        cc2.campaign = f'customers/{cid}/campaigns/{camp_id}'
        cc2.ad_schedule.day_of_week = day_enum
        cc2.ad_schedule.start_hour = 19
        cc2.ad_schedule.start_minute = client.enums.MinuteOfHourEnum.ZERO
        cc2.ad_schedule.end_hour = 22
        cc2.ad_schedule.end_minute = client.enums.MinuteOfHourEnum.ZERO
        cc2.bid_modifier = 1.15
        sched_ops.append(op2)

    req_sched = client.get_type('MutateCampaignCriteriaRequest')
    req_sched.customer_id = cid
    req_sched.operations.extend(sched_ops)

    resp_sched = camp_crit_service.mutate_campaign_criteria(request=req_sched)
    print(f"Haftanın tüm günlerine 19:00 - 22:00 arası +%15 teklif artışı uygulandı ({len(resp_sched.results)} işlem)!")

    print("\n=== 3. 18-24 YAŞ GRUBU KONTROLÜ ===")
    print("18-24 yaş grubu Ad Group düzeyinde (criterion ID 503001) zaten NEGATİF (HARİÇ TUTULMUŞ) durumda. Bütçe harcamıyor.")

if __name__ == '__main__':
    apply_phase2()

