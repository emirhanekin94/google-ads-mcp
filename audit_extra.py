import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def audit_extra():
    client = get_google_ads_client()
    ga_service = client.get_service('GoogleAdsService')
    cid = '3531125048'
    camp_id = '24364938919'

    print("=== 1. YAŞ GRUBU (AGE RANGE) PERFORMANSI ===")
    q_age = f"""
        SELECT 
            ad_group_criterion.age_range.type,
            metrics.clicks,
            metrics.impressions,
            metrics.cost_micros
        FROM age_range_view
        WHERE campaign.id = {camp_id}
        AND segments.date DURING LAST_30_DAYS
    """
    for r in ga_service.search(customer_id=cid, query=q_age):
        c = r.metrics.cost_micros / 1_000_000
        print(f"Yaş: {r.ad_group_criterion.age_range.type.name} | Clicks: {r.metrics.clicks} | Cost: {c:.2f} TL")

    print("\n=== 2. GÜN BAZLI PERFORMANS (DAY OF WEEK) ===")
    q_dow = f"""
        SELECT 
            segments.day_of_week,
            metrics.clicks,
            metrics.impressions,
            metrics.cost_micros
        FROM campaign
        WHERE campaign.id = {camp_id}
        AND segments.date DURING LAST_30_DAYS
    """
    dow_stats = {}
    for r in ga_service.search(customer_id=cid, query=q_dow):
        d = r.segments.day_of_week.name
        dow_stats[d] = dow_stats.get(d, {'clicks': 0, 'cost': 0})
        dow_stats[d]['clicks'] += r.metrics.clicks
        dow_stats[d]['cost'] += r.metrics.cost_micros / 1_000_000
    for d, s in sorted(dow_stats.items(), key=lambda x: x[1]['clicks'], reverse=True):
        print(f"Gün: {d} | Clicks: {s['clicks']} | Cost: {s['cost']:.2f} TL")

    print("\n=== 3. SAAT BAZLI DAĞILIM (EN ÇOK TIKLANAN SAATLER) ===")
    q_hour = f"""
        SELECT 
            segments.hour,
            metrics.clicks,
            metrics.cost_micros
        FROM campaign
        WHERE campaign.id = {camp_id}
        AND segments.date DURING LAST_30_DAYS
    """
    hour_stats = {}
    for r in ga_service.search(customer_id=cid, query=q_hour):
        h = r.segments.hour
        hour_stats[h] = hour_stats.get(h, {'clicks': 0, 'cost': 0})
        hour_stats[h]['clicks'] += r.metrics.clicks
        hour_stats[h]['cost'] += r.metrics.cost_micros / 1_000_000

    sorted_hours = sorted(hour_stats.items(), key=lambda x: x[1]['clicks'], reverse=True)
    for h, s in sorted_hours[:10]:
        print(f"Saat: {h:02d}:00 | Clicks: {s['clicks']} | Cost: {s['cost']:.2f} TL")

    print("\n=== 4. TÜM KELİMELER VE MATCH TİPLERİ SAYISI ===")
    q_kw_match = f"""
        SELECT 
            ad_group_criterion.keyword.match_type,
            ad_group_criterion.status
        FROM ad_group_criterion
        WHERE campaign.id = {camp_id}
        AND ad_group_criterion.type = 'KEYWORD'
        AND ad_group_criterion.negative = FALSE
        AND ad_group_criterion.status = 'ENABLED'
    """
    matches = {}
    for r in ga_service.search(customer_id=cid, query=q_kw_match):
        m = r.ad_group_criterion.keyword.match_type.name
        matches[m] = matches.get(m, 0) + 1
    for m, cnt in matches.items():
        print(f"Eşleşme Türü: {m} -> {cnt} adet aktif kelime")

if __name__ == '__main__':
    audit_extra()

