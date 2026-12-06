import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

client = get_google_ads_client()
ga = client.get_service('GoogleAdsService')

print("=" * 60)
print("GEBZE - CAMPAIGN CRITERIA (geo, device)")
print("=" * 60)
q = """SELECT campaign_criterion.criterion_id, 
        campaign_criterion.location.geo_target_constant,
        campaign_criterion.device.type_,
        campaign_criterion.bid_modifier,
        campaign_criterion.negative,
        campaign.id, campaign.name
        FROM campaign_criterion
        WHERE campaign.id = 24538258041"""
for r in ga.search(customer_id='8754671480', query=q):
    cc = r.campaign_criterion
    loc = cc.location.geo_target_constant or ''
    dev = cc.device.type_.name if hasattr(cc, 'device') else ''
    print(f"Camp={r.campaign.id} | CritID={cc.criterion_id} | Loc={loc} | Dev={dev} | Modifier={cc.bid_modifier} | Neg={cc.negative}")

print("\n" + "=" * 60)
print("MARMARA - CAMPAIGN CRITERIA (geo, device)")
print("=" * 60)
for r in ga.search(customer_id='5413577815', query=q.replace('24538258041', '24411438386')):
    cc = r.campaign_criterion
    loc = cc.location.geo_target_constant or ''
    dev = cc.device.type_.name if hasattr(cc, 'device') else ''
    print(f"Camp={r.campaign.id} | CritID={cc.criterion_id} | Loc={loc} | Dev={dev} | Modifier={cc.bid_modifier} | Neg={cc.negative}")

print("\n" + "=" * 60)
print("MARMARA - CONVERSION ACTIONS + BILLING")
print("=" * 60)
cid = '5413577815'
q2 = """SELECT conversion_action.id, conversion_action.name, conversion_action.status,
        conversion_action.type_
        FROM conversion_action"""
for r in ga.search(customer_id=cid, query=q2):
    ca = r.conversion_action
    print(f"ID={ca.id} | {ca.name} | Status={ca.status.name} | Type={ca.type_.name}")

q3 = """SELECT billing_setup.id, billing_setup.status
        FROM billing_setup"""
for r in ga.search(customer_id=cid, query=q3):
    bs = r.billing_setup
    print(f"Billing ID={bs.id} | Status={bs.status.name}")

print("\n" + "=" * 60)
print("MARMARA - SEARCH TERMS (last 30 days)")
print("=" * 60)
q4 = """SELECT search_term_view.search_term, metrics.clicks, metrics.impressions,
        metrics.conversions, metrics.cost_micros
        FROM search_term_view
        WHERE segments.date DURING LAST_30_DAYS AND campaign.id = 24411438386
        ORDER BY metrics.clicks DESC
        LIMIT 20"""
for r in ga.search(customer_id=cid, query=q4):
    st = r.search_term_view
    m = r.metrics
    print(f"'{st.search_term}' | Clicks={m.clicks} | Impr={m.impressions} | Conv={m.conversions} | Cost={m.cost_micros/1e6:.2f} TL")

print("\nTamamlandi.")
