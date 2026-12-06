from server import get_google_ads_client

def get_hourly():
    client = get_google_ads_client()
    ga_service = client.get_service('GoogleAdsService')
    query = """
        SELECT
            segments.hour,
            segments.date,
            metrics.impressions,
            metrics.clicks,
            metrics.cost_micros
        FROM campaign
        WHERE campaign.id = 23138780865
          AND segments.date DURING LAST_14_DAYS
        ORDER BY segments.date DESC, segments.hour ASC
    """
    response = ga_service.search(customer_id='2098446709', query=query)
    hourly_agg = {}
    daily_hourly = {}
    
    for row in response:
        h = int(row.segments.hour)
        date = str(row.segments.date)
        clicks = int(row.metrics.clicks)
        impr = int(row.metrics.impressions)
        cost = row.metrics.cost_micros / 1_000_000.0
        
        if h not in hourly_agg:
            hourly_agg[h] = {'clicks': 0, 'impr': 0, 'cost': 0.0}
        hourly_agg[h]['clicks'] += clicks
        hourly_agg[h]['impr'] += impr
        hourly_agg[h]['cost'] += cost
        
        if date not in daily_hourly:
            daily_hourly[date] = []
        if clicks > 0 or cost > 0:
            daily_hourly[date].append((h, clicks, cost))

    print("=== SON 14 GÜN TOPLAM SAATLİK DAĞILIM ===")
    total_cost = sum(v['cost'] for v in hourly_agg.values())
    total_clicks = sum(v['clicks'] for v in hourly_agg.values())
    print(f"Toplam Harcama: {total_cost:.2f} TL | Toplam Tıklama: {total_clicks}\n")
    
    for h in sorted(hourly_agg.keys()):
        d = hourly_agg[h]
        pct = (d['cost'] / total_cost * 100) if total_cost > 0 else 0
        bar = "█" * int(pct // 2)
        print(f"Saat {h:02d}:00 - {h+1:02d}:00 | Tık: {d['clicks']:2d} | Gösterim: {d['impr']:3d} | Harcama: {d['cost']:7.2f} TL (%{pct:4.1f}) {bar}")
        
    print("\n=== GÜN BAZINDA HARCAMA SAATLERİ (ÖRNEK GÜNLER) ===")
    for date in sorted(daily_hourly.keys(), reverse=True)[:5]:
        entries = daily_hourly[date]
        hours_str = ", ".join([f"{h:02d}:00 ({c} tık, {cost:.0f} TL)" for h, c, cost in entries])
        print(f"{date}: {hours_str if hours_str else 'Harcama yok'}")

if __name__ == "__main__":
    get_hourly()

