import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

c = get_google_ads_client()
ga = c.get_service('GoogleAdsService')
cid = '8754671480'
camp = '24538258041'

print("=== 1. GUNLUK PERFORMANS (SON 7 GUN) ===")
q1 = f"""SELECT segments.date, metrics.impressions, metrics.clicks, metrics.cost_micros,
                metrics.average_cpc, metrics.conversions, metrics.all_conversions,
                metrics.search_impression_share, metrics.search_top_impression_share,
                metrics.search_absolute_top_impression_share
         FROM campaign WHERE campaign.id = {camp} AND segments.date DURING LAST_7_DAYS
         ORDER BY segments.date DESC"""
for r in ga.search(customer_id=cid, query=q1):
    m = r.metrics
    print(f"  {r.segments.date}: Impr={m.impressions} Click={m.clicks} Cost={m.cost_micros/1e6:.2f}TL "
          f"AvgCPC={m.average_cpc/1e6:.2f}TL Conv={m.conversions} AllConv={m.all_conversions} | "
          f"IS={m.search_impression_share:.0%} TopIS={m.search_top_impression_share:.0%} AbsTop={m.search_absolute_top_impression_share:.0%}")

print("\n=== 2. AD GROUP PERFORMANSI (SON 7 GUN) ===")
q2 = f"""SELECT ad_group.id, ad_group.name, ad_group.status,
                metrics.impressions, metrics.clicks, metrics.cost_micros, metrics.conversions
         FROM ad_group WHERE campaign.id = {camp} AND segments.date DURING LAST_7_DAYS"""
for r in ga.search(customer_id=cid, query=q2):
    m = r.metrics
    print(f"  AG '{r.ad_group.name}' [{r.ad_group.status.name}]: Impr={m.impressions} Click={m.clicks} Cost={m.cost_micros/1e6:.2f}TL Conv={m.conversions}")

print("\n=== 3. SEKERPINAR REKLAMLARI ONAY DURUMU ===")
q_ads = f"""SELECT ad_group.name, ad_group_ad.ad.id, ad_group_ad.ad_strength,
                   ad_group_ad.policy_summary.approval_status, ad_group_ad.policy_summary.review_status
            FROM ad_group_ad WHERE campaign.id = {camp} AND ad_group_ad.status = 'ENABLED'"""
for r in ga.search(customer_id=cid, query=q_ads):
    a = r.ad_group_ad
    print(f"  [{r.ad_group.name}] Ad {a.ad.id} | Strength={a.ad_strength.name} | {a.policy_summary.approval_status.name}/{a.policy_summary.review_status.name}")

print("\n=== 4. ARAMA TERIMLERI (27-28 KASIM) ===")
q_st = f"""SELECT segments.date, ad_group.name, search_term_view.search_term,
                  metrics.impressions, metrics.clicks, metrics.cost_micros, metrics.conversions
           FROM search_term_view
           WHERE campaign.id = {camp} AND segments.date BETWEEN '2026-11-27' AND '2026-11-28'
           ORDER BY segments.date DESC, metrics.clicks DESC, metrics.impressions DESC"""
for r in ga.search(customer_id=cid, query=q_st):
    m = r.metrics
    if m.clicks > 0 or m.impressions >= 2:
        print(f"  {r.segments.date} [{r.ad_group.name}] '{r.search_term_view.search_term}' | "
              f"Impr={m.impressions} Click={m.clicks} Cost={m.cost_micros/1e6:.2f}TL Conv={m.conversions}")

print("\n=== 5. CALL VIEW (TUM ARAMALAR) ===")
q_cv = f"""SELECT call_view.start_call_date_time, call_view.call_duration_seconds,
                  call_view.call_status, call_view.type
           FROM call_view WHERE campaign.id = {camp}"""
calls = list(ga.search(customer_id=cid, query=q_cv))
print(f"  Toplam call_view kaydi: {len(calls)}")
for r in calls:
    cv = r.call_view
    print(f"    {cv.start_call_date_time} | dur={cv.call_duration_seconds}s | {cv.call_status.name}")

print("\n=== 6. DONUSUM DAGILIMI (SON 7 GUN) ===")
q_cs = f"""SELECT segments.date, segments.conversion_action_name, metrics.conversions, metrics.all_conversions
           FROM campaign WHERE campaign.id = {camp} AND segments.date DURING LAST_7_DAYS"""
rows = list(ga.search(customer_id=cid, query=q_cs))
for r in rows:
    print(f"  {r.segments.date} | '{r.segments.conversion_action_name}' | Conv={r.metrics.conversions} AllConv={r.metrics.all_conversions}")
if not rows:
    print("  (Son 7 gunde henuz donusum yazilmamis)")
