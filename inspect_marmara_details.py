import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

client = get_google_ads_client()
ga_service = client.get_service('GoogleAdsService')
cid = '5413577815'
camp_id = '24411438386'

print('=== LOCATIONS ===')
q_loc = f"""
    SELECT campaign_criterion.resource_name, campaign_criterion.criterion_id, campaign_criterion.location.geo_target_constant, campaign_criterion.negative
    FROM campaign_criterion
    WHERE campaign.id = {camp_id} AND campaign_criterion.type = 'LOCATION'
"""
locs = list(ga_service.search(customer_id=cid, query=q_loc))
geo_ids = [str(r.campaign_criterion.criterion_id) for r in locs]
q_geo = f"SELECT geo_target_constant.id, geo_target_constant.name, geo_target_constant.target_type FROM geo_target_constant WHERE geo_target_constant.id IN ({','.join(geo_ids)})"
geo_map = {r.geo_target_constant.id: f"{r.geo_target_constant.name} ({r.geo_target_constant.target_type})" for r in ga_service.search(customer_id=cid, query=q_geo)}
for r in locs:
    cc = r.campaign_criterion
    tag = 'NEG' if cc.negative else 'POS'
    print(f"{tag} | {cc.criterion_id} | {geo_map.get(cc.criterion_id)} | {cc.resource_name}")

print('\n=== ENABLED ADS ===')
q_ads = f"""
    SELECT ad_group.id, ad_group.name, ad_group.cpc_bid_micros, ad_group_ad.ad.id, ad_group_ad.resource_name, ad_group_ad.ad.final_urls, ad_group_ad.ad.responsive_search_ad.headlines, ad_group_ad.ad.responsive_search_ad.descriptions, ad_group_ad.ad.responsive_search_ad.path1, ad_group_ad.ad.responsive_search_ad.path2
    FROM ad_group_ad
    WHERE campaign.id = {camp_id} AND ad_group.status = 'ENABLED' AND ad_group_ad.status = 'ENABLED'
"""
for r in ga_service.search(customer_id=cid, query=q_ads):
    ag = r.ad_group
    ad = r.ad_group_ad.ad
    rsa = ad.responsive_search_ad
    print(f"AG: {ag.name} (ID: {ag.id}, CPC: {ag.cpc_bid_micros/1e6}) | Ad ID: {ad.id} | URL: {list(ad.final_urls)} | Paths: {rsa.path1}/{rsa.path2}")
    print("  Headlines:", [(h.text, h.pinned_field.name) for h in rsa.headlines])
    print("  Descriptions:", [(d.text, d.pinned_field.name) for d in rsa.descriptions])
