import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

c = get_google_ads_client()
ga = c.get_service('GoogleAdsService')
cid = '2098446709'
camp = '23138780865'

print("=== 1. TOP IS / ABS TOP IS + SAATLIK BREAKDOWN (30G) ===")
q_top = f"""SELECT metrics.search_impression_share, metrics.search_top_impression_share,
                   metrics.search_absolute_top_impression_share, metrics.average_cpc
            FROM campaign WHERE campaign.id = {camp} AND segments.date DURING LAST_30_DAYS"""
for r in ga.search(customer_id=cid, query=q_top):
    m = r.metrics
    print(f"30g IS={m.search_impression_share:.0%} TopIS={m.search_top_impression_share:.0%} "
          f"AbsTopIS={m.search_absolute_top_impression_share:.0%} AvgCPC={m.average_cpc/1e6:.0f}TL")

print("\n=== 2. KEYWORD QUALITY SCORE + POSITION ESTIMATES + COST (30G) ===")
q_kw = f"""SELECT ad_group.name, ad_group_criterion.keyword.text, ad_group_criterion.keyword.match_type,
                  ad_group_criterion.quality_info.quality_score,
                  ad_group_criterion.quality_info.search_predicted_ctr,
                  ad_group_criterion.quality_info.creative_quality_score,
                  ad_group_criterion.quality_info.post_click_quality_score,
                  ad_group_criterion.position_estimates.first_page_cpc_micros,
                  ad_group_criterion.position_estimates.top_of_page_cpc_micros,
                  metrics.impressions, metrics.clicks, metrics.cost_micros, metrics.conversions
           FROM keyword_view
           WHERE campaign.id = {camp} AND ad_group_criterion.status = 'ENABLED' AND ad_group.status = 'ENABLED'
             AND segments.date DURING LAST_30_DAYS
           ORDER BY metrics.cost_micros DESC LIMIT 35"""
for r in ga.search(customer_id=cid, query=q_kw):
    kc = r.ad_group_criterion; qi = kc.quality_info; pe = kc.position_estimates; m = r.metrics
    avg_cpc = (m.cost_micros/1e6/m.clicks) if m.clicks else 0
    print(f"  [{r.ad_group.name}] [{kc.keyword.match_type.name}] '{kc.keyword.text}' | "
          f"QS={qi.quality_score} (CTR={qi.search_predicted_ctr.name} Ad={qi.creative_quality_score.name} LP={qi.post_click_quality_score.name}) | "
          f"1stP={pe.first_page_cpc_micros/1e6:.0f} TopP={pe.top_of_page_cpc_micros/1e6:.0f} | "
          f"Impr={m.impressions} Clk={m.clicks} Cost={m.cost_micros/1e6:.0f}TL (Avg={avg_cpc:.0f}TL) Conv={m.conversions}")

print("\n=== 3. AD STRENGTHS & ASSETS ===")
q_ad = f"""SELECT ad_group.name, ad_group_ad.ad.id, ad_group_ad.ad_strength, ad_group_ad.ad.final_urls
           FROM ad_group_ad WHERE campaign.id = {camp} AND ad_group_ad.status = 'ENABLED' AND ad_group.status = 'ENABLED'"""
for r in ga.search(customer_id=cid, query=q_ad):
    print(f"  [{r.ad_group.name}] Ad {r.ad_group_ad.ad.id} Strength={r.ad_group_ad.ad_strength.name} URL={list(r.ad_group_ad.ad.final_urls)}")

print("\n=== 4. CRITERION BID MODIFIERS, SCHEDULE, IP BLOCK, NEGATIVE COUNT ===")
q_sch = f"""SELECT campaign_criterion.ad_schedule.day_of_week, campaign_criterion.ad_schedule.start_hour,
                   campaign_criterion.ad_schedule.end_hour, campaign_criterion.bid_modifier
            FROM campaign_criterion WHERE campaign.id = {camp} AND campaign_criterion.type = 'AD_SCHEDULE'"""
schs = list(ga.search(customer_id=cid, query=q_sch))
print(f"Ad schedules ({len(schs)}):")
for r in schs[:10]:
    s = r.campaign_criterion.ad_schedule
    print(f"  {s.day_of_week.name} {s.start_hour:02d}-{s.end_hour:02d} mod={r.campaign_criterion.bid_modifier}")

q_ip = f"SELECT campaign_criterion.ip_block.ip_address FROM campaign_criterion WHERE campaign.id = {camp} AND campaign_criterion.type = 'IP_BLOCK'"
ips = [r.campaign_criterion.ip_block.ip_address for r in ga.search(customer_id=cid, query=q_ip)]
print(f"IP exclusions ({len(ips)}): {ips}")

q_neg = f"SELECT campaign_criterion.keyword.text, campaign_criterion.keyword.match_type FROM campaign_criterion WHERE campaign.id = {camp} AND campaign_criterion.negative = TRUE AND campaign_criterion.type = 'KEYWORD'"
negs = [(r.campaign_criterion.keyword.text, r.campaign_criterion.keyword.match_type.name) for r in ga.search(customer_id=cid, query=q_neg)]
print(f"Campaign negatives count: {len(negs)}")

q_loc = f"""SELECT campaign_criterion.location.geo_target_constant, campaign_criterion.proximity.radius,
                   campaign_criterion.bid_modifier, campaign_criterion.negative
            FROM campaign_criterion WHERE campaign.id = {camp} AND campaign_criterion.type IN ('LOCATION', 'PROXIMITY')"""
for r in ga.search(customer_id=cid, query=q_loc):
    cc = r.campaign_criterion
    print(f"  LOC/PROX loc={cc.location.geo_target_constant} prox_r={cc.proximity.radius} neg={cc.negative} mod={cc.bid_modifier}")

print("\n=== 5. SAATLIK PERFORMANS (30G) ===")
q_hr = f"""SELECT segments.hour, metrics.impressions, metrics.clicks, metrics.cost_micros, metrics.conversions
           FROM campaign WHERE campaign.id = {camp} AND segments.date DURING LAST_30_DAYS ORDER BY segments.hour"""
for r in ga.search(customer_id=cid, query=q_hr):
    m = r.metrics
    if m.clicks > 0:
        print(f"  {r.segments.hour:02d}:00 | Impr={m.impressions} Clk={m.clicks} Cost={m.cost_micros/1e6:.0f}TL Avg={m.cost_micros/1e6/m.clicks:.0f}TL Conv={m.conversions}")

print("\n=== 6. TUM ARAMA TERIMLERI (30G, 26-50) ===")
q_st2 = f"""SELECT search_term_view.search_term, metrics.clicks, metrics.cost_micros, metrics.conversions
            FROM search_term_view WHERE campaign.id = {camp} AND segments.date DURING LAST_30_DAYS
            ORDER BY metrics.cost_micros DESC LIMIT 60"""
for i, r in enumerate(ga.search(customer_id=cid, query=q_st2)):
    if i >= 20 and r.metrics.clicks > 0:
        print(f"  '{r.search_term_view.search_term}' -> Clk={r.metrics.clicks} Cost={r.metrics.cost_micros/1e6:.0f}TL Conv={r.metrics.conversions}")
