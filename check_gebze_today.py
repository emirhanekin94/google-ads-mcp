import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

c = get_google_ads_client()
ga = c.get_service('GoogleAdsService')
cid = '8754671480'
camp = '24538258041'

print("=== 1. GUNLUK OZET (SON 4 GUN) ===")
q_day = f"""SELECT segments.date, metrics.impressions, metrics.clicks, metrics.cost_micros,
                   metrics.average_cpc, metrics.conversions, metrics.all_conversions,
                   metrics.search_impression_share, metrics.search_top_impression_share,
                   metrics.search_absolute_top_impression_share
            FROM campaign
            WHERE campaign.id = {camp} AND segments.date DURING LAST_7_DAYS
            ORDER BY segments.date DESC"""
for r in ga.search(customer_id=cid, query=q_day):
    m = r.metrics
    print(f"  {r.segments.date}: Impr={m.impressions} Click={m.clicks} Cost={m.cost_micros/1e6:.2f}TL "
          f"AvgCPC={m.average_cpc/1e6:.2f}TL Conv={m.conversions} AllConv={m.all_conversions} | "
          f"IS={m.search_impression_share:.0%} TopIS={m.search_top_impression_share:.0%} AbsTop={m.search_absolute_top_impression_share:.0%}")

print("\n=== 2. BUGUN TIKLAMA TIPLERI (CLICK_TYPE) ===")
q_ct = f"""SELECT segments.date, segments.click_type, metrics.clicks, metrics.impressions, metrics.cost_micros
           FROM campaign
           WHERE campaign.id = {camp} AND segments.date DURING TODAY"""
for r in ga.search(customer_id=cid, query=q_ct):
    m = r.metrics
    print(f"  {r.segments.click_type.name}: Clicks={m.clicks} Impr={m.impressions} Cost={m.cost_micros/1e6:.2f}TL")

print("\n=== 3. BUGUN SAATLIK KIRILIM ===")
q_hr = f"""SELECT segments.hour, metrics.impressions, metrics.clicks, metrics.cost_micros, metrics.conversions
           FROM campaign
           WHERE campaign.id = {camp} AND segments.date DURING TODAY
           ORDER BY segments.hour ASC"""
for r in ga.search(customer_id=cid, query=q_hr):
    m = r.metrics
    if m.impressions > 0 or m.clicks > 0:
        print(f"  {r.segments.hour:02d}:00 | Impr={m.impressions} Click={m.clicks} Cost={m.cost_micros/1e6:.2f}TL Conv={m.conversions}")

print("\n=== 4. BUGUN ARAMA TERIMLERI (TODAY) ===")
q_st = f"""SELECT search_term_view.search_term, search_term_view.status,
                  metrics.impressions, metrics.clicks, metrics.cost_micros, metrics.conversions
           FROM search_term_view
           WHERE campaign.id = {camp} AND segments.date DURING TODAY
           ORDER BY metrics.clicks DESC, metrics.impressions DESC"""
for r in ga.search(customer_id=cid, query=q_st):
    st = r.search_term_view
    m = r.metrics
    print(f"  '{st.search_term}' [{st.status.name}] | Impr={m.impressions} Click={m.clicks} Cost={m.cost_micros/1e6:.2f}TL Conv={m.conversions}")

print("\n=== 5. YERLESTIRME / LOKASYON (BUGUN) ===")
q_geo = f"""SELECT geographic_view.country_criterion_id, geographic_view.location_type,
                   campaign.id, metrics.impressions, metrics.clicks, metrics.cost_micros
            FROM geographic_view
            WHERE campaign.id = {camp} AND segments.date DURING TODAY"""
for r in ga.search(customer_id=cid, query=q_geo):
    m = r.metrics
    if m.clicks > 0 or m.impressions > 0:
        print(f"  LocType={r.geographic_view.location_type.name} | Impr={m.impressions} Click={m.clicks} Cost={m.cost_micros/1e6:.2f}TL")

print("\n=== 6. TELEFON UZANTISI / CALL VIEW (SON 7 GUN) ===")
q_call = f"""SELECT call_view.call_duration_seconds, call_view.call_status, call_view.call_tracking_display_location,
                    call_view.start_call_date_time, call_view.type
             FROM call_view
             WHERE campaign.id = {camp}"""
try:
    calls = list(ga.search(customer_id=cid, query=q_call))
    print(f"  Call count: {len(calls)}")
    for r in calls:
        cv = r.call_view
        print(f"    {cv.start_call_date_time} | dur={cv.call_duration_seconds}s | status={cv.call_status.name} | type={cv.type.name}")
except Exception as e:
    print("  Call view:", e)
