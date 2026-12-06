import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

client = get_google_ads_client()
ga = client.get_service('GoogleAdsService')

for name, cid in [("GEBZE", "8754671480"), ("MARMARA", "5413577815")]:
    print(f"\n=== {name} ({cid}) BUGUN (2026-11-26) ===")
    q = """
    SELECT campaign.id, campaign.name, campaign.status, campaign.serving_status,
           segments.date, metrics.impressions, metrics.clicks, metrics.cost_micros, metrics.conversions
    FROM campaign
    WHERE segments.date DURING TODAY
    """
    rows = list(ga.search(customer_id=cid, query=q))
    if not rows:
        print("  TODAY icin satir donmedi")
    for r in rows:
        m = r.metrics
        print(f"  {r.segments.date} | Camp {r.campaign.id} [{r.campaign.status.name}/{r.campaign.serving_status.name}] Impr={m.impressions} Click={m.clicks} Cost={m.cost_micros/1e6:.2f}TL Conv={m.conversions}")

    # Also check today's changes in change_event
    q_chg = """
    SELECT change_event.change_date_time, change_event.change_resource_type,
           change_event.resource_change_operation, change_event.changed_fields
    FROM change_event
    WHERE change_event.change_date_time DURING TODAY
    ORDER BY change_event.change_date_time DESC
    LIMIT 15
    """
    print("  Bugunku degisiklikler:")
    for r in ga.search(customer_id=cid, query=q_chg):
        ce = r.change_event
        print(f"    {ce.change_date_time} | {ce.resource_change_operation.name} {ce.change_resource_type.name} | {list(ce.changed_fields.paths)}")

    # Check ad_group_ad policy & URLs & search_impression_share today
    q_geo = """
    SELECT campaign_criterion.location.geo_target_constant,
           campaign_criterion.proximity.geo_point.latitude_in_micro_degrees,
           campaign_criterion.proximity.geo_point.longitude_in_micro_degrees,
           campaign_criterion.proximity.radius,
           campaign_criterion.negative
    FROM campaign_criterion
    WHERE campaign.status = 'ENABLED'
    """
    print("  Hedefleme (Geo/Proximity):")
    for r in ga.search(customer_id=cid, query=q_geo):
        cc = r.campaign_criterion
        if cc.location.geo_target_constant:
            print(f"    LOC {cc.location.geo_target_constant} neg={cc.negative}")
        if cc.proximity.radius:
            print(f"    PROX r={cc.proximity.radius} lat={cc.proximity.geo_point.latitude_in_micro_degrees} neg={cc.negative}")
