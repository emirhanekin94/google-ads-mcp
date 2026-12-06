import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

client = get_google_ads_client()
ga = client.get_service('GoogleAdsService')

for name, cid in [("GEBZE", "8754671480"), ("MARMARA", "5413577815")]:
    print(f"\n=== {name} ({cid}) ===")
    q = """
    SELECT campaign.id, campaign.name, campaign.status,
           campaign.bidding_strategy_type,
           campaign.target_spend.cpc_bid_ceiling_micros,
           campaign.manual_cpc.enhanced_cpc_enabled,
           campaign_budget.amount_micros
    FROM campaign
    WHERE campaign.status != 'REMOVED'
    """
    for r in ga.search(customer_id=cid, query=q):
        c = r.campaign
        print(f"Camp {c.id} '{c.name}': status={c.status.name} strat={c.bidding_strategy_type.name} "
              f"target_spend_ceiling={c.target_spend.cpc_bid_ceiling_micros/1e6:.2f} TL "
              f"bud={r.campaign_budget.amount_micros/1e6:.0f} TL")

    q_today = """
    SELECT segments.date, segments.hour, metrics.impressions, metrics.clicks, metrics.cost_micros, metrics.conversions
    FROM campaign
    WHERE segments.date DURING LAST_7_DAYS
    ORDER BY segments.date DESC, segments.hour DESC
    """
    print("Saatlik (son 7 gun, impr>0):")
    for r in ga.search(customer_id=cid, query=q_today):
        m = r.metrics
        if m.impressions > 0 or m.clicks > 0:
            print(f"  {r.segments.date} {r.segments.hour:02d}:00 | Impr={m.impressions} Click={m.clicks} Cost={m.cost_micros/1e6:.2f}TL Conv={m.conversions}")

    q_conv_stats = """
    SELECT segments.conversion_action_name, segments.conversion_action, metrics.all_conversions, metrics.conversions
    FROM campaign
    WHERE segments.date DURING LAST_30_DAYS
    """
    print("Donusum dagilimi (son 30 gun):")
    for r in ga.search(customer_id=cid, query=q_conv_stats):
        print(f"  {r.segments.conversion_action_name} | conv={r.metrics.conversions} all_conv={r.metrics.all_conversions}")

    # Check landing page experience / ads final_urls & url status
    q_ad = """
    SELECT ad_group.name, ad_group_ad.ad.id, ad_group_ad.ad.final_urls,
           ad_group_ad.policy_summary.approval_status, ad_group_ad.ad_strength
    FROM ad_group_ad
    WHERE ad_group_ad.status = 'ENABLED' AND ad_group.status = 'ENABLED'
    """
    print("Aktif Reklamlar:")
    for r in ga.search(customer_id=cid, query=q_ad):
        ad = r.ad_group_ad
        print(f"  [{r.ad_group.name}] Ad {ad.ad.id} | Strength={ad.ad_strength.name} | Approval={ad.policy_summary.approval_status.name} | URLs={list(ad.ad.final_urls)}")
