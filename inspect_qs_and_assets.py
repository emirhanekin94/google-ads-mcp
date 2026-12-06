import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

c = get_google_ads_client()
ga = c.get_service('GoogleAdsService')

# 1. Gebze full ads + assets + all active keywords
cid = '8754671480'
camp = '24538258041'

print("=== GEBZE RSA REKLAMLARI ===")
q_ads = f"""
SELECT ad_group_ad.ad.id, ad_group_ad.status, ad_group_ad.ad_strength,
       ad_group_ad.ad.responsive_search_ad.headlines,
       ad_group_ad.ad.responsive_search_ad.descriptions,
       ad_group_ad.ad.responsive_search_ad.path1,
       ad_group_ad.ad.responsive_search_ad.path2,
       ad_group_ad.ad.final_urls,
       ad_group_ad.policy_summary.approval_status
FROM ad_group_ad
WHERE campaign.id = {camp} AND ad_group_ad.status = 'ENABLED'
"""
for r in ga.search(customer_id=cid, query=q_ads):
    ad = r.ad_group_ad
    rsa = ad.ad.responsive_search_ad
    print(f"\nAd {ad.ad.id} | Strength={ad.ad_strength.name} | Approval={ad.policy_summary.approval_status.name}")
    print(f"  URL={list(ad.ad.final_urls)} | Path=/{rsa.path1}/{rsa.path2}")
    print("  Headlines:", [(h.text, h.pinned_field.name if h.pinned_field else '') for h in rsa.headlines])
    print("  Descriptions:", [(d.text, d.pinned_field.name if d.pinned_field else '') for d in rsa.descriptions])

print("\n=== GEBZE CAMPAIGN ASSETS (CALL, SITELINK, CALLOUT...) ===")
q_ast = f"""
SELECT campaign_asset.field_type, campaign_asset.status,
       asset.id, asset.type_, asset.call_asset.phone_number,
       asset.call_asset.call_conversion_action,
       asset.sitelink_asset.link_text,
       asset.callout_asset.callout_text,
       campaign_asset.primary_status
FROM campaign_asset
WHERE campaign.id = {camp}
"""
try:
    for r in ga.search(customer_id=cid, query=q_ast):
        ca = r.campaign_asset
        a = r.asset
        extra = a.call_asset.phone_number or a.sitelink_asset.link_text or a.callout_asset.callout_text or ''
        print(f"  {ca.field_type.name} | status={ca.status.name} | primary={ca.primary_status.name} | {extra}")
except Exception as e:
    print("Asset err:", e)

print("\n=== GEBZE AKTIF ANAHTAR KELIMELER (TUMU) ===")
q_kw = f"""
SELECT ad_group_criterion.keyword.text, ad_group_criterion.keyword.match_type,
       ad_group_criterion.system_serving_status,
       ad_group_criterion.quality_info.quality_score,
       ad_group_criterion.position_estimates.first_page_cpc_micros,
       ad_group_criterion.position_estimates.top_of_page_cpc_micros,
       metrics.impressions, metrics.clicks
FROM keyword_view
WHERE campaign.id = {camp} AND ad_group_criterion.status = 'ENABLED'
  AND segments.date DURING LAST_7_DAYS
ORDER BY metrics.impressions DESC, ad_group_criterion.position_estimates.top_of_page_cpc_micros DESC
"""
kws = list(ga.search(customer_id=cid, query=q_kw))
print(f"Toplam aktif KW: {len(kws)}")
low_vol = [r for r in kws if r.ad_group_criterion.system_serving_status.name != 'ELIGIBLE']
print(f"ELIGIBLE olmayan KW sayisi: {len(low_vol)}")
for r in low_vol[:15]:
    print(f"  NON-ELIGIBLE: [{r.ad_group_criterion.keyword.match_type.name}] '{r.ad_group_criterion.keyword.text}' -> {r.ad_group_criterion.system_serving_status.name}")
print("En yuksek 1stPage tahmini olan 20 KW:")
for r in kws[:25]:
    kc = r.ad_group_criterion
    pe = kc.position_estimates
    print(f"  [{kc.keyword.match_type.name}] '{kc.keyword.text}' | {kc.system_serving_status.name} | QS={kc.quality_info.quality_score} | 1stP={pe.first_page_cpc_micros/1e6:.1f} TopP={pe.top_of_page_cpc_micros/1e6:.1f} | Impr={r.metrics.impressions} Clk={r.metrics.clicks}")

# 2. Marmara Ads + Assets + Active KWs count + Location names
cid_m = '5413577815'
camp_m = '24411438386'
print("\n=== MARMARA REKLAMLAR + ASSETS ===")
for r in ga.search(customer_id=cid_m, query=q_ads.replace(camp, camp_m)):
    ad = r.ad_group_ad
    rsa = ad.ad.responsive_search_ad
    print(f"\nAd {ad.ad.id} | Strength={ad.ad_strength.name} | URL={list(ad.ad.final_urls)}")
    print("  Headlines:", [h.text for h in rsa.headlines[:6]])

try:
    for r in ga.search(customer_id=cid_m, query=q_ast.replace(camp, camp_m)):
        ca = r.campaign_asset
        a = r.asset
        extra = a.call_asset.phone_number or a.sitelink_asset.link_text or a.callout_asset.callout_text or ''
        print(f"  {ca.field_type.name} | status={ca.status.name} | primary={ca.primary_status.name} | {extra}")
except Exception as e:
    print("Marmara asset err:", e)
