import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

client = get_google_ads_client()
ga = client.get_service('GoogleAdsService')
cid = '5413577815'

print("=" * 60)
print("MARMARA ÇEKİCİ (541-357-7815) FULL AUDIT")
print("=" * 60)

# 1. All campaigns
print("\n--- TÜM KAMPANYALAR ---")
q = """SELECT campaign.id, campaign.name, campaign.status, campaign.serving_status,
       campaign_budget.amount_micros, metrics.clicks, metrics.impressions,
       metrics.conversions, metrics.cost_micros, metrics.search_impression_share,
       metrics.search_budget_lost_impression_share, metrics.search_rank_lost_impression_share
       FROM campaign
       WHERE segments.date DURING LAST_30_DAYS"""
for r in ga.search(customer_id=cid, query=q):
    c = r.campaign
    b = r.campaign_budget
    m = r.metrics
    print(f"\nID: {c.id} | {c.name}")
    print(f"Status: {c.status.name} | Serving: {c.serving_status.name}")
    print(f"Budget: {b.amount_micros/1e6:.0f} TL/gun")
    print(f"Clicks: {m.clicks} | Impressions: {m.impressions} | Conversions: {m.conversions}")
    print(f"Cost: {m.cost_micros/1e6:.2f} TL")
    try:
        print(f"Search IS: {m.search_impression_share:.1%}")
        print(f"Budget Lost IS: {m.search_budget_lost_impression_share:.1%}")
        print(f"Rank Lost IS: {m.search_rank_lost_impression_share:.1%}")
    except:
        pass

# 2. All ad groups
print("\n--- TÜM AD GROUPS ---")
q2 = """SELECT ad_group.id, ad_group.name, ad_group.status, campaign.id, campaign.name,
        metrics.clicks, metrics.impressions
        FROM ad_group
        WHERE segments.date DURING LAST_30_DAYS"""
for r in ga.search(customer_id=cid, query=q2):
    ag = r.ad_group
    m = r.metrics
    print(f"AG {ag.id} '{ag.name}' [{ag.status.name}] | Camp={r.campaign.id} | Clicks={m.clicks} | Impr={m.impressions}")

# 3. All ads + approval status
print("\n--- REKLAMLAR VE ONAY DURUMU ---")
q3 = """SELECT ad_group_ad.ad.id, ad_group_ad.status, ad_group_ad.policy_summary.approval_status,
        ad_group_ad.policy_summary.review_status, campaign.id, ad_group.name
        FROM ad_group_ad"""
for r in ga.search(customer_id=cid, query=q3):
    ad = r.ad_group_ad
    ps = ad.policy_summary
    print(f"Ad {ad.ad.id} [{r.ad_group.name}]: Status={ad.status.name} | Approval={ps.approval_status.name} | Review={ps.review_status.name}")
    if ps.policy_topic_entries:
        for pt in ps.policy_topic_entries:
            print(f"  ⚠ Policy: {pt.topic} | type={pt.type_.name}")

# 4. Keywords - status and quality
print("\n--- ANAHTAR KELİMELER ---")
q4 = """SELECT ad_group_criterion.keyword.text, ad_group_criterion.keyword.match_type,
        ad_group_criterion.status, ad_group_criterion.approval_status,
        ad_group_criterion.quality_info.quality_score,
        metrics.clicks, metrics.impressions, metrics.average_cpc
        FROM keyword_view
        WHERE segments.date DURING LAST_30_DAYS
        ORDER BY metrics.impressions DESC
        LIMIT 30"""
for r in ga.search(customer_id=cid, query=q4):
    kw = r.ad_group_criterion
    m = r.metrics
    qs = kw.quality_info.quality_score
    print(f"[{kw.keyword.match_type.name}] '{kw.keyword.text}' | {kw.status.name} | {kw.approval_status.name} | QS={qs} | Impr={m.impressions} | Clicks={m.clicks}")

# 5. Campaign criteria (geo, device, etc.)
print("\n--- KAMPANYA KRİTERLERİ (geo, device) ---")
q5 = """SELECT campaign_criterion.criterion_id, campaign_criterion.type_,
        campaign_criterion.location.geo_target_constant,
        campaign_criterion.device.type_,
        campaign_criterion.bid_modifier,
        campaign_criterion.negative,
        campaign.id, campaign.name
        FROM campaign_criterion
        ORDER BY campaign.id"""
for r in ga.search(customer_id=cid, query=q5):
    cc = r.campaign_criterion
    if cc.type_.name in ['LOCATION', 'DEVICE']:
        loc = cc.location.geo_target_constant if cc.type_.name == 'LOCATION' else ''
        dev = cc.device.type_.name if cc.type_.name == 'DEVICE' else ''
        print(f"Camp={r.campaign.id} | Type={cc.type_.name} | Loc={loc} | Dev={dev} | Modifier={cc.bid_modifier} | Neg={cc.negative}")

# 6. Conversion actions
print("\n--- DÖNÜŞÜM AKSIYONLARI ---")
q6 = """SELECT conversion_action.id, conversion_action.name, conversion_action.status,
        conversion_action.type_
        FROM conversion_action"""
for r in ga.search(customer_id=cid, query=q6):
    ca = r.conversion_action
    print(f"ID={ca.id} | {ca.name} | Status={ca.status.name} | Type={ca.type_.name}")

# 7. Billing status
print("\n--- FATURA DURUMU ---")
q7 = """SELECT billing_setup.id, billing_setup.status, billing_setup.payments_account_info.payments_account_name
        FROM billing_setup"""
for r in ga.search(customer_id=cid, query=q7):
    bs = r.billing_setup
    print(f"Billing ID={bs.id} | Status={bs.status.name} | Account={bs.payments_account_info.payments_account_name}")

print("\nMarmara audit tamamlandi.")
