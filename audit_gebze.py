import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

client = get_google_ads_client()
ga = client.get_service('GoogleAdsService')
cid = '8754671480'

print("=" * 60)
print("GEBZE ÇEKİCİ (875-467-1480) FULL AUDIT")
print("=" * 60)

# 1. Campaign status + serving status + budget
print("\n--- KAMPANYA DURUMU ---")
q = """SELECT campaign.id, campaign.name, campaign.status, campaign.serving_status,
       campaign_budget.amount_micros, metrics.clicks, metrics.impressions,
       metrics.conversions, metrics.cost_micros, metrics.search_impression_share,
       metrics.search_rank_lost_impression_share, metrics.search_budget_lost_impression_share
       FROM campaign
       WHERE segments.date DURING LAST_7_DAYS AND campaign.id = 24538258041"""
for r in ga.search(customer_id=cid, query=q):
    c = r.campaign
    b = r.campaign_budget
    m = r.metrics
    print(f"ID: {c.id} | {c.name}")
    print(f"Status: {c.status.name} | Serving: {c.serving_status.name}")
    print(f"Budget: {b.amount_micros/1e6:.0f} TL/gun")
    print(f"Clicks: {m.clicks} | Impressions: {m.impressions} | Conversions: {m.conversions}")
    print(f"Cost: {m.cost_micros/1e6:.2f} TL")
    print(f"Search Imp Share: {m.search_impression_share:.1%}")
    print(f"Budget Lost IS: {m.search_budget_lost_impression_share:.1%}")
    print(f"Rank Lost IS: {m.search_rank_lost_impression_share:.1%}")

# 2. Ad approval status
print("\n--- REKLAM ONAY DURUMU ---")
q2 = """SELECT ad_group_ad.ad.id, ad_group_ad.status, ad_group_ad.policy_summary.approval_status,
        ad_group_ad.policy_summary.review_status,
        ad_group_ad.ad.final_urls
        FROM ad_group_ad
        WHERE campaign.id = 24538258041"""
for r in ga.search(customer_id=cid, query=q2):
    ad = r.ad_group_ad
    ps = ad.policy_summary
    print(f"Ad {ad.ad.id}: Status={ad.status.name} | Approval={ps.approval_status.name} | Review={ps.review_status.name}")
    if ps.policy_topic_entries:
        for pt in ps.policy_topic_entries:
            print(f"  Policy Issue: {pt.topic} | type={pt.type_.name}")

# 3. Keyword status + quality score
print("\n--- ANAHTAR KELİME DURUMU (ilk 20) ---")
q3 = """SELECT ad_group_criterion.keyword.text, ad_group_criterion.keyword.match_type,
        ad_group_criterion.status, ad_group_criterion.approval_status,
        ad_group_criterion.quality_info.quality_score,
        ad_group_criterion.quality_info.search_predicted_ctr,
        metrics.clicks, metrics.impressions, metrics.average_cpc
        FROM keyword_view
        WHERE segments.date DURING LAST_7_DAYS AND campaign.id = 24538258041
        ORDER BY metrics.impressions DESC
        LIMIT 20"""
for r in ga.search(customer_id=cid, query=q3):
    kw = r.ad_group_criterion
    m = r.metrics
    qs = kw.quality_info.quality_score
    print(f"[{kw.keyword.match_type.name}] '{kw.keyword.text}' | Status={kw.status.name} | Approval={kw.approval_status.name} | QS={qs} | Impr={m.impressions} | Clicks={m.clicks}")

# 4. Search terms (what actually triggered ads)
print("\n--- ARAMA TERİMLERİ (son 7 gün) ---")
q4 = """SELECT search_term_view.search_term, metrics.clicks, metrics.impressions,
        metrics.conversions, metrics.cost_micros, metrics.ctr
        FROM search_term_view
        WHERE segments.date DURING LAST_7_DAYS AND campaign.id = 24538258041
        ORDER BY metrics.clicks DESC
        LIMIT 20"""
found = False
for r in ga.search(customer_id=cid, query=q4):
    found = True
    st = r.search_term_view
    m = r.metrics
    print(f"'{st.search_term}' | Clicks={m.clicks} | Impr={m.impressions} | Conv={m.conversions} | Cost={m.cost_micros/1e6:.2f} TL | CTR={m.ctr:.1%}")
if not found:
    print("Hic arama terimi yok (hic tetiklenmemis veya veri yok)")

# 5. Geographic performance
print("\n--- KONUM PERFORMANSI ---")
q5 = """SELECT geographic_view.country_criterion_id, geographic_view.location_type,
        metrics.clicks, metrics.impressions, metrics.cost_micros
        FROM geographic_view
        WHERE segments.date DURING LAST_7_DAYS AND campaign.id = 24538258041
        ORDER BY metrics.impressions DESC"""
found = False
for r in ga.search(customer_id=cid, query=q5):
    found = True
    gv = r.geographic_view
    m = r.metrics
    if m.impressions > 0 or m.clicks > 0:
        print(f"Location type={gv.location_type.name} | Clicks={m.clicks} | Impr={m.impressions} | Cost={m.cost_micros/1e6:.2f} TL")
if not found:
    print("Konum verisi yok")

# 6. Conversion actions
print("\n--- DÖNÜŞÜM AKSIYONLARI ---")
q6 = """SELECT conversion_action.id, conversion_action.name, conversion_action.status,
        conversion_action.type_, conversion_action.counting_type
        FROM conversion_action"""
for r in ga.search(customer_id=cid, query=q6):
    ca = r.conversion_action
    print(f"ID={ca.id} | {ca.name} | Status={ca.status.name} | Type={ca.type_.name}")

print("\nAudit tamamlandi.")
