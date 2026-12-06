import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

client = get_google_ads_client()
ga = client.get_service('GoogleAdsService')
cid = '8754671480'
camp_id = '24538258041'

print("=== 1. CONVERSION ACTIONS & TAG SNIPPETS ===")
q_ca = """
    SELECT conversion_action.id, conversion_action.name, conversion_action.status,
           conversion_action.primary_for_goal, conversion_action.type,
           conversion_action.counting_type, conversion_action.phone_call_duration_seconds,
           conversion_action.tag_snippets
    FROM conversion_action
    WHERE conversion_action.status = 'ENABLED'
"""
cas = list(ga.search(customer_id=cid, query=q_ca))
print(f"Enabled Conversion Actions: {len(cas)}")
for r in cas:
    ca = r.conversion_action
    print(f"  CA {ca.id} | {ca.name} | {ca.type_.name} | Primary={ca.primary_for_goal} | Count={ca.counting_type.name} | Dur={ca.phone_call_duration_seconds}s")
    for sn in ca.tag_snippets:
        if sn.event_snippet:
            print("     Snippet:", sn.event_snippet.replace('\n', ' ')[:200])

print("\n=== 2. NETWORK & AUTOMATION SETTINGS ===")
q_net = f"""
    SELECT campaign.network_settings.target_google_search,
           campaign.network_settings.target_search_network,
           campaign.network_settings.target_content_network,
           campaign.asset_automation_settings
    FROM campaign WHERE campaign.id = {camp_id}
"""
for r in ga.search(customer_id=cid, query=q_net):
    ns = r.campaign.network_settings
    print(f"  GoogleSearch={ns.target_google_search} | SearchPartners={ns.target_search_network} | Display={ns.target_content_network}")
    print("  Automation:", [(s.asset_automation_type.name, s.asset_automation_status.name) for s in r.campaign.asset_automation_settings])

print("\n=== 3. ENABLED RSAs (HEADLINES, PINS, URLS) ===")
q_ads = f"""
    SELECT ad_group_ad.ad.id, ad_group_ad.ad_strength, ad_group_ad.ad.final_urls,
           ad_group_ad.ad.responsive_search_ad.headlines,
           ad_group_ad.ad.responsive_search_ad.descriptions
    FROM ad_group_ad
    WHERE campaign.id = {camp_id} AND ad_group_ad.status = 'ENABLED'
"""
for r in ga.search(customer_id=cid, query=q_ads):
    ad = r.ad_group_ad.ad
    rsa = ad.responsive_search_ad
    print(f"  Ad {ad.id} | Güç={r.ad_group_ad.ad_strength.name} | URL={list(ad.final_urls)}")
    print("    Headlines:", [(h.text, h.pinned_field.name) for h in rsa.headlines])
    print("    Descriptions:", [d.text for d in rsa.descriptions])

print("\n=== 4. ASSETS DETAIL ===")
q_a = f"""
    SELECT campaign.id, campaign_asset.field_type, asset.id, asset.type, asset.policy_summary.approval_status,
           asset.final_urls, asset.sitelink_asset.link_text, asset.call_asset.phone_number,
           asset.callout_asset.callout_text
    FROM campaign_asset
    WHERE campaign.id = {camp_id}
"""
for r in ga.search(customer_id=cid, query=q_a):
    a = r.asset
    ft = r.campaign_asset.field_type.name
    if ft == 'SITELINK':
        print(f"  [SITELINK] {a.sitelink_asset.link_text} -> {list(a.final_urls)} ({a.policy_summary.approval_status.name})")
    elif ft == 'CALL':
        print(f"  [CALL] {a.call_asset.phone_number} ({a.policy_summary.approval_status.name})")
    elif ft == 'CALLOUT':
        print(f"  [CALLOUT] {a.callout_asset.callout_text}")
    else:
        print(f"  [{ft}] ID={a.id} ({a.policy_summary.approval_status.name})")
