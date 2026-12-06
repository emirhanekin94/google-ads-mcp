import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

c = get_google_ads_client()
ga = c.get_service('GoogleAdsService')

for name, cid, camp in [('GEBZE', '8754671480', '24538258041'), ('MARMARA', '5413577815', '24411438386')]:
    print(f"\n{'='*60}\n{name} ({cid}) - AYARLAR & PERFORMANS\n{'='*60}")
    q = f"""SELECT campaign.id, campaign.name,
                   campaign.network_settings.target_google_search,
                   campaign.network_settings.target_search_network,
                   campaign.network_settings.target_content_network,
                   campaign.geo_target_type_setting.positive_geo_target_type,
                   campaign.geo_target_type_setting.negative_geo_target_type,
                   campaign.ad_serving_optimization_status
            FROM campaign WHERE campaign.id = {camp}"""
    for r in ga.search(customer_id=cid, query=q):
        cp = r.campaign
        ns = cp.network_settings
        gt = cp.geo_target_type_setting
        print(f"Network: GoogleSearch={ns.target_google_search}, SearchPartners={ns.target_search_network}, Display={ns.target_content_network}")
        print(f"GeoType: Pos={gt.positive_geo_target_type.name}, Neg={gt.negative_geo_target_type.name}")
        print(f"AdServingOpt: {cp.ad_serving_optimization_status.name}")

    # Device breakdown
    q_dev = f"""SELECT segments.device, metrics.impressions, metrics.clicks, metrics.cost_micros, metrics.conversions
                FROM campaign WHERE campaign.id = {camp} AND segments.date DURING LAST_30_DAYS"""
    print("Device breakdown (30d):")
    for r in ga.search(customer_id=cid, query=q_dev):
        m = r.metrics
        print(f"  {r.segments.device.name}: Impr={m.impressions} Click={m.clicks} Cost={m.cost_micros/1e6:.2f}TL Conv={m.conversions}")

    # Device bid modifiers
    q_dm = f"""SELECT campaign_criterion.device.type, campaign_criterion.bid_modifier
               FROM campaign_criterion
               WHERE campaign.id = {camp} AND campaign_criterion.type = 'DEVICE'"""
    print("Device modifiers:")
    try:
        for r in ga.search(customer_id=cid, query=q_dm):
            print(f"  {r.campaign_criterion.device.type.name}: modifier={r.campaign_criterion.bid_modifier}")
    except Exception as e:
        print("  dev mod err:", e)

    # Ad schedule
    q_sch = f"""SELECT campaign_criterion.ad_schedule.day_of_week,
                       campaign_criterion.ad_schedule.start_hour,
                       campaign_criterion.ad_schedule.end_hour,
                       campaign_criterion.bid_modifier
                FROM campaign_criterion
                WHERE campaign.id = {camp} AND campaign_criterion.type = 'AD_SCHEDULE'"""
    sched = list(ga.search(customer_id=cid, query=q_sch))
    print(f"Ad schedules count: {len(sched)}")

    # Shared sets / IP exclusions count
    q_ip = f"""SELECT campaign_criterion.ip_block.ip_address
               FROM campaign_criterion
               WHERE campaign.id = {camp} AND campaign_criterion.type = 'IP_BLOCK'"""
    ips = [r.campaign_criterion.ip_block.ip_address for r in ga.search(customer_id=cid, query=q_ip)]
    print(f"IP exclusions ({len(ips)}): {ips}")
