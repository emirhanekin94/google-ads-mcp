import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

client = get_google_ads_client()
ga_service = client.get_service('GoogleAdsService')
cid = '5413577815'
camp_id = '24411438386'

print("=== 1. CONVERSION TAG SNIPPETS & CAMPAIGN GOALS ===")
q_ca = """
    SELECT conversion_action.id, conversion_action.name, conversion_action.status,
           conversion_action.primary_for_goal, conversion_action.type,
           conversion_action.tag_snippets
    FROM conversion_action
    WHERE conversion_action.status = 'ENABLED'
"""
for r in ga_service.search(customer_id=cid, query=q_ca):
    ca = r.conversion_action
    print(f"CA {ca.id} | {ca.name} | {ca.type_.name} | Primary={ca.primary_for_goal}")
    for sn in ca.tag_snippets:
        if sn.event_snippet:
            print("   Event Snippet:", sn.event_snippet.replace('\n', ' ')[:250])

q_ccg = f"""
    SELECT campaign_conversion_goal.category, campaign_conversion_goal.origin, campaign_conversion_goal.biddable
    FROM campaign_conversion_goal
    WHERE campaign.id = {camp_id}
"""
print("\nCampaign Conversion Goals:")
for r in ga_service.search(customer_id=cid, query=q_ccg):
    g = r.campaign_conversion_goal
    print(f"  {g.category.name} | {g.origin.name} | biddable={g.biddable}")

print("\n=== 2. CAMPAIGN ASSETS DETAIL & APPROVAL STATUS ===")
q_assets = f"""
    SELECT campaign.id, campaign_asset.field_type, campaign_asset.status,
           asset.id, asset.name, asset.type, asset.policy_summary.approval_status,
           asset.final_urls,
           asset.sitelink_asset.link_text, asset.sitelink_asset.description1,
           asset.callout_asset.callout_text,
           asset.call_asset.phone_number, asset.call_asset.call_conversion_reporting_state,
           asset.structured_snippet_asset.header, asset.structured_snippet_asset.values
    FROM campaign_asset
    WHERE campaign.id = {camp_id}
"""
for r in ga_service.search(customer_id=cid, query=q_assets):
    a = r.asset
    ca = r.campaign_asset
    extra = ""
    if a.type_.name == 'SITELINK':
        extra = f"Text='{a.sitelink_asset.link_text}' URL={list(a.final_urls)}"
    elif a.type_.name == 'CALLOUT':
        extra = f"Text='{a.callout_asset.callout_text}'"
    elif a.type_.name == 'CALL':
        extra = f"Phone='{a.call_asset.phone_number}' ConvState={a.call_asset.call_conversion_reporting_state.name}"
    elif a.type_.name == 'STRUCTURED_SNIPPET':
        extra = f"{a.structured_snippet_asset.header}: {list(a.structured_snippet_asset.values)}"
    print(f"  [{ca.field_type.name}] Status={ca.status.name} | Policy={a.policy_summary.approval_status.name} | {extra}")

print("\n=== 3. ASSET AUTOMATION & CALL REPORTING SETTINGS ===")
q_auto = f"""
    SELECT campaign.asset_automation_settings, campaign.advertising_channel_type
    FROM campaign WHERE campaign.id = {camp_id}
"""
for r in ga_service.search(customer_id=cid, query=q_auto):
    print("  Automation:", [(s.asset_automation_type.name, s.asset_automation_status.name) for s in r.campaign.asset_automation_settings])

print("\n=== 4. NEGATIVE KEYWORDS CONFLICT CHECK ===")
q_neg = f"""
    SELECT campaign_criterion.keyword.text, campaign_criterion.keyword.match_type
    FROM campaign_criterion
    WHERE campaign.id = {camp_id} AND campaign_criterion.type = 'KEYWORD' AND campaign_criterion.negative = TRUE
"""
negs = [(r.campaign_criterion.keyword.text.lower(), r.campaign_criterion.keyword.match_type.name) for r in ga_service.search(customer_id=cid, query=q_neg)]
print(f"Total campaign negatives: {len(negs)}")
print("Negatives:", sorted([n[0] for n in negs]))

q_pos = f"""
    SELECT ad_group.name, ad_group_criterion.keyword.text, ad_group_criterion.keyword.match_type,
           ad_group_criterion.approval_status, ad_group_criterion.system_serving_status
    FROM ad_group_criterion
    WHERE campaign.id = {camp_id} AND ad_group.status = 'ENABLED'
      AND ad_group_criterion.status = 'ENABLED' AND ad_group_criterion.type = 'KEYWORD'
      AND ad_group_criterion.negative = false
"""
pos_kws = list(ga_service.search(customer_id=cid, query=q_pos))
print(f"\nTotal active positive keywords: {len(pos_kws)}")
low_vol = [r for r in pos_kws if r.ad_group_criterion.system_serving_status.name != 'ELIGIBLE']
print(f"Rarely shown / low search volume keywords: {len(low_vol)}")
for r in low_vol[:15]:
    print(f"  [{r.ad_group.name}] {r.ad_group_criterion.keyword.text} -> {r.ad_group_criterion.system_serving_status.name}")

# Check negative conflicts
conflicts = []
for r in pos_kws:
    pt = r.ad_group_criterion.keyword.text.lower()
    for nt, nmt in negs:
        if nt in pt.split() or (len(nt.split()) > 1 and nt in pt):
            conflicts.append((r.ad_group.name, pt, nt, nmt))
print(f"Negative keyword conflicts: {len(conflicts)}")
for c in conflicts[:20]:
    print("  CONFLICT:", c)
