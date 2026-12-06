import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

c = get_google_ads_client()
ga = c.get_service('GoogleAdsService')
cid = '2098446709'
camp = '23138780865'

print("=== 1. KAMPANYA AYARLARI ===")
q1 = f"""SELECT campaign.id, campaign.name, campaign.status,
                campaign.bidding_strategy_type,
                campaign.target_spend.cpc_bid_ceiling_micros,
                campaign.maximize_conversions.target_cpa_micros,
                campaign_budget.amount_micros,
                campaign.network_settings.target_search_network,
                campaign.network_settings.target_content_network,
                campaign.geo_target_type_setting.positive_geo_target_type
         FROM campaign WHERE campaign.id = {camp}"""
for r in ga.search(customer_id=cid, query=q1):
    cp = r.campaign
    print(f"Name='{cp.name}' Status={cp.status.name} Strat={cp.bidding_strategy_type.name} "
          f"Ceiling={cp.target_spend.cpc_bid_ceiling_micros/1e6:.0f}TL Budget={r.campaign_budget.amount_micros/1e6:.0f}TL "
          f"SearchPartners={cp.network_settings.target_search_network} Display={cp.network_settings.target_content_network} "
          f"GeoPos={cp.geo_target_type_setting.positive_geo_target_type.name}")

print("\n=== 2. HAFTALIK PERFORMANS (SON 90 GUN) ===")
q2 = f"""SELECT segments.week, metrics.impressions, metrics.clicks, metrics.cost_micros,
                metrics.average_cpc, metrics.conversions, metrics.all_conversions,
                metrics.search_impression_share, metrics.search_budget_lost_impression_share,
                metrics.search_rank_lost_impression_share
         FROM campaign
         WHERE campaign.id = {camp} AND segments.date BETWEEN '2026-08-29' AND '2026-11-27'
         ORDER BY segments.week DESC"""
tot_c, tot_cost, tot_conv = 0, 0.0, 0.0
for r in ga.search(customer_id=cid, query=q2):
    m = r.metrics
    tot_c += m.clicks; tot_cost += m.cost_micros/1e6; tot_conv += m.conversions
    cpa = (m.cost_micros/1e6 / m.conversions) if m.conversions else 0
    print(f"  Hafta {r.segments.week}: Impr={m.impressions} Click={m.clicks} Cost={m.cost_micros/1e6:.0f}TL "
          f"AvgCPC={m.average_cpc/1e6:.0f}TL Conv={m.conversions} CPA={cpa:.0f}TL | "
          f"IS={m.search_impression_share:.0%} BudLost={m.search_budget_lost_impression_share:.0%} RankLost={m.search_rank_lost_impression_share:.0%}")
print(f"90 GUN TOPLAM: Click={tot_c} Cost={tot_cost:.0f}TL Conv={tot_conv} CPA={(tot_cost/tot_conv if tot_conv else 0):.0f}TL")

print("\n=== 3. AD GROUPS & DEVICE & TOP SEARCH TERMS (30 GUN) ===")
q_ag = f"""SELECT ad_group.id, ad_group.name, ad_group.status,
                  metrics.clicks, metrics.cost_micros, metrics.conversions
           FROM ad_group WHERE campaign.id = {camp} AND segments.date DURING LAST_30_DAYS"""
for r in ga.search(customer_id=cid, query=q_ag):
    m = r.metrics
    print(f"  AG '{r.ad_group.name}' [{r.ad_group.status.name}]: Click={m.clicks} Cost={m.cost_micros/1e6:.0f}TL Conv={m.conversions}")

q_dev = f"""SELECT segments.device, metrics.clicks, metrics.cost_micros, metrics.conversions
            FROM campaign WHERE campaign.id = {camp} AND segments.date DURING LAST_30_DAYS"""
for r in ga.search(customer_id=cid, query=q_dev):
    m = r.metrics
    print(f"  Device {r.segments.device.name}: Click={m.clicks} Cost={m.cost_micros/1e6:.0f}TL Conv={m.conversions}")

q_st = f"""SELECT search_term_view.search_term, metrics.clicks, metrics.cost_micros, metrics.conversions
           FROM search_term_view WHERE campaign.id = {camp} AND segments.date DURING LAST_30_DAYS
           ORDER BY metrics.cost_micros DESC LIMIT 25"""
print("\n  Top 25 Harcayan Arama Terimi (30g):")
for r in ga.search(customer_id=cid, query=q_st):
    m = r.metrics
    if m.clicks > 0:
        print(f"    '{r.search_term_view.search_term}' -> Click={m.clicks} Cost={m.cost_micros/1e6:.0f}TL (Avg={m.cost_micros/1e6/m.clicks:.0f}TL) Conv={m.conversions}")
