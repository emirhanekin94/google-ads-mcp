import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

c = get_google_ads_client()
ga = c.get_service('GoogleAdsService')

for cid in ['2098446709', '5413577815']:
    print("\n" + "="*70)
    try:
        q_cust = "SELECT customer.id, customer.descriptive_name, customer.status, customer.currency_code FROM customer LIMIT 1"
        for r in ga.search(customer_id=cid, query=q_cust):
            print(f"HESAP: {r.customer.id} | '{r.customer.descriptive_name}' | Status={r.customer.status.name}")
    except Exception as e:
        print(f"HESAP {cid} ERISIM HATASI: {e}")
        continue

    print("\n--- CONVERSION ACTIONS ---")
    q_ca = """SELECT conversion_action.id, conversion_action.name, conversion_action.status,
                     conversion_action.category, conversion_action.origin,
                     conversion_action.primary_for_goal, conversion_action.counting_type,
                     conversion_action.phone_call_duration_seconds,
                     conversion_action.tag_snippets
              FROM conversion_action"""
    for r in ga.search(customer_id=cid, query=q_ca):
        ca = r.conversion_action
        print(f"  ID={ca.id} | '{ca.name}' | Status={ca.status.name} | Cat={ca.category.name} | "
              f"Origin={ca.origin.name} | Primary={ca.primary_for_goal} | Count={ca.counting_type.name} | "
              f"CallDur={ca.phone_call_duration_seconds}s")
        for ts in ca.tag_snippets:
            if ts.type_.name == 'WEBPAGE_ONCLICK' and ts.event_snippet and 'send_to' in ts.event_snippet:
                for line in ts.event_snippet.splitlines():
                    if 'send_to' in line:
                        print("    ->", line.strip())

    print("\n--- KAMPANYALAR (SON 30 GUN) ---")
    q_cmp = """SELECT campaign.id, campaign.name, campaign.status, campaign.serving_status,
                      metrics.impressions, metrics.clicks, metrics.cost_micros,
                      metrics.conversions, metrics.all_conversions
               FROM campaign
               WHERE segments.date DURING LAST_30_DAYS AND campaign.status != 'REMOVED'"""
    for r in ga.search(customer_id=cid, query=q_cmp):
        cp = r.campaign; m = r.metrics
        print(f"  Camp {cp.id} '{cp.name}' [{cp.status.name}/{cp.serving_status.name}] | "
              f"Impr={m.impressions} Click={m.clicks} Cost={m.cost_micros/1e6:.2f}TL "
              f"Conv={m.conversions} AllConv={m.all_conversions}")

    print("\n--- DONUSUM DAGILIMI (SON 30 GUN) ---")
    q_cs = """SELECT campaign.id, segments.conversion_action_name, segments.conversion_action,
                     metrics.conversions, metrics.all_conversions
              FROM campaign WHERE segments.date DURING LAST_30_DAYS"""
    rows = list(ga.search(customer_id=cid, query=q_cs))
    if not rows:
        print("  (Son 30 gunde hic donusum kaydedilmemis)")
    for r in rows:
        print(f"  Camp {r.campaign.id} | '{r.segments.conversion_action_name}' ({r.segments.conversion_action}) | "
              f"Conv={r.metrics.conversions} AllConv={r.metrics.all_conversions}")

    print("\n--- CALL VIEW (SON 30 GUN ARAMALAR) ---")
    q_cv = """SELECT campaign.id, call_view.start_call_date_time, call_view.call_duration_seconds,
                     call_view.call_status, call_view.type
              FROM call_view"""
    calls = list(ga.search(customer_id=cid, query=q_cv))
    print(f"  Toplam arama kaydi: {len(calls)}")
    for r in calls[-20:]:
        cv = r.call_view
        print(f"    Camp {r.campaign.id} | {cv.start_call_date_time} | dur={cv.call_duration_seconds}s | {cv.call_status.name} | {cv.type.name}")

    print("\n--- AKTIF REKLAM URL'LERI & CALL ASSET ---")
    q_ad = """SELECT ad_group.name, ad_group_ad.ad.id, ad_group_ad.ad.final_urls, ad_group_ad.status
              FROM ad_group_ad WHERE ad_group_ad.status = 'ENABLED' AND ad_group.status = 'ENABLED' LIMIT 15"""
    for r in ga.search(customer_id=cid, query=q_ad):
        print(f"  [{r.ad_group.name}] Ad {r.ad_group_ad.ad.id} -> {list(r.ad_group_ad.ad.final_urls)}")

    q_ca2 = """SELECT campaign.id, campaign_asset.status, campaign_asset.primary_status,
                      asset.call_asset.phone_number, asset.call_asset.call_conversion_action,
                      asset.call_asset.call_conversion_reporting_state
               FROM campaign_asset WHERE campaign_asset.field_type = 'CALL'"""
    for r in ga.search(customer_id=cid, query=q_ca2):
        ca = r.asset.call_asset
        print(f"  CallAsset Camp={r.campaign.id}: {ca.phone_number} | status={r.campaign_asset.status.name}/{r.campaign_asset.primary_status.name} | "
              f"conv_action={ca.call_conversion_action} | state={ca.call_conversion_reporting_state.name}")

